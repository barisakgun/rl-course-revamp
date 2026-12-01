# Week 8.1 · How should the critic learn, and how long should the actor wait?

ChatGPT · 2026-11-26 · Independent initial suggestion for cross-review

Use the original *Policy Space Methods* two-update loop, then extend the original *Model Free Prediction* forward-return diagram into an advantage calculation. I suggest a separate `actor_gae` deck for 8.1. It answers the closing question of the accepted Week 7 deck and can be taught from the same fork. The physical split is a proposal under Week 7 decision D15.

## Where students actually stopped

| Accepted Week 7 slides | What can be taken as given in 8.1 |
| --- | --- |
| 21–22, 26, 36, 41 | Start leads to High on up and Low on down, with reward 2 either way. In High, up/down pay 4/2. In Low they pay 2/0 and the episode ends. The shared scalar preference is θ = 0, the scores are +½ and −½, and γ = 1 for these numbers. The exact gradient from Start is +1. Slide 41's recorded episode was **down, then up**. |
| 48–51 | Students calculated how subtracting a state baseline changes the spread of the sampled gradient. At Start the true advantages are +1 and −1. They fitted a learned baseline to returns and held the baseline fixed in the actor update. |
| 53–54 | Students already derived the conditional identity 𝔼[δₜ ∣ s,a] = q^π(s,a) − v^π(s) with an exact on-policy critic. They calculated 2 + 3 − 4 = +1 for Start/up. The notes already give the one-transition actor direction. |
| 55 | The poor critic predicts **Start 4, High 0, Low 3**, versus true values **4, 3, 1**. Its first-decision expected gradient contribution is −¾. The final decision contributes +½ with either critic. The poor critic therefore yields **−¼** over the whole episode, versus **+1** with exact values. Students have already seen why a current-state error cancels in the expected score update and an action-dependent successor error can survive. |

The unfinished work is to execute **both** parameter updates, then decide how much of the successor prediction to replace with observed rewards. Week 3.2 already supplied the finite forward λ-mixture, its terminal remainder, endpoints and one grid calculation. Spend the accepted 18 minutes transferring that idea to the actor.

## Suggested teaching sequence

| Slide | Min | Teaching move and check |
| --- | ---: | --- |
| 1. What should change after Start → Low? | 3 | Put up the fork, the three poor predictions, and the expected −¼ from slide 55. Cover the target column. On the down transition, students recover the one-step target 2 + 3 = 5. Ask which state value the critic will adjust and which action the actor will reinforce. |
| 2. Two updates from one transition | 5 | Adapt old Policy Space Methods 49 and 52. Sample an action, observe reward and successor, compute the target and residual from the pre-update critic, then use the saved residual twice. Critic step: **w** ← **w** + α_w δₜ ∇v̂(Sₜ,**w**). Actor step: **θ** ← **θ** + α_θ γᵗ δₜ ∇_θ ln π(Aₜ ∣ Sₜ,**θ**). Hold the bootstrap target fixed in the critic semi-gradient and the residual fixed in the actor step. Use zero successor value at a true terminal. The critic learns a state value. |
| 3. Execute the first update | 7 | Give students time to work the down transition. Use one independent value weight per state, α_w = ½ and α_θ = 0.1. Target 5, residual +1. Start's estimate goes 4 → 4.5. The score of down is −½, so θ goes 0 → −0.05 and down becomes more likely. A positive residual reinforces the **sampled** action. Its score can be negative. Compare with the true Start/down advantage −1. |
| 4. Learn from the terminal transition | 5 | Reveal Low/up → end, reward 2. With Low still at 3, target 2 and residual −1 move Low to 2.5. Ask what the next visit to Start/down would bootstrap from: its target drops from 5 to 4.5. This is how real rewards start to correct the misleading successor. For all remaining comparisons reset to the original policy and critic and score the **same recorded episode**. |
| 5. Where should we stop and predict? | 5 | On that recording draw the two cut points from old Prediction 43–45. Stop after one reward: $G_{0:1}=5$. Wait one further step: $G_{0:2}=G_0=2+2=4$. Students mark the term replaced by the second observed reward. Subtract Start's prediction 4 in both columns: the candidate actor weights are +1 and 0. |
| 6. Recover the finite λ weights | 6 | Use old Prediction 46–48. At each available cut put fraction 1−λ of the remaining weight there and pass λ onwards. The terminal return gets everything left. Two steps give (1−λ, λ). Ask for three steps without introducing another trajectory: (1−λ, λ(1−λ), λ²). Check the sum and the endpoints. |
| 7. A mixed critic target and its actor weight | 7 | Students calculate both quantities before the reveal. At λ = ½, G₀^λ = ½(5) + ½(4) = 4.5. Its centered value is 4.5 − 4 = +0.5. At Low there is just one remaining reward, so the target is 2 and the weight is −1 for every λ. Ask why one may average the returns first or subtract the same baseline from each and then average. |
| 8. A second view of credit assignment | 1 | One spoken cue at the forward diagram: eligibility traces provide a backward view that can assign new prediction errors to earlier visits. Leave the forward diagram up for the derivation. |
| 9. Why TD errors appear | 6 | Write δₜ and γδₜ₊₁ beneath the two transitions. Have students cancel the intermediate predictions to obtain $\delta_t+\gamma\delta_{t+1}=G_{t:t+2}-\hat v(S_t,\mathbf w)$. A one-step estimate contains δₜ alone. Mixing these two estimates gives δₜ + γλδₜ₊₁. Use one fixed critic for this algebra. |
| 10. Derive GAE for an episode | 6 | Ask which n-step estimates contain the residual two steps ahead. The surviving mixture weight is λ² and the discount is γ². Generalize: $\hat A_t=G_t^\lambda-\hat v(S_t,\mathbf w)=\sum_{k=0}^{T-t-1}(\gamma\lambda)^k\delta_{t+k}$. The first residual has weight one. The derivation comes from the tail mass on each residual, including the terminal remainder. |
| 11. Calculate the rollout both ways | 5 | Pairs recover δ₀ = +1 and δ₁ = −1. At λ = ½ they should get Â₀ = +0.5 and Â₁ = −1, exactly slide 7. Adding the frozen values recovers critic targets 4.5 and 2. For the supplied A3 cells, compute the same quantities from the last transition towards the first by adding γλ times the next estimate. Start fresh at each episode. Notes: at a rollout cutoff in a continuing episode, bootstrap the last residual from the observed successor and end the residual sum at the batch boundary. |
| 12. How much of the wrong direction survives? | 3 | At λ = 0 the expected gradient was −¼. At λ = 1, whole returns with the fixed state baseline give the true +1 in expectation. On this two-step fork the expected update is linear in λ, so halfway gives **+⅜**. Ask why the one recording still gives a negative update (−½ × ½ + ½ × (−1) = −¾). Longer returns reduce dependence on a wrong successor and expose the estimate to later random actions. Hand the estimated weights to 8.2. |

## Delta against the original course

Original references below use **PowerPoint slide numbers**, including hidden slides. PDF page numbers can differ.

| Original slides | Reuse or change |
| --- | --- |
| *7 – Policy Space Methods* 48–52, 59 | Keep 49's distinction between evaluation and improvement and the native update lines of 52. Adapt the policy step to the Week 7 start-state discount convention. Use 50's Q-critic only as a speaker comparison if asked. Week 7 already used 48, 51 and 59 for motivation, derivation and the bias example. Repeating them would displace the first paired update. |
| *4 – Model Free Prediction* 42–51 | Keep the cut points, averaging question and finite terminal remainder from 43, 45, 47–48. Convert old reward index to Rₜ₊₁ and old n-step superscripts to the course's Gₜ:ₜ₊ₙ. Week 3 did the random-walk comparison. Here the same diagram must produce an actor weight. Use 52's idea for the one-minute mention and omit 53–59's trace mechanisms. |
| *9 – Deep PG* 33–34; *7 – Policy Space Methods* 53–63 | Slide 33 duplicates the two updates. Promote 34's multi-step estimate and brief GAE mention into the residual derivation. Replace its blanket direction-of-variance claim with the fork question. The actor/critic time scales, A3C, compatible approximation and proofs would consume the worked calculation. |

Sutton & Barto §13.5, printed pp. 331–332, supplies the episodic one-step algorithm. §12.1, pp. 288–292, supplies the finite mixture. Berkeley CS285 lecture 6 pp. 21–25 gives the transition from critics through multiple cut points to GAE. Stanford CS234 lecture 7 pp. 10–16 provides a second treatment of exponential weighting. These sources serve different parts of the derivation. [Session source index](../../output/lectures/session_sources.md#topic-generalized-advantage-estimation)

**Pacing and decisions.** Targets sum to 20 + 18 + 1 + 20 = **59 teaching minutes**, leaving 11 of 70 minutes for questions and overruns (59.5 configured usable). If cancellation takes longer, supply the terminal update on slide 4 and give the +⅜ on slide 12 as a reveal. Protect the paired update, the finite remainder and the two independent calculations of +0.5. The scope and A3 workload fit the accepted plan. The proposed deck split and use of the recorded down/up episode await cross-review.
