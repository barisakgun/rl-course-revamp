"""Part 3 tests. Run with:  pytest tests/test_part3_control.py

The trace tests run your ``train`` on a grid without slip, with a scripted
action selector in place of ``select_action``. Each one is a short, fully
determined run: the handout lists the ``debug-tiny`` trace step by step.
"""
import numpy as np
import pytest

import control
from helpers import ScriptedSelector, close, greedy_selector, load_cases, make_case_env
from rlhw import ExponentialDecay


@pytest.mark.parametrize("case", load_cases("part3", "init_q"))
def test_init_q(case):
    Q = control.init_q(case["n_states"], case["n_actions"], case["value"], case["terminal_states"])
    assert np.shape(Q) == (case["n_states"], case["n_actions"])
    assert close(Q, case["expected"]), "terminal rows must be 0, every other entry the given value"


@pytest.mark.parametrize("case", load_cases("part3", "probs"))
def test_epsilon_greedy_probs(case):
    probs = control.epsilon_greedy_probs(np.array(case["q_row"]), case["epsilon"])
    assert close(probs, case["expected"]), (
        f"q_row={case['q_row']}, epsilon={case['epsilon']}: expected {case['expected']}, "
        f"got {np.round(probs, 6)}")


@pytest.mark.parametrize("case", load_cases("part3", "sample"))
def test_select_action_follows_the_probabilities(case):
    rng = np.random.default_rng(case["seed"])
    q_row = np.array(case["q_row"])
    draws = [control.select_action(q_row, case["epsilon"], rng) for _ in range(case["n_draws"])]
    assert all(int(a) == a and 0 <= a < len(q_row) for a in draws), "actions must be valid indices"
    freq = np.bincount(np.array(draws, dtype=int), minlength=len(q_row)) / case["n_draws"]
    assert np.max(np.abs(freq - np.array(case["expected"]))) <= case["tol"] + 1e-12, (
        f"action frequencies {np.round(freq, 3)} do not match the epsilon-greedy "
        f"probabilities {case['expected']}")


def test_select_action_uses_the_given_generator():
    q_row = np.array([0.0, 1.0, 0.5, 0.2])
    a = [control.select_action(q_row, 1.0, np.random.default_rng(3)) for _ in range(2)]
    b = [control.select_action(q_row, 1.0, np.random.default_rng(s)) for s in range(40)]
    assert a[0] == a[1], "the same generator state must give the same action"
    assert len(set(b)) > 1, "different generator states must be able to give different actions"


@pytest.mark.parametrize("case", load_cases("part3", "targets"))
def test_sarsa_target(case):
    target = control.sarsa_target(np.array(case["Q"]), case["r"], case["s_next"], case["a_next"],
                                  case["terminated"], case["gamma"])
    assert close(target, case["expected_sarsa"], atol=1e-10), (
        f"expected {case['expected_sarsa']:.6f}, got {float(target):.6f}")


@pytest.mark.parametrize("case", load_cases("part3", "targets"))
def test_q_learning_target(case):
    target = control.q_learning_target(np.array(case["Q"]), case["r"], case["s_next"],
                                       case["terminated"], case["gamma"])
    assert close(target, case["expected_q_learning"], atol=1e-10), (
        f"expected {case['expected_q_learning']:.6f}, got {float(target):.6f}")


def _run_trace(case):
    env = make_case_env(case["env"])
    eps = ExponentialDecay(**case["epsilon"])
    selector = ScriptedSelector(case["script"], case["episode_starts"], eps)
    q_init = np.array(case["q_init"])
    q_init_copy = q_init.copy()
    Q, returns, lengths = control.train(
        env, case["method"], case["gamma"], eps, ExponentialDecay(**case["alpha"]),
        q_init, case["n_episodes"], 0, select_fn=selector)
    return Q, returns, lengths, selector, np.array_equal(q_init, q_init_copy)


@pytest.mark.parametrize("case", load_cases("part3", "traces"))
def test_trace_epsilon_schedule(case):
    _, _, _, selector, _ = _run_trace(case)
    assert not selector.errors, selector.errors[0]
    executed = set(range(len(case["script"]) - 1))
    missing = sorted(executed - set(selector.calls))
    assert not missing, f"no action was selected with epsilon_schedule.value(k) for k = {missing}"
    expected = {k: n for k, n in enumerate(case["expected_calls"]) if n}
    optional = set(case["optional_calls"])
    wrong = {}
    for k in sorted(set(expected) | set(selector.calls)):
        calls, n = selector.calls.get(k, 0), expected.get(k, 0)
        if calls != n and not (k in optional and calls == n + 1):
            wrong[k] = (calls, n)
    assert not wrong, (
        "select_fn was called the wrong number of times; (calls, expected) per clock value: "
        f"{wrong}. Each executed action is selected once. Q-learning selects nothing once the "
        "episode has ended. SARSA selects one action for its target when the time limit cuts an "
        "episode; after a terminated transition it may select one action, which its target ignores.")


@pytest.mark.parametrize("case", load_cases("part3", "traces"))
def test_trace_episode_boundaries(case):
    _, returns, lengths, _, _ = _run_trace(case)
    exp = case["expected"]
    assert list(lengths) == exp["lengths"], f"episode lengths: expected {exp['lengths']}, got {list(lengths)}"
    assert close(returns, exp["returns"]), f"episode returns: expected {exp['returns']}, got {list(returns)}"


@pytest.mark.parametrize("case", load_cases("part3", "traces"))
def test_trace_q_values(case):
    Q, _, _, _, untouched = _run_trace(case)
    assert untouched, "train must work on a copy of q_init"
    expected = np.array(case["expected"]["Q"])
    assert np.shape(Q) == expected.shape, f"Q has shape {np.shape(Q)}, expected {expected.shape}"
    diff = np.argwhere(~np.isclose(np.asarray(Q, dtype=float), expected, rtol=0.0, atol=1e-8))
    assert len(diff) == 0, (
        f"{len(diff)} Q entries differ; first at (state, action) = {tuple(int(i) for i in diff[0])}: "
        f"expected {expected[tuple(diff[0])]:.6f}, got {np.asarray(Q)[tuple(diff[0])]:.6f}. "
        "Check, in this order: the target at termination (reward only) and at the time limit "
        "(still bootstraps); SARSA uses, in its target, the same next action it then executes; "
        "the step size is alpha_schedule.value(k) for transition k.")


class DrawRecorder:
    """Greedy in the row it is given; also takes one draw from the generator it receives."""

    def __init__(self):
        self.draws = []

    def __call__(self, q_row, epsilon, rng):
        self.draws.append(float(rng.random()))
        return greedy_selector(q_row, epsilon, rng)


def test_train_uses_one_generator_from_the_seed():
    """train must create one generator from ``seed`` and pass it to every selection."""
    from rlhw import Constant, make_env

    def run(seed):
        env = make_env("small", slip=0.0, max_episode_steps=6)
        base = env.unwrapped
        q0 = control.init_q(base.n_states, base.n_actions, 0.0, base.terminal_states)
        recorder = DrawRecorder()
        _, _, lengths = control.train(env, "q_learning", 0.9, Constant(0.1), Constant(0.5), q0, 3,
                                      seed, select_fn=recorder)
        return recorder.draws, lengths

    a, lengths = run(3)
    b, _ = run(3)
    c, _ = run(4)
    assert a == b, "the same seed must give the same random draws"
    assert a != c, "different seeds must give different random draws: create the generator from seed"
    starts = np.cumsum([0] + list(lengths[:-1]))
    firsts = [a[i] for i in starts]
    assert len(set(firsts)) == len(firsts), (
        "the first draw of every episode is the same: create one generator per call of train, "
        "not one per episode")


@pytest.mark.parametrize("case", load_cases("part3", "greedy_traces"))
def test_trace_uses_the_row_of_the_current_state(case):
    """A run whose actions depend on the table: the selector is greedy in the row it gets."""
    env = make_case_env(case["env"])
    Q, returns, lengths = control.train(
        env, case["method"], case["gamma"], ExponentialDecay(**case["epsilon"]),
        ExponentialDecay(**case["alpha"]), np.array(case["q_init"]), case["n_episodes"], 0,
        select_fn=greedy_selector)
    exp = case["expected"]
    hint = ("Every action must be selected from Q[state] of the state the agent is in: the start "
            "state after a reset, the next state afterwards. SARSA selects before its update; "
            "Q-learning selects after its update.")
    assert list(lengths) == exp["lengths"], f"episode lengths: expected {exp['lengths']}, got {list(lengths)}. {hint}"
    assert close(returns, exp["returns"]), f"episode returns differ. {hint}"
    assert close(Q, exp["Q"]), f"Q values differ. {hint}"


def test_smoke_training_reaches_the_goal():
    """Not graded: after training on the 4 x 3 grid the greedy policy should reach the goal."""
    from rlhw import Constant, make_env
    from rlhw.drivers import greedy_rollout
    env = make_env("small")
    base = env.unwrapped
    q0 = control.init_q(base.n_states, base.n_actions, 0.0, base.terminal_states)
    Q, _, _ = control.train(env, "q_learning", 0.9, Constant(0.2), Constant(0.2), q0, 2000, 0)
    reached = sum(greedy_rollout(make_env("small"), Q, 0.9, seed=s)["reached_goal"] for s in range(20))
    assert reached >= 14, f"the greedy policy reached the goal in only {reached} of 20 runs"
