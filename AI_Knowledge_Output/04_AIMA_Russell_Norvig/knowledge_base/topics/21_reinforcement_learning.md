---
source: AIMA 2nd edition, Chapter 21 "Reinforcement Learning" (PDF 792–818 = book 763–789; book page = PDF page − 29)
topics: [reinforcement learning, reward, passive learning, temporal-difference learning, Q-learning, model-free, exploration vs exploitation, GLIE, function approximation, delta rule, TD-Gammon, cart-pole, BOXES, policy search, REINFORCE, PEGASUS]
last_processed: 2026-12-09
---

# 21 — Reinforcement Learning (Học tăng cường)

Source: `knowledge_base/raw/book/chapters/21_reinforcement_learning.md`; **PDF page N = book page N − 29**; chapter runs PDF 792 (book 763) → PDF 818 (book 789).

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| 21 | Reinforcement Learning | Reward and punishment | 792 |
| **21.1** | Introduction | Three agent designs | 792–793 |
| **21.2** | Passive Reinforcement Learning | Fixed policy | 794 |
| 21.2.1 | Direct utility estimation | Reward-to-go average | 795 |
| 21.2.2 | Adaptive dynamic programming | Learn $T$; solve | 796 |
| 21.2.3 | Temporal difference learning | Observed successor | 796–800 |
| **21.3** | Active Reinforcement Learning | Model all actions | 800 |
| 21.3.1 | Exploration | GLIE; $f(u,n)$ | 800–803 |
| 21.3 (box) | Exploration and bandits | Gittins index | 802 |
| 21.3.2 | Learning an Action-Value Function | Model-free $Q(a,s)$ | 804–806 |
| **21.4** | Generalization in Reinforcement Learning | Approximation; delta rule | 806–809 |
| 21.4.1 | Applications to game-playing | Samuel; TD-Gammon | 809 |
| 21.4.2 | Application to robot control | Cart-pole; BOXES | 809–810 |
| **21.5** | Policy Search | REINFORCE; PEGASUS | 810–813 |
| **21.6** | Summary | Seven points | 813–814 |
| — | Bibliographical and historical notes | Turing to Sutton & Barto | 814–817 |
| — | Exercises | 21.1–21.14 | 817–818 |

## Tóm tắt (Summary)

Here the agent learns **what to do** from **reward** alone — "use observed rewards to learn an optimal (or nearly optimal) policy" — facing an MDP without $T$ or $R$. Design dictates what is learned: utility-based ($U$, needs a model), Q-learning ($Q(a,s)$, model-free, cannot look ahead), reflex ($\pi$). §21.2 is **passive**: direct utility estimation, ADP (the benchmark, intractable at scale), TD (a cheap model-free approximation). §21.3 is **active**: actions buy information, so exploitation trades against exploration (bandits, GLIE, optimism). §21.4 adds **function approximation** to generalise; §21.5 optimises a parameterised policy by **policy gradient / REINFORCE** with PEGASUS.

## Nội dung chi tiết (Detailed content)

### 21.1 Introduction (PDF 792–793)

Rewards are percepts hardwired as reward, not sensation. The agent knows neither $T$ nor $R$; full observability, probabilistic effects. Utility-based agents learn $U(s)$ and need a model; Q-learning agents learn $Q(a,s)$; reflex agents learn $\pi(s)$.

### 21.2 Passive Reinforcement Learning (PDF 794)

"In passive learning, the agent's policy $\pi$ is fixed: in state $s$, it always executes the action $\pi(s)$"; the goal is $U^\pi(s)$. Trials run from (1,1) to a terminal state, obeying

$$U^\pi(s) = R(s) + \gamma \sum_{s'} T\big(s,\pi(s),s'\big)U^\pi(s') \tag{21.2}$$

### 21.2.1 Direct utility estimation (PDF 795)

Widrow & Hoff (1960): a running average of each state's reward-to-go — "just an instance of supervised learning". Missing that "the utilities of states are not independent" makes convergence "very slow".

### 21.2.2 Adaptive dynamic programming (ADP) (PDF 796)

ADP "works by learning the transition model … and solving the corresponding Markov decision process using a dynamic programming method". $T$ is a maximum-likelihood frequency table (a footnote prefers a Dirichlet prior); (21.2) is solved directly or by modified policy iteration. ADP is the benchmark but "somewhat intractable for large state spaces".

```
PASSIVE-ADP-AGENT(percept)                    [Fig. 21.2, abridged]
  if s' is new: U[s'] ← r'; R[s'] ← r'
  N_sa[s,a]++; N_sas'[s,a,s']++
  T[s,a,t] ← N_sas'[s,a,t]/N_sa[s,a]
  U ← POLICY-EVALUATION(π,U,mdp); s,a ← s',π[s']; return a
```

### 21.2.3 Temporal-difference learning (TD) (PDF 796–800)

$$U^\pi(s) \leftarrow U^\pi(s) + \alpha\big(r + \gamma U^\pi(s') - U^\pi(s)\big) \tag{21.3}†$$

TD moves each state toward its **observed** successor; rare transitions average out, and $U$ converges if $\sum_n\alpha(n)=\infty$ and $\sum_n\alpha^2(n)<\infty$ ($\alpha(n)=1/n$; Fig. 21.5: $60/(59+n)$). No model needed; slower than ADP, but DYNA's pseudo-experiences and prioritized sweeping close much of the gap.

| Algorithm | Model | Constraint | Cost |
|---|---|---|---|
| Direct utility est. | No | None | O(1) |
| ADP | Learned | All successors via $T$ | Iteration |
| TD | No | Observed successor | O(1) |

### 21.3 Active Reinforcement Learning (PDF 800)

The agent learns outcome probabilities for **all** actions; utilities obey

$$U(s) = R(s) + \gamma \max_a \sum_{s'} T(s,a,s')U(s') \tag{21.4}$$

solved by value or policy iteration, actions by one-step look-ahead.

### 21.3.1 Exploration (PDF 800–803)

A greedy agent trusting its learned model "very seldom converges to the optimal policy … and sometimes … to really horrendous policies". It must trade **exploitation** (maximising reward under current estimates) against **exploration** (long-term well-being). Optimal exploration is a bandit problem, so schemes must be **GLIE** ("greedy in the limit of infinite exploration"); random action a fraction $1/t$ of the time is "extremely slow". Better, the optimistic update

$$U^+(s) \leftarrow R(s) + \gamma \max_a f\Big(\sum_{s'} T(s,a,s')U^+(s'),\, N(a,s)\Big) \tag{21.5}†$$

with $f(u,n)$ increasing in $u$, decreasing in $n$ ($f=R^+$ while $n<N_e$, else $u$); with $R^+=2$, $N_e=5$ a near-optimal policy appears after **18 trials**.

### Sidebar: Exploration and bandits (PDF 802)

$n$ levers, unknown payoffs; optimality needs a prior over models and is "usually wildly intractable". A **Gittins index** (Gittins, 1989) is optimal for independent discounted arms but does not extend to sequential decisions.

### 21.3.2 Learning an Action-Value Function (Q-learning) (PDF 804–806)

Q-learning stores $Q(a,s)$:

$$U(s) = \max_a Q(a,s) \tag{21.6} \qquad Q(a,s) \leftarrow Q(a,s) + \alpha\big(r + \gamma \max_{a'} Q(a',s') - Q(a,s)\big) \tag{21.8}†$$

It is **model-free**: "does not need a model for either learning or action selection". Slower than ADP, yet the model-based/model-free choice "is an issue at the foundations of artificial intelligence".

### 21.4 Generalization in Reinforcement Learning (PDF 806–809)

Approximate ADP handles "10,000 states or more" (2-D mazes). **Function approximation** "simply means using any sort of representation for the function other than a table":

$$U_\theta(x,y) = \theta_0 + \theta_1 x + \theta_2 y \tag{21.9}$$

Its point is inductive generalization over input states. Online least squares gives the **Widrow-Hoff / delta rule**:

$$\theta_i \leftarrow \theta_i + \alpha\big(u_j(s) - U_\theta(s)\big)\frac{\partial U_\theta(s)}{\partial \theta_i} \tag{21.10}†$$

so changing $\theta$ changes $U_\theta$ everywhere. With TD, (21.11) uses target $R(s)+\gamma U_\theta(s')$ (or the max for $Q$). Convergence requires an approximator **linear in the parameters**; "all bets are off" for neural networks.

### 21.4.1 Applications to game-playing (PDF 809)

**Samuel's checkers** (1959, 1967), the first significant learning program: linear evaluation, up to 16 terms, weights from the backed-up search value, **terminal rewards ignored**. **TD-Gammon** (1992) learned from self-play alone: 40 hidden nodes, ~200,000 games / two weeks; with features and 80 units, 300,000 games reached **top-three human** play.

### 21.4.2 Application to robot control (PDF 809–810)

**Cart-pole**: hold $\theta \approx \pi/2$ within the track by jerking left or right (**bang-bang control**); continuous $x,\theta,\dot x,\dot\theta$. **BOXES** (Michie & Chambers, 1968) discretised the space into boxes, balancing a **real** cart and pole over an hour after **~30 trials**, generalising imperfectly off-distribution.

### 21.5 Policy Search (PDF 810–813)

Policy search: "keep twiddling the policy as long as its performance improves, then stop". Policies are parameterized, e.g. $\pi(s)=\max_a Q_\theta(a,s)$ (21.13, printed `max`, used as argmax), targeting performance rather than proximity to $Q^*$. Discrete actions make $\pi$ **discontinuous**, so a **stochastic softmax** policy over $Q_\theta(a,s)$ is used — "nearly deterministic if one action is much better than the others, but … differentiable". Improvement optimises the **policy value** $\rho(\theta)$ by **policy gradient** or hill-climbing. An unbiased gradient comes from trials at $\theta$:

$$\nabla_\theta\rho(\theta) \approx \frac{1}{N}\sum_{j=1}^{N}\frac{\nabla_\theta\pi_\theta(s_0,a_j)}{\pi_\theta(s_0,a_j)}\,R_j \tag{21.12}†$$

This is **REINFORCE** (Williams, 1992), "much more effective than hillclimbing". **PEGASUS** (Ng & Jordan, 2000) replays pre-generated random sequences per candidate policy; it trained autonomous-helicopter policies overnight, beating an expert pilot.

### 21.6 Summary (PDF 813–814)

Design dictates what is learned; utilities by direct estimation, ADP or TD; Q-functions model-free but unable to simulate; exploration traded against value; large spaces need approximation; policy search needs variance control.

### Bibliographical and historical notes (PDF 814–817)

Turing (1948, 1950) proposed RL but doubted it; Samuel (1959) anticipated "temporal differencing and function approximation". Eq. (21.3) is TD(λ) at $\lambda=0$ (Sutton, 1988); DYNA (Sutton, 1990); Q-learning (Watkins, 1989); Gittins (1989). **Reward shaping** keeps optimality iff $F(s,a,s')=\gamma\Phi(s')-\Phi(s)$ (Ng et al., 1999), else pseudorewards are maximised. **Hierarchical RL** treats sub-behaviours as primitive actions (Forestier & Varaiya, 1978). Surveys: Kaelbling et al. (1996); Sutton & Barto (1998).

### Exercises 21.1–21.14 (PDF 817–818)

Passive comparisons; improper policies at $\gamma=1$; approximate ADP; discounted rewards without terminals; vacuum world; tabular vs. Eq. (21.9); features; REINFORCE and PEGASUS; RL and behaviour/evolution.

## Số liệu & dữ kiện (Numbers & facts)

- **4×3 world**: $R(s)=-0.04$, $+1$ at (4,3), $-1$ at (4,2), $\gamma=1$; first-trial reward-to-go $0.72$ (1,1), $0.76$/$0.84$ (1,2), $0.80$/$0.88$ (1,3); $T((1,3),\text{Right},(2,3))=2/3$.
- ADP change at trial **78** (first fall into the $-1$ terminal), 20 runs × 100 trials; TD 20 runs × 500 trials, first 100 shown.
- Greedy lower route (2,1),(3,1),(3,2),(3,3) at trial **39**, fixed from **276**; exploratory ADP ($R^+=2$, $N_e=5$) near-optimal after **18**.
- ~10,000 states; chess/backgammon $10^{50}$–$10^{55}$, "roughly $10^{55}$ equations in $10^{55}$ unknowns" [KHÔNG RÕ: chỉ số mũ bị trích xuất thành `lo5'`]; $n=20$; TD-Gammon 40 nodes / ~200,000 games / 2 weeks, then 80 units / 300,000 games; BOXES >1 hour / 30 trials; 16 terms.

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **† = reconstructed equation.** The extraction lost the displayed bodies of (21.1), (21.3), (21.5), (21.7), (21.8), (21.10), (21.12) and the softmax; forms are rebuilt from prose, pseudocode and (21.11).
- Greedy ADP can lock into "horrendous" policies; pure exploitation and pure exploration both fail; bandits are "usually wildly intractable"; Gittins indices do not extend to sequential problems.
- Approximate ADP trades accuracy for feasibility; convergence holds only for approximators **linear in the parameters**, and neural TD learners can diverge and forget avoided regions; Eq. (21.9) "will fail miserably" for pyramid-shaped utility.
- PEGASUS needs a simulator; RL over belief states is unsolved; Samuel ignored terminal rewards; BOXES generalised poorly off-distribution; §21.3–§21.5 starts are inferred from running heads.

## Nguồn gốc (Provenance)

Single source: `knowledge_base/raw/book/chapters/21_reinforcement_learning.md` (AIMA 2nd edition, Chapter 21, PDF 792–818 / book 763–789). Quoted phrases are verbatim (OCR spelling normalised); nothing external was added apart from the † reconstructions and `[KHÔNG RÕ]` notes.

## Chủ đề liên quan (Related)

- [17 — Making Complex Decisions](17_making_complex_decisions.md): MDPs, Bellman equations (17.3, 17.6, 17.10), value/policy iteration.
- [20 — Statistical Learning](20_statistical_learning.md): maximum-likelihood and Dirichlet estimates for $T$, linear regression, EM.
- [06 — Adversarial Search](06_adversarial_search.md) and [02 — Intelligent Agents](02_intelligent_agents.md): evaluation functions, look-ahead, agent designs.
