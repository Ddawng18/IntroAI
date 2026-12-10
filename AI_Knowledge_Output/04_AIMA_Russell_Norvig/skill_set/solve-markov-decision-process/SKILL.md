---
name: solve-markov-decision-process
description: Model a sequential decision problem as an MDP (states, transition model, reward, discount factor), choose between value iteration and policy iteration, verify convergence, and extend to a POMDP with a belief state when observations are partial. Use when utility depends on a sequence of decisions in a fully observable, Markovian environment.
---

# Mục tiêu (Objective)

Deliver a solved sequential decision problem: the **MDP tuple**; the horizon and the optimality criterion it forces; a **policy covering every reachable state**; the algorithm with convergence evidence; the start-state expected utility; and a **belief-state** formulation when observations are partial.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when:** the environment is **fully observable** and **Markovian**, rewards are **additive**, $T$ and $R$ are known, and the agent must choose repeatedly.

**Do NOT use when:** observations are partial (add $O(s,o)$ and use step 9); $T$ and $R$ must be learned from experience (reinforcement learning); the decision is one-shot (Chapter 16); the state abstraction is not Markovian (refine it); the horizon is finite, so the optimal policy is nonstationary — then store a policy **per time step**.

# Đầu vào cần có (Required inputs)

| # | Input | If missing |
|---|---|---|
| 1 | $S$, $A$, start $S_0$, terminal states | stop — no problem to solve |
| 2 | $T(s,a,s')$ with rows summing to 1 | stop — do not assume determinism |
| 3 | Reward function (book: $R(s)$) | stop — no preference to optimise |
| 4 | $\gamma\in[0,1]$, or an explicit average-reward choice | ask; $\gamma=1$ needs terminals and proper policies |
| 5 | $O(s,o)$ if partial observability | otherwise declare the problem fully observable |

# Quy trình từng bước (Step-by-step procedure)

1. **Fix the tuple.** "The specification of a sequential decision problem for a fully observable environment with a Markovian transition model and additive rewards is called a Markov decision process": $S_0$, $T(s,a,s')$, $R(s)$, $\gamma$. Check every $T(s,a,\cdot)$ sums to 1. If rewards depend on the action, carry $R(s,a)$ through the same equations — an extension of the book's $R(s)$.
2. **Fix the horizon.** **Finite horizon** $N$ ⇒ **nonstationary** optimal policy; **infinite horizon** ⇒ **stationary**. **Stationary preferences** admit only **additive** or **discounted** utility: $U=R(s_0)+\gamma R(s_1)+\gamma^2R(s_2)+\cdots$, $|U|\le R_{max}/(1-\gamma)$ (Eq. 17.1); $\gamma=1$ recovers pure addition.
3. **Check properness.** A policy guaranteed to reach a terminal state is a **proper policy**; an **improper** one earns infinite reward and breaks additive algorithms, so with $\gamma=1$ keep only proper policies (or use average reward). Write the solution as $\pi(s)$ over **every** reachable state, not as a plan: `[Up,Up,Right,Right,Right]` in the 4×3 world follows that exact path with $0.8^5=0.32768$ and succeeds with **0.32776** overall.
4. **Write the Bellman equation:** $U(s)=R(s)+\gamma\max_a\sum_{s'}T(s,a,s')U(s')$ (Eq. 17.5) — $n$ **nonlinear** equations in $n$ unknowns, hence iteration rather than algebra.
5. **Choose VALUE-ITERATION when $S$ is large or no initial policy is available.** Apply the Bellman update $U_{i+1}(s)\leftarrow R(s)+\gamma\max_a\sum_{s'}T(s,a,s')U_i(s')$ from $U_0=0$, stopping at $\delta=\max_s|U_{i+1}(s)-U_i(s)|<\epsilon(1-\gamma)/\gamma$; this bounds utility error by $\epsilon$ and **policy loss** by $2\epsilon\gamma/(1-\gamma)$.
6. **Choose POLICY-ITERATION when actions are few and exact evaluation is affordable.** Alternate **evaluation** $U_i(s)=R(s)+\gamma\sum_{s'}T(s,\pi_i(s),s')U_i(s)$ (Eq. 17.10 — fixing actions removes the `max`, so the system is linear and exact in $O(n^3)$) with **improvement** to the MEU policy; termination follows from finitely many policies. Modified iteration substitutes $k$ value-iteration steps for exact evaluation; asynchronous iteration updates any subset of states.
7. **Prove convergence and validate the policy.** The update is a **contraction**, $\|BU-BU'\|\le\gamma\|U-U'\|$ (Eq. 17.7), so it converges exponentially to the unique fixed point. Do not stop at "values stopped moving": at $\gamma=0.9$ the policy is already optimal at $i=4$ while the maximum error is still **0.46** — extract and test the policy.
8. **Extract the policy** $\pi^*(s)=\arg\max_a\sum_{s'}T(s,a,s')U(s')$, check it covers all reachable states, that terminals take no action, and recompute the start-state expected utility under that policy.
9. **If observations are partial, reformulate as a POMDP.** Add $O(s,o)$, "the probability of perceiving the observation $o$ in state $s$", and replace the state with the **belief state** $b$, "a probability distribution over all possible states": $b'(s')=\alpha\,O(s',o)\sum_sT(s,a,s')b(s)$ (Eq. 17.11). The optimal action depends **only** on $b$, so a POMDP is an MDP over belief space ($\tau(b,a,b')$, $\rho(b)$) — but that space is **continuous** (11 dimensions in the 4×3 world) and exact solution is **PSPACE-hard**. Build the **dynamic decision network**: the backup **averages at chance nodes and maximises at decision nodes**. Sanity datum: sensorless 4×3 reaches $+1$ **86.6%** of the time (utility **0.38**) versus about **0.08** for a sweep.
10. **Report** $\gamma$, horizon, algorithm and variants, stopping test, convergence evidence, the policy table, the start-state expected utility, and the cost. Note that a small $\gamma$ converges fast but **shortens the horizon**.

# Quy tắc & ràng buộc (Rules & constraints)

- $\gamma=1$ is safe **only** with terminal states and proper policies; otherwise use $\gamma<1$ or average reward.
- "Infinite horizon" does **not** mean infinitely long runs — terminal states truncate episodes.
- Never report an action sequence for a stochastic MDP; report $\pi(s)$ for all reachable states, and never substitute the most likely state for a belief state without saying so.

# Ví dụ (input → output)

**Input.** "4×3 grid, start (1,1); exits $+1$ at (4,3) and $-1$ at (4,2); $-0.04$ per step; the intended move succeeds with 0.8, otherwise 0.2 goes at right angles; walls stop the agent. Choose a policy."

**Output.** Nine non-terminal states, four actions, $T$ as given, $R=-0.04$ plus $\pm1$ terminals, $\gamma<1$ (or $\gamma=1$ with terminals); infinite horizon ⇒ stationary policy. Value iteration converges as a contraction with factor $\gamma$. The policy is a table over all nine states — head for the $+1$ exit, never drift to (4,2) — with the start-state expected utility reported. Reward sensitivity: below $-1.6284$ the nearest exit; $-0.4278\ldots-0.0850$ the shortest route; $-0.0221\ldots0$ no risk.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Error | Fix |
|---|---|---|
| 1 | Returning an action sequence | Return a policy over all reachable states |
| 2 | Using $\gamma=1$ with improper policies | Use $\gamma<1$ or average reward |
| 3 | Stopping when values stop changing | Use $\delta<\epsilon(1-\gamma)/\gamma$ and validate the policy |
| 4 | Treating a POMDP as an MDP over the most likely state | Maintain a belief state via Eq. 17.11 |
| 5 | Assuming a small $\gamma$ is harmless | It truncates the horizon and hides long-term cost |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] MDP tuple stated; transition rows sum to 1; reward model explicit.
- [ ] Horizon and $\gamma$ justified; properness checked for $\gamma=1$.
- [ ] Algorithm choice argued (state-space size, initial policy, exact-evaluation cost).
- [ ] Convergence evidence given (contraction, $\delta$ test, iteration count) **and** the extracted policy validated.
- [ ] Policy covers every reachable state; start-state expected utility reported; partial observability handled by a belief state, with the PSPACE-hard caveat.

# Tham chiếu knowledge base (KB references)

- [Chapter 17 — Making complex decisions](../../knowledge_base/topics/17_making_complex_decisions.md) — primary source: MDP definition, 4×3 example, horizons and discounting, Bellman equation, value iteration, convergence bounds, policy iteration, POMDPs, decision networks.
- [Chapter 15 — Probabilistic reasoning over time](../../knowledge_base/topics/15_probabilistic_reasoning_over_time.md) — the belief update and filtering recursion reused in step 9.
- [Skill: build-utility-based-decision-agent](../build-utility-based-decision-agent/SKILL.md) — the one-shot MEU the Bellman backup generalises.

# Nguồn gốc (Provenance)

- Russell & Norvig, *AIMA*, 2nd ed., **Ch. 17** "Making Complex Decisions", PDF pp. 642–677 / book pp. 613–648; raw: `knowledge_base/raw/book/chapters/17_making_complex_decisions.md`.
- Quoted: $0.8^5=0.32768$ → **0.32776**; (17.5), (17.7)–(17.9); $\gamma=0.9$ optimal at $i=4$ with error **0.46**; $O(n^3)$ evaluation; (17.11); sensorless 86.6% / 0.38 vs 0.08; PSPACE-hard.
- Carried gaps: the look-ahead complexity expression and the routing $p_i$ are OCR-damaged in the source and are not asserted here.
