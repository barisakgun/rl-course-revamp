# Actor–critic, GAE and PPO · first-render content

Shared · ChatGPT · 2026-11-29 · COMP 438/538 Introduction to Reinforcement Learning · Barış Akgün · Fall 2026

Freeze this input at the first render. The [deck decision record](../../../decisions/lectures/actor_critic_ppo.md) holds the current status and instructor choices D1–D9. [Shared review](../../../analysis/lecture_suggestions/actor_critic_ppo_review.md) · [Course notation](../../notation_guide.md)

## Renderer handoff

One deck, one live route and a visible 8.2 divider. Each heading gives a stable ID, slide title and time. Render the title alone from the heading. Put ID, time, provenance and speaker cues in the notes. “Show” specifies the screen or layout. “Reveal” supplies the student-facing answer after the question. Use native editable equations and tables. Label observed rewards, frozen predictions and updated predictions explicitly. The three appendix slides follow the live ending and stay visible in the PDF.

| Session | Delivery minutes by block | Total | Buffer in 70 min |
| --- | --- | ---: | ---: |
| 8.1 | Actor–critic 20 · forward mixture 18 · traces mention 1 · GAE 20 | 59 | 11 |
| 8.2 | Likelihood ratios 15 · surrogate and drift 27 · signed clipping 10 · entropy 10 | 62 | 8 |

Both planning allocations are 59. D7 authorizes three additional delivery minutes in 8.2. The 27-minute block uses 5 for the batch objective/fork, 3 for the corridor, 9 for step size through TRPO, 5 for the clipped objective and 5 for the collection loop/replay.

**Source keys.** Numbers count PowerPoint slides including hidden slides. P = [7 – Policy Space Methods](<../../../sources/current_course/7 - Policy Space Methods.pptx>), F = [4 – Model Free Prediction](<../../../sources/current_course/4 - Model Free Prediction.pptx>), C = [5 – Model Free Control](<../../../sources/current_course/5 - Model Free Control.pptx>), D = [9 – Deep PG](<../../../sources/current_course/9 - Deep PG.pptx>). W7 = [instructor’s saved Week 7 deck](../week07/policy_gradients_claude.pptx), fingerprint d7efc1a2be6e. Reuse the objects specified below. Replace inherited notes and notation with the given material. Use bold italic vector θ, scalar θ for the fork, ln for natural logarithms, and reward Rₜ₊₁.

## 8.1 · Learning from the critic

### A00 · Actor–critic, GAE and PPO · 0 min

Show the title and course identification above. Advance into A01 with the opening question.

### A01 · How should the critic learn from its mistake? · 2 min

Copy W7 41’s tree, keeping all state names, arrows and rewards. Highlight Start → **down** (+2) → Low → **up** (+2) → End. Show \(p=\pi(\mathrm{up}\mid s,\theta)=\tfrac12,\ \theta=0,\ \gamma=1\).

| State | Start | High | Low |
| --- | ---: | ---: | ---: |
| Value under the initial policy | 4 | 3 | 1 |
| Critic prediction | 4 | 0 | 3 |

“Last week the expected actor direction changed from +1 to −¼. Which prediction made down look attractive?” Reveal “Down leads to Low, valued at 3. Up leads to High, valued at 0.”

**Notes.** Recall W7 55 in one line: the first decision contributes [v̂(High) − v̂(Low)]/4 and the second +½. W7 54 already established the exact-critic conditional-mean identity. The shared softmax scores are 1−p for up and −p for down.

### A03 · One transition gives both learners a signal · 3 min

Copy P49’s actor–critic diagram. Label the actor output “sample an action” and the critic feedback “TD error”. Reuse the residual from W7 54:
\[
U_t=R_{t+1}+\gamma\hat v(S_{t+1},\mathbf w),\qquad
\delta_t=U_t-\hat v(S_t,\mathbf w).
\]
“Critic: move the current state prediction toward the target. Actor: weight the sampled action’s score by the residual.” Ask which state prediction gets updated.

**Notes.** Save the residual before either learner changes. Hold the bootstrap target fixed in the critic semi-gradient step. Use zero successor value at a true terminal.

### A04 · One-step actor–critic · 3 min

Adapt P52’s loop and the book §13.5 box (printed p. 332). Replace the old A2C heading. Show:

1. Sample \(A_t\) from \(\pi(\cdot\mid S_t,\boldsymbol\theta)\). Observe \(R_{t+1},S_{t+1}\).
2. Compute and save \(\delta_t\).
3. \(\mathbf w\leftarrow\mathbf w+\alpha_{\mathbf w}\delta_t\nabla\hat v(S_t,\mathbf w)\).
4. \(\boldsymbol\theta\leftarrow\boldsymbol\theta+\alpha_{\boldsymbol\theta}\gamma^t\delta_t\nabla_{\boldsymbol\theta}\ln\pi(A_t\mid S_t,\boldsymbol\theta)\).

**Notes.** The actor treats the saved residual as a number. γᵗ corresponds to the start-state objective in Week 7. Subsequently use the per-step score weight for practical rollout estimates, as on A3’s main path. The discount inside targets and residuals remains. In the fork γ = 1.

### A05 · Your turn: update Start and the policy · 4 min

Show the highlighted Start →down Low transition and initial predictions (4, 0, 3). “One value weight per state. Critic step size ½. Actor step size 0.1. Calculate the target, residual and both updates.”

Reveal:
\[
U_0=2+3=5,\quad\delta_0=5-4=+1,\quad
\hat v(\mathrm{Start})\leftarrow4+\tfrac12(+1)=4.5 .
\]
\[
\text{score(down)}=-0.5,\qquad\theta\leftarrow0+0.1(+1)(-0.5)=-0.05.
\]

**Notes.** Give students time before revealing either line. A positive residual reinforces down by decreasing the shared preference for up. The true advantage of down at Start was −1. High and Low retain their original predictions.

### A06 · Now update Low and the policy · 4 min

Show Low →up End with reward 2 and updated θ = −0.05. “Which score do we use at the second step?” Reveal:
\[
p=\frac{e^{-0.05}}{1+e^{-0.05}}\simeq0.48750,\qquad \text{score(up)}=1-p\simeq0.51250 .
\]
\[
U_1=2,\quad\delta_1=2-3=-1,\quad
\hat v(\mathrm{Low})\leftarrow2.5,\qquad
\theta\leftarrow-0.05+0.1(-1)(0.51250)\simeq-0.10125 .
\]

**Notes.** Students calculate both updates again. The three value weights now read (4.5, 0, 2.5). The next Start/down target has fallen from 5 to 4.5.

### A06b · What did one episode repair? · 2 min

Show “Same actions and rewards. Final actor preference.” Reveal:

| Update | Initial values (Start, High, Low) | Actor preference θ |
| --- | --- | --- |
| W7 REINFORCE | Reward-to-go | 0 → −0.10000 |
| Online actor–critic | (4, 0, 3) | 0 → −0.05000 → −0.10125 |
| Online actor–critic | (4, 3, 1) | 0 → +0.05000 → +0.09875 |

“Retest the learned critic (4.5, 0, 2.5) at θ = 0.” Reveal “Expected direction: −⅝ from Start, +½ from the final decision, **−⅛ total**.”

**Notes.** The last row starts exact for the initial policy. Its residuals are −1 and +1, and its second score is 1−0.51250. REINFORCE held θ fixed until the episode ended. The retest fixes the learned predictions and averages all four possible episodes. Updating Low helped; High still needs data.

### A07 · Other ways to organize actor–critic · 2 min

Use P50 and D34 for three rows:

| Method | How it supplies the update |
| --- | --- |
| Q actor–critic | Learn \(\hat q(s,a,\mathbf w)\) and weight the actor’s score by the sampled action value. |
| A2C | Combine short rollouts from parallel environments in a synchronous advantage actor–critic update. |
| A3C | Workers collect experience and apply actor–critic updates asynchronously. |

**Notes.** Exposure only. Networks may share early layers. Use D34’s worker picture only for the asynchronous row. Return to the single stored episode for the next calculation. [Mnih et al.](https://proceedings.mlr.press/v48/mniha16.html) · [PPO §6.2 on synchronous A2C](https://arxiv.org/pdf/1707.06347)

### M01 · How long should we wait before predicting the rest? · 4 min

Show W7 41’s down–up path and a fresh strip: “Recorded episode · frozen θ = 0 · frozen critic (4, 0, 3)”. Keep this strip through G04. Use F43’s cut-point idea with the fork and the course reward indices.

| From Start | Observed rewards | Bootstrap | Target |
| --- | --- | --- | ---: |
| Stop at Low | 2 | v̂(Low) = 3 | 5 |
| Continue to End | 2, 2 | 0 | 4 |

“Which number changed when we waited one more step?” Reveal “The observed second reward 2 replaces the prediction 3.”

**Notes.** Reset explicitly after the online demonstration. Both estimates address the same first action. Keep γ symbolic in the general equations.

### M02 · Center each return on the current prediction · 4 min

Adapt D34’s multi-step advantage line:
\[
\hat A_{t:t+n}=G_{t:t+n}-\hat v(S_t,\mathbf w).
\]
“Calculate the two weights on the score of down.” Reveal
\[
\hat A_{0:1}=5-4=+1,\qquad\hat A_{0:2}=4-4=0.
\]
“At Low, the terminal reward gives \(2-3=-1\).”

**Notes.** The n-step target sums discounted observed rewards through the cut and adds the discounted prediction at the cut. At a terminal the bootstrap is zero. The full-episode centered return uses the starting prediction as a baseline.

### M03 · Give each possible cut a weight · 5 min

Copy F47’s finite-mixture equation structure and F48’s weight diagram. Give the terminal bar its own label. Display:
\[
G_t^\lambda=(1-\lambda)\sum_{n=1}^{T-t-1}\lambda^{n-1}G_{t:t+n}+\lambda^{T-t-1}G_t .
\]
“At each cut, keep a fraction \(1-\lambda\) and pass on the rest. The final return gets the remaining weight.” Ask for the weights with three rewards remaining at λ = ½. Reveal “½, ¼, ¼.” For the two-reward fork reveal \(1-\lambda,\lambda\).

**Notes.** Retrieve Week 3.2’s finite mixture. Ask where the leftover mass goes. At λ = 0 use the first cut, at λ = 1 the final return. With one reward left the terminal weight is one.

### M04 · Work the mixture on the recorded episode · 5 min

“Use λ = ½. Calculate the critic target and the actor weight at each state.” Reveal:
\[
G_0^\lambda=\tfrac12(5)+\tfrac12(4)=4.5,\qquad\hat A_0^\lambda=4.5-4=+0.5 .
\]
\[
G_1^\lambda=2,\qquad\hat A_1^\lambda=2-3=-1 .
\]
“Mix the centered returns at Start: ½(+1) + ½(0) = +0.5.”

**Notes.** Ask why centering before or after averaging agrees. Each term subtracts the same current prediction and the weights sum to one. Save the answers for G03.

### X01 · Assigning credit to earlier visits · 1 min

Hold M04’s diagram and table. **Notes, spoken only.** “There is also a backward view: eligibility traces assign a newly observed prediction error to earlier visits.”

### G01 · Why does the intermediate prediction cancel? · 5 min

Show a two-transition strip, coloring both occurrences of the intermediate prediction alike. Ask students to add:
\[
\begin{aligned}
\delta_t&=R_{t+1}+\gamma\hat v(S_{t+1},\mathbf w)-\hat v(S_t,\mathbf w),\\
\gamma\delta_{t+1}&=\gamma R_{t+2}+\gamma^2\hat v(S_{t+2},\mathbf w)-\gamma\hat v(S_{t+1},\mathbf w).
\end{aligned}
\]
Reveal \(\hat A_{t:t+2}=\delta_t+\gamma\delta_{t+1}\), then \(\hat A_{t:t+n}=\sum_{k=0}^{n-1}\gamma^k\delta_{t+k}\).

**Notes.** Use a single frozen critic. Each additional residual cancels one internal prediction and extends the observed reward sequence by one step.

### G02 · Which residuals survive the mixture? · 4 min

First reveal the two-step case:
\[
(1-\lambda)\delta_t+\lambda(\delta_t+\gamma\delta_{t+1})=\delta_t+\gamma\lambda\delta_{t+1}.
\]
“All cuts contain the first residual. A fraction λ of the weight reaches the next one. A fraction λ² reaches the one after that.” Reveal **generalized advantage estimation (GAE)**:
\[
\hat A_t^\lambda=G_t^\lambda-\hat v(S_t,\mathbf w)=\sum_{k=0}^{T-t-1}(\gamma\lambda)^k\delta_{t+k}.
\]

**Notes.** At offset k the weight of cuts containing that residual totals λᵏ, including the terminal remainder. Its discount is γᵏ. At λ = 0 read off the one-step residual. At λ = 1 read off the full return minus the current prediction for a completed episode. [GAE §3](https://arxiv.org/pdf/1506.02438)

### G03 · Compute from the end of the stored rollout · 4 min

Display \(\hat A_t^\lambda=\delta_t+\gamma\lambda\hat A_{t+1}^\lambda\). “Down–up, frozen critic, λ = ½. Start at the last transition. Check against the forward mixture.”

| Transition | δₜ | Calculation from the end | Âₜ^λ |
| --- | ---: | --- | ---: |
| Low → End | −1 | −1 + ½(0) | −1 |
| Start → Low | +1 | +1 + ½(−1) | +½ |

**Notes.** Reveal after students calculate both rows. Add the frozen values to recover targets 2 and 4.5. This reverse pass uses stored transitions. At a true terminal set the successor prediction to zero. At a collection cutoff in a continuing episode, bootstrap the final residual from the last observed successor. End the residual sum at the boundary and keep consecutive episodes separate. A3 uses a short sequence of this type.

### G04 · One recording and the average over recordings · 5 min

“Weight each score on down–up.” Reveal \((+\tfrac12)(-\tfrac12)+(-1)(+\tfrac12)=-\tfrac34\). “Does the mean over the four possible episodes move the same way?” Reveal:

| λ | Expected actor direction, poor critic | Expected actor direction, exact critic |
| ---: | ---: | ---: |
| 0 | −¼ | +1 |
| ½ | +⅜ | +1 |
| 1 | +1 | +1 |

**Notes.** At Start the mixed estimate still uses the poor successor prediction. At Low the sampled contribution is −½; under the exact value it would be +½. The baseline error adds −1 for up and +1 for down, canceling in the conditional mean. At λ = ½ the four poor-critic episode sums in up–up, up–down, down–up, down–down order are 2, −1½, −¾, +1¾. Their mean is +⅜. If time is tight, reveal the mean after the class computes the recorded path. At λ = 0, ½, 1 the poor-critic variances are 1.69, 2.33, 3.13 on this fork. The exact-critic variances are 0, 0.0625, 0.25. Later rewards reduce reliance on the poor successor here and add sampling noise.

### G05 · What do we keep from a rollout? · 2 min

Show “Collect states, actions and rewards → evaluate the critic → compute residuals and advantages → update actor and critic.” Label the actor input **score × advantage**, the critic target **frozen prediction + advantage**. Ask “What would we need to know about a sampled action to use this rollout for another actor step?”

**Notes.** Save the probability the collecting policy assigned to the observed action. The actor’s first update changes that probability. Stop session 8.1 here.

## 8.2 · Importance ratios, PPO and entropy

### R00 · Importance ratios, PPO and entropy · 0 min

Visible session divider. Show “From estimating which actions helped to deciding how far the policy should move.”

### R01 · Could we use our rollout again? · 2 min

Reuse D13’s interaction-cost question. “We collected one batch, computed an advantage for each action and took one policy step. Another environment interaction costs time. Can we take another optimization step on these actions?” Show “The saved action probability came from the collecting policy. The current policy may give that action a different probability.”

**Notes.** Retrieve W7’s distinction between episode count and interaction cost. Set up an exact question at one observed state before asking what carries over to an entire rollout.

### R02 · Estimate a new policy’s average in High · 5 min

Use the High branch from W7 41. Draw the old and new action probabilities beside the same rewards. Ask students to supply the last two columns before revealing them.

| Action | Reward | Old probability | New probability | New / old | Weighted observation |
| --- | ---: | ---: | ---: | ---: | ---: |
| Up | 4 | ½ | ¾ | 1.5 | 6 |
| Down | 2 | ½ | ¼ | 0.5 | 1 |

Show “Old-sample average in expectation: ½(6) + ½(1) = **3.5**. Direct new-policy average: ¾(4) + ¼(2) = **3.5**.”

**Notes.** C34 and D11 supply the target/behavior question. The old unweighted mean is 3. Multiplying each old action probability by new/old converts it to the new probability. Distinguish probabilities supplied by a policy from counts in a short observed batch.

### R03 · What does reweighting cost? · 5 min

Reuse C39’s support question. Show the High calculation side by side:

| Sampling rule | Possible observations | Mean | Single-draw variance |
| --- | --- | ---: | ---: |
| Sample directly from new | 4 or 2 | 3.5 | 0.75 |
| Sample from old and weight | 6 or 1 | 3.5 | 6.25 |

Separate reveal: “Suppose the old policy always chose up. Which part of the new average is missing?” Answer: “¼ × reward for down. No down outcome appears in the batch.”

**Notes.** Show the variance calculation if needed: ½(6−3.5)² + ½(1−3.5)² = 6.25. Direct sampling uses probabilities ¾ and ¼. A rarely sampled action with a large target probability has a large ratio. If target probability is positive and behavior probability is zero, action reweighting cannot recover that contribution from data. C37’s trajectory product explains in words why ratios over many decisions can amplify variability. Week 5’s sampled Baird panel used this kind of action reweighting.

### R04 · Why did one-step Q-learning need no ratio? · 3 min

Reuse C41’s target with the Week 4 notation. Display \(R_{t+1}+\gamma\max_{a'}Q(S_{t+1},a')\). “Who supplies the first action? Who chooses the next action for the target?”

Reveal “We update the visited pair \((S_t,A_t)\). The environment supplies the reward and successor. The learner computes the maximum over next actions.”

**Notes.** Given the visited pair, this samples the optimality backup of the current Q. Behavior still determines coverage. On-policy SARSA samples its own next action. An off-policy correction may enter when using a behavior-sampled next action to estimate an expectation under another policy.

### R05 · A batch objective for changing action probabilities · 3 min

Adapt D11 and D23. Label numerator “candidate” and denominator “saved when collecting”.
\[
\rho_t(\boldsymbol\theta)=
\frac{\pi(A_t\mid S_t,\boldsymbol\theta)}{\pi_{\rm old}(A_t\mid S_t)},\qquad
L(\boldsymbol\theta)=\mathbb E_{\rm old}[\rho_t(\boldsymbol\theta)\hat A_t].
\]
“Compute one term per recorded decision and average. At the collecting policy, every ratio is 1. What does its derivative give?” Reveal “The score of the sampled action.”

**Notes.** \(\nabla\rho_t=\rho_t\nabla\ln\pi\). At the old parameters this reproduces the **sampled** advantage-weighted score direction. Critic error can bias it even there. Freeze advantages, rollouts and denominator during actor optimization. The expectation here is a practical per-step mean. The next graph uses expected episode return.

### R06 · Which states did the batch visit? · 2 min

Show the fork’s first split. “Change up probability from 0.50 to 0.65. In a fresh batch, what fraction of episodes would visit High? What fraction visited High in the batch we kept?” Reveal “65% in expectation under the new policy; 50% under the old policy.”

**Notes.** The ratio changes relative action weights at each saved state. It cannot create the new state visits. In this symmetric fork all states have identical old advantages +1/−1. With exact advantages, adding the old return to the old-visits **episode-sum** surrogate reproduces the true return for every p. Use the corridor to show why the approximation can matter elsewhere.

### R07 · The corridor exposes update drift · 3 min

Reuse W7 12’s corridor drawing and start-return curve (Sutton & Barto, Example 13.1). Overlay a dashed line labeled **old-policy surrogate on the episode-return scale**. Horizontal axis: probability of right. Vertical axis: expected return from Start per episode. Mark the shared old point (0.50, −12). Ask “The line favors 0.90. Where does the actual return go?” Reveal both points at 0.90: **−8.80 predicted**, **−24.44 actual**.

**Render.** Plot on a common axis with room above −8.8. If the W7 crop hides the upper point, redraw its curve on p = 0.15…0.90 using \(2(p-2)/[p(1-p)]\); preserve the corridor and credit. The overlay is \(-12+8(p-0.5)\). Use ticks at 0.5 and 0.9.

**Notes.** Students read the graph. At p = ½ the expected state visits per episode are 6, 4 and 2. To put the exact-old-advantage gain on this axis, multiply the old per-step mean by 12 and add the old return −12. The exact performance difference can keep old advantages if weighted with **new** visits. Fixing the visits to the old ones produces this tangent; the new policy spends longer cycling. The original optimum is near p = 0.586. [TRPO §2](https://arxiv.org/pdf/1502.05477)

### R08 · How far did the policy move? · 1 min

Use D14’s ridge photo. “A large policy change can lower return. The next batch will then come from the policy we just chose. How should we measure the size of the step?”

**Notes.** Leave the question open for the original LQR picture. The point is the size of the induced change in behavior.

### R09 · Natural gradient measures steps in policy space · 2 min

Copy the **complete two-panel LQR field**, D18 **Picture 7** (PDF page 15). Preserve both axes, arrow fields, ellipses and panel labels. Use this once; Picture 10 is a duplicate crop. Show “Vanilla gradient measures steps in parameter coordinates. Natural gradient accounts for how strongly those coordinates change the action distribution.”

**Notes.** Point to corresponding locations. A change in controller gain and a change in action spread can have different effects on the policy. The Fisher metric rescales and can redirect the update. No derivation or assessment. Source figure credited on the original slide to Peters and Schaal; retain the original figure credit. [Kakade, A Natural Policy Gradient](https://proceedings.neurips.cc/paper/2001/file/4b86abe48d358ecf194c56c69108433e-Paper.pdf)

### R10 · Measure the change at a sampled state · 2 min

Show old→candidate in High. Display
\[
D_{\rm KL}\big(\pi_{\rm old}(\cdot\mid s)\,\|\,\pi(\cdot\mid s,\boldsymbol\theta)\big)
=\sum_a\pi_{\rm old}(a\mid s)\ln\frac{\pi_{\rm old}(a\mid s)}{\pi(a\mid s,\boldsymbol\theta)}.
\]
Reveal “Up probability ½ → 0.60: ½ ln(0.5/0.6) + ½ ln(0.5/0.4) = **0.0204** nats. For ½ → 0.75: **0.1438** nats.”

**Notes.** The weights in the sum come from the collector. Average across sampled states to describe drift. A3’s approximate KL is estimated from rollout data. A larger KL indicates more distribution change by this measure. Use natural logarithms.

### R11 · TRPO sets a budget for mean policy change · 4 min

Use D23–24’s constrained-objective layout. Replace inherited KL order. Three successive builds:

1. \(\displaystyle\max_{\boldsymbol\theta} L(\boldsymbol\theta)\quad\text{subject to}\quad
\mathbb E_{s\sim{\rm old}}[D_{\rm KL}(\pi_{\rm old}(\cdot\mid s)\,\|\,\pi(\cdot\mid s,\boldsymbol\theta))]\le\delta.\)
2. “Local KL cost \(\simeq\tfrac12\Delta\boldsymbol\theta^\top F\Delta\boldsymbol\theta\). Step along \(F^{-1}\hat{\mathbf g}\), scaled to the budget.” Caption: “F is the average outer product of the old-policy score.”
3. “Fork, θ = 0: \(F=\tfrac14,\ \delta=0.02\). Positive step \(\Delta\theta=\sqrt{2(0.02)/(1/4)}=0.4\). New up probability **0.599**. Exact KL **0.0199**.”

**Notes.** State the method, skip the proof. Both scores have squared magnitude ¼ in the fork. The scale uses the quadratic approximation. TRPO computes the direction with conjugate gradient and uses a line search on the batch to improve the surrogate while satisfying the measured mean-KL constraint. In one parameter F can only rescale; D18 shows a direction change in two parameters. Compare the step with PPO’s clip edge on R12. δ here denotes the KL budget; δₜ in 8.1 was a TD error. [TRPO §§4–5 and Appendix C](https://arxiv.org/pdf/1502.05477)

### R12 · PPO changes the incentive to move farther · 5 min

Show D6’s one-line transition: **“Clipping is a practical way to keep the new policy’s KL to the collecting policy small.”** Reuse D29’s native min/clip equation, replacing r by ρₜ and the objective by
\[
L^{\rm CLIP}(\boldsymbol\theta)=\mathbb E_{\rm old}\!\left[
\min\!\left(\rho_t(\boldsymbol\theta)\hat A_t,\,
\operatorname{clip}(\rho_t(\boldsymbol\theta),1-\varepsilon,1+\varepsilon)\hat A_t\right)\right].
\]
Show D30’s positive- and negative-advantage plots in sequence. “With ε = 0.2 and old up probability ½, the upper edge is \(p=0.6,\ \theta=\ln(1.5)\simeq0.405\).”

**Notes.** The upper edge is close to R11’s 0.4 for this example and these settings. Clipping changes the surrogate and imposes no hard bound on the actual KL or probability ratio. The min selects the smaller signed objective. PPO §4 also tested an adaptive KL penalty; the clipped variant performed better in that paper’s benchmark. Reserve the signed calculations for C01. [PPO §§3–4](https://arxiv.org/pdf/1707.06347)

### R13 · PPO trains on the latest collection · 5 min

Replace D29’s algorithm footer with an editable loop:

1. Run the collecting policy. Save states, sampled actions, rewards and old action probabilities.
2. From the rollout, compute and save GAE advantages and critic targets.
3. Take several minibatch steps on this batch. Recompute candidate action probabilities, optimize the clipped actor objective, and fit the critic to the saved targets.
4. Collect a new batch with the updated policy.

Ask “Which probability changes in step 3?” Reveal “The numerator. The saved probability in the denominator stays fixed.”

**Notes.** DQN repeatedly samples a replay buffer containing data from many older policies. PPO reuses the latest collection for a limited number of epochs. Older collections can have severe state mismatch, poor support and high-variance action ratios. The next exercise explains what the clip fraction actually counts. [PPO algorithm 1](https://arxiv.org/pdf/1707.06347)

### C01 · Your turn: which branch wins? · 6 min

With ε = 0.2, give only the first two columns. Ask for both products, the minimum and the slope of that term with respect to the ratio. Reveal row by row.

| Advantage | Ratio | Raw | Clipped product | Minimum | Slope |
| ---: | ---: | ---: | ---: | ---: | ---: |
| +2 | 1.5 | 3 | 2.4 | 2.4 | 0 |
| +2 | 0.5 | 1 | 1.6 | 1 | +2 |
| −2 | 0.5 | −1 | −1.6 | −1.6 | 0 |
| −2 | 1.5 | −3 | −2.4 | −3 | −2 |

**Notes.** Let students finish one negative row before showing the answer. A negative advantage favors reducing that action’s probability. On the wrong side the term retains its slope. If time tightens, work both negative cases, then reveal their positive counterparts.

### C02 · What does clip fraction count? · 4 min

“For a minibatch containing exactly the four rows above, how many ratios are outside [0.8, 1.2]? How many sampled actor terms are flat?” Reveal **4/4 outside; 2/4 flat**. Then ask “Can an action’s ratio pass 1.2?” Reveal “A step can overshoot. Other terms can still move shared policy parameters.”

**Notes.** This is a constructed minibatch; the four rows need not represent a balanced exact-advantage fork. Distinguish the derivative of a single clipped actor term from the gradient of the overall loss. Entropy and shared-network value gradients can also contribute. In A3 read ratio, clip fraction and approximate KL alongside return. None establishes improvement by itself.

### EN01 · What happens to a rarely chosen action? · 2 min

“Fork policy at p = 0.99: in 100 decisions, about 99 up and 1 down. What evidence will the actor collect about down?” Reveal “Up score 1−p = 0.01. Down score −p = −0.99. Opportunities to learn about down are rare.”

**Notes.** A finite softmax still samples either action with positive probability. As the policy concentrates here the expected gradient 4p(1−p) shrinks. Introduce entropy as a way to attach a value to keeping alternatives available.

### EN02 · Entropy measures the spread of the action probabilities · 3 min

“Two unchanged policies both give likelihood ratios of one. Which is harder to predict?” Show (½, ½) and (0.9, 0.1). Reveal
\[
\mathcal H(\pi(\cdot\mid s,\boldsymbol\theta))
=-\sum_a\pi(a\mid s,\boldsymbol\theta)\ln\pi(a\mid s,\boldsymbol\theta).
\]
“Uniform binary policy: **0.693** nats. The 90/10 policy: **0.325** nats.”

**Notes.** Entropy is the expected surprise under the current policy at a state. A deterministic discrete policy has zero entropy. KL compares two distributions; entropy answers a question about one distribution.

### EN03 · The entropy bonus breaks a tie · 4 min

Display the actor objective
\[
L^{\rm CLIP}(\boldsymbol\theta)+\beta\,\mathbb E_{s\sim{\rm old}}\!\left[\mathcal H(\pi(\cdot\mid s,\boldsymbol\theta))\right].
\]
“Start, old up probability ½, exact advantages +1 and −1, ε = 0.2. Which candidate does a positive entropy bonus prefer?” Reveal:

| Candidate up probability | Clipped actor objective | Entropy |
| ---: | ---: | ---: |
| 0.60 | 0.20 | 0.673 |
| 0.65 | 0.20 | 0.647 |

“Both saturate the same two favorable terms. The bonus prefers 0.60.”

**Notes.** At 0.65 the ratios are 1.3 and 0.7. Average the signed terms 1.2 and −0.8 under the balanced old policy to get 0.2. PPO’s bonus uses current-policy entropy on saved states. **Optional speaker calculation only, optimizing the regularized episode return:** two decisions per fork episode give \(2+4p+2\beta\mathcal H(p)\). Its derivative in θ is \((4-2\beta\theta)p(1-p)\), so θ* = 2/β for β > 0. At β = 1 the return optimum is p ≈ 0.881. For the one fixed clipped batch plus mean entropy above, the optimum is 0.60 at β = 1. Keep the objective names attached to the numbers. [PPO §5 eq. 9](https://arxiv.org/pdf/1707.06347)

### EN04 · Read the update alongside the return · 1 min

Show “A3: compare two clip ranges. Inspect return, action ratios, clip fraction, approximate KL and entropy.” Ask “Which quantity compares policies, and which measures spread within a policy?” Reveal “KL compares collector and candidate. Entropy measures the candidate’s action spread.” End on “Next: how SAC puts entropy into the return and learns from replay.”

**Notes.** Do not presume a particular reward-normalization or approximate-KL implementation for A3. This is the timed session ending. Continue into the appendix only if time permits.

## Appendix · KL direction (optional, after 8.2)

### K01 · Which policy goes first? · 0 min

Show the two directions at High, using old up probability ½.

| Candidate up probability | Old ‖ new | New ‖ old |
| ---: | ---: | ---: |
| 0.60 | 0.0204 | 0.0201 |
| 0.75 | 0.1438 | 0.1308 |

“The two directions have the same local quadratic term: \(\tfrac12\Delta\boldsymbol\theta^\top F\Delta\boldsymbol\theta\).” Caption “Kakade’s natural gradient uses the Fisher metric. TRPO’s practical KL constraint and PPO’s KL-penalty variant use old first.”

**Notes.** At the old policy both values and first derivatives are zero. For small smooth policy changes with shared support, the leading terms agree. Kakade defines the geometry directly using F. PPO-Clip uses a probability ratio; the direction in the caption refers to the penalty variant. [Kakade](https://proceedings.neurips.cc/paper/2001/file/4b86abe48d358ecf194c56c69108433e-Paper.pdf) · [TRPO](https://arxiv.org/pdf/1502.05477) · [PPO §4](https://arxiv.org/pdf/1707.06347)

### K02 · Whose actions supply the average? · 0 min

Show “Old ‖ new: average \(\ln\pi_{\rm old}(a\mid s)-\ln\pi(a\mid s,\boldsymbol\theta)\) for actions drawn by the collector. Its saved probabilities give the first term.” Then:
- **Old ‖ new** strongly penalizes dropping probability on actions the old policy used.
- **New ‖ old** strongly penalizes putting probability on actions the old policy rarely used.

**Notes.** Reverse KL weights the sum by the new distribution. It can be calculated exactly by enumeration where feasible, by sampling from the new distribution, or by valid importance reweighting with support. Old samples directly provide the forward expectation in the slide. The finite batch log-ratio average can fluctuate.

### K03 · KL direction in distillation · 0 min

Show:

| Setting | Example divergence |
| --- | --- |
| Policy distillation | Teacher ‖ student. Weight discrepancies by the teacher’s action probabilities. |
| On-policy language-model distillation combined with RL | Student ‖ teacher is a reverse-KL choice. Weight discrepancies by the student’s token probabilities at a visited prefix. |

**Notes.** The policy generating prefixes and the direction used at each prefix are separate decisions. Rusu et al. §3.2 distill a teacher distribution into the student. Agarwal et al. consider several divergences in GKD and discuss reverse KL or skewed Jensen–Shannon divergence for the RL combination. Leave Week 13’s particular objective and reference policy to that deck. [Policy Distillation](https://arxiv.org/pdf/1511.06295) · [GKD](https://arxiv.org/pdf/2306.13649)
