---
source: AIMA 2nd edition, Chapter 16 "Making Simple Decisions" (PDF pages 613–641; book pages 584–612)
topics: [decision theory, MEU, utility function, axioms of utility, risk aversion, multiattribute utility, decision network, value of information]
last_processed: 2026-12-09
---

# 16 — Making Simple Decisions (Ra quyết định đơn giản)

Raw: `knowledge_base/raw/book/chapters/16_making_simple_decisions.md`; **trang sách = PDF − 29**.

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| **16.1** | Combining Beliefs and Desires under Uncertainty | Eq. (16.1), MEU | 613–616 |
| **16.2** | The Basis of Utility Theory | axioms ⇒ utility | 616–618 |
| 16.2 (sub) | Constraints on rational preferences | six axioms | 616–617 |
| 16.2 (sub) | And then there was Utility | utility principle | 617–618 |
| **16.3** | Utility Functions | money, risk, scales | 618–622 |
| 16.3 (sub) | The utility of money | EMV, CE, premium | 618–620 |
| 16.3 (sub) | Utility scales and utility assessment | normalized, micromort | 620–622 |
| 16.3 (box) | Human judgment and fallibility | Allais, regret | 621 |
| **16.4** | Multiattribute Utility Functions | dominance, MPI, MUI | 622–626 |
| 16.4 (sub) | Dominance | strict, stochastic | 623–625 |
| 16.4 (sub) | Preference structure and multiattribute utility | $d^n$; $f[f_1,\dots,f_n]$ | 625 |
| 16.4 (sub) | Preferences without uncertainty | MPI, Debreu | 625–626 |
| 16.4 (sub) | Preferences with uncertainty | MUI | 626 |
| **16.5** | Decision Networks | influence diagrams | 626–629 |
| 16.5 (sub) | Representing a decision problem with a decision network | node types | 627–628 |
| 16.5 (sub) | Evaluating decision networks | three steps | 628–629 |
| **16.6** | The Value of Information | VPI, myopic agent | 629–633 |
| 16.6 (sub) | A simple example | $C/n$ | 629–630 |
| 16.6 (sub) | A general formula | VPI | 630–631 |
| 16.6 (sub) | Properties of the value of information | $\ge0$, order-independent | 631–632 |
| 16.6 (sub) | Implementing an information-gathering agent | myopic | 632–633 |
| 16.6 (sub) | Decision analysis | maker vs analyst | 633 |
| **16.7** | Decision-Theoretic Expert Systems | steps, sensitivity | 633–635 |
| **16.8** | Summary | six points | 635–636 |
| — | Bibliographical notes; Exercises | Pascal → Shachter | 636–641 |

## Tóm tắt (Summary)

Decision theory = probability (beliefs) + utility (desires); the decision-theoretic agent measures state quality continuously; a goal-based agent splits good from bad. §16.1 gives **maximum expected utility (MEU)**, Eq. (16.1); §16.2 derives utility from six axioms; §16.3 treats money, risk aversion, certainty equivalent, insurance premium, scales, QALYs; §16.4 covers multiattribute utility; §16.5 introduces **decision networks**; §16.6 defines **value of perfect information (VPI)** and builds a myopic agent; §16.7 applies this to expert systems.

## Nội dung chi tiết (Detailed content)

### 16.1 Combining Beliefs and Desires under Uncertainty (trang PDF 613–616)

- *Port-Royal Logic* (Arnauld, 1662): weigh good and evil by their probabilities; $U(S)$ is one number per state (complete snapshots, Ch.10; decomposed in 16.4).

$$EU(A\mid E)=\sum_iP(Result_i(A)\mid Do(A),E)U(Result_i(A))\tag{16.1}$$

- **MEU:** maximize expected utility; sequences need all sequences ⇒ **one-shot** here (Ch.17).
- Not a solution to AI: state needs perception/learning/KR/inference, probabilities a causal model and NP-hard BN inference (Ch.14), utilities search/planning; justification: matching the performance measure maximizes average score.

### 16.2 The Basis of Utility Theory (trang PDF 616–618)

- $A\succ B$ preferred, $A\sim B$ indifferent, $A\succeq B$ weak; objects: states or **lotteries** $L=[p_1,C_1;\dots;p_n,C_n]$; nontransitive $A\succ B\succ C\succ A$ over exchangeable goods ⇒ money pump (Fig. 16.1a).

#### Constraints on rational preferences

- Six **axioms of utility theory**:

| Axiom | Constraint |
|---|---|
| Orderability | $(A\succ B)\vee(B\succ A)\vee(A\sim B)$ |
| Transitivity | $(A\succ B)\wedge(B\succ C)\Rightarrow(A\succ C)$ |
| Continuity | $A\succ B\succ C\Rightarrow$ some $p$: $[p,A;1-p,C]\sim B$ |
| Substitutability | $A\sim B\Rightarrow[p,A;1-p,C]\sim[p,B;1-p,C]$ |
| Monotonicity | $A\succ B\Rightarrow(p>q\iff[p,A;1-p,B]\succeq[q,A;1-q,B])$ |
| Decomposability | $[p,A;1-p,[q,B;1-q,C]]\sim[p,A;(1-p)q,B;(1-p)(1-q),C]$ |

- **Utility principle:** axioms ⇒ real $U$: $U(A)>U(B)\iff A\succ B$, $U(A)=U(B)\iff A\sim B$.

#### And then there was Utility

- **MEU:** $U([p_1,S_1;\dots;p_n,S_n])=\sum_ip_iU(S_i)$ ⇒ Eq. (16.1); $U$'s existence ≠ explicit maximization (Ch.2).

### 16.3 Utility Functions (trang PDF 618–622)

#### The utility of money

- **Monotonic preference** for money says nothing about lotteries; $\$1$M sure vs coin for $\$0$/$\$3$M has EMV $\$1.5$M, yet $u(S_k)=5$, $u(S_{k+3M})=10$, $u(S_{k+1M})=8$ ⇒ $EU(Accept)=7.5<8=EU(Decline)$.
- Grayson (1960), Bernoulli (1738): $U(S_{k+n})=-263.31+22.09\log(n+150{,}000)$, $-\$150$k…$\$800$k: utility ≈ $\log$ money; concave for positive wealth, debt reverses it.
- Decreasing slope ⇒ $U(L)<u(S_{\text{EMV}(L)})$: **risk-averse**. **Certainty equivalent** $\$400$ (50–50 $\$1000$/$\$0$); **insurance premium** = EMV − CE > 0 ⇒ insurance; small changes linear ⇒ **risk-neutral**.

#### Utility scales and utility assessment

- $U'=k_1+k_2U$ behaviour-neutral; determinism: any monotonic transform ⇒ **value function** (chess vs backgammon, Ch.6).
- **Normalized** $u_\top=1$, $u_\bot=0$; $S$ vs **standard lottery** $[p,u_\top;(1-p),u_\bot]$ ⇒ $U(S)=p$; $u_\bot$ = death, and refusing to price life undervalues it.
- **Micromort** = $10^{-6}$ death chance; **QALY** = quality-adjusted life year.

#### Human judgment and fallibility (box, trang PDF 621)

- Normative, not descriptive: Allais (1953)/Tversky–Kahneman (1982): 80% of $\$4000$ vs 100% of $\$3000$; 20% of $\$4000$ vs 25% of $\$3000$.
- Most take $\$3000$ surely and 20% at $\$4000$, but $U(\$0)=0$ gives opposite inequalities ⇒ **no $U$ fits**; irrationality or **regret**.

### 16.4 Multiattribute Utility Functions (trang PDF 622–626)

#### Dominance

- **Strict dominance:** $S_1$ cheaper/quieter/safer ⇒ drop $S_2$ (Fig. 16.3); uncertain analog rare.
- **Stochastic dominance:** cost uniform $\$2.8$–$\$4.8$B vs $\$3.0$–$\$5.2$B ⇒ $S_1$ dominates given decreasing utility of cost (Fig. 16.4b); then $EU(A_1)\ge EU(A_2)$ for nondecreasing $U$; not implied by expected costs.
- Definition [KHÔNG RÕ: công thức bị mất trong raw, còn "…dominates $A_2$ on $X$ if"].

#### Preference structure and multiattribute utility

- Worst case $d^n$; $U(x_1,\dots,x_n)=f[f_1(x_1),\dots,f_n(x_n)]$, $f$ "hopefully" addition.

#### Preferences without uncertainty

- **Preference independence:** preference between $(x_1,x_2,x_3)$ and $(x_1',x_2',x_3)$ ignores $x_3$; airport Noise/Cost independent of Deaths (0.06, 0.13 or 0.01 deaths per million passenger miles), all pairs ⇒ **MPI**.
- Debreu (1960) ⇒ **additive value function** $V=\sum_iV_i(x_i)$, e.g. $-noise\times10^4-cost-deaths\times10^{12}$.

#### Preferences with uncertainty

- **Utility independence** over lotteries; **MUI** ⇒ **multiplicative utility** (Keeney, 1974): $n$ utilities + $n$ constants; additive needs more [KHÔNG RÕ: dạng ba thuộc tính bị mất].

### 16.5 Decision Networks (trang PDF 626–629)

- **Influence diagram** (Howard and Matheson, 1984) = **decision network**: Bayes net + actions + utilities.

#### Representing a decision problem with a decision network

| Node | Shape | Role |
|---|---|---|
| Chance | oval | random variable, distribution indexed by parents (decision nodes allowed) |
| Decision | rectangle | choice point; one node (Ch.17 for several) |
| Utility | diamond | utility of parent outcomes, tabulated or parameterized |

- Simplified: outcome chance nodes omitted ⇒ **action-utility table** (Fig. 16.6), a *compiled* form; future states never evidence.

#### Evaluating decision networks

- Set evidence; per decision value infer posteriors of utility parents; return argmax.

### 16.6 The Value of Information (trang PDF 629–633)

#### A simple example

- **Information value theory** judges sensing by its effect on later acts: $n$ blocks, one holds oil worth $C$, price $C/n$; surveying block 3 gives, with probability $1/n$, profit $(n-1)C/n$, else another block (oil $1/(n-1)$) gives $C/(n(n-1))$; expected

$$\tfrac1n\cdot\tfrac{(n-1)C}{n}+\tfrac{n-1}{n}\cdot\tfrac{C}{n(n-1)}=\tfrac{C}{n},$$

so information is worth up to $C/n$.

#### A general formula

- Value = expected gain from switching to a better action, averaged over $E_j$; perfect evidence ⇒ **VPI** (Exercise 16.11):

$$\mathrm{VPI}_E(E_j)=\sum_kP(E_j{=}e_{jk}\mid E)EU(a_{e_{jk}}\mid E,E_j{=}e_{jk})-EU(a\mid E);$$

*[dạng hiển thị bị mất trong raw — ghép từ định nghĩa, hai biểu thức $EU$, bước lấy trung bình]*

- Fig. 16.7: pays iff it likely changes the plan **and** the new plan is significantly better.

#### Properties of the value of information

- $\forall E,E_j:\mathrm{VPI}_E(E_j)\ge0$; subscripted by current information; **not additive**; **order-independent**: $\mathrm{VPI}_E(E_j,E_k)=\mathrm{VPI}_E(E_j)+\mathrm{VPI}_{E,E_j}(E_k)=\mathrm{VPI}_E(E_k)+\mathrm{VPI}_{E,E_k}(E_j)$.

#### Implementing an information-gathering agent

- Cost $Cost(E_j)$; `REQUEST`; pick max $VPI-Cost$, else act (Fig. 16.8); **myopic** (greedy) may act when two observations together would pay (Ch.12).

#### Decision analysis

- **Decision analysis** (1950s–60s): **decision maker** states preferences, **decision analyst** enumerates them.

### 16.7 Decision-Theoretic Expert Systems (trang PDF 633–635)

- **Likelihood ≠ importance:** the most likely diagnosis is useless if the third is lung cancer.
- Aortic coarctation (0.8% of children; surgery, angioplasty, medication; timing): (1) causal model; (2) simplify to a decision model (merge Treatment and Timing); (3) probabilities via Bayes' rule and marginalization, effects given causes; (4) utilities on a scale ($-1000$ death, $0$ recovery), patient or parents, multiattribute if many outcomes; (5) verify against a **gold standard**; (6) **sensitivity analysis**.

### 16.8 Summary (trang PDF 635–636)

- Probability says what to believe, utility what is wanted, decision theory what to do; axioms ⇒ utility function; the agent acts as if maximizing expected utility.
- Stochastic dominance decides without precise utilities; decision networks extend Bayes nets; VPI = expected improvement.

### Bibliographical and historical notes (trang PDF 636–638)

- Pascal's wager (1662); Bernoulli (1738); Ramsey (1931); von Neumann and Morgenstern (1944); Savage (1954); Keeney and Raiffa (1976); Wellman (1985); Howard and Matheson (1984); Shachter (1986); Howard (1966).

### Exercises 16.1–16.13 (trang PDF 638–641)

- 16.1 Almanac; 16.2 lottery; 16.3 St. Petersburg; 16.4–16.5 assessment; 16.6 micromort; 16.7 independence; 16.8–16.10 airport/VPI; 16.11 used car; 16.12 VPI proof; 16.13 code.

## Số liệu & dữ kiện (Examples & data)

| Dữ kiện | Giá trị | Trang PDF |
|---|---|---|
| Certainty equivalent | $\$400$ (50–50 $\$1000$/$\$0$) | 620 |
| Micromort / QALY | $\$20$ (1980); năm sống khoẻ | 622 |
| Value of life | $\$750$k–$\$2.6$M (1994) | 637 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Hầu hết công thức hiển thị bị mất trong text layer**; chỉ Eq. (16.1) còn số hiệu; ba chỗ mất đánh dấu `[KHÔNG RÕ]`: stochastic dominance, multiplicative ba thuộc tính, VPI.
2. **Sáu axiom không có số hiệu**; **MEU là normative** (box 621), **chỉ cho one-shot** (Ch.17).
3. **VPI myopic** có thể bỏ sót tổ hợp hai quan sát; VPI không cộng dồn; biết chính xác $\$3.8$B lại có thể không quyết được (footnote 624).
4. **Lỗi OCR đã sửa, có kiểm chứng:** `A1` → *AI*; `1/(n−It)` → $1/(n-1)$; `ul/u~` → $u_\bot/u_\top$.

## Nguồn gốc (Provenance)

- `knowledge_base/raw/book/chapters/16_making_simple_decisions.md` — 1273 dòng, `## [trang 613]` … `## [trang 641]`; `pdf_pages: 613-641`, `book_pages: 584-612`. Hình 16.1–16.9 không đọc được ảnh; trích dẫn nội bộ 2.4, 6, 10, 12, 13, 14, 17.

## Chủ đề liên quan (Related)

- [13 — Uncertainty](13_uncertainty.md) — nền xác suất (degree of belief, Bayes' rule); 16 lấy utility theory từ 13.1.
- [14 — Probabilistic reasoning](14_probabilistic_reasoning.md) — Bayesian network, NP-hard inference mà 16.1 dẫn; decision network = Bayes net + nodes.
- [17 — Making complex decisions](17_making_complex_decisions.md) — MDP/POMDP, nhiều decision node, quyết định tuần tự; khắc phục one-shot.
