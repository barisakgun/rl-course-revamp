#!/usr/bin/env python3
"""Check the numbers in Claude's Week 8 suggestion (analysis/lecture_suggestions/actor_critic_ppo_claude.md).

Claude-owned helper (`_claude`). Standard library only. Exact fractions where possible.

The example is the Week 7 fork (policy_gradients E1, C09-C10):
  Start --up, +2--> High, Start --down, +2--> Low;
  High: up +4, down +2, then the end; Low: up +2, down 0, then the end.
One shared preference theta for up (0 for down): p = pi(up) = e^theta / (1 + e^theta).
Scores: up 1 - p, down -p. gamma = 1 unless stated.

Sections:
  1. true values at theta = 0; the poor critic (4, 0, 3) of C10
  2. expected first-decision update as a function of the critic, (h - l)/4
  3. one full one-step actor-critic episode (book box, per-step updates)
  4. n-step advantages, lambda-return and GAE on every episode
  5. expected update and variance of the GAE estimator against lambda (poor and exact critic)
  6. importance sampling in High: estimate, variance, support
  7. PPO clipped surrogate: four sign cases; where the fork's clip binds
  8. entropy of the fork's policy, its gradient, the regularized optimum
  9. KL between the old and the new policy in High
 10. short corridor (book Example 13.1): surrogate objective against the true J (update drift)
"""
from fractions import Fraction as F
import math

UP, DOWN = 'up', 'down'
REWARD = {('Start', UP): 2, ('Start', DOWN): 2, ('High', UP): 4, ('High', DOWN): 2,
          ('Low', UP): 2, ('Low', DOWN): 0}
NEXT = {('Start', UP): 'High', ('Start', DOWN): 'Low'}
EPISODES = [(UP, UP), (UP, DOWN), (DOWN, UP), (DOWN, DOWN)]
HALF = F(1, 2)


def score(a, p):
    return 1 - p if a == UP else -p


def episode(acts):
    """States, actions, rewards of one episode: S0 = Start, S1 = High or Low, then the end (None)."""
    s1 = NEXT[('Start', acts[0])]
    states = ['Start', s1, None]
    rewards = [REWARD[('Start', acts[0])], REWARD[(s1, acts[1])]]
    return states, list(acts), rewards


def deltas(acts, v, gamma=1):
    states, _, rewards = episode(acts)
    val = lambda s: 0 if s is None else v[s]
    return [rewards[t] + gamma * val(states[t + 1]) - val(states[t]) for t in range(2)]


def gae(acts, v, lam, gamma=1):
    d = deltas(acts, v, gamma)
    a1 = d[1]
    a0 = d[0] + gamma * lam * a1
    return [a0, a1]


def mean_var(xs, ws=None):
    if ws is None:
        ws = [F(1, len(xs))] * len(xs)
    m = sum(w * x for w, x in zip(ws, xs))
    var = sum(w * (x - m) ** 2 for w, x in zip(ws, xs))
    return m, var


def section(title):
    print(f'\n== {title}')


# 1 ------------------------------------------------------------------
section('1. Values at theta = 0, gamma = 1')
p = HALF
v_true = {'High': p * 4 + (1 - p) * 2, 'Low': p * 2 + (1 - p) * 0}
v_true['Start'] = 2 + p * v_true['High'] + (1 - p) * v_true['Low']
print('v^pi =', {k: str(x) for k, x in v_true.items()})
assert v_true == {'High': 3, 'Low': 1, 'Start': 4}
poor = {'Start': F(4), 'High': F(0), 'Low': F(3)}
print('poor critic (C10) =', {k: str(x) for k, x in poor.items()})

# 2 ------------------------------------------------------------------
section('2. Expected update at theta = 0 with a critic (s, h, l)')


def expected_update(v, lam=0, gamma=1, p=HALF):
    """Mean over the four episodes of sum_t A_hat_t * score_t (no outer gamma^t; gamma = 1 here anyway)."""
    vals, ws = [], []
    for acts in EPISODES:
        pr = (p if acts[0] == UP else 1 - p) * (p if acts[1] == UP else 1 - p)
        a = gae(acts, v, lam, gamma)
        vals.append(a[0] * score(acts[0], p) + a[1] * score(acts[1], p))
        ws.append(pr)
    return mean_var(vals, ws), vals


for name, v in (('true', v_true), ('poor', poor)):
    (m, _), _ = expected_update(v, lam=0)
    first = (v['High'] - v['Low']) / 4
    print(f'{name}: one-step expected update {m} = first decision (h - l)/4 = {first} + second 1/2')
    assert m == first + HALF
print('sign flips when h - l < -2')
after = dict(poor, High=F(2), Start=F(3))
(m_after, _), _ = expected_update(after, lam=0)
print('critic after one episode of TD(0), alpha_w = 1/2 (3, 2, 3): expected update', m_after)
assert m_after == F(1, 4)

# 3 ------------------------------------------------------------------
section('3. One-step actor-critic, episode Start-up-High-up-end, poor critic, alpha_w = 0.5, alpha_theta = 0.1')
theta, w = 0.0, {k: float(x) for k, x in poor.items()}
alpha_w, alpha_th = 0.5, 0.1
states, acts, rewards = episode((UP, UP))
for t in range(2):
    s, a, r, s2 = states[t], acts[t], rewards[t], states[t + 1]
    pt = 1 / (1 + math.exp(-theta))
    d = r + (0 if s2 is None else w[s2]) - w[s]
    w[s] += alpha_w * d
    sc = score(a, pt)
    theta += alpha_th * d * sc  # gamma = 1, so I = 1
    print(f't={t}: p={pt:.4f} delta={d:+.3f} score={sc:+.4f} -> w[{s}]={w[s]:.3f}, theta={theta:+.4f}')
assert abs(theta - (-0.1 + 0.4 / (1 + math.exp(-0.1)))) < 1e-12

# 4 ------------------------------------------------------------------
section('4. n-step advantages, lambda-return and GAE (gamma = 1)')
for v_name, v in (('poor', poor), ('true', v_true)):
    for acts in EPISODES:
        states, _, rewards = episode(acts)
        d = deltas(acts, v)
        g01 = rewards[0] + v[states[1]]
        g0 = rewards[0] + rewards[1]
        a1step, a2step = g01 - v['Start'], g0 - v['Start']
        assert a1step == d[0] and a2step == d[0] + d[1]  # telescoping
        for lam in (F(0), HALF, F(1)):
            glam = (1 - lam) * g01 + lam * g0
            assert glam - v['Start'] == gae(acts, v, lam)[0]
        print(f'{v_name} {acts}: delta0={d[0]}, delta1={d[1]}, G0:1={g01}, G0={g0}, '
              f'A0(lam)= {d[0]} + {d[1]}*lam')

# 5 ------------------------------------------------------------------
section('5. GAE estimator at theta = 0 against lambda')
for v_name, v in (('poor', poor), ('true', v_true)):
    for lam in (F(0), F(1, 5), HALF, F(1)):
        (m, var), vals = expected_update(v, lam)
        print(f'{v_name} lambda={lam}: per-episode {[str(x) for x in vals]}, mean {m}, variance {var}')
    if v_name == 'poor':
        for lam in (F(0), F(1, 5), HALF, F(1)):
            assert expected_update(v, lam)[0][0] == (5 * lam - 1) / 4

# 6 ------------------------------------------------------------------
section('6. Importance sampling in High: old p = 1/2, new p = 3/4')
p_old, p_new = HALF, F(3, 4)
true_new = p_new * 4 + (1 - p_new) * 2
rho = {UP: p_new / p_old, DOWN: (1 - p_new) / (1 - p_old)}
samples = [rho[UP] * 4, rho[DOWN] * 2]
m, var = mean_var(samples, [p_old, 1 - p_old])
print(f'true J_High(new) = {true_new}; ratios up {rho[UP]}, down {rho[DOWN]}; samples {samples}; '
      f'mean {m}, variance {var}')
assert m == true_new == F(7, 2) and var == F(25, 4)
_, var_on = mean_var([F(4), F(2)], [p_new, 1 - p_new])
print('on-policy sampling from the new policy: variance', var_on)
# support: old policy never chooses down
est = p_new / 1 * 4
print(f'old p = 1: every sample is up, estimate {est}, true {true_new}; the missing part is (1/4)(2) = 1/2')
# rare action: old p = 0.9, new p = 0.5
p_old2, p_new2 = F(9, 10), HALF
rho2 = {UP: p_new2 / p_old2, DOWN: (1 - p_new2) / (1 - p_old2)}
m2, var2 = mean_var([rho2[UP] * 4, rho2[DOWN] * 2], [p_old2, 1 - p_old2])
print(f'old p = 0.9, new p = 0.5: ratios {rho2[UP]}, {rho2[DOWN]}; mean {m2} (true 3), variance {float(var2):.3f}')

# 7 ------------------------------------------------------------------
section('7. PPO clipped surrogate, epsilon = 0.2')
eps = F(1, 5)


def clip(x, lo, hi):
    return max(lo, min(hi, x))


for adv in (F(2), F(-2)):
    for r in (F(3, 2), HALF, F(1)):
        unclipped, clipped = r * adv, clip(r, 1 - eps, 1 + eps) * adv
        term = min(unclipped, clipped)
        grad_zero = term == clipped and unclipped != clipped
        print(f'A={adv} rho={r}: rho*A={unclipped}, clip*A={clipped}, min={term}, '
              f'{"zero gradient" if grad_zero else "gradient flows"}')
# Fork, decision in High, old p = 1/2, advantages +1 (up), -1 (down) under the old policy
for pn in (F(1, 2), F(3, 5), F(3, 4)):
    terms = []
    for a, adv, po, pa in ((UP, 1, p_old, pn), (DOWN, -1, 1 - p_old, 1 - pn)):
        r = pa / po
        terms.append(po * min(r * adv, clip(r, 1 - eps, 1 + eps) * adv))
    print(f'new p = {pn}: clipped surrogate in High {sum(terms)} (unclipped would be {2 * pn - 1})')
print('both clips bind from p = 0.6, theta = ln 1.5 =', round(math.log(1.5), 4))

# 8 ------------------------------------------------------------------
section('8. Entropy')


def entropy(p):
    return -sum(x * math.log(x) for x in (p, 1 - p) if x > 0)


for pp in (0.5, 0.75, 0.9, 0.99):
    print(f'p={pp}: H={entropy(pp):.4f}')
for th in (0.0, 1.0, 2.0):
    pp = 1 / (1 + math.exp(-th))
    num = (entropy(1 / (1 + math.exp(-(th + 1e-6)))) - entropy(1 / (1 + math.exp(-(th - 1e-6))))) / 2e-6
    print(f'theta={th}: dH/dtheta={num:.4f}, formula -theta p(1-p)={-th * pp * (1 - pp):.4f}')
    assert abs(num + th * pp * (1 - pp)) < 1e-6
# regularized objective J + beta * E[sum_t H(pi(.|S_t))] = 2 + 4p + 2 beta H(p): stationary at theta = 2 / beta
for beta in (0.5, 1.0, 2.0):
    th = 2 / beta
    pp = 1 / (1 + math.exp(-th))
    grad = 4 * pp * (1 - pp) - 2 * beta * th * pp * (1 - pp)
    print(f'beta={beta}: theta*={th}, p*={pp:.4f}, gradient there {grad:.1e}')
    assert abs(grad) < 1e-12

# 9 ------------------------------------------------------------------
section('9. KL(old || new) in High')
for po, pn in ((0.5, 0.75), (0.5, 0.6)):
    kl = po * math.log(po / pn) + (1 - po) * math.log((1 - po) / (1 - pn))
    print(f'old p={po}, new p={pn}: KL={kl:.4f}')

# 10 -----------------------------------------------------------------
section('10. Short corridor (book Example 13.1): linear surrogate at p_old = 0.5 against the true J(p)')


def corridor(pr):
    """Values of states 1-3 (reward -1 per step, state 2 swaps the actions), visits per episode from state 1."""
    # v1 = -1 + p v2 + (1-p) v1 ; v2 = -1 + p v1 + (1-p) v3 ; v3 = -1 + (1-p) v2
    a = [[pr, -pr, 0.0], [-pr, 1.0, -(1 - pr)], [0.0, -(1 - pr), 1.0]]
    b = [-1.0, -1.0, -1.0]
    # Gaussian elimination
    m = [row[:] + [bb] for row, bb in zip(a, b)]
    for i in range(3):
        piv = m[i][i]
        m[i] = [x / piv for x in m[i]]
        for j in range(3):
            if j != i:
                f = m[j][i]
                m[j] = [x - f * y for x, y in zip(m[j], m[i])]
    return [m[i][3] for i in range(3)]


def corridor_J(pr):
    return 2 * (pr - 2) / (pr * (1 - pr))


p0 = 0.5
v0 = corridor(p0)
assert abs(v0[0] - corridor_J(p0)) < 1e-9
print('v at p = 0.5:', [round(x, 3) for x in v0])
# q_old(s, right/left) = -1 + v_old(next); visits per episode d(s) at p_old
nxt = {1: (2, 1), 2: (1, 3), 3: ('G', 2)}  # (right, left)
val = lambda s: 0.0 if s == 'G' else v0[s - 1]
q = {s: (-1 + val(nxt[s][0]), -1 + val(nxt[s][1])) for s in (1, 2, 3)}
# visits: expected number of visits to each state per episode from state 1 (solve d = e1 + d P)
# P[s][s'] under p_old
P = {1: {2: p0, 1: 1 - p0}, 2: {1: p0, 3: 1 - p0}, 3: {2: 1 - p0}}
d = [1.0, 0.0, 0.0]
tot = [0.0, 0.0, 0.0]
for _ in range(2000):
    tot = [t + x for t, x in zip(tot, d)]
    nd = [0.0, 0.0, 0.0]
    for s in (1, 2, 3):
        for s2, pr in P[s].items():
            nd[s2 - 1] += d[s - 1] * pr
    d = nd
print('visits per episode at p = 0.5:', [round(x, 3) for x in tot])
print('advantages A(right), A(left):', {s: (round(q[s][0] - v0[s - 1], 3), round(q[s][1] - v0[s - 1], 3)) for s in q})
for pn in (0.5, 0.55, 0.59, 0.7, 0.9, 0.99):
    surr = corridor_J(p0) + sum(tot[s - 1] * ((pn - p0) * q[s][0] + ((1 - pn) - (1 - p0)) * q[s][1]) for s in (1, 2, 3))
    print(f'p = {pn}: surrogate prediction {surr:7.2f}, true J {corridor_J(pn):8.2f}')
print('best p = 2 - sqrt(2) =', round(2 - 2 ** 0.5, 4), ', J there', round(corridor_J(2 - 2 ** 0.5), 3))

# §11 Rendered deck (actor_critic_ppo D2): Week 7's recorded episode down–up (slides A05–A06b, G03–G04).
print('\n§11 down–up recording (rendered deck)')
sig = lambda t: 1 / (1 + math.exp(-t))
def online_ac(v, a_w=0.5, a_th=0.1):
    """Start -down-> Low (+2), Low -up-> End (+2); one-hot critic, gamma = 1, shared preference theta."""
    v = dict(v); th = 0.0
    d0 = 2 + v['L'] - v['S']; v['S'] += a_w * d0; th += a_th * d0 * (-sig(th))     # score(down) = -p
    d1 = 2 - v['L']; v['L'] += a_w * d1; th += a_th * d1 * (1 - sig(th))            # score(up) = 1 - p
    return d0, d1, v, th
d0, d1, vp, thp = online_ac({'S': 4, 'H': 0, 'L': 3})
assert (d0, d1) == (1, -1) and vp == {'S': 4.5, 'H': 0, 'L': 2.5}
assert abs(thp - (-0.05 - 0.1 * (1 - sig(-0.05)))) < 1e-12 and abs(thp + 0.10125) < 1e-5
d0, d1, ve, the = online_ac({'S': 4, 'H': 3, 'L': 1})
assert (d0, d1) == (-1, 1) and abs(the - 0.09875) < 1e-5
print('poor critic: theta', round(thp, 5), 'critic', vp, '| exact initial critic: theta', round(the, 5))
# retest the learned poor critic at theta = 0: [v(High) - v(Low)]/4 from Start, +1/2 from the final decision
retest = F(0 - F(5, 2), 4) + F(1, 2)
assert retest == F(-1, 8)
print('retest of (4.5, 0, 2.5) at theta = 0:', retest)
# frozen poor critic, lambda = 1/2: sampled score sum on down–up; same sum at lambda = 1 and with the exact critic
def recording(v, lam):
    S, H, L = v; d0, d1 = 2 + L - S, 2 - L
    return F(-1, 2) * (d0 + lam * d1) + F(1, 2) * d1
assert recording((4, 0, 3), F(1, 2)) == F(-3, 4)
assert recording((4, 0, 3), 1) == F(-1, 2) and recording((4, 3, 1), F(1, 2)) == F(3, 4)
print('down–up sampled sum at lambda = 1/2: poor -3/4, exact +3/4; poor at lambda = 1: -1/2')
# TRPO fork step (R11): F = 1/4, delta_KL = 0.02; exact-advantage gradient dJ/dtheta = 4p(1 - p) = +1 at theta = 0
step = math.sqrt(2 * 0.02 / 0.25)
p_new = sig(step)
kl = 0.5 * math.log(0.5 / p_new) + 0.5 * math.log(0.5 / (1 - p_new))
assert abs(step - 0.4) < 1e-12 and abs(p_new - 0.599) < 5e-4 and abs(kl - 0.0199) < 5e-5 and 4 * 0.5 * 0.5 == 1
print(f'TRPO fork step +{step:.1f}: p = {p_new:.4f}, KL = {kl:.4f}; clip edge theta = ln 1.5 = {math.log(1.5):.4f}')

print('\nAll checks passed.')
