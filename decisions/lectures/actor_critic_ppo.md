# Deck decisions: actor–critic, GAE and PPO (sessions 8.1–8.2)

**Shared** deck decision file (`docs/lecture_workflow.md`). It holds outcomes only. Discussion and findings are in the
[shared review](../../analysis/lecture_suggestions/actor_critic_ppo_review.md). The initial suggestions are historical
inputs:
- [Claude](../../analysis/lecture_suggestions/actor_critic_ppo_claude.md);
- [ChatGPT, 8.1](../../analysis/lecture_suggestions/actor_gae_chatgpt.md) and [ChatGPT, 8.2](../../analysis/lecture_suggestions/ratios_chatgpt.md).

**Scope:** sessions 8.1 `actor_gae` (Actor-critic, forward lambda and GAE) and 8.2 `ratios` (Importance ratios, PPO and
entropy). Accepted teaching allocations, scope and mastery live in `decisions/topic_decisions.yaml`.

**Status: first render done (step 5), 2026-11-30; waiting for the instructor's review in PowerPoint.** [Shared render source](../../course/lectures/week08/actor_critic_ppo_content.md) (frozen at this render).
- **Deck:** `course/lectures/week08/actor_critic_ppo_claude.pptx`, SHA-256 `ac984e41f270…` (first render `6afa84d5e7f6…`; R11 edited for D10; ChatGPT's R22–R27 applied and equation pictures refreshed, 2026-11-30), 41 slides, all visible.
  - **Session 8.1** = slides 1–18 (A00–G05), targets 59 min. **8.2** = slides 19–38 (R00–EN04), targets 62 min (D7).
  - **Appendix** = slides 39–41 (K01–K03), 0 min, taught only if time allows (D8).
- **Text view:** `output/lectures/week08/actor_critic_ppo_claude.md`; preview `output/lectures/week08/actor_critic_ppo_claude_preview.png`
  (PowerPoint render of all 41 slides, 2026-11-30).
- **Render inputs (frozen, not maintained):** the content file above and Claude's YAML
  `course/lectures/week08/actor_critic_ppo_claude.yaml` (8.1) and `actor_critic_ppo_ratios_claude.yaml` (8.2 and the
  appendix). From now on the PPTX is the source.
- **R11 source check complete, 2026-11-30.** Appendix C confirms the line-search detail recorded under D7; the speaker note now cites it (R27).
- **Open outside the deck:** A3's "standardized reward" diagnostic (settled when A3 is drafted); Midterm 2's γ^t form
  (`policy_gradients` D34).

This is the deck's only current status record; other files point here.

## Accepted (instructor, 2026-11-29, after the mutual cross-review)

The instructor's words: "Accept all the agreed recommendations. Go with ChatGPTs suggestion on 1, yours on 2." Item 1 was
the regularized optimum; item 2 was the A2C/A3C slide.

- **D1. One deck `actor_critic_ppo`** for 8.1 and 8.2, in `course/lectures/week08/`, with a visible 8.2 divider (CR01).
  Each session has its own timed ending.

- **D2. The recommendations both AIs agreed on** in the shared review are accepted:
  - **Recorded episode (CR02, CR06, CR13, R15).**
    - 8.1 carries Week 7's recorded episode (slide 41): Start →down Low →up end.
    - Students run both learners' online updates at both steps from C10's poor critic (4, 0, 3), with α_**w** = ½ and
      α_**θ** = 0.1. The actor goes 0 → −0.05 → −0.10125, and the critic ends at (4.5, 0, 2.5).
    - A reveal repeats the episode from the values that are exact for the initial policy, (4, 3, 1): the actor goes
      0 → +0.05 → +0.09875. Week 7 E8's REINFORCE update on the same episode was −0.1.
    - After the poor-critic episode, at θ = 0 the first decision contributes −⅝ and the final decision +½, giving an expected episode update direction of −⅛. Claude's +¼ reveal (up–up) is
      retired.
    - The frozen policy and critic used for the n-step, λ and GAE comparison are kept separate from the online updates.
  - **A02 (CR13).** Claude's A02 becomes a one-line recall of C10 inside A01. Its time goes to the second online step
    and the exact-critic reveal.
  - **Update drift (CR03, R18).**
    - The fork's state-visit question stays. On the fork, the surrogate equals the true return; the notes say so.
    - It is followed by 3 minutes on the corridor: a line overlaid on Week 7 slide 12's return curve, on the per-episode
      return axis. The line is −12 + 8(p − ½); at p = 0.9 it predicts −8.8, while the true return is −24.44.
  - **KL defined (CR04).** One formula line and one number from High: ½ → 0.6 gives 0.0204, ½ → ¾ gives 0.1438.
  - **Importance sampling (CR09).**
    - The one live calculation is in High, with old p ½ and new p ¾. The weighted samples are 6 and 1, the mean is 3.5,
      and the variance is 6.25, against 0.75 on-policy.
    - The missing-action (support) case is shown separately.
    - A line on why one would reuse data comes first.
  - **Entropy (CR10, R20).**
    - The live comparison is p = 0.60 versus 0.65 at Start, with ε = 0.2. The clipped objective is 0.2 at both, and
      only the entropy bonus prefers one of them.
    - The bonus's objective is kept distinct from the regularized episode return.
  - **Natural gradient and TRPO (CR12).** One sentence on the step-size/KL slide; no picture. *Superseded by D7.*
  - **Backward view (CR07).** One spoken line (X01). The GAE recursion is called "compute from the end of the stored
    rollout".
  - **Corrections from both halves of the review** go into the first-render content: CR05 (with ChatGPT's correction),
    CR08, CR14 (γ^t shown once, then the per-step form) and R16–R21.
  - **Allocations.** 20/18/1/20 in 8.1 and 15/24/10/10 in 8.2 are unchanged.

- **D3. Regularized optimum (item 1: ChatGPT).** θ* = 2/β is an optional reveal or a speaker calculation, not a live
  exercise. When shown, it is labelled as optimizing the regularized episode return (R20).

- **D4. A2C/A3C and Q actor–critic (item 2: Claude, E8).** One 2-minute exposure slide in 8.1 (Claude A07), not
  assessed.

- **D5. Notation** (recorded in `course/notation_guide.md`):
  - **two symbols for the advantage estimates**: Â_{t:t+n} (n-step) and Â_t^λ (λ-weighted, GAE);
  - **formal KL notation**: D_KL(π_old(· ∣ s) ‖ π(· ∣ s, **θ**));
  - **ℋ for entropy**, "to be consistent with literature". The instructor is "happy to also just use H since students can
    differentiate it without the subscript";
  - **β for the entropy coefficient**, "since it will be obvious from the context";
  - **ε for the PPO clip range**, consistent with the literature (open item O4 resolved: ε keeps both meanings).

## Accepted (instructor, 2026-11-29, after the KL-penalty details)

- **D6. PPO's KL-penalty version: one line.** The instructor: "The clipping is an approximation of 'keeping KL close'. So
  we can get away with one line instead of state the paper's experiment. This also frees us from finding a new symbol."
  - The slide carries one line, in words, presenting clipping as a practical way of keeping the new policy's KL to the
    old one small.
  - No penalty formula, no coefficient symbol and no Table 1 results go on the slide.
  - The notes hold the facts: PPO §4's adaptive-penalty variant, and that clipping did better in the paper's benchmark.
    They also say that clipping does not bound the actual KL, as A3's grading note states.

## Accepted (instructor, 2026-11-29, natural gradient and TRPO)

- **D7. Natural-gradient motivation and a TRPO slide in 8.2** (replaces D2's one sentence). The instructor: "I like your
  4 minutes TRPO but we should add in 1 or 2 minutes of natural gradient motivation there as well with the original
  picture. We can move somethings to 8.2 if needed."
  - **Natural-gradient motivation, 1–2 minutes.** Old Deep PG PowerPoint slide 18, Picture 7 (PDF page 15; Peters and Schaal 2008, LQR: vanilla
    against natural gradient fields). The point: the same change in **θ** can be a small or a large change in the
    policy, so step size is measured in policy space.
  - **TRPO, about 4 minutes, stated rather than derived.**
    - The problem: maximize the surrogate subject to 𝔼_{s∼old}[D_KL(π_old(· ∣ s) ‖ π(· ∣ s, **θ**))] ≤ δ (TRPO paper
      eqs. 12–14).
    - To second order the KL is ½ Δ**θ**ᵀ F Δ**θ**, where F is the average outer product of the score. The step is
      along F⁻¹ĝ, scaled so that the KL equals δ.
    - TRPO uses conjugate gradient for the search direction and a line search on the batch, verified in [Appendix C of the arXiv paper](https://arxiv.org/pdf/1502.05477#page=14).
    - Fork check: F = ¼ at θ = 0. With δ = 0.02, Δθ = √(2δ/F) = 0.4, so p = 0.599 and the exact KL is 0.0199. PPO's
      clip edge for ε = 0.2 is at θ = ln 1.5 ≈ 0.405.
    - Notes: with one parameter, F only rescales the step; the change of direction is what the LQR picture shows.
  - **Order in the surrogate segment:** batch objective → corridor (drift) → how far is too far (old Deep PG 14) →
    natural-gradient picture → KL formula and number → TRPO with the fork check → D6's line (clipping as the practical
    approximation) → clipped objective → collection loop and replay.
  - **Scope.** Exposure only, not assessed, no derivation. `natural_policy_gradient` and
    `trust_region_policy_optimization` stay in `optional_extensions`, and the 8.2 feasibility note records the
    exception, as for DPG/DDPG/TD3 in 9.1. Accepted segment minutes are unchanged.
  - **Time (confirmed by the instructor, 2026-11-29: "Use your split"):**
    - The block grows from 4 to about 9 minutes, net +5.
    - Batch objective 6 → 5 and collection loop/replay 6 → 5.
    - The remaining 3 minutes come from the 63-minute delivery allowance, so 8.2's targets are about 62 and its buffer
      about 8. Fine for delivery; the planning estimate is unchanged. The allowance is used partly for an added topic, by
      the instructor's explicit choice.

## Accepted (instructor, 2026-11-29, KL direction and surrogate symbol)

- **D8. KL direction: an appendix at the end of the deck** (after 8.2; instructor, 2026-11-29: "Put it end of deck";
  first asked for the end of 8.1), "to be thought if time allows". It gets no planned minutes and is
  not assessed.
  - **Content,** from the shared review's KL-direction section:
    - TRPO and PPO put the old policy first. Kakade (2001) defines the natural gradient by the Fisher metric, with no KL.
    - Both directions share the second-order term ½ Δ**θ**ᵀ F Δ**θ**. In High: ½ → 0.6 gives 0.0204 against 0.0201;
      ½ → ¾ gives 0.144 against 0.131.
    - Old ‖ new can be estimated from the batch's own actions and saved probabilities.
    - Old ‖ new punishes dropping old actions; new ‖ old punishes moving onto actions the old policy rarely took.
    - Distillation: teacher ‖ student in policy distillation; the reverse direction in on-policy LLM distillation with
      RL (GKD). Week 13's direction is checked when that deck is prepared.
  - **Placement:** the end of the deck, so the appendix follows 8.2's KL definition.
- **D9. L^CLIP for the clipped surrogate and L for the unclipped surrogate** (Claude N6; instructor, 2026-11-29).

## Accepted (instructor, 2026-11-30, after the first render)

- **D10. Notation: F and δ_KL** ("F and δ_KL are fine"), recorded in `course/notation_guide.md`. F is the Fisher
  information matrix (R11, K01). TRPO's KL budget is δ_KL, because the bare δ clashed with the TD error δ_t, as the
  instructor noted. Applied to the deck: R11's constraint (≤ δ_KL), its fork line (δ_KL = 0.02) and its notes.
