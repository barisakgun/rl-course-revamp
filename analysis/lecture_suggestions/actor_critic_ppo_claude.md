# Week 8 (`actor_gae` and `ratios`, sessions 8.1–8.2): initial content suggestion (Claude)

**Claude's step-1 suggestion** (`docs/lecture_workflow.md`, pilot v2), 2026-11-26. Analysis only: nothing here is
accepted. It becomes historical after step 3. No deck decision file exists yet; E1 proposes the deck split and the name
used in this file's name. I have not read any ChatGPT file for this deck.

**Scope of this file:**
- teaching sequences for 8.1 `actor_gae` (Actor-critic, forward lambda and GAE) and 8.2 `ratios` (Importance ratios,
  PPO and entropy);
- the old-deck delta for `7 - Policy Space Methods.pptx` slides 48–53, `9 - Deep PG.pptx` slides 9–34 and
  `4 - Model Free Prediction.pptx` slides 45–57, all viewed for this file;
- the choices waiting for the instructor (E1–E10) and the notation items (N1–N8).

All numbers are checked by `scripts/check_actor_critic_ppo_claude.py` (§ numbers below refer to its sections).

## Choices for the instructor

Each has a recommendation; nothing is drafted further until the instructor answers.

| # | Choice | Recommendation | Alternative |
| --- | --- | --- | --- |
| E1 | Deck split and name (open since `policy_gradients` D15) | **One deck for 8.1–8.2, `actor_critic_ppo`**, `course/lectures/week08/`. One deck per week, as in Weeks 2–7. 8.2's surrogate uses 8.1's advantages, so the two sessions belong together. Merging 8.1 into `policy_gradients` would reopen a deck accepted as done (D33), and acceptance is not inherited. 9.1 (SAC, with the DPG/DDPG/TD3 overview) gets its own deck. | (a) 8.1 appended to `policy_gradients`, 8.2 with 9.1 (brainstorming Q2's "PPO and SAC" grouping). (b) One deck per session. |
| E2 | Overlap: 8.1's 20-minute actor–critic segment repeats 7.2's C09–C10 | **Keep the 20 minutes and spend them on what 7.2 left open** (C10: "how should the critic learn, and how should the actor use it?"). 2-minute recall of C09–C10, then: which critic errors bias the actor (v̂(Start) cancels; only v̂(High) − v̂(Low) matters, §2); how the critic learns (TD(0) on the same δ); the complete one-step actor–critic; one full episode of updates for both learners by hand (§3), after which the poor critic's expected update points the right way again. No minutes change. | (a) Shorten to 12 minutes and give 8 to more GAE practice (students fill G04's four-episode table themselves). Changes accepted segment minutes: needs a decision and a log line. (b) Open 8.1 with C09a–C10 again, as the 7.2 timing proposal considered: repeats taught material. |
| E3 | Running example | **The Week 7 fork (Start, High, Low; γ = 1; θ = 0) and C10's poor critic (4, 0, 3) through both sessions.** 8.1: actor–critic, n-step advantages, λ-mixture and GAE share one trajectory (feasibility note), up–up. 8.2: importance sampling, the surrogate, clipping and entropy in High. Episodes have two steps, so from t = 0 the λ-mixture has two terms. The general geometric weights are recalled from 3.2's grid slides (MTL2–MTL3, answer 0.03625), not recomputed. | (a) Extend the fork by a third step: more mixture terms, new numbers, weaker link to 7.2. (b) The 3.2 grid for the mixture: it has no policy parameter, so GAE would need a second trajectory, against the feasibility note. |
| E4 | Example for update drift (8.2, R07) | **Book's short corridor (Example 13.1), the graph students saw on 7.1's S01.** At p = 0.5 the surrogate is the straight line J ≈ −12 + 8(p − 0.5). It promises −8.8 at p = 0.9, where the true J is −24.4; the best p is 0.59 (§10). Students read the picture; there is no corridor calculation, as on S01. | The fork cannot show drift: its surrogate equals J exactly (shared θ, symmetric advantages). Use old Deep PG 14's ridge picture only, without numbers. |
| E5 | The outer γ^t in Week 8 | **Show the book's one-step actor–critic box once with I = γ^t (A04).** From the n-step advantages on (M03), use the code form Σ_t Â_t ∇ln π, with one slide line: "As in code and A3, the outer γ^t is dropped from here on (Week 7, 'Two ways time enters the update')". γ stays inside δ_t and Â_t. This matches A3's main path (D34), the GAE paper and PPO. With γ = 1 the fork's numbers are identical either way. | Keep γ^t in every formula until PPO (D27's Week 7 practice) and drop it at R06. |
| E6 | Natural gradient and TRPO (old Deep PG 15–27) | **One conceptual slide (R09)**: the same parameter step can change the policy by very different amounts (old 18's LQR picture, Peters and Schaal 2008); TRPO maximizes the surrogate under an average-KL limit; second-order cost motivates PPO. Old 17, 19–22, 24–27 cut. **Plus appendix slides with paper links** (Kakade 2001; Peters and Schaal 2008; Schulman et al. 2015, TRPO), visible for the PDF, not taught, no minutes, as for the Week 6 DQN extensions and the 9.1 DPG overview. | Cut with no appendix. Or keep old 19–20 (Fisher matrix, KL quadratic approximation) as appendix content: more for students to misread as examinable. |
| E7 | PPO's KL-penalty variant (old Deep PG 28) | **One line on R10**: PPO also has a version with a KL penalty β D_KL instead of the clip. It reappears in Week 13 (KL to π_ref). | Notes only. |
| E8 | A2C/A3C and Q actor–critic (old 7: 50–51; Deep PG 33–34) | **One exposure slide (A07, 2 minutes)**: Q actor–critic as a line; "advantage actor–critic" in code is the batched n-step version run on several environments in parallel (old Deep PG 34's A3C picture). It answers old Deep PG 32's "Where is the deep part?" and sets up PPO's data collection. | Cut A07 and give 2 minutes to A05's discussion. |
| E9 | Entropy example (8.2, EN04) | **A worked regularized optimum on the fork**: with J_β(**θ**) = J(**θ**) + β 𝔼[Σ_t ℋ(π(· ∣ S_t, **θ**))], the gradient is (4 − 2βθ) p(1 − p), so θ* = 2/β: β = 1 gives p* ≈ 0.881, β = 0.5 gives 0.982 (§8). Shows that the bonus changes the problem, not only exploration. 3 minutes inside the 10-minute segment. | Entropy values only (EN02), with the interpretation in words. |
| E10 | Delivery allowance | **8.1 targets sum to 59, 8.2 to 59** (allocations 59 and 59). The 4 minutes up to the 63-minute allowance stay unplanned, for the protected exercises (A05, G03, R03, C01, EN04). | Plan to 63 where the instructor wants more motivation time. |

**Notation items needing approval** (N1–N8, below) are part of this list: N1 (n-step advantage), N2 (GAE), N5 (clip ε,
guide O4), N6 (surrogate symbol), N7 (entropy ℋ) and N8 (entropy coefficient, guide O3/O6) block rendering.

## Accepted frame

From `decisions/topic_decisions.yaml` and `output/lectures/session_sources.md` §8.1–8.2.

**8.1 `actor_gae`.** 59 teaching minutes (range 55–74). Requires 7.2 `baseline` and 3.2 `returns`.
- Worked activity: one-step actor–critic example; forward mixtures; existence-only backward-view mention; GAE as a
  TD-residual sum.
- Feasibility note: no backward equations or trace algorithm; **the forward-mixture and GAE example share the same
  trajectory**; 3.2 already supplies an initial finite-mixture example (`mc_td` D18); keep the full 18-minute mixture
  segment for retrieval, advantage transfer and the GAE connection unless deck preparation establishes a saving.
- Segments: actor–critic target and bias example 20; forward λ mixture from n-step returns 18; backward-view existence
  mention 1; GAE residual sum and worked target 20.
- Groups: `policy_estimators` (core; derive, implement, analyze: "derive a simple actor-critic target and GAE from TD
  residuals"); `return_mixtures` (core; 8.1 "develops the mixture-to-advantage/GAE connection"); `backward_trace_mention`
  (exposure; recognize); `prediction` (core).

**8.2 `ratios`.** 59 teaching minutes (range 55–72). Requires 8.1.
- Worked activity: ratio support/variance example, surrogate/clipping signs, entropy as an objective term.
- Feasibility note: small-update motivation stays conceptual; no natural-gradient/TRPO proof. **Within the
  likelihood-ratio segment, pose the question why the one-step Q-learning target needs no importance ratio**
  (`model_free_control` D6).
- Segments: likelihood ratios, support and variance 15; PPO surrogate and update drift 24; clipping example for advantage
  signs 10; entropy objective and interpretation 10.
- Group `policy_updates` (core; explain, analyze): "Explain likelihood ratios, support/variance, clipped surrogate and
  entropy bonus. Analyze clipping on a scalar example; distinguish recent-batch reuse from arbitrary replay. No PPO
  convergence guarantee or full implementation requirement." Status scope: PPO is a contemporary baseline in the cited
  2025 MuJoCo/control benchmarking scope, not a claim of universal deployment or superior performance.

**Constraints from other decisions.**
- **DPG, DDPG and TD3 are not in Week 8** (decision log 2026-11-26): 9.1 overview slide plus appendix links. Old Deep PG
  35–43 stay out of this deck.
- **No backward-view mathematics** (`backward_trace_math: false`).
- **Week 7 conventions** (`policy_gradients` D19–D27): ln; bold italic **θ**, scalar θ for the fork; "score"; τ is a
  trajectory with rewards (ℳ); numbers with γ = 1, said on the slide; one defined example used after each idea, steps
  shown on slides.
- **No hedging on slides** (2026-11-12): conditions and "this is not…" statements are in the "Notes:" parts below.
- **Readings:** none required in current planning. Book §13.5, the GAE paper and the PPO paper are optional pointers.

**Assessment link.**
- **A3** (release Week 8, due Week 11; prerequisites `baseline`, `actor_gae`, `ratios`):

  | A3 element | Prepared by |
  | --- | --- |
  | "Construct a simple actor-critic target" with automatic checks | A04–A05 (δ_t, terminal v̂ = 0) |
  | "A short GAE sequence in provided code cells" | G02 (recursion through a stored rollout, terminal handling), G03 |
  | "Connect them to forward returns through a compact answer" | M06, G01 (Â_t^λ = G_t^λ − v̂(S_t, **w**)) |
  | Discount convention: main path drops the outer γ^t, tests check both (D34) | E5; A04 shows the γ^t form once |
  | Pinned PPO, one clip-range change; diagnostics: standardized reward, likelihood ratio, clip fraction, approximate KL, entropy | R06, R10–R11, R08 (KL), C02–C04 (clip fraction), EN02 (entropy). "Standardized reward" is a property of the pinned code; see open item O-A3. |
  | Grading note: clip fraction ≠ share of samples whose surrogate is clipped for its advantage sign; clipping is not a hard bound on policy change | C02 and C03, on the slides |

- **Midterm 2** (A3 `exam_bridge`: "modify a return/baseline/ratio in a small example and predict the consequence"):
  A02 (critic errors), G04 (λ), R03–R04 (ratios), C01 (clipping signs) are of that type.

## What students already have

- **3.2:** n-step targets G_{t:t+n} with a tabular V; the finite-episode λ-return (weights (1 − λ)λ^{n−1}, the complete
  return takes λ^{T−t−1}); endpoints λ = 0 and 1; one grid calculation (G_0^λ = 0.03625); MTL1's notes already said that a
  backward (trace) formulation exists. MT25: "Later: connect λ mixtures to advantages and GAE."
- **Week 4:** on- and off-policy learning, behaviour policy b(a ∣ s); Q-learning's one-step target; **no importance
  sampling** (`model_free_control` D6).
- **Week 5:** v̂(s, **w**), semi-gradient TD(0), one-hot features as the tabular case.
- **Week 6:** replay buffer and target network; replay requires an off-policy method.
- **7.1–7.2 (accepted deck):** the fork and its exact gradient 1; scores ±½; reward-to-go; the theorem; REINFORCE (one
  update per episode, **θ** fixed, data discarded, I27 notes "On-policy: after an update, collect new episodes");
  baselines, A^π, v^π = (4, 3, 1) and q^π; REINFORCE with a learned baseline (C08: v̂ is a number in the actor update);
  Fig. 13.2 read as interactions (B06); C09: δ_t as the weight, 𝔼[δ_t ∣ s, a] = A^π(s, a) for an exact critic; C10: the
  poor critic (4, 0, 3) gives −¼ against +1. D06: code drops the outer γ^t.
- **7.1 S01:** the short corridor's J(p) graph, best p ≈ 0.59 (no corridor calculation was done).

## Is the old material substantial?

**Yes for 8.2, partly for 8.1.**
- 8.2: `9 - Deep PG.pptx` 11–30 covers the off-policy gradient, step sizes, natural gradient, TRPO and PPO's clipped
  objective. Its PPO part is short (28–30) and has no worked numbers; entropy is absent from the old deck.
- 8.1: old Policy Space 48–53 (critic, Q and advantage actor–critic, A2C pseudocode) and Deep PG 33–34 (actor–critic,
  multi-step advantage, GAE named, A3C picture). 48 and 51 are already used in 7.2 (C09a, C09). The old λ-return slides
  (Model Free Prediction 45–48) are already used in 3.2 (MTL1–MTL3). **The old course has no GAE derivation**: Deep PG 34
  names GAE in one line. M03–G06 are new slides.

I did not need to ask.

## Central idea and the motivation thread

**8.1: one dial between "trust the critic" and "trust the rewards".** 7.2 ended with a critic that turned the update
around. The actor–critic answers its two questions: the critic learns by TD from the same transitions, and the actor
weights its score by the critic's TD error. Which errors hurt is now precise: an error at the current state is a baseline
(variance only), an error at the next state is bias. n-step advantages are sums of TD errors; mixing them with 3.2's
λ-weights gives GAE, Σ_k (γλ)^k δ_{t+k}. On the same episode λ moves the expected update of the poor critic from −¼
(λ = 0) to +1 (λ = 1), while the variance grows from 1.69 to 3.13 (§5).

**8.2: reuse a batch without leaving the region where it is informative.** One gradient step per rollout wastes data.
Taking more steps means the data come from an older policy, so an importance ratio corrects the action probabilities
(support and variance limit it). The ratio-weighted surrogate has the right gradient at **θ**_old but ignores which
states the new policy visits, so it keeps promising improvement as the policy drifts (corridor). Limit the change:
TRPO's KL limit (conceptual), PPO's clip (calculated). Finally, a policy-gradient learner explores only through its own
randomness; an entropy term keeps it, and changes the objective.

**Explicit motivation time** (memory "motivation first").
- **8.1:** about 13 of 59 minutes: A01–A02 (why the poor critic misled the actor), M01 (why a dial), G04 (when small λ
  helps), A06 (what goes wrong while the critic is learning).
- **8.2:** about 14 of 59 minutes: R01 (why reuse data), R05 (why Q-learning needed no ratio), R07 (drift), R08 (why
  "small" is measured in policies), EN01 (collapse of exploration).

## Teaching sequence for 8.1 `actor_gae` (slide level, unpolished)

Slide IDs are proposals. Minutes are planning targets. "Old N" is `7 - Policy Space Methods.pptx` slide N, "DPG N" is
`9 - Deep PG.pptx` slide N and "MFP N" is `4 - Model Free Prediction.pptx` slide N, all in PPTX numbering. Fork values:
v^π = (4, 3, 1) for (Start, High, Low); poor critic v̂ = (4, 0, 3); θ = 0, scores ±½, γ = 1.

| ID | Slide | Content and reason | Sources | Min |
| --- | --- | --- | --- | ---: |
| A00 | Title | Title Slide layout: course name; **Actor–Critic, GAE and PPO** / instructor / Fall 2026. Session goal line on A01. | deck title format | 0.5 |
| A01 | Where we stopped | Segment 1 (**actor–critic, 20 minutes**). The fork picture, C09's weight δ_t = R_{t+1} + γv̂(S_{t+1}, **w**) − v̂(S_t, **w**) and C10's result: true critic +1, poor critic −¼. Today: how the critic learns, how the actor uses it, and a dial between critic and rewards. Question: which of the poor critic's three numbers caused the wrong sign? | 7.2 C09–C10 | 2 |
| A02 | Which critic errors bias the actor? | Students write the first decision's expected update at θ = 0: ½(2 + v̂(High) − v̂(Start))(½) + ½(2 + v̂(Low) − v̂(Start))(−½) = [v̂(High) − v̂(Low)]/4. v̂(Start) cancels: an error at the current state is a baseline. True ½, poor −¾ (§2). The total is [v̂(High) − v̂(Low)]/4 + ½, wrong in sign when v̂(High) − v̂(Low) < −2. Notes: the second decision's next state is the end, so its critic error is a baseline too (C10 notes); the book (p. 331) says the bias is not due to bootstrapping as such: a Monte Carlo-trained critic used this way is also biased. | §2; book §13.5 printed 331 / PDF 353 | 4 |
| A03 | How does the critic learn? | The critic evaluates the current policy: Week 5's semi-gradient TD(0), **w** ← **w** + α_**w** δ_t ∇v̂(S_t, **w**), with the same δ_t the actor uses. Old 49's diagram (actor, critic, environment, TD error). Its target moves: each actor step changes the policy it evaluates. Notes: old 49's "least-squares (if model permits)" is dropped (LSTD needs no model and is not taught). | old 49 (fixed); book §13.5 p. 331; Week 5 | 2 |
| A04 | One-step actor–critic | The book's box (printed 332 / PDF 354): per step, sample A, observe R, S′; δ (v̂ of the terminal state is 0); critic update; actor **θ** ← **θ** + α_**θ** I δ ∇ln π(A ∣ S, **θ**); I ← γI. Objectives stated: the actor ascends J(**θ**), the same start-state objective as REINFORCE; the critic reduces the squared TD error by semi-gradient steps. Fully online: every transition is used once, then dropped. E5: I is the outer γ^t; the code form drops it. Notes: old 52's pseudocode is the same algorithm without I. | old 52 (fixed: I, ∇v̂, label); book box printed 332; CS224R L4 pp. 6–22; Silver L7 pp. 23–34 | 3 |
| A05 | **Your turn: one episode of actor–critic** | **Protected, 5 minutes.** Poor critic (4, 0, 3) as one-hot weights, θ = 0, α_**w** = 0.5, α_**θ** = 0.1, γ = 1. Episode Start →up (+2) High →up (+4) end. t = 0: δ_0 = 2 + 0 − 4 = −2; v̂(Start) 4 → 3; θ → −0.1 (up made less likely). t = 1: p ≈ 0.475, score ≈ 0.525; δ_1 = 4 + 0 − 0 = 4; v̂(High) 0 → 2; θ → ≈ 0.110 (§3). Reveal: with the critic (3, 2, 3), A02's formula gives ¼, positive again (§2). Question: why was up blamed at t = 0? (The critic said High was worth 0.) | §§2–3 | 5 |
| A06 | Two learners at once | Three consequences, one line each: the actor follows a critic that is still learning (early updates can point the wrong way, A05); a critic that cannot represent v^π keeps its bias (the shared-feature corridor critic of the Week 7 suggestion is the notes example); compared with REINFORCE, updates come every step and do not wait for the episode end. Notes: critics are often given larger step sizes or more updates than actors (old 54–55's time-scale idea, cut by D11, in words only). | old 53, 59 (text); D11 | 1.5 |
| A07 | Variants you will meet | Exposure (E8). Q actor–critic: critic q̂(s, a, **w**), actor weight q̂(S_t, A_t, **w**) (old 50). "Advantage actor–critic" (A2C) in code: several environments in parallel, short n-step rollouts, one batched update; A3C runs the workers asynchronously (DPG 34 picture). Networks for actor and critic, separate or with a shared body. Notes: old 52 calls its one-step algorithm "a2c"; the common name refers to the batched version (Mnih et al. 2016, verify before naming details). | old 50–52; DPG 32–34; Abbeel L3 pp. 34–51 | 2 |
| M01 | Between one step and the whole episode | Segment 2 (**forward λ mixture, 18 minutes**). Two weights for the same score: δ_t (one step, leans on the critic) and G_t − v̂(S_t, **w**) (whole episode, leans on rewards). 3.2 had the same choice for values. Question: what is the n-step version of an advantage? | 7.2 C08, C09; 3.2 MT20, MT25 | 2 |
| M02 | Recall: n-step and λ-return targets | Retrieval from 3.2: G_{t:t+n} (now with v̂(·, **w**) for V), the finite λ-return weights and endpoints (3.2's MTL2 figure, book Fig. 12.2). Quick check from 3.2's grid: at λ = 0.5 the three weights were ½, ¼, ¼, and G_0^λ = 0.03625. | 3.2 MT21, MTL2–MTL3; MFP 46–48; book §12.1 | 3 |
| M03 | n-step advantage estimates | Â_{t:t+n} ≐ G_{t:t+n} − v̂(S_t, **w**) (N1). n = 1 is δ_t (actor–critic); n reaching the end is G_t − v̂(S_t, **w**) (REINFORCE with a learned baseline). Short n: low variance, biased when the critic is wrong; long n: the critic only as a baseline, more variance. E5's line about the outer γ^t goes here. | CS285 lec-6 pp. 21–25; DPG 34 (formula fixed); book §13.5 p. 332 (n-step and λ forward versions) | 3 |
| M04 | Derive: n-step advantages are sums of TD errors | Students do n = 2: G_{t:t+2} − v̂(S_t) = δ_t + γδ_{t+1} (add and subtract γv̂(S_{t+1})). General: Â_{t:t+n} = Σ_{k=0}^{n−1} γ^k δ_{t+k} while the episode runs; δ after the end is 0. This is the "derive" step of the scope. | CS234 L7 pp. 10–16; GAE paper §3 (Schulman et al. 2016, arXiv 1506.02438) | 4 |
| M05 | **Your turn: two advantages on one episode** | Same episode as A05 (up, up), at θ = 0, before any update. Poor critic: δ_0 = −2, δ_1 = 4; Â_{0:1} = −2, Â_{0:2} = 2 = 6 − 4. True critic: δ_0 = 1, δ_1 = 1; Â_{0:1} = 1, Â_{0:2} = 2 (§4). The true advantage of up in Start is +1. Question: which estimate is closer with each critic? | §4 | 3 |
| M06 | Mixing advantages with λ | Apply 3.2's weights to the n-step advantages: Â_t^λ = (1 − λ)Σ_{n=1}^{T−t−1} λ^{n−1} Â_{t:t+n} + λ^{T−t−1} Â_{t:T} = G_t^λ − v̂(S_t, **w**), because the weights sum to one (N2). On the fork from t = 0: (1 − λ)Â_{0:1} + λÂ_{0:2}. Old MFP 50's forward-view picture (looking ahead along the trajectory). | MFP 50; book §12.1; 3.2 MTL2 | 3 |
| X01 | The backward view exists | Segment 3 (**1 minute**). One line: the same mixtures can also be computed online, one step at a time, with eligibility traces (the backward view; book Ch. 12, and the book's actor–critic with traces, p. 332). Not covered. Notes: 3.2's MTL1 already said this; no trace algorithm, equations or equivalence claim, as there. | `backward_trace_mention`; MFP 52; book §12.2 | 1 |
| G01 | GAE: a λ-weighted sum of TD errors | Segment 4 (**GAE, 20 minutes**). Substitute M04 into M06: Â_t^λ = Σ_{k=0}^{T−t−1} (γλ)^k δ_{t+k}. Students check t = 0 on the fork: (1 − λ)δ_0 + λ(δ_0 + γδ_1) = δ_0 + γλδ_1. Name: generalized advantage estimation (Schulman et al. 2016). λ = 0: δ_t; λ = 1: G_t − v̂(S_t, **w**). | GAE paper §3; CS234 L7 pp. 10–16; Abbeel L3 pp. 34–51 | 4 |
| G02 | Compute it backward through a stored rollout | Â_t = δ_t + γλ Â_{t+1}, starting from the last step (Â after the end is 0). This is how code and A3 compute it, one pass from the end of the rollout. Notes: a recursion over stored data, not the backward view of X01; a rollout cut by a time limit bootstraps δ from v̂ at the cut, a true terminal uses 0 (A3's terminal tests). | GAE paper §3; A3 task 3 | 3 |
| G03 | **Your turn: GAE on our episode** | **Protected, 4 minutes.** Up–up, poor critic: δ_0 = −2, δ_1 = 4. Â_1 = 4 for every λ; Â_0 = −2 + 4λ: −2, 0, 2 at λ = 0, ½, 1. Check λ = ½ by M06: G_{0:1} = 2, G_0 = 6, G_0^{½} = 4, minus v̂(Start) = 4 gives 0 (§4). | §4 | 4 |
| G04 | What λ does to the update | Over the four episodes at θ = 0 (§5): poor critic, expected update (5λ − 1)/4: −¼ (λ = 0), 0 (λ = 0.2), ⅜ (λ = ½), 1 (λ = 1); variance 1.69, 1.93, 2.33, 3.13. Exact critic: mean 1 at every λ; variance 0, 0.01, 0.06, 0.25. Question: when is a small λ the better choice? (When the critic is good.) | §5 | 4 |
| G05 | Two knobs, γ and λ | γ inside δ_t sets the credit horizon (Week 7 D06); λ sets how far to trust the critic. The critic's regression target in practice is Â_t + v̂(S_t, **w**) = G_t^λ. Notes: typical settings γ = 0.99, λ = 0.95 (PPO paper, MuJoCo table; verify before showing numbers); the GAE paper calls γ a variance-reduction parameter when the goal is undiscounted (`analysis/ideas_backlog.md`). | GAE paper §§2–4; backlog item on γ^t | 2 |
| G06 | Actor–critic with GAE | Loop: collect a rollout with π_**θ**; compute δ_t and Â_t (G02); one ascent step on Σ_t Â_t ∇ln π(A_t ∣ S_t, **θ**); fit v̂ to G_t^λ; discard the rollout. DPG 10's "vanilla policy gradient" box is the template, with Â_t from GAE. Question for 8.2: why use the rollout for one step only? | DPG 10 (rewritten); CS224R hw2 (PPO and GAE), A3 | 2 |
| G07 | Summary | Three weights for the score: δ_t (λ = 0), Â_t^λ, G_t − v̂(S_t, **w**) (λ = 1). Bias from the critic shrinks as λ grows; variance grows. | old 53 (replaced) | 1 |

**Targets sum to 59 minutes:** actor–critic 20 (A00–A07), mixture 18 (M01–M06), backward mention 1 (X01), GAE 20
(G01–G07). Protected: A05 (5), G03 (4).

## Teaching sequence for 8.2 `ratios` (slide level, unpolished)

| ID | Slide | Content and reason | Sources | Min |
| --- | --- | --- | --- | ---: |
| R00 | Session divider | "Importance ratios, PPO and entropy" (same deck). | — | 0 |
| R01 | One gradient step per rollout? | Segment 1 (**likelihood ratios, 15 minutes**). G06 uses a rollout once. Interactions cost (7.2 B06). Why not several steps on the same batch? After the first step the data come from an older policy; how large may the steps be? DPG 13's three issues in one line. | DPG 13 (compressed); 7.2 B06; G06 | 2 |
| R02 | Averaging under one policy with samples from another | 𝔼_{A∼b}[(π(A)/b(A)) f(A)] = Σ_a b(a)(π(a)/b(a)) f(a) = 𝔼_{A∼π}[f(A)]. The ratio ρ = π(a ∣ s)/b(a ∣ s) reweights each sample (book §5.5 notation, b as in Week 4). | book §5.5 printed 103–104 / PDF 125–126; DPG 11 | 3 |
| R03 | **Your turn: reuse old samples in High** | **Protected, 4 minutes.** Old policy p = ½ (θ = 0) collected the samples; the new policy has p = ¾. Ratios 1.5 (up) and 0.5 (down); weighted samples 6 and 1; mean 3.5 = 2 + 2(¾), the new policy's value in High. Variance 6.25, against 0.75 when sampling from the new policy (§6). | §6 | 4 |
| R04 | Support and rare actions | If the old policy never chose down (p = 1), every sample is up and the estimate is 3, not 3.5: the missing ¼ × 2 can never be seen. Old p = 0.9, new p = 0.5: down's ratio is 5, variance 5.44 (§6). Over several steps the ratios multiply (ρ_{t:h}). Requirement: b(a ∣ s) > 0 wherever π(a ∣ s) > 0. | §6; book §5.5; Sutton 9-10-MC pp. 17–27 | 3 |
| R05 | Why did Q-learning need no ratio? | Students answer first (Week 4's question, `model_free_control` D6). Answer: R_{t+1} + γ max_{a′} q̂(S_{t+1}, a′) estimates q^\*(S_t, A_t) for the action that was taken; A_t is a condition, not averaged over. The next action is not sampled: the max is computed. R and S′ come from the environment, whatever chose A_t. Contrast: a sampled next action (Sarsa from b), multi-step returns through later actions, and the policy gradient, an average over the policy's own actions, need ratios. | Week 4 Q-learning; book §6.5, §7.3 | 3 |
| R06 | The surrogate objective | Segment 2 (**PPO surrogate and update drift, 24 minutes**). ρ_t(**θ**) = π(A_t ∣ S_t, **θ**)/π(A_t ∣ S_t, **θ**_old); L(**θ**) = 𝔼_old[ρ_t(**θ**) Â_t] (N6), Â_t from GAE under π_old. Derive in two lines: ∇ρ_t = ρ_t ∇ln π, and ρ_t = 1 at **θ**_old, so ∇L(**θ**_old) = 𝔼[Â_t ∇ln π(A_t ∣ S_t, **θ**)], the policy gradient (code form). Notes: the states and advantages stay those of π_old, so L matches J's slope at **θ**_old only; DPG 12's "some assumptions" is this one. | DPG 11–12, 23 (fixed); CS285 lec-9 pp. 7–16; Abbeel L4 pp. 9–22 | 5 |
| R07 | Update drift: the surrogate keeps promising | E4. The corridor graph from 7.1 S01 with the surrogate's line at p_old = 0.5, J ≈ −12 + 8(p − 0.5). p = 0.59: surrogate −11.28, true −11.66; p = 0.7: −10.40 against −12.38; p = 0.9: −8.80 against −24.44 (§10). Question: why does the line keep rising? (It keeps p = 0.5's visit counts and advantages; at larger p the agent bounces between states 1 and 2 far more often.) Notes: advantages at p = 0.5 are +1/−1, −3/+3, +5/−5 in states 1–3, visits per episode 6, 4, 2. | §10; book Example 13.1, Fig. on p. 323 | 3 |
| R08 | How far is too far? | DPG 14's ridge picture: a step too far gives a bad policy, and the next batch is collected by that bad policy (Abbeel L4: in supervised learning the next step would correct it). DPG 15: limit the change in the policy, not in **θ**. KL divergence D_KL(π_old(· ∣ s) ‖ π(· ∣ s, **θ**)) = Σ_a π_old ln(π_old/π) (N3). High: p ½ → ¾ gives 0.144; ½ → 0.6 gives 0.020 (§9). Notes: DPG 15's "sufficiently small ε guarantees improvement" moves here with its conditions (R09 notes). | DPG 14–15 (fixed); Abbeel L4 "Step-sizing and Trust Regions" | 4 |
| R09 | Natural gradient and TRPO in one picture | E6. Old 18's picture (Peters and Schaal 2008, LQR): the plain gradient and the natural gradient point differently because a change in one parameter can move the policy much more than a change in another. Natural gradient: rescale by how much the policy changes (Fisher matrix, named only). TRPO: maximize L(**θ**) subject to average KL ≤ δ. Both need second-order computations; PPO keeps the idea with first-order steps. Notes: no derivation. The improvement guarantee (Kakade and Langford 2002; Schulman et al. 2015) bounds J(**θ**) − J(**θ**_old) from below by the surrogate gain minus a penalty in the largest KL; TRPO's average-KL limit is a practical stand-in. DPG 26's "maximizing L guarantees maximizing J" is not used. | DPG 15, 18, 23–26 (conceptual only); CS285 lec-10 pp. 6–22; CS234 L6 pp. 33–40 | 3 |
| R10 | PPO's clipped objective | L^CLIP(**θ**) = 𝔼_t[min(ρ_t(**θ**) Â_t, clip(ρ_t(**θ**), 1 − ε, 1 + ε) Â_t)], ε = 0.2 in the PPO paper. DPG 30's plot (PPO paper Fig. 1): for Â > 0 the gain stops at 1 + ε, for Â < 0 at 1 − ε; the min takes the lower, more pessimistic value. E7: one line on the KL-penalty version. | DPG 28–30 (fixed: ρ_t, ε note); Schulman et al. 2017 (arXiv 1707.06347); CS234 L6 pp. 43–48; CS224R L5 pp. 8–14 | 4 |
| R11 | PPO: the algorithm | Collect N steps with π_**θ**_old (several environments); compute GAE advantages and value targets (8.1); for K epochs, minibatch ascent on L^CLIP − c·(value loss) + β·(entropy) (entropy: segment 4); **θ**_old ← **θ**; discard the batch. DPG 29's "max L^CLIP at each step, pretty much close to REINFORCE" is replaced by the epoch loop, which is the point. Notes: advantage normalization per minibatch and other code details belong to A3's pinned implementation. | DPG 29 (fixed); PPO paper Alg. 1 | 3 |
| R12 | Reusing the latest batch is not replay | PPO reuses one recent batch for a few epochs, with ratios near 1, then discards it. A replay buffer (Week 6) holds data from many older policies: Q-learning's target needs no ratio (R05), a policy gradient would need ratios far from 1, with R04's variance and support problems. 9.1: SAC uses replay with a Q-critic. | accepted scope; Week 6; DPG 33's "experience replay?" | 2 |
| C01 | **Your turn: four clipping cases** | Segment 3 (**clipping example, 10 minutes**). **Protected, 4 minutes.** ε = 0.2. Â = +2, ρ = 1.5: min(3, 2.4) = 2.4, clipped, zero gradient. Â = +2, ρ = 0.5: min(1, 1.6) = 1, gradient flows. Â = −2, ρ = 0.5: min(−1, −1.6) = −1.6, clipped, zero gradient. Â = −2, ρ = 1.5: min(−3, −2.4) = −3, gradient flows (§7). | §7; DPG 30 | 4 |
| C02 | Read the four cases | Clipped: the objective already gained what it may on that sample. Not clipped: the ratio moved the wrong way, and the full gradient pulls it back. All four ratios lie outside [0.8, 1.2], so the clip fraction is 100%, but only two samples have zero gradient (A3's grading note). | §7; A3 grading design | 2 |
| C03 | The fork in High under PPO | Old p = ½, advantages ±1: the clipped surrogate rises like 2p − 1 until p = 0.6 (θ = ln 1.5 ≈ 0.405), then stays at 0.2; unclipped it would keep rising (§7). Question: can the policy still end with p above 0.6 after K epochs? (Yes: other samples share **θ**, and one step can overshoot; clipping removes the incentive, it does not bound the change.) | §7; A3 grading design | 3 |
| C04 | What to watch while PPO trains | Approximate KL between π_old and π (R08), clip fraction (C02), entropy (next segment): the quantities A3 plots. | A3 task 4 | 1 |
| EN01 | When the policy stops exploring | Segment 4 (**entropy, 10 minutes**). The fork's gradient 4p(1 − p) pushes p → 1; preferences can grow without bound (7.1 S02). As p → 1 the scores shrink and the down action is no longer sampled, so nothing more is learned about it. A policy-gradient learner explores only through its own randomness. | 7.1 S02, E2; book p. 323 | 2 |
| EN02 | Entropy measures randomness | ℋ(π(· ∣ s, **θ**)) = −Σ_a π(a ∣ s, **θ**) ln π(a ∣ s, **θ**) (N7). Fork: p = ½: ln 2 ≈ 0.693; p = 0.9: 0.325; p = 0.99: 0.056 (§8). Maximal for the uniform policy, 0 for a deterministic one. | §8 | 2 |
| EN03 | Entropy as part of the objective | The objective, stated: J_β(**θ**) = J(**θ**) + β 𝔼[Σ_t ℋ(π(· ∣ S_t, **θ**))] (N8). PPO adds β times the mean entropy of the batch's states to its surrogate. Notes: PPO's bonus is a per-state regularizer; SAC (9.1) puts the entropy into the return and the critic. On the fork both coincide, because every episode has two decisions with the same policy. | PPO paper §5; 9.1 | 2 |
| EN04 | **Your turn: the regularized optimum** | **Protected, 3 minutes** (E9). dℋ/dθ = −θ p(1 − p) (given); ∇J_β = (4 − 2βθ) p(1 − p), zero at θ* = 2/β. β = 1: p* ≈ 0.881; β = 0.5: 0.982; β = 2: 0.731 (§8). The optimum is now stochastic: the bonus changed the problem, so β is a choice to report. | §8 | 3 |
| EN05 | Summary and next | Weights from 8.1, ratios and the clip from 8.2, entropy as an objective term. Next: SAC (9.1) keeps entropy in the objective and reuses replay, targets and a Q-critic. | DPG 31 (replaced) | 1 |

**Targets sum to 59 minutes:** ratios 15 (R01–R05), surrogate and drift 24 (R06–R12), clipping 10 (C01–C04), entropy 10
(EN01–EN05). Protected: R03 (4), C01 (4), EN04 (3).

## Old-deck delta

| Old slides | Action | Where | Reason or fix |
| --- | --- | --- | --- |
| Policy Space 48 (remember the critic) | Already used | 7.2 C09a | Recall only (A01). |
| Policy Space 49 (actor–critic methods, diagram) | Keep | A03 | Drop "least-squares (if model permits)"; flavours list feeds A07. |
| Policy Space 50 (Q actor–critic) | Compress | A07, one line | log → ln; Q̂ → q̂(s, a, **w**). |
| Policy Space 51 (estimating the advantage) | Already used | 7.2 C09 | First line (two critics vs one) in A07. |
| Policy Space 52 (A2C pseudocode) | Fix and keep | A04 | Add I = γ^t (book box) or state the code form (E5); "a2c" label → one-step actor–critic. |
| Policy Space 53 (summary) | Replace | G07 | — |
| Policy Space 54–58, 60–63 | Cut | — | D11. 59 used in 7.2 C10. |
| Policy Space 64–66 (hidden), 67 | Cut | — | 66's references (Amari; Kakade) go to the R09 appendix links (E6). |
| Deep PG 9 (empty), 22 (empty), 32 (empty board slide) | Cut | — | Board slides. 32's question is answered by A07. |
| Deep PG 10 (vanilla PG box, Schulman and Abbeel) | Rewrite | G06 | Course notation; Â_t from GAE. |
| Deep PG 11–12 (off-policy gradient) | Fix and keep | R02, R06 | θ_new/θ′ → **θ**, **θ**_old; ratio → ρ_t; mixed denominators fixed; "some assumptions" made explicit in the notes (old state distribution). |
| Deep PG 13 (issues with PG) | Compress | R01 | One line. |
| Deep PG 14–15 (step sizes, ridge) | Keep | R08 | "Sufficiently small ε guarantees improvement" moves to notes with conditions. |
| Deep PG 16 (hidden), 17, 19–21, 24–25, 27 | Cut | Appendix links (E6) | No natural-gradient/TRPO derivation (feasibility note). |
| Deep PG 18 (Peters and Schaal LQR picture) | Keep | R09 | Conceptual. |
| Deep PG 23 (TRPO surrogate) | Merge | R06 | Its gradient statement holds at **θ**_old. |
| Deep PG 26 (monotonic improvement) | Notes only, corrected | R09 notes | "Maximizing L guarantees maximizing J" is wrong; the bound is a lower bound with a KL penalty. |
| Deep PG 28 (PPO penalty version) | One line | R10 (E7) | Links to Week 13. |
| Deep PG 29–30 (clipped objective, plot) | Fix and keep | R10, C02 | r → ρ_t(**θ**); ε note per guide O4; "close to REINFORCE" → epoch loop (R11). |
| Deep PG 31 (summary) | Replace | EN05 | — |
| Deep PG 33 (AC pseudocode, replay?/targets?/NG? questions) | Merge | A04, R12 | Questions reused. |
| Deep PG 34 (advantage-estimation extensions, A3C picture) | Fix and keep | M03, A07 | "Baselines: reduce variance due to past actions" is wrong (reward-to-go removes past rewards; a baseline removes a common offset); r_t → R_{t+1}. |
| Deep PG 35–43 (DPG, DDPG, TD3) | Not in this deck | 9.1 | Decision log 2026-11-26. |
| MFP 45–48 (multiple n, λ-return, weights) | Already used | 3.2 MTL1–MTL3 | M02 recalls 3.2's slides. |
| MFP 49–50 (forward TD(λ), forward-view picture) | Picture only | M06 | — |
| MFP 52 (backward view) | One line | X01 | — |
| MFP 53–57 (traces), 59 | Cut | — | `backward_trace_math: false`. |

## Notation

Items not in `course/notation_guide.md`, or open there. Proposals; nothing is changed in the guide.

| # | Need | Proposal | Alternative |
| --- | --- | --- | --- |
| N1 | n-step advantage estimate | Â_{t:t+n} ≐ G_{t:t+n} − v̂(S_t, **w**), mirroring G_{t:t+n} | Â_t^{(n)} (CS285, GAE paper) |
| N2 | GAE estimate | Â_t^λ, mirroring G_t^λ; name "GAE" in words | Â_t^{GAE(γ,λ)} (paper) |
| N3 | KL divergence | D_KL(π_old(· ∣ s) ‖ π(· ∣ s, **θ**)), defined on R08 | KL(·‖·) |
| N4 | Old policy parameters | **θ**_old, π_old for π(· ∣ ·, **θ**_old) (the guide's ρ_t(**θ**) entry implies it) | — |
| N5 | PPO clip range (guide O4) | ε, stated as the clip range on R10, as in the PPO paper | ε_clip |
| N6 | Surrogate objective | L(**θ**) and L^CLIP(**θ**), as in the papers; the argument separates them from the Week 6 loss L(**w**) | J^CLIP(**θ**) (maximized, like J) |
| N7 | Entropy | ℋ(π(· ∣ s, **θ**)); calligraphic, because H_t is the history and H the planning horizon | — |
| N8 | Entropy coefficient (guide O3, O6) | β, also for SAC's temperature in 9.1 (avoids α, the step size); O6 says to choose per unit and state it on first use | c₂ (PPO paper) for 8.2 and α for SAC, as in the papers |

Conversions from the old slides: V(s, w), Q̂ → v̂(s, **w**), q̂(s, a, **w**); r (ratio) → ρ_t(**θ**); A(s, a) → A^π(s, a)
or Â_t; log → ln; θ′, θ_new → **θ**, and θ → **θ**_old in the ratio; r_t → R_{t+1}.

## Evidence used

- **Viewed for this file:** old Policy Space 48–53 (PDF pp. 44–49; 54–67 by text extraction), Deep PG 9–34 (PDF pp. 7–31;
  9, 22, 32 are empty board slides), Model Free Prediction 45–52 (LibreOffice render); the 3.2 deck's text view (MT20–MT25,
  MTL1–MTL3); the accepted Week 7 deck's text view; book §13.5 and the one-step actor–critic box (printed 331–332 / PDF
  353–354); Abbeel L4 pp. 9–32.
- **From the session source index only** (not opened here): CS285 lec-6 pp. 21–25, lec-9 pp. 7–16, lec-10 pp. 6–22;
  CS234 L6 pp. 33–48, L7 pp. 10–16; CS224R L4 pp. 6–22, L5 pp. 8–14, hw2 pp. 7–9; Abbeel L3 pp. 34–51; Sutton slides
  9-10-MC pp. 17–27. The step-2 cross-review can check any slide that relies on them.
- **Not in local sources, to verify before a fact goes on a slide:** PPO paper hyperparameters (ε = 0.2; γ = 0.99,
  λ = 0.95 in the MuJoCo table); Mnih et al. 2016 for the A2C/A3C names; Kakade and Langford 2002 for the improvement
  bound.

## Open items and limitations

- **O-A3.** A3's diagnostics list "standardized reward". If that is reward or advantage normalization in the pinned PPO
  code, R11's notes cover it; if it is something students must interpret, 8.2 needs one line. Ask when A3 is drafted.
- **Midterm 2's γ^t form** is still open (D34); E5 does not decide it.
- **G04's variances** are for this example at θ = 0. A general monotone ordering in λ is not claimed (notes).
- **Corridor numbers (R07)** assume the surrogate built from visit counts per episode at p = 0.5, the same scale as J.
- Both sessions sum exactly to their allocations; arithmetic fit is not proof that the protected exercises fit. The 4
  minutes up to the delivery allowance are their reserve (E10).
