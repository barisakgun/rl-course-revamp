# Deck decisions: policy gradients (sessions 7.1–7.2)

**Shared** deck decision file (`docs/lecture_workflow.md`). It holds outcomes only. Discussion and findings are in the
[shared review](../../analysis/lecture_suggestions/policy_gradients_review.md). The initial suggestions are historical
inputs:
- [Claude](../../analysis/lecture_suggestions/policy_gradients_claude.md);
- [ChatGPT](../../analysis/lecture_suggestions/policy_gradients_chatgpt.md).

**Scope:** sessions 7.1 `reinforce` (Policy-search history and REINFORCE) and 7.2 `baseline` (Sampled gradients,
baselines and critic motivation). Accepted teaching allocations, scope and mastery live in
`decisions/topic_decisions.yaml`.

**Status: DONE** (accepted by the instructor, 2026-11-26, D33). A later substantive change reopens the status.
- **Deck:** `course/lectures/week07/policy_gradients_claude.pptx`, SHA-256 `d7efc1a2be6e…` (notes updated by D35; accepted as `9a1b7874292e…`), 56 slides, 50 visible.
  - Hidden: I09–I11 (aliased gridworld, replaced by the corridor), D07b, B00 (divider), ADM (project checkpoint, 5 separate
    minutes).
  - **Session 7.1** = slides 1–31, targets 62.5 min; **7.2** = slides 32–55, targets 62 min (D30, D32). Allocations 59 and 54 + 5.
  - Slide 37 (brainstorm) stays visible with a 0-minute target; the instructor decides in class.
- **Text view:** `output/lectures/week07/policy_gradients_claude.md`; preview `output/lectures/week07/policy_gradients_claude_preview.png`
  (PowerPoint render of all 50 visible slides, 2026-11-26).
- **Open outside the deck:** D4's check of the Williams (1992) attribution and the REINFORCE acronym (I27, D07b notes); the
  γ^t convention for Midterm 2 (decided when the exam is created, D34); click reveals were not played in slideshow mode (the
  videos play, D35).
This is the deck's only current status record; other files point here.

## Accepted (instructor, 2026-11-21, after the initial suggestions, before the cross-review)

The instructor answered Claude's early choices E6, E8, E12 and the paper-check note.

- **D1. Discounting.** The slides keep the discount: the estimator is taught in its exact discounted form,
  Σ_t γ^t G_t ∇log π(A_t ∣ S_t, **θ**). A slide note says that most code drops the γ^t factor, and slides explain why
  that is acceptable.

- **D2. The finite-difference formula goes on the slides** (answer to E8), so that students remember the methods when
  they revisit the slides. The 10-minute allocation and `recognize` mastery are unchanged. This changes the accepted
  `policy_history` scope ("No mathematics or algorithms") in `decisions/topic_decisions.yaml`; recorded in
  `decisions/decision_log.md`. The CEM steps were added by D9.

- **D3. Notation** (recorded in `course/notation_guide.md`):
  - **log**, not ln, for the logarithm (more general): ∇log π(a ∣ s, **θ**);
  - **τ** for an episode (trajectory), with a note that context separates it from the Polyak rate τ (Week 6);
  - **μ(s, **θ**), σ(s, **θ**)** for the Gaussian policy's mean and standard deviation, treated
    the same way as τ (context, with a note): this μ is not the state distribution μ^π(s);
  - approved as proposed: h(s, a, **θ**) action preference; ĝ for a policy-gradient estimate; α_**θ**, α_**w** for
    the two step sizes; A^π(s, a) = q^π(s, a) − v^π(s); ℛ(a) for a single-state problem's expected reward; the word
    "score" for ∇log π, with the book's "eligibility vector" named once.

- **D4. Unverified facts stay marked; remind the instructor after the first render.** Facts from papers that are not in
  the local sources (Kohl and Stone 2004; Szita and Lőrincz 2006; Salimans et al. 2017; Williams 1992, including the
  REINFORCE acronym; Sutton et al. 2000) keep their "verify" notes. **After rendering, Claude reminds the instructor to
  check them.**

## Accepted (instructor, 2026-11-23, answers to Q1, Q3–Q8 and Q10 of the shared review)

- **D5. Worked examples (Q1).** The book's short corridor motivates stochastic policies and replaces the old aliased
  gridworld (old 8–10). ChatGPT's two-step fork, with the corrected critic of R01, carries every calculation in both
  sessions. No corridor critic.
- **D6. Reasons to learn a policy (Q3).** 2 extra minutes in 7.1 for the list promised in Week 6.
- **D7. Book Fig. 13.2 (Q7)** is used in 7.2's four-minute evaluation slide.
- **D8. Presentation of dropping γ^t (Q4; details D1).** A common, deliberate approximation: late decisions keep full
  weight, and γ inside the return shortens the credit horizon; fork values 0.5 (discounted gradient), 0.75 (γ^t dropped)
  and 1.0 (undiscounted gradient). The formal limits go in the notes.
- **D9. CEM steps on the slide (Q5)**, beside the finite-difference formula. Changes the `policy_history` scope again;
  logged.
- **D10. Symbols (Q6).** ε**u**_k for finite differences on the slide; ∇_**θ** where **θ** and **w** both appear; scalar
  θ for the fork's single preference. In `course/notation_guide.md`.
- **D11. Cuts (Q8, in part).** Old 54–58 (time scales, traces) and 60–63 (compatible approximation) are cut with no
  appendix. Old 43 (puck world) is open.
- **D12. Agreed items (Q10).** Accepted segment order; a one-decision check before the path derivation; the policy
  gradient theorem stated without the book's proof, **with a pointer to where the proof is** (Sutton and Barto §13.2, box
  on printed p. 325 / PDF p. 347); one update per episode with **θ** fixed; old 49–52 move to 8.1; two short psychology
  lines.

## Accepted (instructor, 2026-11-23, second answer)

- **D13. Gaussian score (Q2).** 2 minutes in 7.1.
- **D14. Puck world (Q8; old 43) is kept and gets class time**: the variable goal, the multi-dimensional action, and the
  learning curve, which shows that a seemingly simple problem can need a lot of training (tied to high variance). Extends
  D11.
- **D15. One deck for 7.1–7.2 (Q9).** Merging 8.1 into it may be decided later. File name `policy_gradients`.

- **D16. Pendulum in 7.1, puck world in 7.2** (third answer, same day; choice C18 of the shared review).
  - 7.1 opens with the pendulum (old 41) as an MDP and reuses it for the Gaussian policy and its score.
  - 7.2 uses puck world (old 43), about 4 minutes, at the start of the variance segment.
  - Slide targets estimated at 63 (7.1) and 58 + 5 administrative (7.2); planning allocations (59 and 54 + 5) unchanged.

- **D17. Puck world's actions** (fourth answer, same day; C21): show the published controller (four discrete thrusts,
  softmax), then ask how to redesign it for a freely adjustable two-axis force.

- **D18. D03 wording; the γ^t explanation is kept outside the slides** (instructor, 2026-11-23, after the first render).
  D03 reads "Suppose the weight on this score is positive" (K47). The explanation of dropping γ^t is recorded in
  `analysis/ideas_backlog.md` for later offerings.

## Accepted (instructor, 2026-11-24, redesign)

- **D19. Order of the example.** A small example (Start, High, Low; actions up and down; γ = 1 first) is introduced after
  finite differences and used after each idea: objective, one decision, score, episode probability, reward-to-go, theorem,
  REINFORCE, then the discount (D06) last. Slides E1–E8 (`policy_gradients_example_claude.yaml`, not maintained) replace
  D01, D02a–b, D04a–b, D05a–b and D08, which were removed by the instructor (2026-11-25; also D07a; D05b is kept as a visible slide).
- **D20. ln, not log, in policy-gradient material.** Supersedes D3's log.
- **D21. "Score" or "score function"** in titles and text; the other names stay on slide I22, after it.
- **D22. θ as a vector is bold italic** on slides: bold from the notation guide, italic because the guide left the slant open
  and the instructor asked for italic in that case. A single scalar parameter stays italic.
- **D23 (superseded by D26). 𝒯 and ℛ instead of ℳ** in the episode-probability equation; ℛ is in the return, not in the product.
- **D25. τ is a trajectory**, not necessarily a complete episode (its "no rewards" is superseded by D26). p for
  the probability of up is local to the example and stays out of the guide. E6b shows the full-return arithmetic.
- **D26. τ keeps the rewards, with ℳ** (instructor, 2026-11-25): Pr{τ ∣ **θ**} uses ℳ(s, a, r, s′) and G_0(τ) the rewards in τ.
  Supersedes D23 and the reward-free part of D25. Guide updated.
- **D27. The discount** (instructor, 2026-11-25: students may be confused when γ disappears): formulas keep γ throughout; the
  numbers use γ = 1 and say so; the last slide of the example uses γ = ½. The theorem slide is the start-state form,
  𝔼[Σ_t γ^t q^π ∇ln π], with the book's proof pointer; D06 writes ≈, not ∝. E6b shows its column expressions without 𝔼.
- **D28. 7.2 revised on the same example** (instructor, 2026-11-25): γ = 1, Start/High/Low. B01 (repeats E8) and the other
  first-render B-slides are replaced by C02b–C10; B02a and B06 stay, B06 after the learned baseline. Last year's 44, 46, 48 and 51
  supply steps, the book box, the critic and the TD-error derivation. Estimated 47 minutes plus 5 administrative.
- **D29. 7.1 trims so far** (instructor, 2026-11-25): I09–I11 hidden; the final timing decision waits until the deck is
  finished, and some of 7.1 may move to 7.2.
- **D24. Instructor-added slides are kept.** They may be fixed, with alternatives made for review where needed.

## Accepted (instructor, 2026-11-26, revised deck review)

- **D30. Week 7 timing and slide 48 fallback.** Count the five project minutes separately from teaching. The 62.5 and 62 teaching minutes fit. If time runs short on slide 48, work one trajectory through the baseline table and reveal the other cases for comparison.
- **D32. Session break after slide 31** (instructor, 2026-11-26). 7.1 ends when the trajectory gradient has been checked on the
  four episodes (E5c, slide 31). 7.2 opens with reward-to-go (E6a) and continues through the theorem, REINFORCE, the sampled
  update and the discount before the baseline material. Slide targets 62.5 and 62 minutes; the five project minutes are separate
  (D30). Recorded in `decisions/topic_decisions.yaml` and the decision log.
- **D33. Deck accepted as done** (instructor, 2026-11-26: "commit everything and close this week"). SHA-256 `9a1b7874292ec2e5727182092e48ddee433c13fe929c4709628ba297bf1dba2d`.
- **D31. Batch REINFORCE on slide 39.** Sum the weighted scores over the steps of each episode, then average those episode sums across the batch before updating the policy (R12).

## Accepted (instructor, 2026-11-26, after acceptance)

- **D34. γ^t convention outside the deck.** A3: the main path drops the outer γ^t (Σ_t G_t ∇ln π, as most code does), and the
  reference tests check both forms. Recorded in the A3 entry of `decisions/assignment_decisions.md`. Midterm 2: decided when the
  exam is created.
- **D35. D4 checks, in part.** Kohl and Stone (2004) is good enough for teaching (H01's verify note removed). Szita and Lőrincz
  and Salimans et al. are not discussed; the instructor points students to CMA-ES instead (I17's note). The videos play in
  slideshow mode. Notes-only change; deck SHA-256 after it `d7efc1a2be6e24edc30273a6ddb12189b9ae490f519273b3f19f88e49fb832f8` (status above).

## Open

D4: the Williams (1992) attribution and the REINFORCE acronym (notes of I27 and D07b) are not checked; Sutton et al. (2000)
appears in no note. Midterm 2's γ^t form (D34). Click reveals not played in slideshow mode. The Baxter et al. source check is
complete (shared review R07–R08).
