---
source: AIMA 2nd edition, Ch. 14 "Probabilistic Reasoning", book pp. 492-536 (PDF pp. 521-565)
topics: [Bayesian networks, conditional independence, exact inference, variable elimination, sampling, MCMC, relational probability models, Dempster-Shafer, fuzzy logic]
last_processed: 2026-12-09
---

# Chương 14. Probabilistic Reasoning (Lập luận xác suất)

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt | Trang PDF |
|---|---|---|---|
| 14.1 | Representing Knowledge in an Uncertain Domain | DAG plus CPTs | 522 |
| 14.2 | The Semantics of Bayesian Networks | Two equivalent semantics | 524 |
| 14.2.1 | Representing the full joint distribution | Eq. 14.1 | 524 |
| 14.2.2 | A method for constructing Bayesian networks | Chain rule | 525 |
| 14.2.3 | Compactness and node ordering | Sparsity | 525 |
| 14.2.4 | Conditional independence relations in Bayesian networks | Blanket | 528 |
| 14.3 | Efficient Representation of Conditional Distributions | Canonical CPT families | 529 |
| 14.3.1 | Bayesian nets with continuous variables | Hybrid nets | 530 |
| 14.4 | Exact Inference in Bayesian Networks | Exact posterior inference | 533 |
| 14.4.1 | Inference by enumeration | $O(2^n)$ | 533 |
| 14.4.2 | The variable elimination algorithm | Factors | 536 |
| 14.4.3 | The complexity of exact inference | NP-hard | 538 |
| 14.4.4 | Clustering algorithms | Clusters | 539 |
| 14.5 | Approximate Inference in Bayesian Networks | Monte Carlo approximation | 540 |
| 14.5.1 | Direct sampling methods | Prior | 540 |
| 14.5.2 | Rejection sampling in Bayesian networks | Rejection | 541 |
| 14.5.3 | Likelihood weighting | Weights | 543 |
| 14.5.4 | Inference by Markov chain simulation | MCMC | 545 |
| 14.5.5 | The MCMC algorithm | Gibbs | 545 |
| 14.5.6 | Why MCMC works | Balance | 546 |
| 14.6 | Extending Probability to First-Order Representations | Relational probability models | 548 |
| 14.7 | Other Approaches to Uncertain Reasoning | Alternative calculi | 552 |
| 14.7.1 | Rule-based methods for uncertain reasoning | Locality | 553 |
| 14.7.2 | Representing ignorance: Dempster-Shafer theory | Belief | 554 |
| 14.7.3 | Representing vagueness: Fuzzy sets and fuzzy logic | Vagueness | 555 |
| 14.8 | Summary | Chapter recap | 557 |

## Tóm tắt (Summary)

The chapter builds the representation that makes probability usable: the Bayesian network, "a directed graph in which each node is annotated with quantitative probability information," whose topology encodes conditional independence and whose CPTs fix the semantics via $P(x_1,\ldots,x_n)=\prod_i P(x_i\,|\,parents(X_i))$. Exact inference is linear on polytrees but NP-hard generally, so Monte Carlo approximation and relational probability models follow, with a critique of rule-based, Dempster-Shafer and fuzzy alternatives.

## Nội dung chi tiết

### 14.1 Representing Knowledge in an Uncertain Domain

"A Bayesian network is a directed graph in which each node is annotated with quantitative probability information": links mean "X is said to be a parent of Y", nodes hold $P(X_i\,|\,Parents(X_i))$; CPT rows are conditioning cases ("a miniature atomic event") summing to 1.

### 14.2 The Semantics of Bayesian Networks

Two equivalent readings: joint distribution (construction) or independence statements (inference).

#### 14.2.1 Representing the full joint distribution

$P(x_1,\ldots,x_n)=\prod_{i=1}^{n}P(x_i\,|\,parents(X_i))$ (Eq. 14.1): each entry is "the product of the appropriate elements of the conditional probability tables."

#### 14.2.2 A method for constructing Bayesian networks

The chain rule gives $P(X_i\,|\,X_{i-1},\ldots,X_1)=P(X_i\,|\,Parents(X_i))$ (Eq. 14.2) when $Parents(X_i)\subseteq\{X_{i-1},\ldots,X_1\}$: parents are the direct influencers.

#### 14.2.3 Compactness and node ordering

"Locally structured (also called sparse) systems" need $n2^k$ numbers against $2^n$; a reversed ordering needs 31 probabilities.

#### 14.2.4 Conditional independence relations in Bayesian networks

"A node is conditionally independent of its non-descendants, given its parents," and of all others given its Markov blanket (parents, children, children's parents); d-separation is omitted.

### 14.3 Efficient Representation of Conditional Distributions

Canonical distributions replace $O(2^k)$ tables: *deterministic nodes* fix the child exactly; *noisy-OR* (all causes listed, a *leak node*, independent inhibition) gives $P(\neg child)=\prod_{i\in\text{true parents}}q_i$, so CPCS needs 8,254 values instead of 133,931,430.

#### 14.3.1 Bayesian nets with continuous variables

Discretization is lossy; a mixed network is a *hybrid Bayesian network*. A *linear Gaussian* uses $P(c|h,subsidy)=N(a_t h+b_t,\sigma_t^2)(c)$ or $P(c|h,\neg subsidy)=N(a_f h+b_f,\sigma_f^2)(c)$, giving a multivariate Gaussian joint, or a *conditional Gaussian* (CG) with discrete parents. A discrete child uses the *probit* $\Phi((-c+\mu)/\sigma)$ or *logit* $1/(1+\exp(-a\cdot c+b))$.

### 14.4 Exact Inference in Bayesian Networks

Inference computes "the posterior probability distribution for a set of query variables, given some observed event", e.g. $P(Burglary|j,m)=(0.284,0.716)$.

#### 14.4.1 Inference by enumeration

Each term of $P(X|e)=\alpha\sum_Y P(X,e,y)$ is a CPT product; depth-first evaluation uses linear space and $O(2^n)$ time.

```text
function ENUMERATION-ASK(X, e, bn) returns distribution over X
  for each value x_i of X do
    Q(x_i) <- ENUMERATE-ALL(VARS[bn], e with X=x_i)
  return NORMALIZE(Q(X))

function ENUMERATE-ALL(vars, e) returns real
  if EMPTY?(vars) then return 1.0
  Y <- FIRST(vars)
  if Y has value y in e then return P(y|Parents(Y)) x ENUMERATE-ALL(REST(vars), e)
  else return sum_y P(y|Parents(Y)) x ENUMERATE-ALL(REST(vars), e_y)
```

#### 14.4.2 The variable elimination algorithm

Factors combine by *pointwise product* over the union of their variables, $f(x_1..x_j,y_1..y_k,z_1..z_l)=f_1(x_1..x_j,y_1..y_k)f_2(y_1..y_k,z_1..z_l)$, then variables are *summed out*. ELIMINATION-ASK builds a factor per variable, sums out hidden ones, normalizes and prunes non-ancestors: for $P(JohnCalls|Burglary)$, $\sum_m P(m|a)=1$ removes MaryCalls.

#### 14.4.3 The complexity of exact inference

The largest factor dominates. In *polytrees* ("at most one undirected path between any two nodes") inference is linear in network size; *multiply connected* networks can be exponential because inference subsumes propositional inference and is NP-hard — indeed #P-hard, "strictly harder than NP-complete problems."

#### 14.4.4 Clustering algorithms

Clustering merges nodes until the graph is a polytree, then message passing gives $O(n)$ for all posteriors.

| Algorithm | Exact? | Cost |
|---|---|---|
| Variable elimination | yes | polytrees |
| Clustering | yes | $O(n)$ |
| Likelihood weighting | no | degrades |

### 14.5 Approximate Inference in Bayesian Networks

*Monte Carlo* accuracy "depends on the number of samples generated."

#### 14.5.1 Direct sampling methods

PRIOR-SAMPLE samples in topological order from $P(X_i\,|\,parents(X_i))$, so $S_{ps}=\prod_i P(x_i\,|\,parents(X_i))=P(x_1,\ldots,x_n)$: *consistent* estimates (511/1000 → 0.511).

#### 14.5.2 Rejection sampling in Bayesian networks

Discard samples inconsistent with $e$, normalize the rest: consistent, but it "rejects so many samples," the consistent fraction falling exponentially with evidence variables.

#### 14.5.3 Likelihood weighting

Fix the evidence, sample $X$ and $Y$, weight each event by $w(z,e)=\prod_{i=1}^{m}P(e_i\,|\,parents(E_i))$ (Eq. 14.7); as $S_{ws}(z,e)w(z,e)=P(z,e)$ estimates stay consistent, though weights collapse with much evidence.

#### 14.5.4 Inference by Markov chain simulation

MCMC makes "a random change to the preceding event," sampling one nonevidence variable given its Markov blanket, and so flips one variable at a time.

#### 14.5.5 The MCMC algorithm

MCMC-ASK resamples each $Z_i$ from $P(Z_i\,|\,mb(Z_i))$; 20/60 visits give (0.25,0.75).

#### 14.5.6 Why MCMC works

Stationarity needs $\pi(x')=\sum_x\pi(x)q(x\to x')$ (Eq. 14.9); *detailed balance* $\pi(x)q(x\to x')=\pi(x')q(x'\to x)$ (Eq. 14.10) implies it. The *Gibbs sampler* $q(x\to x')=P(x_i'\,|\,\bar{x}_i,e)$ satisfies it for $\pi(x)=P(x|e)$, with $P(x_i\,|\,mb(X_i))=\alpha\,P(x_i\,|\,parents(X_i))\prod_{y_j\in Children(X_i)}P(y_j\,|\,parents(Y_j))$ (Eq. 14.11).

### 14.6 Extending Probability to First-Order Representations

A first-order KB assigns $P(\phi)=\sum_{M:\phi\text{ true}}P(M)$ over infinitely many models, so *RPMs* restrict the language: *simple functions* map objects to values (Intelligence(Jones)) and are the variables, *complex functions* map objects to objects (Advisor(Jones)); parents come from quantified assertions, and under unique names and acyclicity each RPM gives an equivalent finite network, extensible to *recursive*, *relational* and *identity* uncertainty.

### 14.7 Other Approaches to Uncertain Reasoning

Laplace (1819) called probability "common sense reduced to calculation," yet probabilistic AI lost favour after 1975.

#### 14.7.1 Rule-based methods for uncertain reasoning

*Locality*, *detachment* and *truth-functionality* all fail: beliefs need the Markov blanket, and $P(H_1\vee T_1)=1$ while $P(H_1\vee H_2)=0.75$. Chaining also loops, and explaining away is inverted. *Certainty factors* (MYCIN) worked only for diagnostic, singly connected rule sets; Heckerman (1986) matched polytree inference there.

#### 14.7.2 Representing ignorance: Dempster-Shafer theory

A *belief function* $Bel(X)$ measures evidential support, separating ignorance: without evidence $Bel(Heads)=0$ **and** $Bel(\neg Heads)=0$; with 90% testimony for a fair coin, $Bel(Heads)=Bel(\neg Heads)=0.45$ — interval $[0.45,0.55]$. Decision-making fails, and utility remains unclear.

#### 14.7.3 Representing vagueness: Fuzzy sets and fuzzy logic

Fuzzy sets grade "how well an object satisfies a vague description": with Nate's height known, "tall" is only "sort of" true, so "fuzzy set theory is not a method for uncertain reasoning at all." Truth-functionality gives $T(A\wedge B)=\min(T(A),T(B))$, $T(A\vee B)=\max(T(A),T(B))$, $T(\neg A)=1-T(A)$, hence $T(Tall(Nate)\wedge\neg Tall(Nate))=0.4$ when $T=0.6$.

### 14.8 Summary

A DAG with one distribution per node encodes independence; exact inference is linear on polytrees but intractable generally; RPMs lift it to first-order representations.

### Ví dụ chuẩn của chương: mạng "burglar alarm" (Figure 14.2, PDF 522–523)

> Phần này bổ sung để ghi lại **ví dụ trung tâm** của chương (mạng 5 node được dùng xuyên suốt §14.1–14.4).

**Bối cảnh (nguyên văn, dịch):** "a new **burglar alarm** installed at home. It is fairly reliable at detecting a burglary, but also responds on occasion to **minor earthquakes**." — "(This example is due to **Judea Pearl**, a resident of Los Angeles — hence the acute interest in earthquakes.)"

**Năm node và ký hiệu trong CPT** (Figure 14.2): "the letters **B, E, A, J, and M** stand for **Burglary, Earthquake, Alarm, JohnCalls, and MaryCalls**, respectively."

**Topology (nguyên văn, dịch):** "the topology shows that **burglary and earthquakes directly affect the probability of the alarm's going off**, but **whether John and Mary call depends only on the alarm**." — "The network thus represents our assumptions that they **do not perceive any burglaries directly**, they **do not notice the minor earthquakes**, and they **do not confer before calling**."

**Bài học về "laziness and ignorance" (nguyên văn, dịch):** "the network **does not have nodes** corresponding to Mary's currently listening to loud music or to the telephone ringing and confusing John. These factors are **summarized in the uncertainty associated with the links** from Alarm to JohnCalls and MaryCalls. This shows both **laziness and ignorance** in operation: it would be a **lot of work** to find out why those factors would be more or less likely in any particular case, and we have **no reasonable way to obtain the relevant information** anyway."

**Các yếu tố được "gộp" vào xác suất (nguyên văn, dịch):** "The probabilities actually summarize a potentially **infinite set of circumstances** in which the alarm might fail to go off (**high humidity, power failure, dead battery, cut wires, a dead mouse stuck inside the bell**, etc.) or John or Mary might fail to call and report it (**out to lunch, on vacation, temporarily deaf, passing helicopter**, etc.)."

**Kết luận của sách:** "In this way, **a small agent can cope with a very large world**, at least approximately. The **degree of approximation can be improved** if we introduce **additional relevant information**."

**Hai khái niệm CPT được định nghĩa ở đây:**

| Thuật ngữ | Định nghĩa (nguyên văn, dịch) |
|---|---|
| **Conditional probability table (CPT)** | "each distribution is shown as a **conditional probability table**" — dùng được cho **biến rời rạc**; biến liên tục cần biểu diễn khác (§14.2) |
| **Conditioning case** | "just a **possible** …" `[KHÔNG RÕ: câu định nghĩa bị cắt trong raw tại trang 523]` — mỗi hàng trong CPT chứa xác suất có điều kiện của **mỗi giá trị node** cho một **conditioning case** |

> `[KHÔNG RÕ: các **giá trị số** trong CPT của Figure 14.2 không có trong lớp văn bản (hình là ảnh); chỉ tên node và cấu trúc topology được ghi lại]`

## Số liệu & dữ kiện

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Free CPT values, $k$ Boolean parents | $2^k$ | 495 |
| Joint entry $P(j,m,a,\neg b,\neg e)$ | $0.000628$ | 495 |
| Burglary posterior after both calls | $(0.284,0.716)$ | 505 |
| Enumeration weights | $0.00059224$, $0.0014919$ | 505 |
| Size at $n=30$, $k=5$ | 960 vs. over a billion | 497 |
| Noisy-OR inhibitions | 0.6, 0.2, 0.1 | 500 |
| CPCS | 448 nodes, 906 links, 8,254 vs. 133,931,430 | 501 |
| Rejection, 100 samples | (0.296,0.704) vs. (0.3,0.7) | 513 |
| Likelihood weight | 0.099 | 514 |
| MCMC visits | 20/60 → (0.25,0.75) | 517 |
| Dempster-Shafer belief | 0.45, 0.45; $[0.45,0.55]$ | 525-526 |
| Fuzzy contradiction | 0.4 given $T=0.6$ | 527 |

## Ngoại lệ & cảnh báo

- **Query assumptions.** The query variable is not evidence (else a point mass) and is single; joint queries extend easily (p. 504). $P(e)$ denotes both $P(E=true)$ and $P(E=e)$ (p. 505).
- **d-separation omitted** as "not needed for deriving the algorithms" (p. 499); **ergodicity** is needed for a unique stationary distribution (p. 517).
- **Sampling pathologies.** Rejection's acceptance falls exponentially; likelihood weights collapse with extensive evidence; consistency holds only as $N\to\infty$, and no polynomial-time approximation scheme exists (Dagum and Luby 1993); clustering leaves exponential CPT construction (p. 510). Linear Gaussian price can go negative, so the model "is reasonable only if the harvest size is limited to a narrow range" (p. 502).
- **Extraction gaps.** `[KHÔNG RÕ: trang PDF 564 không có lớp văn bản (scan/ảnh), bài tập bị thiếu]`; `[KHÔNG RÕ: bảng noisy-OR ở PDF 530 lỗi trích xuất]`; `[KHÔNG RÕ: hình 14.4(b) mất chi tiết]`.

## Nguồn gốc (Provenance)

- Nguồn duy nhất: `raw/book/chapters/14_probabilistic_reasoning.md` (Ch. 14, sách tr. 492-536, PDF tr. 521-565; trang sách = PDF − 29), đọc trọn 2.073 dòng.
- Trích dẫn đã chuẩn hoá lỗi OCR; không thêm gì ngoài nguồn.

## Chủ đề liên quan

- [13_uncertainty.md](13_uncertainty.md) — probability semantics, independence, Bayes' rule, the joint factorised here.
- [15_probabilistic_reasoning_over_time.md](15_probabilistic_reasoning_over_time.md) — temporal models, Markov chains, Metropolis-Hastings, identity uncertainty.
- [20_statistical_learning.md](20_statistical_learning.md) — sigmoid/logit units; learning CPTs from data.
