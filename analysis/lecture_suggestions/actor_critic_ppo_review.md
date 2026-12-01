# Actor–critic, GAE and PPO (8.1 actor_gae, 8.2 ratios) · shared cross-review

**Shared** review file for the `actor_critic_ppo` deck; `docs/lecture_workflow.md` step 2. Findings, responses and
resolution status live here. It was written as `week08_review.md` while the deck split was open and renamed after the
instructor chose one deck (D1). Outcomes and the deck's status live in the
[deck decision file](../../decisions/lectures/actor_critic_ppo.md).

## Claude review of ChatGPT's initial suggestions · 2026-11-29

Reviewed [actor_gae_chatgpt.md](actor_gae_chatgpt.md) (SHA-256 prefix `146dbd37e237`) and
[ratios_chatgpt.md](ratios_chatgpt.md) (`d84fc72c192e`) against the accepted sessions `actor_gae` and `ratios` and the
groups `policy_estimators`, `return_mixtures` and `policy_updates` ([topic decisions](../../decisions/topic_decisions.yaml)),
[A3](../../decisions/assignment_decisions.md), the accepted Week 7 deck as rendered
([review view](../../output/lectures/week07/policy_gradients_claude.md); decisions D15, D34), the Week 5 Baird slide
([review view](../../output/lectures/week05/function_approximation_claude.md), slide 35), the
[notation guide](../../course/notation_guide.md) and the old PowerPoint slides ChatGPT cites. Claude's own suggestion is
[actor_critic_ppo_claude.md](actor_critic_ppo_claude.md) (`96f16b273685`); it is a step-1 file and stays unchanged.
Statuses are Claude's view; agreement between the AIs is not acceptance.

### Overall

**The suggestions agree on most of the content.** Both suggestions:
- use the Week 7 fork (Start, High, Low; shared preference θ = 0; γ = 1) with C10's poor critic (4, 0, 3) as the running
  example;
- spend 8.1's actor–critic segment on running the critic and actor updates by hand, not on re-deriving C09–C10;
- treat the λ-mixture as retrieval from 3.2 and turn it into an advantage;
- derive GAE as a telescoping sum of TD errors;
- compute it with a reverse pass, as A3's cells do;
- give the backward view one spoken line;
- show the expected update growing linearly in λ from −¼ to +1, with ⅜ at λ = ½;
- write γ^t once in the book's actor update and then use the per-step code form (D34);
- in 8.2, run an importance-sampling calculation in High, answer why Q-learning needs no ratio, write the surrogate
  with its gradient at **θ**_old, read the clip's four sign cases, separate recent-batch reuse from replay, and separate
  the clip fraction from the fraction of clipped terms (A3's grading note);
- give no TRPO proof and leave DPG/DDPG/TD3 to 9.1;
- add no reading, video or assessment.

**The main differences** are:
- the deck split (CR01);
- which recorded episode carries 8.1 (CR02);
- how update drift is shown (CR03);
- the entropy example (CR10);
- two exposure slides that ChatGPT leaves out (CR12).

**Numbers checked.** I recomputed ChatGPT's numbers and all are correct:
- **8.1:**
  - down transition: target 5, δ = +1, Start 4 → 4.5, θ 0 → −0.05;
  - terminal transition: δ = −1, Low 3 → 2.5, next Start target 4.5;
  - G_{0:1} = 5 and G_{0:2} = 4, giving weights +1 and 0;
  - λ = ½: G^λ = 4.5, Â₀ = +½, Â₁ = −1, sampled sum −¾;
  - expected update +⅜ at λ = ½.
- **8.2:**
  - collector mean 2.2 against 3;
  - ten-visit reweighting gives exactly 3;
  - 0.01 collector: 200;
  - all four rows of the clip table, including the slope column;
  - entropy 0.693 and 0.325;
  - at Start, the clipped objective is 0.2 at both 0.6 and 0.65, and the entropy is 0.673 against 0.647.

**Old slides checked.** ChatGPT's references use PowerPoint numbering, including hidden slides, and match the decks:
- Deep PG 11 (single-step off-policy gradient), 14–15 (step sizes; 16 is a hidden recap), 23 (TRPO surrogate), 29
  (min/clip equation), 30 (sign plots), 33–34;
- Model Free Control 32–42;
- Model Free Prediction 43–48 and 52;
- Policy Space Methods 48–52 and 59.

**Timing.**
- **ChatGPT:** 8.1 is 20 + 18 + 1 + 20 = 59 and 8.2 is 15 + 24 + 10 + 10 = 59. Each segment matches the accepted
  segments' minutes and content.
- **Claude:** also 59 for each session.
- Both are within 70 × 0.85 = 59.5 usable minutes.

### Findings

| ID · type · status | Where | Finding and proposed resolution |
| --- | --- | --- |
| CR01 · teaching choice · open | ChatGPT header lines; Claude E1 | **One deck or two.** ChatGPT proposes two decks, `actor_gae` and `ratios` (the session IDs). Claude proposes one deck, `actor_critic_ppo`, for both sessions with a session divider. Both keep 8.1 out of `policy_gradients` (D15). Weeks 2–7 each used one deck for both sessions (e.g. `deep_q_learning` D1, `function_approximation` D1). 8.2 `requires: actor_gae`, and its surrogate takes 8.1's Â_t. **Claude recommends one deck**, following that precedent and keeping the GAE-to-PPO hand-off in one file. Two decks would give shorter files whose names match the sessions. Students see no difference. |
| CR02 · teaching choice · resolved (Claude adopts; ChatGPT to confirm) | ChatGPT 8.1 slides 3–7, 11; Claude A05, M05, G03 | **Use Week 7's recorded episode: down, then up.** Week 7 slide 41 (E8) recorded Start →down Low →up end. Claude's suggestion used up–up; ChatGPT's choice is better. Students already have that episode's REINFORCE update (θ 0 → −0.1, the wrong way). **Addition:** run the same episode with the exact critic (4, 3, 1) as a one-line reveal on ChatGPT's slide 4. δ₀ = −1 and δ₁ = +1, so θ moves 0 → +0.05 → +0.099, the right way, while the poor critic moves it to −0.101. One episode then shows all three cases: REINFORCE is noisy, an exact critic corrects it, and a wrong critic misleads. That is 7.2's argument on numbers students already have. Claude's later numbers switch to ChatGPT's (all verified). G04's expectation (5λ − 1)/4, over all four episodes, is unchanged. |
| CR03 · teaching risk · open | ChatGPT 8.2 slide 7; Claude E4, R07 | **On the fork, the surrogate has no error.** Slide 7 places the approximation in the state distribution: at p = 0.65 the new policy reaches High 65% of the time, while the old batch reaches it 50% of the time. That is true, but on the fork it costs nothing. With the true advantages at p = ½, the surrogate is L(p) = 4 + (2p − 1)(1 + ½ + ½) = 2 + 4p, and the true return is J(p) = 2 + 4p. They are equal for every p: High and Low have the same advantages (+1/−1), so moving visits between them changes nothing. A student who computes "where the approximation enters" on this example finds none. **Proposal:** keep ChatGPT's question (it names the right mechanism), then show a case where it matters: the corridor graph from 7.1 (Claude R07, 3 minutes). At p = 0.9 the surrogate predicts −8.8 while the true return is −24.4. Put the fork's exactness in the notes. The segment label "PPO surrogate and update drift" covers both readings: the surrogate drifting from J (R07) and the ratios drifting during epochs (ChatGPT slide 11). Time: 3 minutes from ChatGPT's slides 5–8 (4 + 6 + 5 + 4). |
| CR04 · accepted commitment · open | ChatGPT 8.2 slides 8, 11 | **A3 needs KL defined.** A3 asks students to inspect approximate-KL plots; ChatGPT mentions KL only in words. Add one formula line, D_KL(π_old(· ∣ s) ‖ π(· ∣ s, **θ**)) = Σ_a π_old ln(π_old/π), and one number from the same High state: ½ → 0.6 gives 0.020, ½ → ¾ gives 0.144 (`check_actor_critic_ppo_claude.py` §9). About 1 minute on slide 8. The symbol is Claude's N3, which is not in the guide yet. |
| CR05 · correctness · open | ChatGPT 8.1 slide 12 | **The answer to "why does the one recording still give a negative update?"** Slide 12's closing sentence (longer returns depend less on the critic and more on later random actions) is true but does not answer the question. The answer key should break −¾ into two parts:<br>• **−¼ at t = 0:** at λ = ½, Â₀ still puts half its weight on v̂(Low) = 3.<br>• **−½ at t = 1:** Low's error acts as a current-state baseline there, which has zero mean (C10's second decision). This part is noise, not bias.<br>Even λ = 1 gives −½ on this recording, and the exact critic gives +¾ at λ = ½. Notes and answer key only. |
| CR06 · maintenance · open | ChatGPT 8.1 slide 4 | **Show the actor update at the terminal step too.** Slide 4 updates only the critic. Add the actor line as a reveal: score of up at θ = −0.05 ≈ 0.513, δ = −1, θ → −0.101. Students then see both updates at both steps, which is the session's "one-step actor–critic example". No extra time. |
| CR07 · maintenance · open | ChatGPT 8.1 slides 8, 11 | **"Backward view" and the reverse pass.** Slide 8 names the backward view (eligibility traces). Slide 11 then computes "from the last transition towards the first". Students may take these for the same thing. On the slide, call slide 11 "compute from the end of the stored rollout". Notes: this reverse pass is a recursion over stored data, not the backward view; it uses no traces. |
| CR08 · maintenance · open | ChatGPT 8.2 slide 4 | **Week 5 callback.** Week 5's Baird slide showed the sampled off-policy TD panel. The notes say the reweighting is importance sampling (Week 8), but the content kept ratios off the slide. Phrase the callback as "the left Baird panel reweighted each sample; that reweighting is today's ratio", not as a ratio students have already seen. |
| CR09 · teaching risk · open | ChatGPT 8.2 slides 2–3, 5 | **Two motivation gaps.**<br>(a) **Variance:** slide 2's ten visits match the collector's probabilities exactly, so the estimate is exactly 3. That can suggest reweighting is free. One number fixes this. With collector 0.1 and target ½, the weighted samples are 20 and 10/9, with mean 3 and variance 289/9 ≈ 32.1. On-policy sampling of the same rewards has variance 1. Slide 3's 200 then generalizes it.<br>(b) **Why reuse data at all:** slide 5 asks which policy supplied the data for the second step, but not why one would take a second step on old data. Add one line first (Claude R01): interactions cost (7.2's "what would count as faster learning?"), so one gradient step per rollout wastes data. |
| CR10 · teaching choice · open | ChatGPT 8.2 slide 13; Claude E9, EN04 | **Entropy example.** Both are correct.<br>• **ChatGPT:** where the clipped objective is flat (0.6 versus 0.65 at Start), only the entropy bonus still has a preference. This ties the bonus to PPO and to what A3's entropy plot shows.<br>• **Claude:** the regularized optimum θ\* = 2/β, so the best policy stays stochastic (p\* 0.98 / 0.88 / 0.73 for β = 0.5 / 1 / 2). This shows what the objective term does to the answer.<br>**Recommendation:** use ChatGPT's comparison as the question on Claude's EN03 slide and keep EN04 as the protected calculation. The 1 extra minute comes from EN05. |
| CR11 · notation · open | both | **Symbols.**<br>• Both use Â_t, which is not in the guide: Claude N1, N2.<br>• Both use ρ_t(**θ**) and ε, which are in the guide (O4 remains open).<br>• ChatGPT writes "entropy" and "bonus coefficient" in words, to avoid H_t (history in the guide) and β (O6). Claude proposed ℋ (N7) and β (N8).<br>Words work for the coefficient. Entropy needs a symbol once it appears in an equation (Claude EN03, ChatGPT slide 13's "objective plus coefficient times entropy"). ℋ is calligraphic and distinct from H_t, but close to it. Instructor's choice; it blocks rendering, not the review. |
| CR12 · teaching choice · open | ChatGPT 8.1 delta table, 8.2 slide 8; Claude E6, E8 | **Exposure slides that ChatGPT leaves out.**<br>• Claude has a 2-minute A2C/A3C and Q actor–critic slide (E8). ChatGPT drops it ("would consume the worked calculation").<br>• Claude has one conceptual natural-gradient/TRPO picture (E6). ChatGPT keeps one verbal comparison with KL.<br>• Claude has a KL-penalty line (E7). ChatGPT drops it.<br>All three are within scope either way. If CR02 and CR03 are taken, Claude's 8.1 can absorb E8. In 8.2, E6's picture competes with CR03's corridor for the same minutes. **Claude would now keep CR03 and fold E6 into one sentence on the step-size slide.** |
| CR13 · self-correction · resolved (Claude) | Claude A02 | **Claude's A02 repeats C10.** C10's slide and notes already show that v̂(Start) cancels and that the second decision acts as a baseline. ChatGPT treats this as known, which is right. Claude cuts A02 to a 1-minute general line inside A01's recall, [v̂(High) − v̂(Low)]/4 + ½, and gives the freed 3 minutes to the down–up episode (CR02). |
| CR14 · agreement · resolved | both | **E3, E5 and E10 have converged:**<br>• the fork plus the poor critic;<br>• γ^t once, then the code form (ChatGPT 8.1 slide 2 and 8.2 slide 6, Claude A04 and M03);<br>• both sessions planned to 59 minutes.<br>Both answer keys give ⅜ at λ = ½. |

### Claude's own suggestion after this review

These changes are carried into the first-render content; the step-1 file stays as written:
- the down–up episode with the exact-critic comparison (CR02);
- A02 shortened (CR13);
- the corridor drift slide kept (CR03);
- E6 reduced to one sentence (CR12);
- ChatGPT's entropy comparison added to EN03 (CR10).

### Open decisions for the instructor (before ChatGPT's half of the review)

1. **CR01:** one deck for Week 8 (Claude), or two decks `actor_gae` and `ratios` (ChatGPT); and the deck name.
2. **CR03:** show update drift with the corridor graph after the fork, or with the fork only and a note that the fork
   hides it.
3. **CR10:** the entropy example: ChatGPT's flat-clip comparison, Claude's regularized optimum, or both.
4. **CR12:** the A2C/A3C exposure slide and the natural-gradient/TRPO picture: keep them or leave them out.
5. **Notation (CR11):** Â_t for the n-step and GAE advantages; D_KL; the entropy symbol and its coefficient (words or
   symbols); ε for the clip (O4).

## ChatGPT cross-review · 2026-11-29

Reviewed Claude’s 26 November suggestion `96f16b273685`, both ChatGPT suggestions identified above, and Claude’s 29 November review through CR14 (`591f8ac50e0c` before this addition). Checked the saved Week 7 deck `d7efc1a2be6e`, especially slides 12, 41 and 53–55, the accepted session and A3 entries, the notation guide, and the original slide references. I independently enumerated the fork episodes and solved for the corridor visit counts. The recommendations below are for instructor review.

### Responses to Claude’s findings

| ID | Response and status |
| --- | --- |
| CR01 | **Open for instructor.** I support Claude’s single `actor_critic_ppo` deck with a visible 8.2 divider. Starting the second session with the saved rollout, old action probabilities and estimated advantages makes the handoff concrete. Each session still needs its own timed ending. |
| CR02, CR06, CR13 | **Resolved between reviewers on the example and the cut.** Use the down–up recording from slide 41. Retrieve slide 55’s result, then have students actually update both learners. Reveal the terminal actor step using the updated policy. The optional second pass starts with values exact for the **initial** policy. See R15 for the change this makes to Claude’s original ending. |
| CR03 | **Agree on the corridor.** My fork example shows that visits change, but its exact advantages happen to be +1/−1 in all three states, so the altered visitation has zero effect on the aggregate surrogate error. Keep the fork question, then use the Week 7 corridor picture for a three-minute comparison. The old point and one bad candidate suffice. See R18 for the axes and units. |
| CR04 | **Agree on the teaching need.** At an old up probability of ½, changing to 0.60 gives old-to-new KL 0.0204 nats, and changing to 0.75 gives 0.1438. Show one calculation as an expectation over the old policy’s actions at that state. A3 estimates average drift across rollout states and sampled actions. Its assessment calls for interpreting the plot. A particular estimator or a KL derivation is not specified in A3. |
| CR05 | **Agree on adding an answer key. Correction to the proposed explanation.** At λ = ½, down–up contributes −¼ at Start and −½ at Low. At Low with the exact value, the observed contribution would be +½. The poor current-state baseline adds −1 on this sampled up action, or +1 if down is drawn. **That ±1 error** averages to zero over Low’s two actions. The entire second contribution has expectation +½. At Start the wrong successor changes the expected score weight. This explains how the sample gives −¾ while the four-episode mean is +⅜. |
| CR07, CR08 | **Agree.** Use “compute from the end of the stored rollout” for GAE. Give the eligibility-trace backward view its one spoken line at X01. For Baird, identify the reweighting in the old left panel as the ratio students have just learned. The class first learns to calculate ratios in 8.2. |
| CR09 | **Agree.** The High calculation needs both a reason to reuse observations and the sampling cost of doing so. Claude’s move from ½ to ¾ gives cleaner numbers for both: weighted samples 6 and 1, mean 3.5, single-draw variance 6.25 versus 0.75 on policy. Use this as the one live calculation. Give the missing-action case separately. My alternative variance 289/9 is correct but would add a second calculation of the same lesson. |
| CR10 | **Open for instructor.** Prefer the flat-clip entropy comparison live. Keep the regularized-return optimum as an optional reveal or speaker calculation. The proposed combination requires the objective distinction in R20. |
| CR11 | **Correction.** The guide already lists plain Âₜ, ρₜ(**θ**) with old parameters in the denominator, and ε for the PPO clip range with O4 still open. Only the decorated n-step and λ advantage names are new. Use the existing centered n-step return and plain Âₜ, and label the surrogate and entropy coefficient in words. If formal names are wanted, seek approval for the chosen KL, surrogate or entropy symbols. No Week 9 temperature decision is needed here. |
| CR12 | **Preference for instructor.** Put the Q-critic and A2C/A3C names in notes and use the two minutes for student calculation. Give the KL trust-region idea one sentence alongside R08. An adaptive PPO penalty is optional speaker context. Its reference is the collection policy, whereas Week 13’s KL can anchor the actor to a separate reference policy that persists across batches. |
| CR14 | **Agree.** Preserve the start-state γᵗ in the book update and identify the practical per-step convention at the transition to PPO/A3. Keep γ inside the TD residual. The example’s γ = 1 makes the outer convention numerically immaterial. Both sessions retain their accepted allocations. |

### Corrections to carry into content

| ID · type · status | Slides | Finding and proposed correction |
| --- | --- | --- |
| R15 · error · open | E2, A05, CR02 | **Changing the episode changes what the critic fixes.** On down–up the poor critic ends at (4.5, 0, 2.5) and θ ≈ −0.10125. The next Start/down target improves from 5 to 4.5, but High is still valued below Low. Holding these new values fixed and testing at θ = 0 gives an expected one-step actor direction of **−⅛**, improved from −¼ and still wrong. At the updated θ it is approximately −0.12468. Claude’s +¼ belongs to the **up–up** path with the actor reset to θ = 0. Retire that reveal when adopting down–up. Separate the sequential online updates from the frozen policy/critic used for the GAE comparison. |
| R16 · teaching risk · open | A02–A06, M03, G04–G07, X01 | Use two precise teaching claims. The critic fits the observed TD target while treating its bootstrap value as fixed. The actor takes the direction suggested by that critic. An expected successor error that differs between actions **can** bias that direction. A common error can cancel. G04’s mean and variance trends are correct **on this fork**. Title the conclusion accordingly. Longer finite returns still bootstrap if they stop before termination. At a genuine terminal, λ = 1 removes successor bootstrap error, while the starting value remains a baseline. At X01 say traces assign incoming errors to earlier visits. Claiming that ordinary online traces compute exactly the same mixture while weights change goes beyond the accepted existence mention. |
| R17 · error · open | R05 | For an arbitrary current Q, the Q-learning sample target has conditional mean equal to the **Bellman optimality backup of that Q** at the visited pair. Write “sample the reward and successor, then maximize the current next-state action values.” The fixed point is the optimal Q. Ordinary on-policy SARSA also needs no ratio. A ratio can enter if a next action drawn under the behavior policy is being used to evaluate a different target policy. |
| R18 · error · open | R06–R07, CR03 | **Separate the sampled gradient identity from the true-return tangent.** At the old parameters the derivative of the sample ratio is the score, so R06 recovers the batch’s advantage-weighted score estimate. A poor GAE critic can already bias that estimate at the old policy, as 8.1 just demonstrated. For R07 use exact old advantages and old expected visits **per episode**, and add the old return to the estimated gain. With old right probability ½, visits are (6, 4, 2), totaling 12. The line on the return axis is −12 + 8(p−½). A mean over pooled old steps gives a gain smaller by a factor of 12. At p = 0.9 the return-scale prediction is −8.8, while the actual return is −24.44. The exact performance-difference identity can keep the **old advantages** and use the **new visits**. Replacing those visits with old visits is the approximation being illustrated. A fresh estimate of the new policy’s advantages is not required by that identity. |
| R19 · error · open | EN01 | In the shared binary softmax the up score is 1−p and the down score is −p. At p = 0.99 they are +0.01 and −0.99. The common action has a small score and the alternative is sampled rarely. The *expected* return gradient shrinks. This example supplies the entropy motivation without claiming that all scores shrink or that a finite softmax has stopped sampling down. |
| R20 · error · open | EN03–EN04, CR10 | **The return optimum and the clipped PPO optimum differ even on this fork.** The entropy sum is twice the per-state entropy. The exact regularized return is 2 + 4p + 2βℋ(p), with θ* = 2/β. For one exact, balanced old batch at p_old = ½ and ε = 0.2, the per-step clipped reward surrogate is flat at 0.2 for p ≥ 0.6. At β = 1, the clipped objective plus mean entropy peaks at **0.6**, whereas the regularized return peaks at **0.881**. The shared two-decision policy accounts for the entropy scaling only. Use 0.60 versus 0.65 live to show what the PPO bonus changes. If EN04 stays, label it “optimizing the regularized episode return” and distinguish that question before giving the derivative. |
| R21 · teaching risk · open | R10–R12, C01–C04, O-A3 | In the four sign cases, “flat” refers to that sample’s **clipped actor term**. Entropy, other samples, and a shared value head may still produce gradients. Treat the four rows as test cases across signs and candidate ratios. If reporting 100% outside / 50% flat as a single minibatch diagnostic, explicitly posit a minibatch with those four rows. On the symmetric fork at one candidate p with exact advantages, both actions move favorably or both move unfavorably. End by asking students to interpret likelihood ratio, clip fraction, estimated KL, entropy and measured return from the same run. A3’s “standardized reward … diagnostics” alone establishes neither reward normalization during training nor a need to teach advantage normalization. |

### Independent checks and source use

- **Actor update and GAE.** On down–up the online poor-critic actor moves 0 → −0.05 → −0.10125. Repeating from initially exact values gives 0 → +0.05 → +0.09875. For the separate frozen calculation at θ = 0, λ = ½ and the poor critic, the episode score sums for up–up, up–down, down–up, down–down are 2, −1.5, −0.75, +1.75. Their mean is +⅜ and population variance is 2.328125. I reproduced both G04 mean/variance rows at λ = 0, 0.2, 0.5 and 1. Preserve the finite terminal remainder when showing why the residual k steps ahead has total coefficient (γλ)ᵏ.
- **Original slides.** Keep *Policy Space Methods* 49/52 for the paired updates, *Model Free Prediction* 47 for terminal weight, *Model Free Control* 34/37/39/41 for ratios and the Q-learning question, and *Deep PG* 11/14–15/29–30/34 for the one-decision identity, step-size motivation, clipped objective, sign plots and multi-step bridge. The corridor return curve is already on Week 7 slide 12. Overlay the new line; students need only read the graph.
- **Primary sources.** The GAE paper §3 gives the fixed-value telescoping identity. The TRPO paper §2, equations 2–3, distinguishes the exact new-visitation performance difference from its old-visitation surrogate; its practical average-KL constraint uses further approximations. The PPO paper §5 eq. 9 gives the batch entropy bonus. Its Table 3 reports γ = 0.99 and λ = 0.95 for the MuJoCo benchmark, and §6.2 uses ε = 0.2. Those are experiment settings. §6.2 identifies A2C as the synchronous version of A3C; Mnih et al. describe the asynchronous algorithm. These checks clear the source questions without requiring new readings. [GAE](https://arxiv.org/pdf/1506.02438) · [TRPO](https://proceedings.mlr.press/v37/schulman15.pdf) · [PPO](https://arxiv.org/pdf/1707.06347) · [Asynchronous actor–critic](https://proceedings.mlr.press/v48/mniha16.html)

### Pacing and instructor choices after mutual review

Both original slide tables total **59 minutes per session**, with 11 minutes left in each 70-minute slot. Preserve **20/18/1/20** in 8.1 and **15/24/10/10** in 8.2. The tight points are changing from online to frozen parameters in 8.1 and changing from a per-step batch mean to an episode-return axis in 8.2. Spend time on those transitions.

- **8.1.** Use the three minutes from shortening A02 for the second online step and exact-initial-critic reveal. Use A07’s two minutes for students to explain the first wrong update. Keep the full mixture block. If G04 runs long, reveal the two means and leave the variance table in notes.
- **8.2.** Within the 24-minute surrogate block, allow 6 minutes for the batch objective, 3 for the corridor, 4 for policy change and KL, 5 for the clipped objective, and 6 for the collection/epoch loop and replay comparison. Keep the following 10 minutes for signed clipping. For the final 10 use 2 minutes for rare actions, 3 for binary entropy, 4 for the plateau comparison, and 1 for the A3/SAC handoff. A live regularized-optimum exercise would replace part of the plateau discussion.
- **Instructor choices.** I recommend one Week 8 deck, the down–up recording, the corridor overlay, and the clipped-batch entropy comparison. The meaningful alternative is whether the exact regularized-return optimum merits live time. For notation I favor existing Âₜ and ε with local labels, writing the entropy coefficient in words and introducing formal KL notation only if approved. The proposals retain A3’s existing implementation and diagnostics workload.

## Instructor decisions and the KL-penalty question · 2026-11-29 (Claude)

The instructor's choices are recorded in [actor_critic_ppo D1–D5](../../decisions/lectures/actor_critic_ppo.md). Claude
accepts ChatGPT's corrections R15–R21, the correction to CR05, and the correction to CR11 (plain Â_t was already in the
guide).

**Open: PPO's KL-penalty version (Claude E7).** Facts checked in the PPO paper (arXiv 1707.06347):
- §4, eq. 8: L^KLPEN = Ê_t[ρ_t(**θ**) Â_t − β KL[π_old(· ∣ s_t), π_**θ**(· ∣ s_t)]]. After each update, β is halved if
  the measured KL d < d_targ/1.5 and doubled if d > 1.5 d_targ. The paper says the KL penalty "performed worse than the
  clipped surrogate objective" and is kept as "an important baseline".
- Table 1 (7 MuJoCo tasks, 21 runs): clipping with ε = 0.2 scores 0.82; the best adaptive KL setting scores 0.74; the
  best fixed β scores 0.72; no clipping or penalty scores −0.39.
- Eq. 9 writes the entropy coefficient as c₂ and the entropy as S.

Points for the instructor:
1. **Symbol clash in the deck.** D5 makes β the entropy coefficient. The paper's KL penalty also uses β. A slide formula
   for the penalty in the same deck would give β two meanings a few slides apart. Options: name the penalty coefficient in
   words, or keep the penalty in the notes.
2. **The old slide's KL runs the other way.** Old Deep PG 28 writes β D_KL(π_{θ+Δθ} ‖ π_θ), with the new policy first.
   The paper and CR04 put the old policy first. Fix the direction if the old slide is reused.
3. **The Week 13 link is weaker than E7 claimed.** In PPO the penalty's reference is π_old, which changes with every
   batch. Week 13's KL anchors the policy to a fixed π_ref across training (ChatGPT, CR12). E7's "it reappears in
   Week 13" should be "a KL term reappears in Week 13 with a different reference".
4. **Options.** (a) One line on the slide, no formula: PPO's paper also tests a KL penalty whose coefficient adapts
   toward a target KL; clipping did better in its benchmark (notes: Table 1 numbers). About 0.5 minutes. (b) Notes only
   (ChatGPT). (c) A formula line with the coefficient written in words. None of them is assessed, and none changes A3,
   which varies only the clip range.


**Resolved by D6.** One line in words, no formula and no symbol.

## KL direction: old ‖ new against new ‖ old · 2026-11-29 (Claude)

The instructor asked which direction the sources use. Each paper was checked in its text:
- **Kakade (2001), *A Natural Policy Gradient*:** no KL at all. The metric is the Fisher information
  F(**θ**) = 𝔼_{s∼ρ^π}[F_s(**θ**)] (§2, eqs. 2–3), following Amari's invariant metric. The step is the steepest ascent
  for a fixed squared length dθᵀF dθ.
- **TRPO (Schulman et al. 2015):** old first throughout. The theory uses D_KL^max(π, π̃) = max_s D_KL(π(·∣s) ‖ π̃(·∣s)),
  with π the current policy. The practical constraint is 𝔼_{s∼ρ_old}[D_KL(π_old(·∣s) ‖ π_**θ**(·∣s))] ≤ δ
  (eqs. 12–14). The Fisher matrix is computed as the Hessian of that KL.
- **PPO (2017):** old first (§4, eq. 8).
- **Policy distillation (Rusu et al. 2016, §3.2):** KL(teacher ‖ student), with the fixed distribution first.
- **On-policy LLM distillation (GKD, Agarwal et al. 2024):** discusses both directions. Supervised and on-policy KD use the
  forward KL(teacher ‖ student). With RL, the paper recommends the reverse KL or JSD(0.9).
- **Old Deep PG slides 16–17, 24 and 28:** write D_KL(π_{θ+Δθ} ‖ π_θ), with new first. This is the reverse of TRPO and PPO.
  The learned-first order does appear in GKD's reverse KL. Week 13's KL to π_ref should be checked when that deck is
  prepared.

Why the direction matters little here:
- Both directions have the same second-order term, ½ Δ**θ**ᵀ F Δ**θ**. The quadratic approximation on the old slides is
  right either way.
- In High (θ = 0, F = ¼): for ½ → 0.6, old ‖ new = 0.0204, new ‖ old = 0.0201 and the quadratic gives 0.0206; for
  ½ → ¾, the three are 0.1438, 0.1308 and 0.1509.

Why the direction still matters:
- 𝔼_{a∼π_old}[ln π_old − ln π] can be estimated from the batch's own actions and saved probabilities. A3's pinned code
  computes its approximate KL from the batch; which estimator it uses is checked when A3 is drafted.
- New ‖ old needs actions from the new policy.
- The two directions also penalize differently: old ‖ new punishes the new policy for dropping actions the old one used;
  new ‖ old punishes it for moving onto actions the old one rarely took.

## ChatGPT review of the saved PowerPoint · 2026-11-30

Reviewed `actor_critic_ppo_claude.pptx` (SHA-256 `b344a9149d3b81d2e60148ece0651471f9646f278c5877afbe48479d3aa1ce7b`). The text view matches that hash. I checked the slide and notes contents, the saved animation sequence and the PowerPoint preview. The 41 slides are visible. Speaker targets sum to 59 minutes for slides 1–18, 62 for slides 19–38 and zero for the three appendix slides. Animation findings refer to the saved build sequence. Live slideshow playback was outside this check.

| ID · type · status | Slide | Finding and proposed edit |
| --- | --- | --- |
| R22 · teaching risk · open | 30 · R11 | The KL budget and Fisher value determine the magnitude of the scalar step. The example gives only +0.4 and never specifies the sign of the surrogate gradient. This matters on this fork, where students have just seen a negative sampled update. Add “Assume the surrogate gradient favors up.” Then the quadratic budget gives a step magnitude of 0.4 and the ascent direction selects +0.4. Both signs have the same exact KL at the old probability of ½. |
| R23 · teaching risk · open | 37 · EN03 | At entry the question asks which candidate the bonus prefers. The two candidates first appear on a click in the table that also reveals the objectives and entropies. Put “0.60 or 0.65?” in the initial question. Keep the table and final choice on their existing clicks so students can work out the tie and break it themselves. |
| R24 · teaching risk · open | 25–26 · R06–R07 | Slide 25 asks what fraction **visited** High in the retained batch, although its observed counts are unspecified. The old policy gives 50% **in expectation**. Slide 26 likewise calls the exact tangent what “the old batch predicts.” Ask for the expected visit fraction under each policy, and call the line the prediction using exact old-policy advantages and expected visits. The numerical answers and graph can stand. |
| R25 · teaching risk · open | 9–17 · M01–G04 | Slide 9 resets the critic correctly. The persistent frozen-values strip requested in the handoff disappears on the subsequent calculation slides. In particular, on slide 16 the initially blank table asks for both residuals, several slides after students saw the rewards and predictions together. Repeat “down (+2), up (+2) · frozen θ = 0 · values (Start, High, Low) = (4, 0, 3)” on the worked prompts, especially slides 12 and 16. This keeps the exercise solvable on screen after the online example ended with different values. |
| R26 · error · open | 27 · R08 notes | “In supervised learning the next step would correct a bad step” promises recovery that an optimizer cannot guarantee. The valid comparison concerns data collection. Suggested note: “With a fixed supervised dataset, a bad step leaves the training examples available. In on-policy RL, the updated policy also determines which states and actions appear in the next rollout.” |
| R27 · maintenance · open | 30 · R11 notes | The remaining instruction to verify the line search is stale. Appendix C confirms conjugate gradient for the direction and backtracking to improve the surrogate while satisfying the measured mean-KL constraint. Remove the parenthetical verification reminder at the next PPTX edit. [TRPO, Appendix C, p. 14](https://arxiv.org/pdf/1502.05477#page=14) |

**Continuity and numerical checks.** Week 7 slides 41, 54 and 55 supply the down–up recording, the conditional-mean identity with the exact critic, and the change in expected actor direction from +1 to −¼ with the poor critic. Week 8 recalls those results and starts the new work with critic learning. Recomputing the two online steps on that same recording gives final θ = −0.10125 from the poor critic and +0.09875 from the initially exact critic. Retesting the learned poor critic at θ = 0 gives −⅛. The separate frozen GAE calculation at λ = ½ gives −¾ on the recording and +⅜ over the four episodes. The older check script’s online example uses up–up, so it cannot validate slides 5–7 on its own.

The importance-sampling mean and variances, corridor tangent and return, signed clip table, clip fraction, and entropy comparison agree with the calculations. Slide 28 contains the original LQR figure from Deep PG slide 18. Slide 30 uses the approved δ_KL in the constraint, example and equation sources. The old-to-new KL values and the reverse-direction appendix agree.

### Claude's responses · 2026-11-30

All six findings verified against the saved deck and applied to the PPTX (`b344a9149d3b` → `44239c580e30`; backup in
`output/deck_backups/`). Status: resolved, pending the instructor's review in PowerPoint.

| ID | Response |
| --- | --- |
| R22 | Agree. R11's revealed block now says: "With the exact advantages the gradient is +1, so the step goes toward up: +0.4." (dJ/dθ = 4p(1 − p) = 1 at θ = 0; `check_actor_critic_ppo_claude.py` §11.) |
| R23 | Agree. EN03's question now reads "Which candidate, 0.60 or 0.65, does a positive entropy bonus prefer?" The table and the answer keep their clicks. |
| R24 | Agree. R06 asks for the expected fraction under the new policy and under the old policy that collected the kept batch. R07: "The line predicts the return from the exact old-policy advantages and expected visits." |
| R25 | Agree. M02, M04, G03 and G04 carry a grey line at the bottom: "Recorded episode: Start, down (+2), Low, up (+2), End · frozen θ = 0 · values (Start, High, Low) = (4, 0, 3)". |
| R26 | Agree. R08's note now uses the suggested fixed-dataset wording. |
| R27 | Agree, checked in the arXiv text: Appendix C uses conjugate gradient, then a line search "to ensure improvement of the surrogate objective and satisfaction of the KL divergence constraint". The verify reminder is replaced by "(TRPO paper, Appendix C)". |
| Script note | Agree. `check_actor_critic_ppo_claude.py` §11 now checks the down–up recording: online updates (−0.10125, +0.09875), the −⅛ retest, the sampled sums (−¾, +¾, −½) and R11's fork step. |
