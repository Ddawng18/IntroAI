---
source: AIMA 2nd edition, Chapter 17 "Making Complex Decisions" (PDF 642–677; book 613–648)
topics: [sequential decision problem, MDP, transition model, reward function, policy, discount factor, proper policy, Bellman equation, value iteration, contraction, policy iteration, POMDP, belief state, dynamic decision network, game theory, dominant strategy, Nash equilibrium, prisoner's dilemma, maximin, mechanism design]
last_processed: 2026-12-09
---

# 17 — Making Complex Decisions (Ra quyết định phức tạp)

Source: `knowledge_base/raw/book/chapters/17_making_complex_decisions.md`; **PDF page N = book page N − 29**.

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| **17.1** | Sequential Decision Problems | 4×3 world; MDP tuple; policy | 642–647 |
| 17.1 (sub) | An example | Grid; motion; reward −0.04 | 642–644 |
| 17.1 (sub) | Optimality in sequential decision problems | Horizons; discounting; proper policy | 645–647 |
| **17.2** | Value Iteration | Bellman equation; update; contraction | 647–653 |
| 17.2 (sub) | Utilities of states | $U^{\pi}$, $U$, MEU, (17.5) | 648–649 |
| 17.2 (sub) | The value iteration algorithm | `VALUE-ITERATION` (Fig. 17.4) | 649–650 |
| 17.2 (sub) | Convergence of value iteration | Contraction by γ; (17.8), (17.9) | 650–653 |
| **17.3** | Policy Iteration | Evaluation ($O(n^3)$) plus improvement | 653–654 |
| **17.4** | Partially Observable MDPs | Observation model; belief state | 654–658 |
| **17.5** | Decision-Theoretic Agents | DDN; look-ahead; limits | 658–660 |
| **17.6** | Decisions with Multiple Agents: Game Theory | Dominance; Nash; maximin; repetition | 660–669 |
| **17.7** | Mechanism Design | Externalities; English, Vickrey auctions | 669–672 |
| **17.8** | Summary | Seven-point recap (notes 673–675; exercises 675–677) | 672–677 |

## Tóm tắt (Summary)

Chapter 16 handled one-shot decisions; here utility "depends on a sequence of decisions". §17.1 defines the **MDP** for a fully observable, Markovian environment with additive rewards. A solution is a **policy** over every reachable state, not an action sequence. **Stationary preferences** leave only **additive** or **discounted** utility; **γ < 1** excludes **improper policies**. §17.2 derives **value iteration** from the **Bellman update**, a **contraction by γ**. §17.3 alternates **policy evaluation** (linear, $O(n^3)$) with **policy improvement**. §17.4 adds an **observation model**; the **belief state** suffices, so a POMDP becomes an MDP over a **continuous** belief space (**PSPACE-hard**). §17.5–17.7 cover **decision networks**, **game theory** and **mechanism design**.

## Nội dung chi tiết (Detailed content)

### 17.1 Sequential Decision Problems (PDF 642–647)

Verbatim: "The specification of a sequential decision problem for a fully observable environment with a Markovian transition model and additive rewards is called a Markov decision process, or MDP." **MDP tuple**: initial state $S_0$; transition model $T(s,a,s')$; reward function $R(s)$; γ enters later.

#### An example (PDF 642–644)

4×3 grid, start (1,1), terminal **+1** at (4,3) and **−1** at (4,2), reward **−0.04** elsewhere; actions `Up/Down/Left/Right`; intended motion w.p. **0.8**, w.p. **0.2** at **right angles**, wall ⇒ stay put; $T$ is **Markovian**. `[Up,Up,Right,Right,Right]` succeeds w.p. $0.8^5=0.32768$, overall **0.32776**. The solution must "specify what the agent should do for any state that the agent might reach"; this is a **policy** $\pi(s)$, with optimal $\pi^*$ maximizing expected utility.

#### Optimality in sequential decision problems (PDF 645–647)

**Finite horizon** $N$ ⇒ **nonstationary** policy; **infinite horizon** ⇒ **stationary**. **Stationary preferences** admit only **additive** or **discounted** rewards:

$$U=R(s_0)+\gamma R(s_1)+\gamma^2R(s_2)+\cdots,\qquad |U|\le\frac{R_{max}}{1-\gamma} \tag{17.1}$$

**Discount factor** $\gamma\in[0,1]$ ≡ interest rate $(1/\gamma)-1$; $\gamma=1$ recovers additive. "A policy that is guaranteed to reach a terminal state is called a proper policy"; improper policies earn infinite reward and break additive algorithms; third: **average reward**.

### 17.2 Value Iteration (PDF 647–653)

$U^{\pi}(s)=\mathbb{E}[\sum_t\gamma^tR(s_t)]$, $U=U^{\pi^*}$. **Bellman equation**:

$$U(s)=R(s)+\gamma\max_a\sum_{s'}T(s,a,s')\,U(s') \tag{17.5}$$

$n$ **nonlinear** equations in $n$ unknowns, so iterate via the **Bellman update** $U_{i+1}(s)\leftarrow R(s)+\gamma\max_a\sum_{s'}T(s,a,s')U_i(s')$ (17.6):

```
function VALUE-ITERATION(mdp, ε) returns a utility function
  U, U′ ← 0;  repeat
     U ← U′
     for each s in S: U′[s] ← R[s] + γ max_a Σ_{s′} T(s,a,s′) U[s′]
     δ ← max_s |U′[s] − U[s]|
  until δ < ε(1 − γ)/γ
  return U
```

#### Convergence of value iteration (PDF 650–653)

A **contraction** maps two inputs to outputs "closer together" by a constant factor; with the max norm, $\|BU-BU'\|\le\gamma\|U-U'\|$ (17.7), so iteration converges exponentially to the unique fixed point. Stopping below $\epsilon(1-\gamma)/\gamma$ bounds error by ε (17.8) and **policy loss** by $2\epsilon\gamma/(1-\gamma)$ (17.9); the policy is usually optimal earlier — at $\gamma=0.9$, $i=4$ with max error still **0.46**.

### 17.3 Policy Iteration (PDF 653–654)

Alternate **policy evaluation** ($U_i=U^{\pi_i}$) with **policy improvement** (MEU on $U_i$). Fixing actions removes `max`, so evaluation is linear and exact in $O(n^3)$:

$$U_i(s)=R(s)+\gamma\sum_{s'}T(s,\pi_i(s),s')\,U_i(s') \tag{17.10}$$

```
function POLICY-ITERATION(mdp) returns a policy
  U ← 0, π ← random
  repeat U ← POLICY-EVALUATION(π,U,mdp); π ← MEU-policy(U)
  until unchanged?;  return π
```

Termination follows from finitely many policies. **Modified policy iteration** substitutes $k$ simplified value-iteration steps for exact evaluation; **asynchronous policy iteration** updates any chosen subset of states.

### 17.4 Partially Observable MDPs (PDF 654–658)

Adds an **observation model** $O(s,o)$, "the probability of perceiving the observation $o$ in state $s$". Verbatim: "A belief state $b$ is now a probability distribution over all possible states"; initially uniform over the **nine** nonterminal states. With normalizer α:

$$b'(s')=\alpha\,O(s',o)\sum_{s}T(s,a,s')\,b(s) \tag{17.11}$$

abbreviated $b'=\text{FORWARD}(b,a,o)$. "The optimal action depends only on the agent's current belief state" ⇒ $\pi^*(b)$. Belief space is **continuous** (11 dimensions here), so **value of information** enters. With $\tau(b,a,b')$ (17.12) and $\rho(b)$, a POMDP becomes an MDP over belief space. **Sensorless 4×3**: `Left, Up, Up, Right, …` reaches +1 **86.6%** of the time (utility **0.38**) versus ~**0.08** for a sweep (77.5%). Exact solution is **PSPACE-hard**.

### 17.5 Decision-Theoretic Agents (PDF 658–660)

A DBN plus decision and utility nodes is a **dynamic decision network (DDN)**; filtering updates the belief state, look-ahead projects action sequences. With $X_t,E_t,A_t,R_t,U_t$: $T=P(X_{t+1}|X_t,A_t)$, $O=P(E_t|X_t)$; the network is unrolled **three** steps, with reward nodes for $X_{t+1},X_{t+2}$ and a utility node for $X_{t+3}$. Triangular nodes are decisions, round nodes observations; action outcomes need no chance nodes (deterministic belief update). Backup averages at chance nodes and maximizes at decision nodes; depth-$d$ search costs $O(|A|^d|E|^d)$ [KHÔNG RÕ: công thức bị lỗi OCR]. Limits: forward search; propositional encoding.

### 17.6 Decisions with Multiple Agents: Game Theory (PDF 660–669)

A game has **players**, **actions**, a **payoff matrix**; a **pure strategy** is deterministic, a **mixed strategy** $[p:a;(1-p):b]$ randomizes; a **strategy profile** assigns one strategy per player. **Prisoner's dilemma** (utility = negative years served):

| Alice \ Bob | `testify` | `refuse` |
|---|---|---|
| `testify` | −5, −5 | 0, −10 |
| `refuse` | −10, 0 | −1, −1 |

Verbatim: "a strategy $s$ for player $p$ strongly dominates strategy $s'$ if the outcome for $s$ is better for $p$ than the outcome for $s'$, for every choice of strategies by the other players"; a **dominant strategy** dominates all others. Both testify ⇒ **dominant strategy equilibrium** (−5,−5), worse for both than (−1,−1). **Nash equilibrium**: no player benefits by switching given the others' strategies; Nash proved **every game has one**.

The **coordination game** (DVD/CD) has no dominant strategy and **two** Nash equilibria, so agents pick the Pareto-optimal one or communicate. **Zero-sum** games (constant-sum generalizes) use **maximin**: revealing first bounds the value, giving $-3\le U\le 2$ for two-finger Morra in pure strategies; the mixed strategy $[7/12:\text{one};5/12:\text{two}]$ solves $5p-3=4-7p$ ⇒ $U=-1/12$ for both, the **maximin equilibrium**. **Repeated games**: 100 known rounds force `testify` by backward induction (**500 years** each); with 99% continuation, **perpetual punishment** or **tit-for-tat** sustains cooperation.

### 17.7 Mechanism Design (PDF 669–672)

Inverse game theory: choose rules whose solutions maximize a **global utility**. A **mechanism** is a language of allowable strategies plus an **outcome rule** $G$. $U=\sum_i U_i$ does not make individual optimization globally optimal — the **tragedy of the commons** overgrazes a free commons — so the fix is to price **externalities**. **English auction**: the price rises, the winner pays $b_o+d$, and bidding below one's value is **strategy-proof**. **Sealed-bid**: truthful bidding is not dominant, and the top-value bidder may lose. **Second-price (Vickrey)**: the winner pays the second-highest bid, making truthful bidding dominant. **Routing** pays $p_i$ = (shortest path avoiding edge $i$) − (shortest path with $c_i=0$), unused in practice because costs fluctuate.

### 17.8 Summary (PDF 672–673)

MDPs are defined by transition and reward models; value iteration iterates Bellman updates and policy iteration alternates evaluation with improvement. POMDPs reduce to MDPs over continuous belief space, so optimal behaviour includes information gathering. Nash equilibria solve games; mechanism design maximizes global utility. Chapter 21 continues with **reinforcement learning**.

## Số liệu & dữ kiện (Examples & data)

| Dữ kiện | Giá trị |
|---|---|
| 4×3 world, motion | start (1,1); +1 (4,3); −1 (4,2); −0.04 elsewhere; 0.8/0.2, wall ⇒ stay |
| `[Up,Up,Right,Right,Right]` | 0.32768 + 0.00008 ⇒ **0.32776** |
| $R(s)$ thresholds | < −1.6284 nearest exit; −0.4278…−0.0850 shortest route; −0.0221…0 no risk; > 0 avoid exits |
| Morra / PD / DVD-CD | pure bounds −3, +2; maximin $[7/12;5/12]$, $U=-1/12$; 5/1/0/10 years, 100 rounds ⇒ **500**; 9,9 / −3,−1 / −4,−1 / 5,5 |
| γ, bounds | $(1/\gamma)-1$; $|U|\le R_{max}/(1-\gamma)$; γ=0.9 ⇒ optimal at $i=4$, error **0.46** |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **γ = 1 is safe only with terminal states and proper policies**; improper policies give infinite reward and break standard algorithms.
- **Small γ converges fast but shortens the horizon**, missing long-term effects.
- **Early stopping still costs policy loss** (up to $2\epsilon\gamma/(1-\gamma)$); test (17.8) is conservative.
- **Finite horizon ⇒ nonstationary policy**; "infinite horizon" does not imply infinite sequences, since terminals truncate runs.
- **Standard MDP algorithms fail on POMDPs** (continuous belief space).
- **Nash equilibrium is necessary, not clearly sufficient**; with multiple equilibria, mismatched choices mean neither profile is a solution and "both agents will suffer".
- **Not every game has a pure Nash equilibrium** (Morra) or a dominant strategy (DVD/CD); non-zero-sum search is exponential.
- **OCR damage** (`[KHÔNG RÕ]`): look-ahead complexity and routing $p_i$; perpetual-punishment payoffs and Fig. 17.3 numbers were unrecoverable.

## Nguồn gốc (Provenance)

All content from `knowledge_base/raw/book/chapters/17_making_complex_decisions.md` = **PDF 642–677 / book 613–648**: §17.1 642–647; §17.2 647–653; §17.3 653–654 (heading inferred from the following page header); §17.4 654–658; §17.5 658–660; §17.6 660–669; §17.7 669–672; §17.8 672–673; notes 673–675; exercises 675–677.

Markers: Bellman (1957) value iteration; Howard (1960) policy iteration and average reward; van Nunen (1976) and Puterman & Shin (1978) modified iteration; Williams & Baird (1993) asynchronous iteration and (17.9); **Shapley (1953) described value iteration first**; Åström (1965) belief-state reduction; Sondik (1971) exact POMDP; Dean & Kanazawa (1989a) DDNs; von Neumann (1928) maximin; Nash (1950; Nobel 1994); Tucker (1950) prisoner's dilemma.

## Chủ đề liên quan (Related)

- [16 — Making Simple Decisions (Ra quyết định đơn giản)](16_making_simple_decisions.md) — one-shot utility theory, MEU, decision networks, **value of information** (Section 16.6).
- [21 — Reinforcement Learning (Học tăng cường)](21_reinforcement_learning.md) — learning from **experience**, announced in §17.8.