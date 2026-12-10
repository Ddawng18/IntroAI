---
name: train-rl-agent
description: Choose and run a reinforcement-learning design for an MDP whose transition and reward models are unknown — passive (ADP, TD) versus active (Q-learning), reward shaping, exploration schedule, generalisation, and how convergence is judged. Use when the only feedback is a scalar reward and the agent must learn by interacting.
---

# Mục tiêu (Objective)

Produce a **defensible RL design** for a fully observable, probabilistic environment: what is learned ($U$, $Q(a,s)$ or $\pi$), which algorithm, how reward is defined, how exploration is scheduled, how values generalise, and what evidence counts as convergence (AIMA 2e ch. 21). Deliverable: the design, its hyper-parameters and a convergence report — never an optimality claim the source does not support.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when:** the agent knows neither $T$ nor $R$ and must "use observed rewards to learn an optimal (or nearly optimal) policy"; feedback is reward, not a label; the policy is fixed (passive evaluation) or free (control).

**Do NOT use when:** correct output values exist — that is supervised learning, see `../design-supervised-learning-experiment/SKILL.md`; $T$ and $R$ are known — solve the MDP directly (ch. 17); the task is a single bandit decision, where optimal exploration needs a prior and is "usually wildly intractable"; the environment is partially observable, where the source leaves belief-state RL unsolved.

# Đầu vào cần có (Required inputs)

- State and action description, terminal states, episode structure — stop if absent.
- Reward signal and scale (the source's 4×3 world uses $R(s)=-0.04$, $+1$ at (4,3), $-1$ at (4,2), $\gamma=1$).
- Discount $\gamma$ and a horizon or terminal condition.
- A simulator or the real environment, plus the interaction budget.
- State-space size: tabular below about $10^4$ states, approximation beyond it.

# Quy trình từng bước (Step-by-step procedure)

1. **Fix what is learned.** Design dictates it: utilities $U(s)$ (needs a model), action values $Q(a,s)$ (model-free), or $\pi(s)$ (reflex).
2. **Decide passive or active.** Passive fixes $\pi$ and targets $U^\pi(s)=R(s)+\gamma\sum_{s'}T(s,\pi(s),s')U^\pi(s')$; active also chooses actions, so $U(s)=R(s)+\gamma\max_a\sum_{s'}T(s,a,s')U(s')$.
3. **If passive, pick the estimator.** Direct utility estimation averages reward-to-go — "just an instance of supervised learning" — but ignores that utilities are not independent, so it converges very slowly. **ADP** learns $T$ as a maximum-likelihood frequency table and solves the MDP: the benchmark, yet "somewhat intractable for large state spaces". **TD** needs no model: $U^\pi(s)\leftarrow U^\pi(s)+\alpha\big(r+\gamma U^\pi(s')-U^\pi(s)\big)$, moving each state toward its observed successor.
4. **Set the learning rate.** TD converges if $\sum_n\alpha(n)=\infty$ and $\sum_n\alpha^2(n)<\infty$; use $\alpha(n)=1/n$ or $60/(59+n)$.
5. **Make exploration GLIE** — "greedy in the limit of infinite exploration". A random action $1/t$ of the time is "extremely slow"; prefer the optimistic $U^+(s)\leftarrow R(s)+\gamma\max_a f\big(\sum_{s'}T(s,a,s')U^+(s'),N(a,s)\big)$ with $f$ increasing in $u$ and decreasing in $n$; with $R^+=2$ and $N_e=5$ a near-optimal policy appears after **18 trials**.
6. **Use model-free control when no model can be maintained**: $Q(a,s)\leftarrow Q(a,s)+\alpha\big(r+\gamma\max_{a'}Q(a',s')-Q(a,s)\big)$, which "does not need a model for either learning or action selection" but is slower than ADP and cannot simulate ahead.
7. **Design the reward.** Rewards are percepts hardwired as reward, not sensation. Shaping $F$ preserves optimality **iff** $F(s,a,s')=\gamma\Phi(s')-\Phi(s)$; otherwise the agent maximises pseudorewards.
8. **Generalise when the table is too big.** Function approximation is "any sort of representation for the function other than a table", e.g. $U_\theta(x,y)=\theta_0+\theta_1x+\theta_2y$, trained online by the delta rule $\theta_i\leftarrow\theta_i+\alpha\big(u_j(s)-U_\theta(s)\big)\partial U_\theta(s)/\partial\theta_i$. Convergence requires an approximator **linear in the parameters**; for neural nets "all bets are off", and the linear form "will fail miserably" on a pyramid-shaped utility.
9. **Search the policy space if values are inadequate**: parameterise $\pi_\theta$, keep it stochastic (softmax) so it is differentiable, and improve policy value by policy gradient (REINFORCE); PEGASUS replays pre-generated random sequences, so it needs a simulator.
10. **Evaluate convergence before claiming success.** Run many seeds and plot error against trials (source: 20 runs × 100 trials for ADP, 20 × 500 for TD), comparing with the exact solution.

# Quy tắc & ràng buộc (Rules & constraints)

1. **A greedy agent is not an optimal agent**: trusting learned values "very seldom converges to the optimal policy … and sometimes … to really horrendous policies".
2. **Do not claim convergence for a non-linear approximator**; neural TD learners can diverge and forget avoided regions.
3. **Do not shape without a potential**: state $\Phi$ and verify $F=\gamma\Phi(s')-\Phi(s)$.
4. **Do not use Q-learning where look-ahead is required**; it trades planning for simplicity.
5. **Never judge on one run**; report runs × trials and the exact-model baseline.
6. **Name any simulator dependency** (ADP model solving, PEGASUS replay, DYNA pseudo-experiences).

# Ví dụ (input → output)

**A. 4×3 grid world, passive.** Input: fixed policy, $R(s)=-0.04$, terminals $+1$ and $-1$, $\gamma=1$, no model. Output: ADP learns $T$ (e.g. $T((1,3),\text{Right},(2,3))=2/3$) and re-solves, changing its estimate at trial **78**; TD needs no model and moves each state toward its observed successor; direct estimation converges too slowly to serve as the baseline.

**B. Cart-pole, active.** Input: continuous $x,\theta,\dot x,\dot\theta$, bang-bang control, reward for staying upright. Output: active design with optimistic exploration, either discretised into BOXES (a real cart balanced over an hour after about **30 trials**, generalising imperfectly off-distribution) or approximated with $U_\theta$ and the delta rule, accepting that the linear form may fail.

# Lỗi thường gặp & cách xử lý (Common errors)

1. Greedy policy locked into a bad basin → add GLIE exploration or optimistic values.
2. Permanent exploration → decay it, so the policy is greedy in the limit.
3. TD with a fixed large $\alpha$ → schedule $\alpha(n)$ so both series conditions hold.
4. Shaping that changes the optimal policy → potential-based shaping only.
5. Tabular method on $10^{50}$ states → switch to function approximation or policy search.
6. Single-run convergence claim → many seeds, error curve, exact-model comparison.

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] What is learned ($U$, $Q$, $\pi$) stated, with passive/active and model-based/model-free labels.
- [ ] Algorithm chosen with rejected alternatives and their costs (ADP benchmark, TD cheap, Q model-free).
- [ ] Learning-rate schedule given and checked against the two convergence conditions.
- [ ] Exploration rule named and shown GLIE, with parameters $R^+$, $N_e$ or the decay.
- [ ] Reward defined; any shaping accompanied by $\Phi$ and the optimality check.
- [ ] Representation stated, with the linearity requirement addressed.
- [ ] Convergence report: runs × trials, error curve, exact-model comparison; no unfinished markers.

# Tham chiếu knowledge base (KB references)

- [Chapter 21 — Reinforcement Learning](../../knowledge_base/topics/21_reinforcement_learning.md) — passive and active learning, ADP, TD, exploration, Q-learning, approximation, policy search.
- [Chapter 17 — Making Complex Decisions](../../knowledge_base/topics/17_making_complex_decisions.md) — MDPs, Bellman equations, exact solutions.
- [Chapter 20 — Statistical Learning Methods](../../knowledge_base/topics/20_statistical_learning.md) — ML and Dirichlet estimates for $T$, linear regression.
- [Skill: design-supervised-learning-experiment](../design-supervised-learning-experiment/SKILL.md) — when feedback becomes a label.

# Nguồn gốc (Provenance)

- Russell & Norvig, *AIMA*, 2nd ed., ch. 21 (PDF 792–818 / book 763–789); book page = PDF page − 29.
- Anchors: designs (792–793); passive formulation (794); direct estimation (795); ADP and pseudocode (796); TD and $\alpha$ conditions (796–800); active utilities and exploration (800–803); Gittins (802); Q-learning (804–806); approximation and delta rule (806–809); BOXES (809–810); REINFORCE and PEGASUS (810–813); reward shaping (814–817).
- `[KHÔNG RÕ: phương trình (21.1), (21.3), (21.5), (21.7), (21.8), (21.10), (21.12) và softmax mất phần thân khi trích xuất; dạng trên dựng lại từ văn xuôi, mã giả và (21.11), khớp topic 21]`.
- Out-of-source note: input, error and acceptance lists are editorial.

# Phụ lục: bảng chọn nhanh (Appendix: quick selection table)

- Policy fixed, small state space → ADP.
- Policy fixed, no model → TD.
- Actions free, model available → value iteration plus exploration.
- Actions free, no model → Q-learning with GLIE.
- State space huge → function approximation or policy search.
