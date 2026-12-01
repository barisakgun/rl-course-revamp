# Decision Log

## 2026-11-30 — A1 build: fixes from ChatGPT's full homework review

- ChatGPT's review (B9–B19) and Claude's responses are in the [shared A1 review](../analysis/assignment_suggestions/a1_review.md). All findings are applied.
- Behaviour that changed for students: experiments run independently and record their status; `train` must create one generator from `seed`; Q-learning selects no action after a terminated transition; arrays are float64 and policies are integer action indices. The handout explains E1's work units, E2's true values and the two selections at one clock value in the trace.
- Staff side: the grader checks its case files against a manifest before grading, and lists experiments that are not complete.
- Instructor, same day ("Allow it"): a SARSA loop may select one action after a terminated transition, as the book's pseudocode does; the selection-count test accepts it. Q-learning still may not. Recorded in `a1_design_choices.sarsa_selection_after_termination`.
- Part 3's provisional points were redistributed within its 35. No workload, lecture-minute, mastery or grade-weight change.

## 2026-11-29 — Natural-gradient motivation and TRPO slide in 8.2 (`actor_critic_ppo` D7)

- Authority: instructor ("I like your 4 minutes TRPO but we should add in 1 or 2 minutes of natural gradient motivation there as well with the original picture"), recorded as [actor_critic_ppo D7](lectures/actor_critic_ppo.md).
- What changes: the `ratios` (8.2) feasibility note in `decisions/topic_decisions.yaml` adds about 6 minutes of natural-gradient motivation (old Deep PG LQR picture) and one TRPO slide stating how it bounds the average KL, with a one-parameter check on the fork. Exposure only, not assessed, no derivation. `natural_policy_gradient` and `trust_region_policy_optimization` stay in `optional_extensions`, following the 9.1 DPG/DDPG/TD3 precedent.
- Why: A3 asks students to read approximate-KL plots, and D6 presents clipping as a practical way to keep KL small. Showing a method that explicitly limits KL gives both meaning. The fork check (δ = 0.02 gives Δθ = 0.4, against PPO's clip edge at 0.405) needs no new setup.
- Evidence: old *9 - Deep PG* slides 14–17 and 23–24; TRPO paper (eqs. 12–14; Fisher matrix as the KL Hessian); Kakade (2001) defines the natural gradient by the Fisher metric. `analysis/topic_matrix.md` (inferred depth, not a vote): natural policy gradient covered in depth by Silver, CS285 and the old course; TRPO by CS285, the old course and Abbeel; CS234 and CS224R unknown for both.
- Displacement and time: the step-size block grows from about 4 to about 9 minutes. Batch objective and collection loop/replay each 1 minute shorter, and 3 minutes from the 63-minute delivery allowance, so 8.2's targets are about 62 (instructor: "Use your split"). Using the allowance partly for an added topic is the instructor's explicit choice. The 59-minute allocation and segments are unchanged.
- Prerequisites: the score and its variance (7.x), KL (defined earlier in the same block) and the surrogate (8.2) precede it.
- Regenerated `analysis/time_budget.md`, `output/lecture_plan.md` and the session source index; the Phase 3 and Phase 4 audits pass (teaching total 1450.5 minutes, unchanged).

## 2026-11-29 — Week 8 deck (`actor_critic_ppo`): instructor choices after the cross-review

- Authority: instructor ("Accept all the agreed recommendations. Go with ChatGPTs suggestion on 1, yours on 2", plus the notation answers), recorded as [actor_critic_ppo D1–D5](lectures/actor_critic_ppo.md).
- What changes:
  - One deck for 8.1–8.2 (D1).
  - Content choices for the first-render content (D2–D4): Week 7's down–up episode, the corridor overlay for update drift, a defined KL, the flat-clip entropy comparison, the regularized optimum as an optional reveal, and a 2-minute A2C/A3C exposure slide.
  - Notation guide (D5): Â_{t:t+n}, Â_t^λ, D_KL, ℋ, β for the PPO entropy coefficient, and ε for the clip range (O4 resolved).
- No scope, mastery, allocation or assessment change; the session allocations (20/18/1/20 and 15/24/10/10) stand. D6 (same day): PPO's KL-penalty version gets one line in words (clipping as a practical way to keep KL small), no formula or symbol. D8–D9 (same day): an untimed KL-direction appendix at the end of the deck, after 8.2's KL definition, taught if time allows; L and L^CLIP for the unclipped and clipped surrogates, added to the notation guide. 2026-11-30 (D10, after the first render): F for the Fisher matrix and δ_KL for TRPO's KL budget (separate from the TD error δ_t), in the guide and on R11.

## 2026-11-26 — DPG, DDPG and TD3: overview slide and appendix in 9.1

- Authority: instructor ("Let's add these as appendix. We can do like we have done it for the q-learning extensions; 1 slide info + appendix for links"; placement "9.1 SAC", chosen over 8.2 when asked).
- What changes: the `ppo_contrast` (9.1) feasibility note in `decisions/topic_decisions.yaml` adds one 3-minute overview slide on deterministic policy gradients, DDPG and TD3 (exposure only, not assessed) and appendix slides with paper links, visible for the PDF and not taught, following `deep_q_learning` D7/D17. `deterministic_policy_gradient`, previously in no group, joins `optional_extensions`, beside `ddpg` and `td3`; that group's role (extension, recognize) is unchanged, as for Rainbow after Week 6.
- Why: direct students to the deterministic, replay-based continuous-control actor-critics that the course does not teach, as Week 6 did for the DQN extensions. 9.1 hosts it because these methods share SAC's replay, target networks and Q-critics (TD3's clipped double critics), and 9.1 has the most room.
- Evidence: old *9 - Deep PG* slides 35–43 (DPG, DDPG, TD3, design decisions); the Week 6 precedent; `analysis/topic_matrix.md` rows for these topics: all three are explicitly covered in the old course (deck 9); DDPG also in CS285 (lecture 8) and Abbeel (lecture 5); TD3 and DPG not found in the other reference material reviewed (not evidence that they are not taught).
- Displacement and time: about 3 minutes from 9.1's ten-minute contingency; the 49-minute allocation and segments are unchanged, and the slide target stays well within the 63-minute delivery allowance. Appendix slides carry no minutes, reading or assessment.
- Prerequisites: replay, target networks and Q-critics (6.1) and the policy-gradient estimator (7.x) precede 9.1. Old slides 35–43 are not moved into Week 8.
- Regenerated `analysis/phase3_plan.md`, `analysis/time_budget.md`, `output/lecture_plan.md`, `output/topic_details.md`, `output/audits/curriculum_consistency.md` and the session source index; both audits pass.

## 2026-11-26 — A3 discount convention; Week 7 paper checks (`policy_gradients` D34–D35)

- Authority: instructor ("For A3, we can have it as a 'test both' but mainly go with dropping it"; Kohl and Stone "good enough for teaching purposes"; CMA-ES instead of Szita and Lőrincz and Salimans et al.; "Videos play no issues"), recorded as [policy_gradients D34–D35](lectures/policy_gradients.md).
- What changes: the A3 starter in `decisions/assignment_decisions.md` now fixes the estimator form (outer γ^t dropped on the main path; reference tests check both forms). `output/assignments.md` regenerated. Deck speaker notes only on H01 and I17 (deck SHA-256 now `d7efc1a2be6e24edc30273a6ddb12189b9ae490f519273b3f19f88e49fb832f8`; backup in `output/deck_backups/`); no slide text, scope, mastery or time change.
- Why: the deck teaches the exact discounted estimator and explains that code usually drops γ^t (D1, D8); the assignment follows common practice while the tests keep both forms visible.
- Displacement, prerequisites, time budget: none. A3 workload unchanged (one extra test case in the supplied tests). Midterm 2's form is left to exam design.

## 2026-11-26 — Week 7 deck (`policy_gradients`) done

- Authority: instructor ("commit everything and close this week"), recorded as [policy_gradients D33](lectures/policy_gradients.md). Accepted deck SHA-256 `9a1b7874292ec2e5727182092e48ddee433c13fe929c4709628ba297bf1dba2d`, 56 slides (50 visible). Session break after slide 31 (D32); targets 62.5 and 62 minutes within the delivery allowance, allocations unchanged. No scope, mastery or assessment change beyond the 2026-11-26 entries.

## 2026-11-26 — Week 7 session break moved (`policy_gradients` D32)

- Authority: instructor ("Yes, break after 31"), recorded as [policy_gradients D32](lectures/policy_gradients.md).
- What changes: the accepted plan put the score-function **and reward-to-go** derivation in 7.1 (`reinforce`) and only the end of the sampled example in 7.2 (`baseline`). Delivery now ends 7.1 after the trajectory gradient is checked on the worked example; reward-to-go, the policy-gradient theorem, REINFORCE and the sampled update open 7.2. Feasibility notes of both sessions in `decisions/topic_decisions.yaml` updated.
- Why: the redesigned 7.1 (motivation, objective, worked example, one-step and trajectory derivations) needs about 62.5 minutes up to that point, and the check of the trajectory gradient is a natural stopping point (ChatGPT review, K56).
- Evidence: slide-level estimates in the deck notes, including the instructor's trims (D29, D30).
- Displacement: about 23 minutes of derivation and REINFORCE move into 7.2; 7.2's baseline, advantage and critic material was compressed by the instructor (identity, table, advantage, critic slides shortened; live fallback on the baseline table, D30). Nothing is removed from scope.
- Prerequisites: unchanged at session level; 7.2 now starts mid-derivation, so the trajectory slides precede it. A3 (release Week 8) still follows both sessions.
- Time budget: allocations unchanged (59 and 54 + 5). Slide targets are 62.5 and 62 minutes, within the 63-minute delivery allowance; the five project minutes in 7.2 are separate, which leaves a buffer of about 3 minutes in that class.

## 2026-11-26 — Week 7 delivery and REINFORCE batching

- The instructor confirmed the checkpoint accounting and live fallback for the baseline exercise, and agreed with the correction to the batch estimator. See [policy_gradients D30–D31](lectures/policy_gradients.md).

## 2026-11-24 — Week 7 deck (`policy_gradients`): redesign started

- Authority: instructor, recorded as [policy_gradients D19–D29](lectures/policy_gradients.md). The first render lacked motivation, flow, a clear example and a discussion of the objective; the instructor ported last semester's slides to teach in time. The example is reordered (γ = 1 first), log becomes ln, vector **θ** is bold italic, and 𝒯 and ℛ replaced ℳ in the episode probability until 2026-11-25, when the instructor returned to ℳ with the rewards in τ (D26). The discount convention across the example is D27 (2026-11-25). D28–D29 (2026-11-25): 7.2 revised on the same example; timing to be decided when the deck is finished. Notation guide updated. No scope, mastery or assessment change; slide targets are not set yet.

## 2026-11-23 — Week 7 deck (`policy_gradients`): instructor choices after the cross-review

- Authority: instructor's answers to Q1, Q3–Q8 (Q8 in part) and Q10, recorded as [policy_gradients D5–D12](lectures/policy_gradients.md); a second answer the same day added D13–D15 (2-minute Gaussian score, puck world kept with class time, one deck for 7.1–7.2 with a later merge of 8.1 possible). D16: pendulum in 7.1 and puck world in 7.2; slide targets estimated at 63 and 58 + 5 administrative minutes, allocations unchanged. D17: puck world is shown with its published discrete actions, then redesigned for a two-axis force.
- D9 changes the `policy_history` scope in `decisions/topic_decisions.yaml` once more: the CEM steps may also appear on slides for later recognition. Evidence: old Policy Space Methods 17–20. Role, mastery and the 10 minutes are unchanged; no displacement, prerequisite or assessment consequence recorded. Dependent views regenerated.
- D18 (after the first render): D03's wording changed; the explanation of dropping γ^t is kept in `analysis/ideas_backlog.md` for later offerings. No scope, time or assessment change.
- D6 adds 2 minutes of motivation to 7.1's slide targets within the 63-minute delivery allowance; the 59-minute planning allocation is unchanged.

## 2026-11-21 — Week 7 deck (`policy_gradients`): instructor choices before the cross-review

- Authority: instructor's answers to Claude's initial suggestion (E6, E8, E12, paper checks), recorded as [policy_gradients D1–D4](lectures/policy_gradients.md).
- D1: the estimator keeps the discount (γ^t); a slide note says most code drops it, with slides on why that is acceptable.
- D2 changes the accepted `policy_history` scope in `decisions/topic_decisions.yaml` from "No mathematics or algorithms" to: the finite-difference formula may appear on slides for later recognition; no other mathematics or algorithms. Why: students should remember the methods exist when they revisit the slides. Mastery (recognize), role (exposure) and the 10-minute allocation are unchanged; nothing is displaced. (Corrected 2026-11-23 before commit: an earlier draft of this entry also listed the CEM steps, then still an open question; see D9, 2026-11-23.) Regenerated the dependent views (`analysis/phase3_plan.md`, `analysis/time_budget.md`, `output/lecture_plan.md`, `output/topic_details.md`, session source index); the regeneration also brought two views up to date with the 2026-11-18 `dqn_diagnosis` feasibility note.
- D3: notation for Week 7 added to `course/notation_guide.md` (log; τ for an episode and μ(s, **θ**) for the Gaussian mean, each with a slide note on its other meaning; h, ĝ, α_**θ**/α_**w**, A^π(s, a), ℛ(a)).
- D4: unverified paper facts stay marked; reminder to the instructor after the first render.

## 2026-11-19 — Week 6 deck (`deep_q_learning`) done

- Authority: instructor ("Accept the deck"), recorded as [deep_q_learning D18](lectures/deep_q_learning.md). Accepted deck SHA-256 `1ec0df827bae0d5c7c9ffb75291422d29bd7c1cd72a0b1586bd50a34da2d2b8b`, 46 slides (39 visible). Slide targets: 6.1 = 57 and 6.2 = 58 minutes, within the delivery allowance; planning allocations unchanged. No scope, mastery or assessment change beyond the 2026-11-18 entry.

## 2026-11-18 — Week 6 deck (`deep_q_learning`): extensions overview slide in 6.2

- Authority: instructor ("It conflicts with previous decisions but I think it is a good addition to direct the students. Also better for completeness. I can spare 3 minutes for that. I will not include that in the exam."), recorded as [deep_q_learning D17](lectures/deep_q_learning.md).
- Changes the accepted `dqn_diagnosis` feasibility note in `decisions/topic_decisions.yaml` ("Rainbow and extension catalog removed") and deck decision D7 (uncovered methods only in a notes line and a hidden appendix): 6.2 ends with a 3-minute overview slide D13a (Double DQN, n-step, prioritized replay, dueling, noisy networks, C51, Rainbow). Exposure only; not assessed in the exam. The appendix H01–H03 stays in the deck for the PDF and is not taught.
- Time: 6.2 slide targets 58 minutes (allocation 55; delivery allowance 63). Displaced: nothing in the protected blocks; D12 gains a row (3 → 4) and D13 loses one question (3 → 2). Teaching allocation in `topic_decisions.yaml` unchanged.
- Prerequisites: none new (the slide names methods; prioritized replay's sampling correction is not named before Week 8).

## 2026-11-16 — Week 6 deck (`deep_q_learning`): instructor choices after the cross-review

- Authority: instructor, recorded as [deep_q_learning D1–D12](lectures/deep_q_learning.md). One deck; the worked example (two-row minibatch or corridor) and the replay motivation (pictures or mixing toy) go in as marked alternates; the Week 5 fragment demonstrates the target network; 6.2 opens with the Double DQN paper's figure; old slides 22 and 14 become a 1-minute slide; uncovered methods go to one notes line and a hidden appendix with paper links; the published Atari ablation table is used, with cells from Mnih et al. (2015); slide targets up to 63 minutes per session.
- Notation approved for now and added to `course/notation_guide.md` (D9; O5 partly resolved: τ for the Polyak rate).
- Next: ChatGPT checks the record and writes the first-render content. No scope, mastery, assessment or allocation change.

## 2026-11-15 — Week 5 deck (`function_approximation`) done

- Authority: instructor ("I accept the deck"), recorded as [function_approximation D20](lectures/function_approximation.md). Accepted deck SHA-256 `72837e0a8984d400f2a3738d5aaa0c967416ecb94bbdfba61aa204fdf1c834b3`, 50 slides (40 visible). Slide targets: 5.1 = 60 and 5.2 = 62.5 minutes, within the delivery allowance; planning allocations unchanged. No scope, mastery or assessment change.

## 2026-11-15 — Week 5 final review fixes approved

- The instructor approved R26–R31 for Claude to apply to the saved Week 5 deck. [Deck decision D19](lectures/function_approximation.md)

## 2026-11-15 — A1 build: code-review fixes applied

- ChatGPT's code review (B1–B8) and Claude's responses are in the [shared A1 review](../analysis/assignment_suggestions/a1_review.md). All findings are applied in the working tree.
- Behaviour that changed: the reference Q-learning loop selects its next action after its update (and the handout requires it); a new graded test checks that actions are selected from the current state's row; every scored case now uses the 4 × 3 grid, in line with `a1_design_choices.grading_boundary`; the grader isolates each part and lists missing submission items; the handout's definition of optimistic initialization is corrected.
- The initialization experiment reports training outcomes instead of a frozen greedy rollout. Refreshed reference numbers are in `course/assignments/a1/README.md`.
- ChatGPT's recheck confirmed the fixes and raised three further grader and test-case items (ungraded cases executed during grading, target successors that cannot occur on the grid, incomplete plot sets passing); these are applied too.
- No accepted decision changes. Grading shares and testing conditions remain Claude's suggestions in that README; Part 3's provisional points were redistributed within its 35. No workload, lecture-minute, mastery or grade-weight change.

## 2026-11-15 — A1 control grid kept; explicit link to the book's cliff example

- Authority: instructor ("We can try the addition. I agree with having an explicit link with the book"), after reviewing the build's reward settings. Recorded in `a1_design_choices.control_grid` of the [assignment decisions](assignment_decisions.md).
- The control-experiment grid keeps goal +1, pit −1 (episode ends), step reward 0 and γ = 0.95, so a zero table is not optimistic there. The handout states how this differs from the book's cliff example, and the initialization experiment gains a fourth run with book-style rewards (−1 per transition, −100 for a pit) from a zero table.
- Instructor, same day: accepts the build's experiment order (initialization first; control comparison and decay run from the optimistic table) and keeping `solution/`, `grading/` and `staff/` out of git for now. Grading shares and exact testing conditions are decided after the instructor sees the built assignment; Claude's suggestions stay explicit in `course/assignments/a1/README.md`. The clean-install check follows ChatGPT's code review.
- Pilot: that run reaches the goal in 184 of 200 episodes with full coverage, against 0 of 200 for the zero table under the original rewards. The exact experiment reporting remains deferred. No workload, lecture-minute, mastery or grade-weight change beyond one more supplied run.

## 2026-11-14 — A1 first build (shared homework files); pilot findings, not yet accepted

- Authority: instructor ("start building"). Claude built `course/assignments/a1/`: handout, generated starter, reference solution, public and hidden tests, grading script and staff notes (`README.md` there lists rebuild steps, pilot results and what is not done).
- Pilot findings for instructor review, not accepted decisions: with zero initialization, zero step reward and lowest-index ties the agent never reaches the goal on the control grid, so the build runs the initialization experiment first (E3) and starts the SARSA/Q-learning comparison (E4, E5) from the optimistic table. E2 uses γ = 0.9 and compares only states the data visit.
- `solution/`, `grading/` and `staff/` are excluded from git, like exam material. Points and handout shares are provisional. No timed student pilot, clean-install check, or release date. No curriculum, lecture-minute or grade-weight change.

## 2026-11-14 — A1 cross-review: grading boundary settled; draft revised

- Authority: instructor ("Yes, allow ledge answers"), answering R1 of the [shared A1 review](../analysis/assignment_suggestions/a1_review.md). Recorded in `a1_design_choices.grading_boundary` of the [assignment decisions](assignment_decisions.md).
- Scored correctness tests use the 4 × 3 grid only. The marked short answers may interpret the supplied runs on the separate control-experiment grid (`ledge` in Claude's draft).
- Instructor, same day: the timed pilot is coordinated by the instructor with the TAs; exact testing conditions, experiment reporting and grading shares are revisited once a version of the homework exists. Both are in `a1_design_choices`.
- ChatGPT's review (R1–R11) and Claude's responses are in the shared review; Claude's draft is revised to match. The revised test list, experiment reporting and grading shares remain suggestions. Who runs the timed pilot from the starter (R9) is open. No workload, lecture-minute, mastery or grade-weight change.

## 2026-11-14 — A1 design choices: no n-step, constant-α MC, lowest-index ties, 2 × 2 debugging grid

- Authority: instructor ("n-step: Let's leave this out"; "let's go with constant"; "Lowest-index ... let's keep that for now"; "We can utilize both but only grade on 4 x 3"). Recorded in `a1_design_choices` and the A1 prediction task of the [assignment decisions](assignment_decisions.md).
- n-step is left out of A1; the task text no longer mentions supplied n-step checks. MC prediction uses a constant step size without visit counts; count-based step sizes may be added for MC and TD(0) if the pilot shows convergence suffers.
- Action ties go to the lowest index, for now. The 4 × 3 lecture grid is graded; the 2 × 2 lecture grid is supplied for debugging and is not graded. The release date is revisited once the assignment is built.
- Other details in Claude's draft (`analysis/assignment_suggestions/a1_claude.md`), including the experiment list, test list and grading shares, remain suggestions pending ChatGPT's review and instructor comments. No workload, lecture-minute, mastery or grade-weight change.

## 2026-11-14 — A1 tasks: policy iteration, decay schedule and optimistic initialization added

- Authority: instructor ("I agree with the decay idea"; "having the policy evaluation part being supplied and also adding the policy iteration as a question"; "Students should implement the kernels. Let's write the first A1 draft"). Recorded in the A1 tasks and `refinements.A1` of the [assignment decisions](assignment_decisions.md).
- What changes: students implement policy iteration (improvement step and outer loop) on a supplied iterative policy evaluation, replacing the supplied policy-iteration comparator. The control loop uses a supplied ε and α decay schedule. A zero versus optimistic Q-initialization comparison is added as a small extra.
- Unchanged: students still implement value iteration, the MC and TD(0) prediction kernels, and the shared SARSA/Q-learning control loop.
- Why: policy iteration gives implementation practice on the improvement step; decay and initialization are small additions that connect to the Week 4 decaying-ε material and to the later optimism-in-the-face-of-uncertainty material.
- Untaught content: optimistic initialization is not taught in class. The handout introduces it briefly; it creates no exam requirement, and the later material refers back to it.
- Workload: Claude estimates 2 to 3 added hours (unpiloted) on the 9–13 hour A1 planning range, inside this semester's two-week window with the discretionary extra week. The hours in `analysis/assignment_proposal.yaml` are not updated here. Nothing is displaced. No lecture-minute, mastery, prerequisite or grade-weight change.
- Draft: Claude's first A1 suggestion is `analysis/assignment_suggestions/a1_claude.md`; it is a suggestion, not an accepted design.
- Consistency fix after ChatGPT's review (same day): the A1 `starter` field said "supplied PI comparator"; it now says supplied iterative policy evaluation, matching the task change above.

## 2026-11-14 — Assignments: Gymnasium framework; Fall 2026 timing special cases

- Authority: instructor ("I am leaning towards this framework"; "Yes, go with 2.5. We can log the 3 week departure as a special case for this semester"). Recorded in `implementation_framework` and `fall_2026_exceptions` of the [assignment decisions](assignment_decisions.md).
- Framework: all assignments use the Gymnasium environment API. Inefficient GPU use is accepted for homework. Graded code is in `.py` modules; students are told how to convert notebooks.
- Checking: an automated script, expected numbers for a subset of results (value table, Q-value table, policies) that students compare against, or both. For randomness, either a fixed seed with one required random library, or calls to student functions on known inputs and fixed transitions.
- File ownership: each AI writes its own suggestion; the homework files are shared, as with the lecture decks.
- Fall 2026 special case, A1: a two-week window, extended by one week at the instructor's discretion if students are having a hard time finishing. A2 is released about two weeks after A1 either way. This departs from the three-week rule for this semester only; `schedule_policy` (21 days) is unchanged as the standing rule.
- Fall 2026, A4: the deadline may extend to the end of the finals period, about three additional weeks; exact date pending. A1's stale Midterm 1 exam bridge is left as is this semester.
- Consequences: A1 student workload is compressed into two weeks and is unpiloted; the extension is the mitigation. No topic, mastery, prerequisite, lecture-minute or grade-weight change. Generated schedule views still show the standing targets and are not regenerated here; `scripts/phase6_report.py --check` already reported a stale `output/assessment_timeline.md` before this entry.

## 2026-11-09 — Proposal grading documents ready for the pilot

- After Claude's check of the applied revisions, the instructor confirms R16 as is: format violations may lower R16 (at most 4 points) and add no other penalty.
- The guidelines' section 7 review questions are marked "release will be decided by the instructor"; the rest of the assessment output remains student-facing. ChatGPT applied the wording in the response-order introduction and item 7, regenerated the PDF and checked it.
- Milestone timing is dynamic, so the grader scope context carries no fixed milestone dates. Layout cosmetics are low priority because the rubric is internal.
- The section 7 wording is now applied; the rubric and AI guidelines are ready for the pilot. No proposal graded or sent; no teaching scope, live time or student workload change.

## 2026-11-09 — Reviewed proposal-grading revisions applied for the pilot

- Instructor authorizes applying the recorded revisions with ChatGPT's corrections and explicitly accepts the R01 4/4/4 split. R01a/b/c replace the former combined row, yielding 18 scored rows with the same 100-point total and category balance. R16's four-point citations-and-format text and guidance remain verbatim.
- Technical correctness is explicit in partial-credit anchors; R12 assesses intended evaluation experiments. Calibration procedures now live only in the AI guidelines, with repeated independent runs per AI. The guidelines supply shared timeline/resource context, diagnostic format reporting and student-facing advisory assessments/review questions. No separate automatic format penalty is added.
- Corrections preserve valid partial observability and hidden-state-dependent rewards, avoid adding alternative-method comparisons to R01, keep HPC access conditional, and distinguish rough equivalent-page estimates from actual pagination. All assessment output is prepared for students, but no grades are sent by this task.
- Both pilot PDFs are regenerated under `output/projects/`; accepted student handouts are unchanged. Row consolidation, final rounding, cosmetic refinements and calibration outcomes remain deferred. No teaching scope, prerequisites, lecture allocation or student workload changes.

## 2026-11-09 — R16 retained for the pilot; ChatGPT review of recorded revisions

- Instructor explicitly keeps the current R16 rather than the review's citation-only revision, with reconsideration after the pilot. Retain its four points for citation traceability and format under the existing level guidance; no separate automatic format penalty is introduced. This supersedes the earlier same-day blanket no-format-deduction interpretation below.
- ChatGPT reviewed the shared findings and recorded implementation cautions in `analysis/proposal_grading_review.md`: do not treat hidden-state-dependent reward as inherently erroneous; do not add unreleased alternative-method comparisons to R01; treat HPC access as conditional and equivalent-page calculations as rough diagnostics. The accepted all-output-to-students decision takes precedence over the review's conflicting instruction to retain instructor-only section 7.
- This step reviews the requested revisions and resolves R16 in the records; it does not yet apply the remaining document revisions or accept the proposed R01 point split. No teaching-time or student-workload change.

## 2026-11-09 — Proposal grading pilot: instructor responses to Claude's review

- Instructor responded to Claude's review of the ChatGPT rubric and AI grading guidelines; findings, responses and requested revisions are in the [shared review](../analysis/proposal_grading_review.md), outcomes in `proposal_grading_pilot.instructor_decisions_2026_11_09` of the [project decisions](project_decisions.md).
- Format violations are not deducted for now: AI graders highlight page overflows (with the font-size equivalent-length math) and other format violations in the feedback. This replaces a 10-points-per-page deduction the instructor first proposed the same day. R16's format part therefore does not deduct for now.
- Technical errors enter the level scale and feedback; R01 to be broken down (split pending); R12 rephrased as intended evaluation experiments; calibration text moves to the guidelines only; multiple runs per AI; all output, including advisory labels, goes to students for now.
- Scope context for graders: about 8 weeks remain after feedback, most teams will use AI help, and undergraduates who justify it may get HPC access. Row consolidation, rounding and cosmetics are deferred. No teaching scope, live time or student workload changes; grader workload is still unmeasured.

## 2026-11-09 — Proposal rubric and AI grading guidelines prepared for calibration

- Instructor authorizes the discussed 100-point, 16-criterion rubric and separate AI grading guidelines for a pilot on submitted proposals. Preserve the original category balance while making partial credit explicit; the pilot allocations remain subject to calibration. The proposal still contributes 5 percent of the course grade.
- Scope reasonableness accounts for group size; RL centrality and expected work balance are separate advisory assessments. Neither changes the score, imposes a cap or adds a penalty. Rubric criteria unpack the released requirements without adding implementation, exhaustive-survey or novelty requirements.
- Instructor plans independent assessments by two AIs and one human on a few projects. Preserve their initial judgments and compare evidence and criterion-level disagreements before cohort-wide use. No student grading or publication is authorized by this preparation step.
- Editable sources remain under `course/projects/`; pilot PDFs remain under `output/projects/`. The accepted proposal and LLM-use handouts are unchanged. No teaching scope, prerequisites, live-time allocation or student workload is added; grader calibration effort has not yet been measured.

## 2026-11-05 — Fall 2026 midterm bookings recorded

- At the instructor’s request, recorded the university’s dates, booked times and rooms for COMP 438 and COMP 538 in the [grading decisions](grading_decisions.md). The bookings supersede the earlier Week 10 and Week 13 targets for midterms 2 and 3. The instructor deferred further planning until closer to each exam.

## 2026-11-05 — Week 4 deck (`model_free_control`, sessions 4.1–4.2) accepted (done)

- Authority: instructor ("If there are no issues, close week 4 and commit"; "Keep, fix notes"), recorded as [model_free_control D12–D13](lectures/model_free_control.md). Accepted deck: `course/lectures/week04/model_free_control_claude.pptx`, SHA-256 `c41a00117380c4c70b2638776227ae9d0a251c567c56c82a713be4e67608dda7`, 39 slides (C01b and P11 hidden); text view and previews are in sync. D13 supersedes D9.
- Scope refinement (D12): the Expected SARSA recap keeps a one-line mention that the target policy may differ; `expected_sarsa_recap` still excludes any off-policy algorithm, ratios, implementation or assessment. Slide targets stay 63.5 and 60.5 + 5; planning allocations stay 58 and 53 + 5. No assessment or workload change.


## 2026-11-03 — Week 4 deck (`model_free_control`): editing round 2; Expected SARSA as exposure; Week 3 next-offering note

- Authority: instructor, after discussing the draft change list in the shared review. Recorded as [model_free_control D10–D11](lectures/model_free_control.md); the deck is reopened from D9.
- Deck changes:
  - 4.1: C08 gains the ε extremes and slow decay; C09 explains "best ε-soft policy" and asks what decaying ε would give; the instructor's GPI recall slide is kept hidden.
  - 4.2: P00 is removed; an Expected SARSA recap replaces P01's retrieval; a tabular convergence slide is added, followed by P08; a regret-intuition slide and one verbal decaying-ε/slip slide are added. P06 and P07 stay live. Maximization bias stays in 6.2.
- Curriculum: `expected_sarsa` moves from `optional_extensions` (extension) to the new exposure group `expected_sarsa_recap` (explain, no assessment) in `control_practice`. The analysis group list is updated and the audits pass.
- Timing: slide targets 63.5 (4.1) and 60.5 + 5 (4.2). 4.2 is accepted above the 63-minute delivery allowance (instructor: no further trimming). Planning allocations stay 58 and 53 + 5.
- Next offering: a Week 3 note on MC/TD convergence behaviour is added to the `mc_td` session in `topic_decisions.yaml`, pointed to from `decisions/lectures/mc_td.md`. The Fall 2026 Week 3 deck is unchanged.
- No new assessment requirement; A1 is unchanged.


## 2026-11-02 — Midterm 1 question selection

- Authority: instructor, recorded in the git-ignored `decisions/exams/midterm_1.md` X7–X8. Accepted the combined selection from both AI suggestions and the cross-review corrections. Question-specific changes, allocations and remaining grading choices are recorded only in the confidential exam decisions and shared review, in accordance with the repository contract.
- No coverage, format, lecture-minute, mastery or assignment change.

## 2026-11-15 — Week 5 deck (`function_approximation`): full 13-minute geometry

- Authority: instructor, recorded as [function_approximation D17](lectures/function_approximation.md). The O1 geometry depth is the full 13-minute version (G02, G03-A, G04); projection itself stays at about 8 minutes, as in the accepted scope. No minute, scope or assessment change; 5.2 stays at 61.5 minutes.

## 2026-11-15 — Next offering: reconsider introducing importance-ratio corrections earlier

- Authority: instructor, while resolving the Week 5 deck's R16 (G10 shows the sampled off-policy TD panel of book Figure 11.2, which reweights samples by importance ratios). "We need to re-introduce importance-ratio corrections earlier (in the course planning and not for this semester), just to be able to talk about the convergence issues."
- Next offering: reconsider placing importance-ratio corrections before the Week 5 approximation-instability material, rather than only in 8.2 `ratios`. The aim is to be able to discuss off-policy convergence (sampled off-policy TD, convergence tables) without a forward reference. Possible place: the Week 4 on-/off-policy discussion, which Fall 2026 deliberately kept free of IS (`model_free_control` D6).
- Fall 2026 is unchanged: D6 stands, and G10 keeps the full figure with a notes explanation that defers the reweighting to Week 8 (`function_approximation` D16). A pointer is in `topic_decisions.yaml` (`ratios` feasibility note). No scope, minute, mastery or assessment change now; the time and displacement consequences are to be worked out when the next offering is planned.

## 2026-11-14 — Week 5 deck (`function_approximation`): I07 restored, G11 hidden

- Authority: instructor ("Restore I07"), recorded as [function_approximation D15](lectures/function_approximation.md). This keeps 5.2's accepted worked activity ("vary one part of the deadly triad"). G11 is then hidden (instructor, "Hide G11"), since G12a covers it, so 5.2's slide targets are 61.5 minutes, within the delivery allowance. The planning allocation is unchanged.

## 2026-11-12 — Week 5 deck (`function_approximation`): 5.2 divergence example settled by instructor edit

- Authority: instructor's saved deck (`13e58d03…`), recorded as [function_approximation D14](lectures/function_approximation.md). 5.2 teaches the complete two-state construction; the fragment slides are hidden alternatives. I07's relation to the accepted worked activity is open (R17). No other change.

## 2026-11-12 — Week 5 deck (`function_approximation`): convergence slides; grid geometry picture

- Authority: instructor, recorded as [function_approximation D12–D13](lectures/function_approximation.md). Convergence comparison slides G12a/G12b were added after G12, so 5.2's timed route targets 62 minutes within the delivery allowance; the planning allocation is unchanged. The instructor's edit keeps the grid geometry picture and hides P2. A "consider for next semester" note records showing B^π, the projection and backup-and-fit steps in 5.2. No scope, mastery or assessment change.

## 2026-11-12 — No hedging or disclaimers on slides (shared rule)

- Authority: instructor, during Week 5 editing. Slide text states what is taught; caveats, conditions and disclaimers go in the speaker notes, and the instructor moves warnings onto slides when needed. Added to the shared lecture-content conventions in `AGENTS.md` (CLAUDE.md links to it), binding both AIs from now on. No curriculum change.

## 2026-11-10 — Week 5 deck (`function_approximation`): round-1 fixes; μ^π in the notation guide

- Authority: instructor replies to R10–R15, recorded as [function_approximation D11](lectures/function_approximation.md). F03 and F05 equation fixes applied. The notation guide defines μ^π(s) for the policy-dependent on-policy state distribution (μ(s) when π is fixed). F02 and F03 gain 1.5 minutes, so 5.1's grid route targets 60 minutes, within the delivery allowance; the planning allocation is unchanged. No scope, mastery or assessment change.

## 2026-11-10 — Week 5 deck (`function_approximation`): 5.1 example settled by instructor edit

- Authority: instructor's saved deck (`ddb48789…`), recorded as [function_approximation D10](lectures/function_approximation.md). 5.1 teaches the grid example; the landmark slides are kept as hidden alternatives at the end of the deck. No scope, mastery, allocation or assessment change.

## 2026-11-08 — Readings ignored for Fall 2026

- Authority: instructor ("We will ignore readings this semester … 'go over it from the start' for the next semester"). Recorded as a note in `decisions/reading_decisions.md`; its structured block is unchanged.
- The stale `output/readings.md` is not regenerated or maintained this semester. Next semester, the reading work restarts from the beginning.
- Assignments are to be reviewed soon. Known stale items, such as A1's Midterm 1 exam bridge, wait for that review.
- No scope, lecture, assessment or workload change.

## 2026-11-08 — Week 5 step-4 basis; forward λ-return stays out of assignments

- Authority: instructor ("Claude's order"; "For the assignment, do not put forward lambda in").
  - Recorded as [function_approximation D9](lectures/function_approximation.md). Claude's 5.1 sequence and the 5.2 time-check frame, with the accepted alternates, are the basis for ChatGPT's step-4 content. O4 is closed.
- Assignment alignment (`analysis/assignment_proposal.yaml`):
  - The Core group `return_mixtures` gets an alignment row with no assignment task. Its assessment path is Midterm 1's short forward-λ question (`grading_decisions.md`). The 8.1 GAE connection adds no separate λ task.
  - The approximation row's stale "Midterm 1 covers approximation" is replaced by the per-midterm coverage rule.
  - `scripts/assignment_report.py` passes again, and `output/assignments.md` and `output/audits/assignment_alignment.md` are regenerated.
  - No assignment task, release, workload or grading change.
- Not addressed here: `phase5_report.py` (readings view) and `phase6_report.py` (assessment schedule/timeline) were already stale at HEAD from the midterm-date decisions.

## 2026-11-08 — Week 5 deck (`function_approximation`): remaining early choices; A2 exam bridge

- Authority: instructor, recorded as [function_approximation D8](lectures/function_approximation.md).
  - Out-of-scope old slides are removed: average reward, gradient TD, least squares. Old 57–58 and 62–74 are kept as pointers for Week 6 and the optional offline LSTD mention.
  - Control with approximation stays in 5.1.
  - 5.1 may use the delivery allowance (58.5 or 59.5).
  - The grid alternate keeps its second update.
  - Alternates are tagged Alt A/Alt B, with only one timed.
  - Q-Pacman is removed.
- `decisions/assignment_decisions.md`: A2's `exam_bridge` loses its stale Midterm 1 sentences, since Week 5 is outside Midterm 1. Generated assignment views are not regenerated: `scripts/assignment_report.py` currently fails on a separate check (Core group `return_mixtures` has no assignment alignment row).
- The step-4 content basis stays open (O4). No change to scope, mastery, allocations or assessment.

## 2026-11-02 — Week 5 deck (`function_approximation`): instructor choices after cross-review

- Authority: instructor, recorded as [function_approximation D1–D4](lectures/function_approximation.md).
  - One deck covers 5.1–5.2.
  - Alternate worked examples are kept in the deck for later selection: 5.1 grid or landmark features; 5.2 complete two-state construction or fragment, each followed by a Baird picture.
  - Mountain Car and scoped convergence statements are kept.
- Geometry depth (13 versus 8 minutes) and notation stay open (O1, O2). No change to scope, mastery, allocations or assessment.
- Same day, follow-up (D5, D6):
  - Geometry pictures P1 (grid slice) and P2 (two-state line) are kept as alternates tied to the example selection. P3 (book Figure 11.3) is left out for now: a possible later appendix, with ChatGPT's DP-process and exposure-scope caveat.
  - Claude's symbol proposals are accepted. ∇, VE(**w**) and **x**(s, a) are added to `course/notation_guide.md`, with Week 5 avoidance conventions and a layout fallback that allows repeated symbols when the context separates them. O2 is closed; geometry depth (O1) stays open.
- Same day, second follow-up (D7): the AIs' agreed corrections are accepted for consolidation.
  - R07 is changed: old slide 15's "may be called gradients" disclaimer stays.
  - R03, C01 and C02's first bullet stay open for the instructor's review of the alternates.
  - No change to scope, mastery, allocations or assessment.

## 2026-11-02 — University-set midterm 1 placement confirmed

- Authority: instructor clarification during the requested review of Claude's exam suggestion. The university schedules the exam and placed midterm 1 in calendar Week 5. Record Week 5 with the already decided November 5 date; retain the old Week 6 window only in the future-offering template.
- Update the schedule renderers to prefer a decided date and show its duration, then regenerate only the assessment schedule/timeline. No assignment deadline, lecture allocation, coverage, question selection or later-exam decision changes.

## 2026-11-02 — Exam workflow adopted; midterm 1 delivered scope confirmed

- Authority: instructor replies during ChatGPT's independent exam preparation. Adopt `docs/exam_workflow.md` with documentation corrections; confirm the same midterm 1 for COMP 438 and COMP 538, and no additional teaching omissions or material shortening beyond recorded exclusions through 3.2. Public format and delivery confirmations live in `decisions/grading_decisions.md`.
- Clarify the workflow's remaining later-exam format choices, current-source checks and fresh question-only solve; add exam authority references to the repository contract. Close the stale `mc_td` O6 pointer using the already accepted November 2 forward-λ decision, without changing its scope.
- The decided November 5 date governs over the legacy Week 6 planning field. Generated calendar views still require synchronization before use; no assignment dates or later-exam coverage are changed here.
- No ChatGPT candidate questions, point split or complete equation sheet are accepted. Existing per-exam choices remain in the confidential exam decision file. No curriculum, lecture-minute, notation, reading/video or assignment-workload change.

## 2026-11-02 — Week 4 deck (`model_free_control`, sessions 4.1–4.2) accepted (done)

- Authority: instructor, after ChatGPT's recheck left no open issue ([model_free_control D9](lectures/model_free_control.md)). Accepted deck: `course/lectures/week04/model_free_control_claude.pptx`, SHA-256 `af4fc62455721d19427252635d870ba29dcd6b049d91a582be6d15717eed78e6`, 36 slides (P11 hidden); text view and previews are in sync. Slide targets are 61.5 minutes for 4.1 (within the delivery allowance) and 53 + 5 for 4.2; planning allocations are unchanged. The Fall 2026 delivery note stays in force. No scope, assessment or workload change.

## 2026-11-02 — Week 4 deck (`model_free_control`): C01a timed

- Authority: instructor, recorded as [model_free_control D8](lectures/model_free_control.md). The instructor-added slide C01a ("Why Model-Free Control?", old P5) gets 2 minutes and a short note. 4.1's slide targets become 61.5 minutes, within the delivery allowance up to 63; the planning allocation stays 58. No scope, mastery, assessment or workload change.

## 2026-11-02 — Week 4 deck (`model_free_control`): Fall 2026 recorded delivery

- Authority: instructor ([model_free_control Fall 2026 delivery note](lectures/model_free_control.md)). There is no live class on 3 November; the lecture is recorded and shared, and may run shorter. The P09/P09a project activity is done at home this semester only.
- The design is unchanged for future offerings: the activity stays in class with 15 protected minutes, and no scope, allocation, worked-activity, assessment or workload decision changes. This closes the deck's O1.

## 2026-11-02 — Midterm 1 coverage and date; coverage decided before each midterm

- Authority: instructor. Midterm 1 is on November 5, 2026 and covers sessions 1.1–3.2 (`formulate` through `returns`). The class runs one week behind after a class cancellation and a holiday; the exam date could not move. Each midterm's coverage is decided right before that midterm; the session lists for midterms 2 and 3 in `grading_decisions.md` become planning windows.
- What changes: `control_targets`, `control_practice`, `linear` and `instability` leave the midterm 1 coverage. Their exam placement is open until the midterm 2 coverage decision. The 3.2 forward λ-return (`return_mixtures`, whose scope left midterm 1 inclusion open) is settled below.
- Midterm 1 format (instructor answers, same day): 100 minutes in a separate slot; closed book, no aids, with a supplied equation sheet similar to previous exams. The forward λ-return gets one short written or true/false question at its 3.2 taught scope, which settles its midterm 1 inclusion. Exam suggestions, decisions, sources and PDFs stay git-ignored until the exam has been held.
- Scope of these midterm 1 decisions (instructor, same day): Fall 2026 only. Midterm 1 topics may change in future offerings; the previous Weeks 1–5 session list is kept as a non-binding `future_template` in `grading_decisions.md`.
- Midterm 1 exam choices (instructor, same day, recorded in the git-ignored `decisions/exams/midterm_1.md` X1–X6): the equation sheet includes the λ-return formula; COMP 438 and 538 take the same exam; the remaining points stay open for the instructor's review.
- No lecture minutes, scope, mastery or assignment changes. A1 is not due before midterm 1, consistent with the accepted rule that exams never assume assignment submission or feedback. Draft exam guideline and workflow: `docs/exam_workflow.md` (not yet adopted).
- Midterm 1 final (instructor, 2026-11-05): exam accepted with source SHA-256 `c8bf949d539ce6a84061fc69b54a176280cbd20424419daee5fad22fd6c324bd`; the status and the question-level record are in the git-ignored `decisions/exams/midterm_1.md`. Partial credit on one question stays open for grading (X6).

## 2026-11-02 — Week 4 deck (`model_free_control`): SARSA-variants figure; Week 8 ratio question

- Authority: instructor, recorded as [model_free_control D6 refinement and D7](lectures/model_free_control.md).
  - The C14 importance-ratio question moves to Week 8 (8.2 `ratios`); a forward note is added to that session's `feasibility_note`, with no minute or scope change.
  - New slide C12a: the old deck's SARSA-variants figure (book Figure 7.4 and Example 12.1), linking to multi-step targets with no algorithm coverage. It takes 2 minutes, so 4.1's slide targets become 59.5, within the delivery allowance; the planning allocation stays 58.
- No mastery, assessment or workload change.

## 2026-11-02 — Week 4 deck (`model_free_control`): no importance sampling in Week 4

- Authority: instructor, during the first editing round, recorded as [model_free_control D6](lectures/model_free_control.md). On-/off-policy is taught through SARSA and Q-learning (behaviour versus target). The C14 importance-ratio question and its notes are removed, and importance sampling stays in 8.2 as already accepted. No scope, allocation, mastery, assessment or workload change.

## 2026-10-27 — Week 4 deck (`model_free_control`, sessions 4.1–4.2): instructor choices after cross-review

- Authority: instructor answers to the five items in the shared review, recorded as [model_free_control D1–D5](lectures/model_free_control.md). One deck `model_free_control`; the 2×2 grid for 4.1 (MC cycle, lock-in at (2,1), always-left with ε = 0 in place of the windy gridworld, target exercise) and book cliff walking for 4.2; project timing relative to the proposal deadline left to the instructor outside the deck; the fixed-policy cliff route returns shown initially; the merged sequence with the R01–R23 fixes as the basis for first-render content (targets 57.5 and 53 + 5 minutes).
- No scope, planning-allocation, mastery, notation, assessment, reading or workload change. The instructor's remark that the A1 release might move a week is not a recorded schedule or assignment change.

## 2026-10-27 — Week 3 deck (`mc_td`, sessions 3.1–3.2) accepted (done)

- Authority: the instructor marked 3.2 done after the edit round following D18 and Claude's notes check ([mc_td D19](lectures/mc_td.md)). Accepted deck: `course/lectures/week03/mc_td_claude.pptx`, SHA-256 `b4ca75d4317a629ca7941888759a70ca926aae93d2c96baadde10e46f1ef72ba`; text view and previews in sync. Slide targets 60 minutes per session; planning estimates unchanged at 59 and 58. Instructor-added optional slides 43–44 carry no live time. No scope, assessment or workload change; O6 remains open.

## 2026-10-27 — Week 3 forward-λ introduction and shorter evaluation accepted

- Authority: instructor asks to update the documents for Claude's render after ChatGPT's review and clarification of which slides move to appendices; recorded as [mc_td D18](lectures/mc_td.md). Use current saved deck `d73b6547…`, whose fingerprint still matches the reviewed text view. Accepted 3.1 and all frozen first-render inputs stay unchanged.
- Change/evidence: introduce forward λ immediately after n-step prediction using the book §12.1 mixture/terminal-weight construction and one calculation on the existing grid. Three new live slides receive seven minutes. Shorten evaluation from twelve to six minutes across two slides; move MT24–MT24c and the additional λ-versus-n-step performance plot to an optional appendix. The n-step plot discussion shortens by one minute and continues into the λ motivation. The existing n-step exercise and closing method-reference table remain live. This is a reduction in evaluation depth, not equivalent coverage through optional reading; 4.2's existing baseline/metric activity is a later revisit, not newly allocated catch-up time.
- Timing: six recovered evaluation minutes plus one discussion minute fund the seven-minute introduction. Slide targets stay 60 (0.5 above 59.5 usable; 10 physical minutes remaining), planning allocation stays 58. Week 8.1 keeps all 18 mixture minutes and its 59-minute allocation for retrieval/advantage/GAE work; no assumed saving or new topic.
- Prerequisites/mastery: n-step prediction immediately precedes the introductory mixture. `lambda_return` is separated into a narrowly scoped `return_mixtures` group so the 3.2 introduction and Week 8 deeper work map explicitly without bringing policy methods into 3.2. It retains its existing Core classification and later mastery/assessment path. No trace mathematics, λ implementation task, A1 change, required reading/video or new Midterm 1 requirement. An explicit early-exam choice remains open and does not block rendering. Regenerate the affected curriculum views and time/consistency audits from the accepted records.

## 2026-10-22 — Proposal and written-report LLM-use guidelines accepted

- Instructor accepts the two current guideline documents and requests their PDFs under `course/`, with a local Git commit for a separate instructor push. The accepted distribution copies are `course/projects/handouts/proposal_guidelines_chatgpt.pdf` and `course/projects/handouts/llm_use_written_reports_chatgpt.pdf`; editable TeX sources remain in their existing project directories. Remove the duplicate PDF locations under `output/projects/` and document this storage exception in the repository contract.
- Acceptance includes the instructor-edited submission, formatting and LLM-report instructions, with the clarified grading-start cutoff preserving syllabus late days. The rubric remains the first-pass reference for later grading review; its weights are not frozen by this acceptance. Publication is not recorded.
- No curriculum scope, prerequisite, lecture allocation or workload change; this closes document review. No new time-budget audit is required for acceptance and relocation of unchanged handouts.

## 2026-10-22 — Proposal submission cutoff clarified

- Instructor explicitly retains the syllabus late-day allowance and clarifies that submissions are not accepted after grading begins. The proposal handout now states that the syllabus submission and late-day policies apply, and that no further submissions or replacement files will be accepted once grading begins.
- Resolves the wording question in the preceding guideline-review entry. No grading-start date is specified; publication remains unrecorded. No teaching-time, prerequisite or workload change.

## 2026-10-22 — Instructor edits proposal and LLM-use guidelines; rubric review deferred

- Instructor reports slight edits to both TeX handouts. Preserve the saved sources, including the removed visible draft labels, proposal emphasis/submission wording, grouped attribution for similar AI use, at most three representative examples and the reference to CLI logs. Refresh the derived PDFs from those sources; no publication or formal freeze is inferred.
- The instructor's first rubric pass found no significant issues and directs detailed review to grading. Preserve the rubric as the first-pass reference; do not invent further weights or penalties.
- One clarification remains: the proposal's new "We will not accept submissions later" wording can conflict with its next sentence retaining the syllabus late-day policy. Ask whether this concerns later replacement files; preserve the instructor's text until clarified. No late-day-policy change is accepted by this record.
- No teaching scope, prerequisite, allocation or student deliverable change. Existing workload estimates remain unpiloted.

## 2026-10-22 — Proposal deadline and guidelines drafting

- Authority: instructor's request to draft the proposal guidelines using `ProposalSpring21.pdf` for content and `sources/NonRL/COMP341_example_hw.tex` for formatting. Accept November 1, 2026 at 23:59 (course local time) and LearnHub submission. This fits the existing Week 4 target. Omit the anticipated release date from the student document.
- Record the instructor's ownership boundary: students choose and justify the project and develop its substantive content; AI must not select the project on their behalf or write the entire proposal/later report. Disclosed brainstorming and writing assistance remain permitted. No new automatic penalty or project-coding restriction is adopted.
- Authorize drafts of the guidelines, concise rubric, and generic written-report LLM-use instructions with a proposal-specific section. Numeric rubric weights, disclosure packaging/page treatment, example limits and other operational details remain recommendations for review in `analysis/project_proposal_preparation_chatgpt.md`. The frozen syllabus and assignments are unchanged.
- No new lecture content, method prerequisite or milestone. The disclosure draft operationalizes the existing reporting obligation. Its effort estimate and bounded evidence approach are documented in the preparation note; workload is not claimed piloted. The editable overview deck retains its earlier TBD wording and needs its proposal date updated before publication.

## 2026-10-22 — Week 3 deck (`mc_td`): session 3.2 choices after cross-review

- Authority: instructor answers to Q1–Q3, recorded as [mc_td D12–D15](lectures/mc_td.md): keep the 19-state n-step plot for now (about 6 minutes); one course-generated learning-curve figure in the evaluation block under the review's conditions; keep a single MC-versus-TD reference slide; the consolidated sequence becomes the content basis once finalized (O4). No scope, allocation, assessment or workload change; the 58-minute planning allocation and the ten evaluation minutes are unchanged.
- D16 (same day): the generated figure gets about 2 minutes of its own; the evaluation block becomes 12 minutes and 3.2's slide targets 60, using 2 minutes of the delivery allowance for worked reasoning. Amends D13's replacement condition. Planning allocation stays 58; the physical buffer drops from 12 to 10 minutes. No scope, assessment or workload change.

- D17 (same day): instructor authorizes the render-ready 3.2 addition after sequence finalization. ChatGPT prepared shared `course/lectures/week03/mc_td_returns_content.md` (21 new slides, 60-minute targets), with the generated evaluation figure and declared protocol/data. Accepted 3.1, its frozen inputs and notation remain unchanged. Ready for Claude to append/render; no new scope, allocation, assessment or workload decision.

## 2026-10-22 — Proposal clarifications and project overview deck authorized

- Authority: instructor's project-deliverables request. The proposal baseline is tentative; high-level and incomplete related work is acceptable when it supports motivation/problem definition. Accept a broader initial evaluation/feasibility plan and two pages plus references. These clarify the existing Week 4 scope; full protocols, runnable baselines and preliminary results remain later-milestone expectations. Recorded in `decisions/project_decisions.md`.
- Prepare a project-requirements summary deck with 1–3 dedicated proposal-detail slides, using the regular lecture template. The instructor explicitly requests a ChatGPT PowerPoint render for this artifact; this is a scoped exception to the usual Claude rendering workflow. The render is for instructor review, not accepted as final by this request.
- Show release and due dates as TBD. Internal milestone week targets remain unchanged. Standalone proposal guidelines will be given on release day; likely early next week is tentative. For now, record their requirements in the project decisions rather than producing the separate handout. LLM-report details/page-count treatment, formatting, rubric and exact dates remain open.
- Displacement/prerequisites/workload: compress related-work coverage within the existing proposal rather than adding a survey or implementation task. No new milestone, advanced-method prerequisite, required reading/video or accepted lecture allocation. References sit outside the two-page main text. The existing proposal effort estimate remains unpiloted; a brief overview delivery estimate does not reserve teaching time or establish workload fit.

## 2026-10-22 — Week 3 deck (`mc_td`): session 3.1 accepted

- Authority: instructor acceptance after both AIs' final checks ([mc_td D11](lectures/mc_td.md)). Accepted 3.1 deck: `course/lectures/week03/mc_td_claude.pptx`, SHA-256 `b1d2c2dec74ada2066b8a6134340c22e6a49688dbaf4b7dd0e505504c08b3be1`, 20 slides, slide targets 60 minutes (D10); planning estimate stays 59. No scope, allocation, assessment or workload change. The combined deck is not done; session 3.2 has not started.

## 2026-10-22 — Week 3 deck (`mc_td`): 3.1 delivery target 60 minutes

- Authority: instructor ("Timing is fine as is"), recorded as [mc_td D10](lectures/mc_td.md); resolves O3 (review R22). Change: the instructor's added two-minute recap raises 3.1's slide targets from 58 to 60. This uses one minute of the existing delivery allowance up to 63 minutes. It amends D6's statement that 3.1 uses no delivery allowance. No scope, planning-allocation (59), assessment or workload change; the protected exercise and average-reward minutes are unchanged, and no overrun moves into 3.2.

## 2026-10-22 — Week 3 deck (`mc_td`): session 3.1 choices after cross-review

- Authority: instructor answers I1–I3, recorded as [mc_td D6–D8](lectures/mc_td.md). D6: Examples 6.1 in 3.1, 6.2 and 6.4 in 3.2 (resolves O1). D7: ChatGPT's continuing service example for the average-reward contrast (resolves O2). D8: the consolidated 15-unit 3.1 sequence (slide targets 58 minutes) is the basis for the first-render content. No scope, allocation, assessment or workload change: average reward keeps 5 minutes, the 3.1 planning estimate stays 59, and 3.2's fit for 6.2/6.4 is to be shown in its step 1.
- Subsequent instructor request authorized the first-render content after checking the cross-review (D9). No 3.1 question remained. ChatGPT prepared shared `course/lectures/week03/mc_td_content.md`: 19 slides retaining the 15 units and 58-minute targets, with checked equations, reuse references, answers and speaker cues. No PPTX, frozen earlier input, notation or curriculum allocation changed; the 19-state example remains deferred to 3.2.

## 2026-10-21 — Week 3 deck (`mc_td`): N(s) notation; continuing example for average reward

- Authority: instructor answers after Claude's step-1 suggestion, recorded as [mc_td D4–D5](lectures/mc_td.md). D4 adds N(s), the Monte Carlo visit count, to `course/notation_guide.md`. D5: the average-reward contrast uses a continuing example (the recycling robot or another; open as O2), not the episodic 2×2 grid. No scope, allocation, assessment or workload change. O1 (book-example placement) is decided after the cross-review.

## 2026-10-21 — Delivery allowance up to 63 minutes per lecture

- Authority: instructor choice (a) between a delivery rule and a formal change of the usable fraction. Deck slide targets may go up to 63 minutes per lecture where motivation and intuition need the time; recorded in the timing convention of `docs/lecture_workflow.md`. Not adopted: raising `planned_content_fraction` to 0.90. `config/course.yaml` (0.85), the accepted session allocations in `decisions/topic_decisions.yaml`, the semester time budget and all planning views are unchanged. Consequence: a lecture that uses the allowance keeps about 7 minutes of buffer instead of 10.5; with a day already lost to flooding, the remaining buffers and the three makeup lectures absorb delivery slips. No scope, assessment or workload change.

## 2026-10-21 — Pilot v2 retrospective: continue with pilot v2

- Authority: instructor comments on the first deck under pilot v2 (`bellman`). The retrospective is in the [Bellman shared review](../analysis/lecture_suggestions/bellman_review.md). The lecture workflow continues as pilot v2 (`docs/lecture_workflow.md`); it is not yet a complete, final switch. Lesson recorded: give motivation and intuition behind methods more time. The instructor's willingness to raise the nominal lecture budget to 63 minutes is a separate, pending decision (it would change `config/course.yaml` or the per-session allocations). No scope, allocation or workload change by this record.

## 2026-10-21 — Week 3 deck (`mc_td`): pre-suggestion choices; 3.1 psychology connection removed

- Authority: instructor answers before step 1 for session 3.1, recorded as [mc_td D1–D3](lectures/mc_td.md): one deck for 3.1–3.2; the 2×2 grid as running example plus the book's example as a standalone one- or two-slide illustration; the average-reward contrast stays.
- Curriculum change (D3): the embedded psychology/neuroscience connection is removed from 3.1. Why: instructor judgement that 3.1's time is better spent on prediction and average reward. Evidence/displacement: it had no minutes of its own (embedded in the prediction-error example), so nothing is displaced and the 59-minute allocation and 54/5 segment split are unchanged. The `psychology_connections` group keeps its 7.2 placement, so the accepted "dispersed connections, no separate block" scope still holds with one placement fewer. No prerequisite, assessment, reading or workload consequence. Updated `decisions/topic_decisions.yaml` (`mc_td`) and regenerated the dependent views (Phase 3/4/6 views, `output/lecture_plan.md`, `output/topic_details.md`, `analysis/time_budget.md`, session source index); all freshness checks pass.

## 2026-10-20 — Bellman deck (sessions 2.1–2.2) accepted (done)

- Authority: the instructor accepted the `bellman` deck after both AIs' final checks and confirmed the animations ([Bellman C25](lectures/bellman.md)). Accepted deck: `course/lectures/week02/bellman_claude.pptx`, SHA-256 `ec28bf43c37e2b7f37fa8e18e3f400414a0aaaeea91645923e847ea9561d20db`; text view and previews in sync. Slide targets 61 (2.1) and 59.5 (2.2) minutes; planning estimates unchanged at 60 and 58. No scope, assessment or workload change.

## 2026-10-20 — Bellman deck: 2.2 settled for teaching; open issues closed

- Authority: the instructor accepted the 59.5-minute 2.2 slide targets for delivery (planning estimate stays 58), kept the notes-level fixes for R24–R28 (closing the C16 checkpoint) and the visible 0-minute appendix BA1, and stated that all open issues are answered ([Bellman C23–C24](lectures/bellman.md)). No scope, allocation, assessment or workload change. The deck is not yet marked done.

## 2026-10-20 — Bellman deck: C22 additions in the 2.2 edit round

- Authority: instructor request. A hidden appendix slide (deterministic-policy and ℛ(s, a, s′) forms of the policy-iteration updates) and a 2-minute slide on choosing between policy and value iteration were added to the `bellman` deck ([C22](lectures/bellman.md)). 2.2's slide targets now total 59.5 minutes against the 58-minute estimate, which is unchanged by this record. No scope, assessment or workload change.

## 2026-10-11 — Session 2.2 cross-review and initial content handoff

- Instructor requests review of Claude's latest suggestions and initial render-ready content if no outstanding issue remains. Reciprocal review completed with routine correctness qualifications and no further instructor choice needed; Bellman C21 records the content authorization. The shared 2.2 addendum `course/lectures/week02/bellman_improvement_content.md` implements C17–C20 and the agreed improvement/PI/VI sequence: 15 slides, 57.5 minutes against the unchanged 58-minute estimate and 59.5 usable. The γ = 0.9 reward panels were independently recomputed. No required student workload or assessment change. Existing PPTX, frozen 2.1 inputs and R24–R28's pending next-edit status are preserved.

## 2026-10-11 — Session 2.2 instructor choices C17–C20

- Authority: the instructor answered Claude's 2.2 questions: γ = 0.9 with an explanatory sentence for the reward-sensitivity comparison; the book's improvement proof; a short Q-value-iteration bridge to Q-learning (notation Q_k added to the guide); one line on asynchronous DP. Recorded in [Bellman decisions C17–C20](lectures/bellman.md). The 58-minute 2.2 estimate, scope, assessment and workload are unchanged.

## 2026-10-11 — Session 2.2 independent preparation and pending review items

- Instructor authorizes step-1 suggestions for 2.2 in the combined Bellman/DP deck, preserving entry rewards, instructor edits, the improvement argument, VI/PI comparison, reward sensitivity and the 58-minute estimate. C16 in [Bellman decisions](lectures/bellman.md) records the instruction. R24–R28 remain pending for the next PPTX edit despite earlier recorded fixes; the shared review preserves that implementation history. PPTX and frozen first-render inputs remain unchanged. No new content proposal is accepted by this record.

## 2026-10-11 — Superscript value notation and equation colour

- Authority: the instructor chose superscripts for policy and optimality marks (v^π, q^π, v^\*, q^\*, π^\*, B^π), departing from the book's subscripts, and blue (theme Accent 5) equations for 1.2, 2.1 and later decks; earlier decks are unchanged. Recorded in `course/notation_guide.md`, [`bellman` C11–C12](lectures/bellman.md) and [`mdp_values` B17](lectures/mdp_values.md). The accepted 1.2 deck was updated (new fingerprint `cb460398…`; content and timing unchanged); the instructor announces the switch and uploads the corrected PDF. No scope, timing, assessment or workload change.

## 2026-10-09 — Bellman 2.1 grid, reward convention and longer first-render draft approved

- Instructor accepts the 3×4 introduction with 2×2 calculations and rewards on terminal entry, retains the optimality equations in 2.1 and authorizes the shared render-ready content ([deck decisions C7–C10](lectures/bellman.md)). Implement the existing approximately 60-minute consolidated draft, replacing the 58-minute planning estimate and using 0.5 minute of local buffer; the instructor will cut if needed. Synchronize the audit baseline and generated views. Scope/mastery, the 58-minute 2.2 allocation, assessments and student workload remain unchanged; 2.2 content is still pending, and this is not deck acceptance.

## 2026-10-09 — Week 2 deck: instructor choices on the step-1 questions

- Authority: the instructor answered Claude's step-1 questions for session 2.1 ([`bellman` deck decisions](lectures/bellman.md) C1–C6). One deck `bellman` covers sessions 2.1 and 2.2. The worked example moves to a grid; which grid is open (G1). The Bellman optimality equation goes at the end of 2.1 and moves to 2.2 if time is short. The instructor derives the matrix form on the tablet. The one-line convergence argument stays in the first draft. V_k(s) is added to the notation guide. Scope, mastery, teaching allocations (58 + 58), assessments, readings and videos are unchanged.

## 2026-10-09 — Lecture workflow pilot v2 adopted

- Authority: the instructor reviewed both AIs' post-pilot recommendations (`analysis/phase7_workflow_review_claude.md`, `analysis/phase7_workflow_review_chatgpt.md`), decided their points and asked for the workflow update. `docs/lecture_workflow.md` now describes pilot v2.
  - Initial suggestions pull from all sources, starting from a delta against substantial old course slides and preserving introductory motivation.
  - One cross-review; no review of the text proposal; at most one correctness pass before handoff.
  - The PPTX is the source from the first render. Content file and YAML are frozen first-render inputs; a maintained YAML only on request.
  - Instructor-edit ↔ AI-check iteration, with a final full check including a PowerPoint render.
  - Deck status only in the deck decision file. Dropbox and backups for deck versions this semester.
- The shared conventions (`AGENTS.md`, linked as `CLAUDE.md`) were aligned. The shortened chain and the deck split remain open. Curriculum scope, timing allocations, assessments and student workload are unchanged.

## 2026-10-09 — Session 1.2 deck accepted (done)

- Authority: the instructor marked the 1.2 deck done after the R15–R17 follow-up ([MDP deck decisions](lectures/mdp_values.md), status). Accepted deck: `course/lectures/week01/mdp_values_claude.pptx`, SHA-256 `b0bb3ee851bb9630c95d75089dde71703b734c511fbccbeed0a3f38cd861c331`; source, text view and previews in sync.
- Timing: the slides total 62.5 minutes, from the instructor's revised targets of 2026-10-08, within the accepted 65-minute ceiling. The planning baseline in `decisions/topic_decisions.yaml` stays approximately 62, so the 59.5 usable minutes are exceeded by 3 within the recorded allowance. Scope, mastery, prerequisites, assessments, readings and videos are unchanged. No 1.1 carry-over is charged.
- This completes the second round of the Phase 7 workflow pilot (sessions 1.1 and 1.2).

## 2026-10-08 — Session 1.2 instructor edits reviewed and handoff status synchronized

- Recorded the existing instructor-approved notation update from the shared guide in [MDP decision B16](lectures/mdp_values.md), and synchronized the observed instructor-takeover status and frozen proposal. Reviewed saved deck `49da30ae…` (22 live slides, one hidden appendix, 62.5-minute delivery estimate within the existing ceiling); findings are in the shared review R15–R17. The approximately 62-minute curriculum baseline is unchanged. This records review and prior decisions, not new deck acceptance, a new live learning/planning block, or resolution of remaining notation O12 choices.

## 2026-10-08 — Session 1.1 title slide restyled; deck re-accepted

- Authority: the instructor restyled the Introduction title slide (the format for all later decks) and slide 15, then asked Claude to write notes suited to this deck with a 0.5-minute target, record the new fingerprint and update the source ([Introduction decisions A21](lectures/introduction.md)). The slides now total 42 minutes; the accepted 42.5-minute teaching time in `decisions/topic_decisions.yaml` is unchanged.
- The saved deck had the stale slide 9 notes line again ("2 and 1 … No probabilities"); Claude restored the accepted wording from the source. Deck and source are in sync.
- Accepted deck: `course/lectures/week01/introduction_claude.pptx`, SHA-256 `60b76c839f5b8dcbccc26aedd4ea2609b4af2f4adad98d8a9fa05f303247a7bb`. This supersedes the 2026-10-07 fingerprint.

## 2026-10-07 — Session 1.2 consolidated revision approved

- Instructor explicitly approved C1–C8 and C10–C12, omitted C9, and authorized the shared-content revision and planning-view refresh; outcomes are recorded in [MDP decisions B12–B15](lectures/mdp_values.md), with the revised timing in `decisions/topic_decisions.yaml`. Earlier 58-minute/proposal records below are historical. Stop at Claude's review/rendering handoff; no PPTX or renderer-YAML edit or new acceptance is implied.

## 2026-10-07 — Old-deck comparison: Week 2 placements and deferred search decision

- Instructor accepted moving the relevant model-prediction, reward-sensitivity and formal value material to Week 2, and leaving the detailed search-tree framing decision to search/model-based RL preparation, e.g. MCTS. Placement and displacement constraints are recorded in `decisions/topic_decisions.yaml` under `bellman`, `improvement` and `mcts`; [MDP decisions B10–B11](lectures/mdp_values.md) record the handoff and timing permission. Exact examples remain preparation choices; later lecture allocations and assessments are unchanged.
- Instructor permits 1.2 to run up to 65 minutes without filling that allowance. The 58-minute rendered baseline stays recorded; ChatGPT's approximately 62-minute replacement outline remains a proposal in the temporary note. Local time check: 59.5 usable minutes; a 62-minute delivery uses 2.5 minutes of the general buffer, and the permitted ceiling uses 5.5, leaving 5 of the physical 70 minutes. No 1.1 carryover is charged and no new required student work is added. No teaching-content or PPTX edit is authorized by this record alone.

## 2026-10-07 — Session 1.2 consolidation accepted and documents finalized

- Instructor accepted ChatGPT's consolidation recommendations and requested the documents for rendering. Outcomes, including the previously approved reward/history clarifications, are synchronized in [MDP deck decisions B3/B5/B7–B9](lectures/mdp_values.md); notation O10 is resolved. The single shared content file is ready for Claude's proposal check/rendering and subsequent deck review. Local time check: 58 of 59.5 usable minutes, no 1.1 carryover; scope, mastery, assessment and required workload unchanged. No PPTX acceptance or alteration of the accepted Introduction deck is implied.

## 2026-10-06 — Introduction shared content proposal authorized

- Instructor requested reading the [introduction decisions](lectures/introduction.md) first and creating the shared content file. The 1.1 proposal and single shared review are now available. This authorizes content drafting, not rendering or acceptance of unaddressed proposals; scope, mastery and teaching allocation remain unchanged.
- In follow-up answers, the instructor selected legged locomotion / learning to walk, ChatGPT / learning from human feedback, and an appendix reference for the recycling-robot formulation. Recorded as A11/A12; resolves O1/O2. The draft uses ANYmal (2019) and historical ChatGPT training (2022). The appendix adds no required teaching time or student task; other open content proposals remain open for review.

## 2026-10-06 — Consolidation workflow clarified

- Authority: the instructor requested updating the workflow after the review of its two inconsistencies. `docs/lecture_workflow.md` now specifies one shared review file, one content file kept editable through the AI review/render/fix loop, and freezing at instructor takeover of the PPTX. `AGENTS.md` includes the shared review in its ownership exception. Existing independent proposals/reviews remain historical; the deck decision file remains outcomes-only. This is a workflow update, not authorization to create render-ready content or change curriculum scope, timing or workload.

## 2026-10-07 — Session 1.1 deck re-accepted after the wait-reward change

- Authority: the instructor saved the deck with the wait reward changed to 0 (figure wait loops, summary table, slide 9 notes). Claude fixed one stale notes line ("2 and 1 … No probabilities") and pulled the deck back; deck and source are in sync.
- Accepted deck: `course/lectures/week01/introduction_claude.pptx`, SHA-256 `52ef4fea584bd2b1dc7039acccea296b5ff374fbbe39bda2480c7f339bc4082f`. This supersedes the earlier 1.1 fingerprint.

## 2026-10-07 — Recycling robot: wait reward 0

- Authority: an instructor decision during 1.2 preparation.
- The wait reward changes from +1 to **0**; the book's reason for +1 (someone brings a can) is ignored. With +1 and γ = 0.5, waiting at low is optimal (2.0 vs recharge 1.83), undermining the example. With 0, the optimal policy is search when high, recharge when low (checked by value iteration).
- Updated: Introduction deck decisions A14/A14a, the 1.2 decision B3, the deck source (`introduction_claude.yaml`) and the DOT figure. The instructor edits the 1.1 PPTX manually; the deck's done status is reopened until the edited deck is pulled back and its fingerprint recorded. The frozen content file and the historical analysis files are not changed.
- No change to scope, mastery, minutes, assessment or workload.

## 2026-10-07 — Session 1.2 decisions before the AI suggestions

- Authority: the instructor's answers to Claude's pre-1.2 questions.
- Recorded in a new deck decision file, `decisions/lectures/mdp_values.md`, B1–B6:
  - 1.2 is a separate deck;
  - the instructor picks old slides after the initial AI suggestions, marking must-keeps in advance;
  - the robot keeps the 1.1 numbers, plus a terminal-state version (old MDP slide 21 mentions absorbing states);
  - γ = 0.5, noted as not the norm;
  - the history symbol stays available (notation O10 stays open);
  - the model and returns are covered formally again in 1.2.
- Introduction deck: O8 resolved (formulation checklist goes in the project-proposal instructions, not the deck); O9 moved to the 1.2 file.
- No change to scope, mastery, minutes, assessment or workload.

## 2026-10-07 — 1.1 teaching time updated; `_chatgpt` decks untracked

- Authority: the instructor's instruction to update 1.1's timing in the course plan, keep work on `main`, and ignore `_chatgpt` PPTX files.
- `decisions/topic_decisions.yaml` `formulate`: teaching minutes 38 → **42.5** (inside the accepted 35–45 range), with `accepted_overrun_minutes: 3` and its authority. 1.1 introduces the model and returns informally; 1.2 keeps its 58 minutes and covers them again formally.
- The Phase 3 time audit now accepts a session overrun only when the lecture plan records it with an authority, and its reports still show the negative remainder. The Phase 6 baseline (`analysis/phase6_review.yaml`) is updated to match.
- Time-budget audit (regenerated):
  - semester: 1,444.5 teaching + 19 administration = 1,463.5 of 1,527 usable minutes; unallocated 63.5 (was 68);
  - Week 1: 100.5 of 99 (−1.5); 1.1 shows −3.
  - The resulting spill-over from 1.1/1.2 into Week 2 is managed in delivery and not carried into later planning (timing convention). All audit checks pass.
- `.gitignore` no longer whitelists `course/lectures/**/*_chatgpt.pptx`, and `nuts_and_bolts_chatgpt.pptx` is removed from Git tracking (the file stays on disk). Other `_chatgpt` files stay tracked. Claude decks were already ignored.
- No change to scope, mastery, assessment or workload.

## 2026-10-07 — Workflow pilot extended to session 1.2

- Authority: the instructor, after accepting the 1.1 deck: "I want to also have 1.2 be part of it as I think we can improve more."
- Session 1.2 (`mdp_values`) is the second pilot round of `docs/lecture_workflow.md`. The evaluation of the workflow (including whether both review steps earn their cost) moves to after 1.2.
- No change to scope, mastery, minutes, assessment or workload.

## 2026-10-07 — Session 1.1 deck accepted (done)

- Authority: the instructor's explicit thumbs-up.
- Accept `course/lectures/week01/introduction_claude.pptx`, SHA-256 `fd460cf5264650dbc0aab2b94ec6bacb6b51a097d51d24bb20257dfa5f4044e2`, as the done 1.1 deck. This identifies the saved version; later substantive edits reopen it.
- Last change before acceptance: the "Why is RL different?" first bullet now uses the evaluative vs instructive feedback framing, with a sub-bullet that RL can also use a teacher (AlphaGo human games, ChatGPT human comparisons). Deck decision A20.
- The deck source `introduction_claude.yaml` is in sync. The content file stays frozen as the pre-handoff record. The pilot's workflow evaluation (are both review steps worth their cost?) is still open in `docs/lecture_workflow.md`.
- No change to accepted scope, mastery, assessment or workload.

## 2026-10-07 — Session 1.1 deck handed off and pulled back

- Authority: the instructor's edits to the 1.1 deck and the instruction to update the content and decision files.
- Deck decisions A13–A19 are recorded in `decisions/lectures/introduction.md`, resolving O3–O7:
  - structure;
  - the robot model with numbers: every search +2, rescue −3, at high a search stays high with 0.8, at low a search stays low with 0.7;
  - other model versions drawn only if time allows;
  - no reward-table slide;
  - a live summary with a Model row;
  - the reworded "no teacher" line;
  - 42.5 planned minutes accepted (above 38, within the slot).
- The shared content file is frozen at handoff. The deck (SHA-256 `53c870887b16283402c08c797f8798191ac341fdb321ff1c2d4735bbf503a61f`) and its source `introduction_claude.yaml` are in sync. Awaiting the instructor's thumbs-up.
- No change to accepted topic scope, mastery, assessment or workload. The 1.1 teaching-time overrun uses part of that lecture's buffer, by instructor decision.

## 2026-10-07 — Lecture timing convention; 1.1 deck notes

- Authority: the instructor's notes after the first lecture.
- Plan and time lecture content as if delivery goes to plan. In-class time lost (1.1 stopped after the robot video and resumes from the Atari slide) is not carried into calculations; each lecture's buffer absorbs it. Recorded in `docs/lecture_workflow.md` (timing convention).
- 1.1 deck: put the four-step reward table back with a 2.5-minute target. The book's recycling-robot figure (with symbols) stays for now as a "formulation" picture, by the instructor's choice; a redrawn, editable version is under discussion. Video sources: the robot video is the instructor's own; the Atari video is from DeepMind (pre-Google). Recorded in `introduction_media/credits.md`.
- No change to accepted scope, mastery, minutes, assessment or workload.

## 2026-10-06 — Lecture workflow adopted; second 1.1 comments; local reference slides

- Authority: the instructor's second comments in the Claude conversation.
- Adopt the per-deck lecture workflow in `docs/lecture_workflow.md`: the instructor's sequence, ChatGPT's Q12 refinements and Claude's round-2 adjustments.
  - The instructor's addition: a per-deck decision file, `decisions/lectures/<deck>.md`, that keeps outcomes separate from content and reviews.
  - The deck decision file and the render-ready content file are shared; `AGENTS.md` records this as an exception to the ownership rule.
- Session 1.1 decisions are recorded in `decisions/lectures/introduction.md`, A6–A10:
  - no symbols in 1.1;
  - a short contrast with other learning methods;
  - learning from experience and exploration;
  - motivation with Go, fusion, one robotics and one LLM example;
  - the CS224R chatbot example kept for 1.2.

  The first comments (A1–A5) are copied there from the entry below.
- Download the four linked-only reference courses' lecture and discussion slides into `sources/<id>/lectures/` with `scripts/download_source_slides.py`. Each folder gets an `index.json` with URL, hash and retrieval time; the PDFs are git-ignored. This is a local reference copy; manifests and evidence are unchanged.
- No accepted scope, mastery, minutes, assessment or workload change. Render-ready content is not yet requested.

## 2026-10-06 — Instructor comments on the session 1.1 pilot

- Authority: the instructor's identical feedback to both AIs after their initial suggestions and cross-reviews.
- Use the recycling robot as the working example for 1.1; gridworlds will receive ample later exposure. This resolves the pilot example choice, not the exact examples for all subsequent sessions.
- Reuse the interaction diagram from `sources/current_course/1 - Introduction.pptx`, slide 42 (PPTX position, including hidden slides).
- The instructor will reveal the robot progressively through discussion and can use an empty slide. Do not require a dedicated reveal slide or a prescribed pair exercise.
- The instructor generally agrees with both sets of cut suggestions. This supports reducing the broad prerequisite review, history and extended applications material; it does not approve every proposed slide deletion or every unaddressed content detail.
- Briefly contrast learning and planning only if it fits the discussion naturally.
- Current authorization is to revisit the cross-reviews, inspect the other sources' introductory material, and recommend the consolidation workflow. Do not create render-ready content yet. The instructor's proposed ChatGPT-content / Claude-review-and-render / ChatGPT-deck-review sequence remains under discussion pending these comparisons.
- No accepted topic scope, mastery, assessment or student workload changes. The pilot retains 38 teaching minutes within 39.5 available content minutes after the briefing; the chosen example replaces the proposed grid rather than adding a second activity.

## 2026-10-06 — Teaching assistants added to the syllabus and deck 0

- Authority: instructor announced the TAs and asked for the syllabus DOCX to be updated. This reopens the frozen syllabus for this change only.
- The instructor had already edited `course/syllabus/syllabusFall26.docx`:
  - The TA table now lists Alper Saydam (asaydam21@ku.edu.tr) and Aydın Ahmadi (aahmadi22@ku.edu.tr), office hours by appointment.
  - One wording change: deep learning familiarity "is helpful" (was "would be helpful").
- No other text or table changed against the committed version. New DOCX SHA-256 `393d71e06d7a386d03dc20b2c754e38b5ee7c039cdc57e0ef042c5a8e8bc4cfd`, recorded in `decisions/syllabus_decisions.yaml`. A LibreOffice render of page 1 was inspected.
- `course/syllabus/syllabusFall26.pdf` was re-exported by the instructor and lists both TAs (text checked). New PDF SHA-256 `75799d1b8f44054ba16ca087b0dba8d9c04b2631a9d5deac7457f4be0044813e`, recorded in `decisions/syllabus_decisions.yaml`. This corrects an earlier version of this entry that said the PDF still showed "TBA".
- Deck 0, `course/lectures/week01/nuts_and_bolts_claude.pptx`:
  - Slide 2 replaces "Teaching assistants: TBA" with both TAs and their e-mails; the speaker note is updated. Backup in `output/deck_backups/`.
  - The content source `nuts_and_bolts_claude.yaml` is kept in step.
  - New SHA-256 `427b0edde8e85c6ecc23489e4df1c5a496c735edc24d21757ee0e7b7e5fb78e3` supersedes the accepted deck-0 fingerprint for this change only. Rendered slide inspected.
- Staffing only; no curriculum, assessment, timing or workload change.

## 2026-10-06 — Notation guide: observation symbol and Week 1 items

- Authority: instructor instruction in the Claude conversation to update the notation guide with Claude's session 1.1 notation suggestions.
- Add O_t (observation at time t, book §17.3) to `course/notation_guide.md`.
- List the known old-deck conversions under O9.
- Record the history symbol H_t (and its clash with the MPC horizon H) as open item O10, and the recycling-robot α/β and r(s, a, s′) issue as open item O11. Both remain open with proposals; O11 applies only if the robot is chosen as the running example.
- Notation only; no curriculum, assessment, timing or workload change. The running-example choice (D1) remains open.

## 2026-10-06 — Clarification: scope of content suggestions and roles

- Authority: instructor instruction in the Claude conversation, restating the process given to ChatGPT; this fills gaps in the entry below.
- Each AI provides initial content suggestions per topic (deck); a suggestion may propose splitting the deck.
- Both AIs decide on content; Claude is the sole PPTX renderer. Old-slide reuse is still decided by the instructor editing the PPTX; Claude keeps the deck's content source in step with the edited deck. ChatGPT maintains no parallel deck or deck source.
- Suggest new preliminary or detailed planning material only when the information does not already exist in the accepted plan, decisions, instructor sources or analysis. A way to compile existing sources into one place for easier access may be proposed.
- Process and role clarification only; no curriculum, assessment, timing or workload change.

## 2026-10-06 — Lecture-content pilot and deck 0 acceptance

- Authority: instructor feedback on the Phase 7 workflow proposal in the ChatGPT conversation.
- Accept the current Claude deck 0 (nuts and bolts): `course/lectures/week01/nuts_and_bolts_claude.pptx`, SHA-256 `bb87519e5a6fa2d364d47b77651435f7e5df484a2602ccdc4e922a6df069a951`. This identifies the accepted saved version, not future edits or the earlier ChatGPT deck/candidate. No Markdown extraction or deck regeneration is requested. Recording instructor acceptance does not claim a new technical/visual review or amend the frozen syllabus and curriculum decisions.
- Use session 1.1 (`formulate`) as the content-workflow pilot. Its accepted scope and teaching allocation remain unchanged. The pilot choice does not approve ChatGPT's previous two-session content outline or a particular running example.
- Prepare two independent initial content suggestions, followed by at least one iteration of both AIs checking each other's work, then instructor comments. After those comments, decide whether to continue brainstorming or develop content detailed enough to render. Claude handles PPTX production; two renders are not required.
- Keep lecture planning lightweight and reuse the existing sources and accepted lecture plan. Do not impose an extremely detailed plan on each lecture. Cross-comparison of render-ready content remains deferred for evaluation after the pilot, not an adopted mandatory step.
- Resolve notation and other preparation issues when the material needs them, not all in advance. The instructor accepts action/advantage distinction through context and permits `A_t`; resolve notation-guide O1 accordingly. Other notation questions remain deferred until needed, with instructor approval still required for changes to the guide.
- Unanswered proposals are neither accepted nor rejected. Preserve them as open recommendations. Deck boundaries, a compulsory slide structure, review-file format and other unaddressed implementation suggestions remain unresolved.
- These are artifact acceptance and Phase 7 working conventions. No topic, mastery, assessment, teaching-time or student-workload revision is made; no curriculum time-budget rerun is needed for this documentation change.

## 2026-10-05 — Shared lecture-content conventions for Claude and ChatGPT

- Authority: instructor direction while comparing Claude and ChatGPT lecture workflows.
- One lecture deck per topic; the exact deck split is open in `analysis/phase7_brainstorming.md`.
- Claude and ChatGPT draft independently and review each other's work on request (read-only cross-review); the instructor makes the final decision.
- Both AIs may suggest reuse of old slides; the instructor decides by editing the PPTX, and each AI updates its own content source from it.
- Equations: reuse existing PowerPoint equations where possible; LaTeX where they are not enough.
- Adopt the shared `course/notation_guide.md`. Its open overlap items await instructor resolution; authors ask when it is missing a symbol or is ambiguous.
- `sources/current_course/NOTES_FOR_NEXT_YEAR.txt` is not used as guidance.
- This is a Phase 7 working convention. It does not change curriculum, assessment, timing or workload decisions.

## 2026-10-05 — ChatGPT file suffix and separate Claude work

- Instructor renamed the edited working deck to `course/lectures/week01/nuts_and_bolts_chatgpt.pptx` and requests the `_chatgpt` suffix on all subsequently created ChatGPT PPTX files, including candidates.
- Point the Markdown exporter and current navigation at the renamed deck. Generated views follow the matching basename. Preserve the deck and Office lock files without modification.
- Ignore Claude-created files unless obviously shared, such as the syllabus, or explicitly marked as shared. Ask when a needed file's ownership/shared status is uncertain. This does not undo prior work in either workflow.
- These are naming and collaboration rules only. No curriculum, assessment or artifact acceptance change is inferred.

## 2026-10-05 — Instructor edits lecture PPTX directly

- Authority: instructor prefers viewing and editing the PPTX, requests refreshing Markdown from it if practical, and asks that generators preserve edited files.
- Adopt PPTX-first lecture artifact editing. The nuts-and-bolts working file remains `course/lectures/week01/nuts_and_bolts.pptx`; its derived Markdown view moves to `output/lectures/week01/nuts_and_bolts.md` and refreshes through `scripts/pptx_to_markdown.py`.
- Remove the former independently editable Markdown draft from `course/`; its earlier version remains in Git history. Protect the working PPTX from generator replacement. Reconstruction proposals use separate `.candidate.pptx` files, not automatic promotion into `course/`.
- This accepts an editing workflow, not the contents of the current deck or a curriculum/policy revision. Current saved slide text and notes are extracted as-is; no slide changes, new pacing judgment or artifact acceptance is inferred. Visual previews must be refreshed separately after PowerPoint edits.

## 2026-10-04 — Phase 7 started with Week 1 nuts and bolts

- Authority: instructor requests beginning Week 1 with the nuts-and-bolts material, permits a planning start, and supplies the source PPTX.
- Start artifact revision with a syllabus-aligned slide-content draft and revision plan. This does not accept a new curriculum, policy, assessment, timing or workload decision.
- Preserve the supplied PPTX under sources and the frozen syllabus DOCX/PDF. The first deliverable is editable Markdown under `course/lectures/week01/`; PowerPoint editing and visual verification remain pending.
- Mark Phase 7 in progress. Phase 6 remains closed and actual-date calendar/operational finalization remains deferred as previously directed.

## 2026-09-30 — Align generators and views with the frozen syllabus

- Authority: instructor explicitly requests aligning generators and Markdown views with the final syllabus. The DOCX/PDF remain unchanged; Phase 6 stays closed and Phase 7 has not started.
- Consolidate the accepted artifact identity and freeze scope in `decisions/syllabus_decisions.yaml`; its fingerprints are those recorded at the September 29 freeze. The exporter reads the final DOCX, preserves its wording, and refuses changed frozen artifacts rather than updating fingerprints automatically.
- Reconcile accepted records with the actual final wording: four assignments/best-three remain the current internal design, while the syllabus reserves discretion to change the count and drop the lowest if more than three are offered. A changed count requires a renewed aggregation/alignment/workload review; no new count or formula is adopted here.
- Record the final project disclosure/report obligation and writing-quality policy in project decisions. The final syllabus retains the assignment-specific one-shot/few-shot no-credit rule; it does not extend it to project coding. Concrete report instructions and rubrics remain deferred.
- Detailed dates, project lengths, assignment windows and video rules omitted from the concise syllabus remain internal planning decisions, not additional published commitments. No topic, mastery, prerequisite, teaching-time allocation or grade weight changes; the unchanged time/workload audits remain applicable and are rerun during alignment.
- Replace stale draft checks with final-file identity, published-fact and Markdown consistency checks. Preserve the old visual-review record explicitly as historical draft evidence; do not claim a new visual review, final-PDF layout verification or upload.

## 2026-09-29 — Instructor freezes syllabus; Phase 6 closed

- Authority: instructor confirms incorporating the editorial suggestions, completing the PDF conversion for upload, and explicitly directs marking the syllabus frozen. Phase 6 is closed by instructor acceptance; Phase 7 will be addressed later and has not started.
- Frozen student-facing artifacts: `course/syllabus/syllabusFall26.docx` and its instructor-produced `course/syllabus/syllabusFall26.pdf`. These supersede the earlier draft as the syllabus for this offering. Upload is not claimed completed.
- Preserve the instructor's concise syllabus and deliberate flexibility on timing and requirements. Do not repopulate it from the older detailed draft or internal planning views.
- Scope of freeze: the instructor-approved syllabus. Actual-date calendar mapping and operational scheduling remain deferred until after Phase 7, retaining the post-Week-2 checkpoint. Existing workload uncertainty, task pilots, rubric/example preparation, staffing and grading-turnaround follow-ups remain tracked; they are not newly resolved by this freeze.
- Prior Phase 6 workload/design audits and the subsequent editorial review were completed. The instructor performed the final edits and PDF conversion. No new agent render, final-PDF verification, syllabus modification or report regeneration was requested or performed in this closeout.
- Repository follow-up before reusing generators in Phase 7: reconcile final syllabus wording with structured policy records, update the old draft-path/export assumptions, and distinguish historical draft verification from final-artifact verification. Do not infer that every suggested alternative was adopted or reverse instructor edits to satisfy stale checks.
- Frozen artifact fingerprints (SHA-256):
  - `course/syllabus/syllabusFall26.docx`: `71a332e99ca52eb41da303f0dbec0e07d310224f2339114d06c109ebeb337fb1`
  - `course/syllabus/syllabusFall26.pdf`: `687b7f5e0196d059a3d43f67894067bf04d7ca4c10187cc5bd6b1556111e6598`

## 2026-09-29 — Phase 6 provisional integration prepared for review

- Completed the authorized generator repairs, provisional-design/workload audit and supplied-syllabus revision. No teaching scope, mastery, assessment weight or week target was changed.
- Preserved the supplied catalog/prerequisite text verbatim and retained administrative policies. Reconciled syllabus assessment/delivery text with existing decisions; changed the obsolete phrase “early final” to “early exam” because no final exam is required.
- Read class hours and room from the supplied DOCX rather than requesting them again. Actual-date mapping remains deferred after Phase 7; this discovery does not book makeup or assessment dates.
- Reviewed all five rendered syllabus pages and recorded file-hash-bound verification in analysis. Workload ranges remain unpiloted; the retained final-report late-day policy creates a grading-turnaround follow-up, not a new policy decision.
- The provisional integration package is ready for instructor review. Final syllabus/design freeze is not declared and Phase 7 has not started. The possible later workflow phases remain a note for future discussion.

## 2026-09-28 — Phase 6 integration resumed

- Instructor explicitly authorizes the Phase 6 plan, lifting the syllabus/audit hold: repair generators, audit the provisional design, inspect the supplied DOCX, review findings, revise the syllabus and verify consistency after editing.
- Calendar finalization and operational follow-up remain deferred until after Phase 7, retaining the post-Week-2 checkpoint. Unknown dates must be reported as limitations rather than passed checks.
- No curriculum, grading or assessment-scope change is authorized by this integration step. Final syllabus/design freeze remains a separate instructor decision; Phase 7 is not started.

## 2026-09-28 — Calendar finalization deferred until after Phase 7

- Instructor directs that completion of actual-date calendar mapping and its operational follow-up be left until after Phase 7. Retain the existing post-Week-2 registration/attendance checkpoint; this work is no longer an immediate Phase 6 step. Accepted week-level targets, prerequisites and full 21-day assignment windows remain binding.
- Note for later workflow review: consider additional phases for work after lectures start, including calendar/staffing finalization and affected audit reruns. No new phases are defined or adopted now.
- Instructor suggests the Phase 6 order of generator fixes, audit, DOCX inspection, review of artifacts/issues, then syllabus revision, leaving final sequencing to the assistant. This is a planning note, not an instruction to execute those steps now; the syllabus/audit hold remains in effect.
- Phase 6 can assess the provisional design with explicit calendar limitations. Final syllabus consistency must still be verified after editing; a pre-edit review does not establish final syllabus/design freeze.

## 2026-09-28 — Schedule provisionally frozen; syllabus and audit held

- Instructor freezes the reviewed week-level schedule until it is reopened after the first two weeks of classes, once attendance and registration stabilize. Exact dates remain unbooked; this is not final syllabus/design freeze.
- Accept A1 release Week 4 / due early Week 7; A2 Week 6 / Week 9; A3 Week 8 / late Week 11; A4 Week 12 / Week 15. Retain 21-day windows and taught prerequisites, with the A1 early-week issue explicitly deferred to calendar mapping.
- Accept MT1 Week 6, MT2 Week 10 and MT3 Week 13; exam coverage and 15% weights unchanged.
- Project: proposal Week 4, design late Week 7, progress early Week 11, presentations Week 14, final report Week 16 subject to one week before letter grades. Weights, lengths and scope unchanged.
- Accept online, recorded, TA-led presentations with TA/group grading. Exact slots, staffing and grading split remain unresolved; keep three two-hour slots and own-slot attendance. Regular-semester template unchanged.
- Update capacity inputs to two assumed unavailable holiday slots and three makeups (October/November/December), retaining 26 lectures. December 31 loss is a planning assumption, not verified holiday status. No lecture scope or minute change.
- Instructor explicitly defers syllabus editing and the full audit. Record completeness/handoff information and render only the schedule snapshot; do not run audit-bearing generators or edit the DOCX.

## 2026-09-28 — Regular-semester timing and current timing review

- Record the instructor’s regular-semester template: midterm 3 early Week 14; presentations late Week 14 or early Week 15 when available throughout. Current-semester dates are not changed by this template.
- Instructor supplied a new tentative current-semester timeline and requested timing assessment before other changes. Review it in `analysis/timing_review.md`; do not replace the current generated schedule or edit the supplied DOCX before this timing review is considered.
- The requested additional October makeup offsets an assumed lost December 31 slot; the review retains 26 teaching sessions. The holiday/half-day status is not independently confirmed.

## 2026-09-28 — Three-week assignments and workload review

- Instructor accepts current syllabus content and judges workload acceptable against a 150–180-hour semester target, noting estimates may be high. Retain unpiloted ranges rather than lowering them without evidence.
- Preserve original assignment releases after 4.2, 6.2, 8.2 and 12.2; extend each deadline by one week to allow 21 calendar days. This supersedes the 14-day/no-overlap rule. A1/A2 and A2/A3 overlap by one week on the relative schedule.
- Keep accepted midterm windows and project deadlines. Homework may support exam preparation, but completion and graded feedback are not prerequisites for exams.
- Generate a compact combined timeline. Indicative calendar ranges assume uninterrupted weeks anchored on October 5; they are not booked dates. A4 now falls at relative 15.2, and its proximity to the project final report needs calendar confirmation.
- Weekly curriculum and live-time allocation are unchanged. Final calendar mapping and operational arrangements remain provisional.

## 2026-09-28 — Semester start clarified

- Instructor confirmed the starting week is October 5, correcting the earlier November 5 statement. The expected January 8 end and 14-week term are retained.
- Preserve 26 planned lectures and tentative November/December makeups. Exact session dates and late-course assessment mapping remain provisional; weekly teaching scope and minutes are unchanged.

## 2026-09-28 — Midterm weights and provisional calendar envelope

- Instructor confirmed three midterms at 15% each.
- Retain 26 lectures, with one tentative makeup in November and one in December. Instructor reports October 29 holiday, November 3 absence and January unavailability; exact makeup dates are not booked.
- Start was stated as the week of November 5, with a 14-week term ending January 8. These do not align; request start-month clarification and preserve the raw statement rather than silently correcting it. Exact lecture weekdays/year and letter-grade deadline are not inferred.
- Accepted grading totals and frozen teaching capacity remain unchanged; dated release/deadline mapping stays provisional.

## 2026-09-28 — Phase 5 accepted; Phase 6 authorized

- Instructor accepted the first three assignment review choices: integrated Double DQN, scaffolded IQL and workload calibration. High-level tasks are accepted; performing the pilots remains future artifact work, not a claim that pilots ran.
- Apply explicit curriculum revisions: Double DQN Core with bounded target-patch implementation; IQL Core with three scaffolded losses. Clarify maximization bias as Core in line with instructor intent (it was previously grouped under Exposure in the repository); tabular Double Q remains Exposure. No weekly topic moves or minute changes. Existing examples in 6.2/12.2 connect equations to code within their allocated time.
- Move accepted assignment tasks/strategy and finalized project scope into decisions. Preserve single authoritative copies; keep estimates, evidence and rationale in analysis.
- Close Phase 5 at the high-level design gate. The fourth review item—rubric/penalty details and example LLM report—is explicitly deferred to the semester. Project presentation scheduling and its midterm-3 conflict remain deferred as directed.
- Phase 6 assignment rule supersedes prior candidate windows: release after the final relevant topic, give 14 calendar days, and delay release to the previous assignment deadline if needed. The prior January A4 target must be checked against the official calendar rather than guessed.
- Tentatively release each required video seven days before its first relevant live topic, retaining Weeks 4/8/11 review checkpoints. No readings this semester.
- Phase 6 is authorized; syllabus/design freeze is not yet declared. No Phase 7 teaching artifact construction.

## 2026-09-28 — Assignment refinements and grading-capacity constraint

- Instructor reports at most one TA, possibly none. Remove A1's separate hand-worked target task. Keep correctness checks in automated assignment support.
- Accept using existing PPO code for behavior/clipping analysis in A3, with no PPO/SAC implementation requirement; exact experiment remains proposed.
- Remove CQL conservatism from A4 and route a conceptual question to midterm 3 at existing Exposure/explain scope, replacing comparable exam content rather than adding an exam category.
- Accept A1–A3 timing windows and A4 due in the final period around the second week of January; no final exam. Exact calendar dates remain unassigned. Project final-report rule is unchanged; check the adjacent January workload.
- Accept the proposed LLM-use report contents; prepare an example only with concrete assignments. Defer all numerical rubrics and final penalty details to that stage.
- Integrated Double DQN and scaffolded IQL are recommendations requested by the instructor, not accepted coding/mastery changes. Document their prerequisites, displacement, workload and zero-added-live-time substitutions in analysis/assignment_proposal.yaml; frozen topic decisions are unchanged.

## 2026-09-28 — Individual assignments; best three of four accepted

- Instructor selected individual assignments and best three of four, normalized to the entire 20% category. Missing submissions count as zero when selecting the three scores; no separate all-four completion requirement is inferred.
- Each counted normalized score contributes up to 20/3 course percentage points. Four-task scope and delivery dates remain proposals.
- Record the implementation-evidence limitation when a distinct assignment is omitted. Midterms can assess reasoning, but do not establish implementation mastery; the frozen intended masteries are unchanged.

## 2026-09-28 — Project details accepted; assignment design authorized

- Instructor excludes readings from current planning. Preserve the internal map without further reading selection; no new reading workload or reading-only exam content.
- Accept project milestone weights 5/5/7.5/7.5/10% of the course and existing proposal/design/progress lengths. Final report is 6–8 pages plus references, due one week before letter grades (expected third week of January); do not infer a date/year or Week 14 deadline.
- Retain other deadline weeks: proposal 4, design 7, progress 10 and presentation 13. Encourage teams of 2–3; individual work and four-person teams require case-by-case decisions.
- Retain the 10-minute presentation plus three-minute discussion length. Tentatively schedule three two-hour slots of eight teams, up to 24 teams, with attendance only at the team's own slot. This leaves 16 minutes per slot for transitions. Finalize after proposals/team freeze. Peer grading remains an undecided possibility without assigned weight.
- Keep the Week 13 midterm/presentation coincidence explicitly unresolved for in-semester scheduling; no rescheduling is inferred. Presentation sessions and exams stay outside lectures.
- Move accepted milestone fields into project decisions, leaving workload estimates and recommendations in analysis. Enter assignment design within Phase 5; do not change frozen curriculum or start Phase 6.

## 2026-09-28 — Phase 5 exam and reading clarifications

- Instructor explicitly confirmed keeping midterm 3 in Week 13, covering 9.2 and Weeks 10–12. LLM RL in Week 13 is excluded from this exam. Preserve Week 14 / through-Week-13 coverage only as the future-offering template.
- The 45% exam category is unchanged. Equal 15% weights are a recommendation; exact dates and durations are still unresolved. The instructor confirmed separate exam slots, preserving all frozen lecture minutes.
- Instructor chose an internal reading map and deferred student readings this semester. No reading-only exam requirement or required reading workload is introduced. Required prerequisite videos are unaffected.

## 2026-09-28 — Curriculum frozen; Phase 5 grading, project and reading work authorized

- Authority: explicit instructor request to freeze the reviewed curriculum and begin grading/project/reading work; assignment design will be addressed separately within Phase 5.
- Accept remaining role/status classifications and the audited baseline lecture sequence. Move those fields and sessions from the Phase 3 proposal into `decisions/topic_decisions.yaml`, preserving one authoritative copy. Masteries and content scope are unchanged.
- Record curriculum frozen following the Phase 4 consistency audit. Session times remain planning estimates; two video scopes retain their authorized checkpoints. This is not syllabus/design freeze.
- Preserve the 1,440 teaching + 19 additional administration allocation and 68-minute usable margin. Midterm placement must not silently consume the existing lecture budget; unresolved exam scheduling is Phase 5 assessment work.
- Adopt the instructor's 45% midterm, 35% project, 20% assignment categories. Project subweights are explicitly tentative; assignment aggregation and this-semester third-midterm scheduling need resolution.
- Record assignment LLM permission with disclosure/examples and the instructor's no-credit rule for one-/few-shot solution delegation. Operational criteria and assignment-comprehension exam items remain for assignment design; do not silently expand this into a project policy.
- Reading publication/exam policy remains under review. Prepare a book-first internal map using normalized evidence and existing references, without a broad current-paper search or adding required readings.

## 2026-09-28 — CQL clarified; Phase 3 closed and Phase 4 authorized

- Authority: instructor clarified Conservative Q-Learning and authorized starting Phase 4 if no handoff blocker remained. Scope/mastery review and pacing judgment were already accepted.
- Make the existing CQL entry discoverable by name; record its explicitly accepted Exposure role and explain mastery. Retain its five-minute Week 12.2 contrast within the existing allocation. This adds no topic time and does not introduce BCQ or safety-constrained Q-learning.
- Close Phase 3: major scope changes, masteries and video direction are reviewed; optional LSTD/IRL remain outside the base allocation. Enter Phase 4 consistency review.
- Generate the audit, topic view and preliminary lecture plan. Remaining role/status proposals and assessment paths stay in analysis pending formal adoption; no curriculum freeze or Phase 5 authorization is inferred.

## 2026-09-28 — Mastery review accepted; Q-learning exposure term being clarified

- Authority: instructor reviewed the masteries and found them in good shape, with latitude to fine-tune teaching according to pacing and student interest.
- Move the reviewed mastery fields from the working proposal into `decisions/topic_decisions.yaml`. Generated views now join accepted mastery with the remaining proposed classifications; do not maintain a second editable copy in analysis.
- Accepted mastery applies to the bounded scope of the existing groups, not every conceivable method under each topic ID. No new assignment or assessment design is accepted.
- The instructor also requested “constrained Q-learning” as Exposure. Conservative Q-Learning is already a five-minute exposure in the offline unit; Batch-Constrained Q-learning and safety/cost-constrained Q-learning are different possible readings of that term. A focused clarification is pending; no equivalence or additional time has been assumed.
- Existing live-time allocation remains unchanged until the intended method is identified. No Phase 4 work or freeze action.

## 2026-09-28 — Phase 3 pacing, video checkpoints and future-topic register

- Authority: instructor follow-up on outstanding Phase 3 tasks. Topic scope/mastery review is still pending; the instructor judges the tight timings doable.
- Keep the configured 0.85 advance-planning fraction. The generic 15% buffer is available during delivery when needed, with the corresponding loss of question/example/consolidation time. This supersedes the earlier analytical wording that treated the buffer as unavailable. The fraction and calendar arithmetic are unchanged; generic buffer cannot be counted twice.
- Accept thirty minutes for SAC within the five policy lectures, releasing ten minutes of contingency relative to the previous candidate. The ten-minute gradient-free/finite-difference history stays.
- Calibrate BC to a high-level motivation for distribution shift. The candidate's eight-minute BC segment is an implementation estimate, not a separately accepted minute commitment. IQL remains primary and CQL a brief contrast.
- Clarify LLM RL as exposure supported by video, sufficient to begin reading papers, not comprehensive coverage. Proposed mastery labels are updated for instructor review.
- Semi-freeze the two video scopes with Week 4 (plan search), Week 8 (verify search, consider policy supplement, plan LLM preparation), and Week 11 (verify LLM requirements) checkpoints. A policy supplement is considered at the checkpoint, not automatically assigned now. See `decisions/video_decisions.md`.
- Record early-MDP redistribution, trimming repeated n-step examples and extended questions/next-session recaps as pacing options, not automatic simultaneous time savings. Preserve one n-step worked target for GAE. Moving MDPs earlier only relieves Week 2 if the freed time also advances Bellman preparation.
- Create `analysis/future_topics.md` for deferred topics and tentative connections, including the possible future classical/theory and deep/LLM course split. This authorizes a reference register, not designing two courses or adding all listed topics to the current course.
- LSTD remains an explicit optional five-minute note. The possible five-minute IRL mention and optional diffusion-policy/VLA pointers are likewise not compulsory additions; the base plan does not charge them as if accepted. Selecting multiple mentions must use real time or identify displacement.
- No new accepted assignments/readings, source normalization, teaching artifacts, Phase 4 audit or freeze action.

## 2026-09-28 — Phase 3 first review: smaller changes accepted with refinements

- Authority: explicit instructor response accepting R1–R6/C1–C5 with the refinements below. This is partial curriculum acceptance, not curriculum freeze or Phase 3 completion.
- Accepted content scope is recorded in `decisions/topic_decisions.yaml`; accepted video scope is in `decisions/video_decisions.md`. Detailed allocation, proposed taxonomy classifications and assessment paths remain analysis. The empty topic-decision schema now records accepted scopes by normalized topic groups.
- R1/C1: preserve the foundational reductions/moves; eliminate backward-lambda mathematics entirely, retaining only an existence mention alongside forward lambda/GAE.
- R2/C2: five live policy-method lectures accepted. Retain a ten-minute, nonmathematical historical overview of gradient-free/finite-difference methods and expand SAC beyond the prior brief contrast. Exact SAC depth/allocation is conditional on a focused time-budget audit, not approval of unrestricted extra material.
- R3: accept approximation/instability depth and explicit embedded experimental-design teaching.
- R4/C3: one bandit lecture accepted; move selected general exploration concepts into learned-model teaching. Preserve the narrower search/model sequence.
- R5/C4: replace the proposed CQL-primary treatment with IQL-primary and a CQL mention. Emphasize the reasons for online optimism versus offline pessimism/support constraints.
- R6/C5: accept LLM transfer/synthesis with greater use of video preparation and somewhat greater live post-training depth. Transformer, autoregressive-model, pretraining and SFT background may be carried by video. Search preparation likewise uses video, assuming CS-level BFS/DFS knowledge. These replace the earlier analytical delivery recommendations, not earlier accepted video decisions.
- Other scope: accept a five-minute average-reward introduction and dispersed psychology/neuroscience connections within existing teaching, with no separate block. LSTD is an optional five-minute suggestion, not a required addition; the instructor explicitly allowed BC to suffice.
- Displacement: reallocate within the five policy lectures; retain SAC at a bounded mechanism level rather than a full derivation/implementation unit. Move model exploration into existing model teaching and reduce latent-model survey time; replace CQL detail with IQL; carry LLM prerequisites in the video. Exact reallocations are proposed and audited in analysis, not separately accepted minute commitments.
- Prerequisites: no backward-trace dependency; replay/targets/critic knowledge supports SAC. IQL needs a bounded expectile/advantage-weighted fitting bridge. Video preparation precedes search and LLM live units. Offline support restrictions must not be confused with a claim that IQL is itself a generic pessimistic lower bound.
- Calendar, 0.85 fraction, syllabus overhead, outside-class presentations, project requirement and no-mandatory-LLM-assignment constraint remain unchanged. No source evidence, Phase 4 audit, assignment design or teaching artifact is modified by this decision.

## 2026-09-28 — Teaching-time allowances clarified before Phase 3

- Accepted explicitly by the instructor after the Phase 2 review.
- Changed the usable-content fraction from 0.90 to 0.85; reserved 20 minutes in
  Week 1 for the syllabus overview; scheduled project presentations outside
  class hours. Current values are authoritative in `config/course.yaml`.
- Accounting convention: apply the content fraction to scheduled contact time,
  then deduct the syllabus overhead separately, preserving the full slack reserve.
- Capacity check at acceptance: 28 − 1 − 3 + 2 = 26 lectures, matching 13 × 2;
  26 × 70 × 0.85 − 20 = 1,527 content minutes. Week 1 has 99 content minutes;
  each other planned week has 119. Presentations consume no lecture minutes;
  their student workload remains for later assessment/workload design.
- No topics, learning outcomes or provisional milestone weeks were changed.
  Pedagogical feasibility and topic allocations remain Phase 3 work.

## 2026-09-28 — Assignment principles clarified during repository setup

- Accepted by the instructor in the repository sanity-check follow-up.
- Removed the detailed provisional assignment sequence from `decisions/course_principles.md`; the existing hypotheses remain in `config/provisional_plan.yaml`.
- Replaced that sequence with a high-level principle: assignments support relevant learning outcomes through practice and feedback and provide evidence of expected mastery.
- Rationale: keep principles at a high level and avoid maintaining the same provisional assignment sequence in two places.
- This clarification does not revise the planned topics, assignment hypotheses, delivery, or teaching-time allocation.
