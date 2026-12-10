---
source: AIMA 2nd edition, Chapter 18 "Learning from Observations", PDF pp. 678-706 (book pp. 649-677)
topics: [inductive learning, decision trees, information gain, overfitting, boosting, PAC learning]
last_processed: 2026-12-09
---

# Chapter 18 — Learning from Observations (Học từ quan sát)

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| 18.1 | Introduction | Three design issues; feedback types. | 678 |
| 18.2 | Inductive Learning | Hypotheses, Ockham's razor, realizability. | 679 |
| 18.3 | Learning Decision Trees | Trees as performance elements; induction. | 682 |
| 18.3.1 | Decision trees as performance elements | Attribute tests, leaves, classification. | 682 |
| 18.3.2 | Expressiveness of decision trees | All Boolean functions; parity exponential. | 684 |
| 18.3.3 | Inducing decision trees from examples | Four cases; DECISION-TREE-LEARNING. | 684 |
| 18.3.4 | Choosing attribute tests | Entropy, information gain. | 688 |
| 18.3.5 | Assessing the performance of the learning algorithm | Train/test split, learning curve. | 689 |
| 18.3.6 | Noise and overfitting | $\chi^2$ pruning, cross-validation. | 690 |
| 18.3.7 | Broadening the applicability of decision trees | Missing, multivalued, continuous attributes. | 692 |
| 18.4 | Ensemble Learning | Enlarged hypothesis space; boosting. | 693 |
| 18.5 | Why Learning Works: Computational Learning Theory | PAC, stationarity, sample complexity. | 697 |
| 18.5.1 | How many examples are needed? | Error, $\epsilon$-ball, sample bound. | 698 |
| 18.5.2 | Learning decision lists | $k$-DL size; greedy learning. | 699 |
| 18.5.3 | Discussion | Identification in the limit; worst case. | 701 |
| 18.6 | Summary | Chapter recap. | 702 |
| — | Bibliographical and Historical Notes | Ockham, ID3, C4.5, boosting, VC theory. | 703 |
| — | Exercises | Exercises 18.1–18.15. | 705 |

## Tóm tắt (Summary)

Chapter 18 treats **inductive learning from observations**: finding a hypothesis $h$ approximating an unknown $f$ from examples $(x,f(x))$. It covers feedback types, Ockham's razor, and the hypothesis space; builds decision-tree induction on information gain; measures performance with test sets and learning curves; covers noise, overfitting, pruning, cross-validation, and boosting; and shows via computational learning theory that consistency with enough examples yields **probably approximately correct** hypotheses only under an inductive bias restricting the hypothesis space.

## Nội dung chi tiết (Detailed content)

### 18.1 Introduction (Giới thiệu)

"Percepts should be used not only for acting, but also for improving the agent's ability to act in the future." A learning agent is a performance element plus a learning element, shaped by three issues: which components are learned, what feedback exists, what representation is used.

Supervised learning supplies correct output values: it is "learning a function from examples of its inputs and outputs" — **classification** for discrete outputs, **regression** for continuous. Unsupervised learning finds patterns with no outputs ("good" vs "bad traffic days"), and a purely unsupervised agent "cannot learn what to do." Reinforcement learning learns from reward (no tip at journey's end, Ch. 21) and is the most general. Full observability exposes action effects, allowing supervised methods; partial observability hides them.

### 18.2 Inductive Learning (Học quy nạp)

An **example** is a pair $(x,f(x))$. Pure inductive inference: *given examples of $f$, return a function $h$ approximating $f$.* $h$ is a **hypothesis**; a good one **generalizes** to unseen examples — the **fundamental problem of induction**.

$H$, the **hypothesis space**, holds the hypotheses considered (Figure 18.1: polynomials of degree at most $k$). A **consistent** hypothesis agrees with all data, yet a line and a degree-7 polynomial both fit. **Ockham's razor** prefers the simplest consistent hypothesis. For nondeterministic functions "there is an inevitable tradeoff between the complexity of the hypothesis and the degree of fit to the data" (Ch. 20). A problem is **realizable** if $H$ contains $f$, else **unrealizable**; we cannot usually tell. All Turing machines as $H$ maximize expressiveness, but consistency becomes undecidable and $h(x)$ slow.

### 18.3 Learning Decision Trees (Học cây quyết định)

### 18.3.1 Decision trees as performance elements

Internal nodes test attributes; leaves return decisions. Attributes: Alternate, Bar, Fri/Sat, Hungry, Patrons, Price, Raining, Reservation, Type, WaitEstimate. Figure 18.2 ignores Price and Type; Patrons = Full with WaitEstimate = 0-10 is positive.

### 18.3.2 Expressiveness of decision trees

Each tree asserts $\forall s \; WillWait(s) \Leftrightarrow (P_1(s)\lor\cdots\lor P_n(s))$, each $P_i$ a conjunction along a root-to-positive-leaf path. It is "in a sense, propositional" (unary predicates), so relations between objects escape it. Trees cover all Boolean functions, but **parity** and **majority** need exponentially large ones: with $2^n$ truth-table rows there are $2^{2^n}$ functions; six attributes give $2^{2^6}=18{,}446{,}744{,}073{,}709{,}551{,}616$.

### 18.3.3 Inducing decision trees from examples

The training set holds 12 examples (Figure 18.3; $x_1,x_3,\dots$ positive). One path per example is consistent but "just memorizes the observations"; the smallest consistent tree is intractable to find. Four cases recurse: mixed — choose the best attribute; one class — answer it; no examples — the parent's majority default; no attributes — **noise**, resolved by majority vote.

```
function DECISION-TREE-LEARNING(examples, attribs, default) returns a tree
  if examples is empty then return default
  else if all examples have the same classification then return it
  else if attribs is empty then return MAJORITY-VALUE(examples)
  else best ← CHOOSE-ATTRIBUTE(examples); m ← MAJORITY-VALUE(examples)
       for each value v_i of best do
         add branch v_i with DECISION-TREE-LEARNING({e: best = v_i}, attribs − best, m)
       return tree
```

### 18.3.4 Choosing attribute tests

Information is measured in bits (Shannon and Weaver, 1949):
$$I(P(v_1),\dots,P(v_n)) = \sum_{i=1}^{n} P(v_i)\log_2 \frac{1}{P(v_i)}.$$

A fair coin gives 1 bit; a coin loaded to 99% heads gives $I(1/100,99/100)=0.08$ bits. With $p$ positives and $n$ negatives the requirement is $I(p/(p+n),n/(p+n))$ — 1 bit when $p=n=6$:

$$\mathrm{Remainder}(A)=\sum_{i=1}^{v}\frac{p_i+n_i}{p+n} I\!\left(\frac{p_i}{p_i+n_i},\frac{n_i}{p_i+n_i}\right), \qquad \mathrm{Gain}(A)=I\!\left(\frac{p}{p+n},\frac{n}{p+n}\right)-\mathrm{Remainder}(A).$$

CHOOSE-ATTRIBUTE takes the largest gain: $\mathrm{Gain}(\text{Patrons})=0.541$ bits, the highest, so Patrons is the root.

### 18.3.5 Assessing the performance of the learning algorithm

Split examples disjointly into a **training** and a **test set**, learn $h$, and measure the fraction correctly classified. The **learning curve** (Figure 18.7: 100 examples, 20 trials) rises with training size.

### 18.3.6 Noise and overfitting

Contradictory examples cannot be fitted consistently; leaves then report the majority class or relative frequencies. Irrelevant attributes let the learner fake consistency: a die-roll domain described by Day, Month, and Color yields an exact but "totally spurious" tree, whereas one leaf with probabilities near 1/6 is wanted. That is **overfitting**, which "afflicts every kind of learning algorithm." Irrelevant attributes have gain near zero, so **pruning** tests that null hypothesis: deviations from expected counts $\hat p_i=p(p_i+n_i)/(p+n)$ are $\chi^2$-distributed with $v-1$ degrees of freedom, a 5%-unlikely deviation revealing a pattern (**$\chi^2$ pruning**). **Cross-validation** holds out $1/k$ per run and averages ($k$ = 5, 10; $k=n$ leave-one-out).

### 18.3.7 Broadening the applicability of decision trees

*Missing data*: follow all branches with frequency weights, adapting the gain formula. *Multivalued attributes*: RestaurantName would maximize gain yet be useless — use the gain ratio. *Continuous inputs*: pick the **split point** of highest gain (e.g., Weight > 160), the costliest step in applications. *Continuous outputs*: a **regression tree** puts a linear function at each leaf.

### 18.4 Ensemble Learning (Học tổ hợp)

An **ensemble** combines predictions, e.g., a hundred trees voting. With $M=5$, at least three must err; independent errors of probability $p$ below 1/10 fall below 1/100. Diversity lowers their error correlation. Ensembles enlarge the hypothesis space: conjoining three linear thresholds yields a triangular region absent from it (Figure 18.8). **Boosting** uses a **weighted training set** ($w_j>0$): weights start equal, misclassified examples gain weight after each hypothesis, and the final hypothesis is a weighted-majority vote. ADABOOST sets $z_m=\log\frac{1-\text{error}_m}{\text{error}_m}$ and multiplies correct weights by $\text{error}/(1-\text{error})$. If the base learner is a **weak learning algorithm** (weighted error slightly above 50%), ADABOOST fits the training data perfectly for large enough $M$, "no matter how inexpressive the original hypothesis space." With **decision stumps** on 100 restaurant examples, accuracy is 81% unboosted versus 93% at $M=5$; test accuracy peaks at 0.98 at $M=137$, then falls to 0.95 — contrary to a naive Ockham reading.

### 18.5 Why Learning Works (Vì sao học được)

**PAC.** Computational learning theory holds that "any hypothesis that is seriously wrong will almost certainly be 'found out' with high probability after a small number of examples." Consistency with enough examples makes a hypothesis **probably approximately correct**; returning such hypotheses defines **PAC-learning**. The key assumption is **stationarity**: training and test sets are drawn randomly and independently from the same distribution.

### 18.5.1 How many examples are needed?

With $D$ the distribution, $H$ the hypotheses, and $\mathrm{error}(h)=P(h(x)\neq f(x))$, $h$ is approximately correct if $\mathrm{error}(h)<\epsilon$ — inside the **$\epsilon$-ball** around $f$, outside which lies $H_{bad}$. Any $h_b\in H_{bad}$ agrees with all $N$ examples with probability at most $(1-\epsilon)^N$, so $P(H_{bad}\text{ consistent})\le|H|(1-\epsilon)^N$; requiring at most $\delta$, with $1-\epsilon\le e^{-\epsilon}$, gives $N\ge\frac{1}{\epsilon}(\ln\frac{1}{\delta}+\ln|H|)$, the **sample complexity**. Since $|H|=2^{2^n}$ it grows as $2^n$: no better than a lookup table. Unrestricted spaces cannot be learned, restricted ones may exclude $f$.

### 18.5.2 Learning decision lists

A **decision list** is a series of tests, each a conjunction of literals; the first succeeding test returns its value. Tests of at most $k$ literals give **$k$-DL** (containing $k$-DT); the number of such lists is $|k\text{-DL}(n)|=2^{O(n^k\log_2(n^k))}$, so polynomial sample complexity suffices and any consistent-decision-list algorithm PAC-learns $k$-DL. DECISION-LIST-LEARNING greedily adds a test matching a uniformly classified subset, removes those examples, and recurses.

### 18.5.3 Discussion

Identification in the limit demands an exact match to $f$ — order hypotheses by simplicity, keep the simplest consistent one — but may need enormous data and time, so PAC theory settles for predictive accuracy. Pure inductive learning without prior knowledge "is generally very hard."

### 18.6 Summary (Tóm tắt chương)

Learning's form depends on the performance element, the component improved, and the feedback; correct feedback makes it supervised (inductive) learning — classification or regression. Consistent, Ockham-simple hypotheses are the goal; decision trees with information gain find them.

## Số liệu & dữ kiện (Numbers & facts)

| Item | Value | Page (PDF) |
|---|---|---|
| Restaurant examples | 12, with $p=n=6$ (1 bit) | 685, 688 |
| Gain of Patrons | 0.541 bits, highest | 689 |
| Boolean functions, 6 attributes | $2^{2^6}=18{,}446{,}744{,}073{,}709{,}551{,}616$ | 684 |
| Learning curve | 100 examples, 20 trials | 690 |
| Cross-validation | $k$ = 5 or 10; $k=n$ leave-one-out | 692 |
| Stumps unboosted / $M=5$ | 81% / 93% | 694 |
| Test peak | 0.98 at $M=137$, then 0.95 | 696 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **Consistent ≠ correct**: the tree of Figure 18.6 fits all 12 examples yet errs on unseen cases.
- **Memorization does not generalize**; the smallest consistent tree is intractable to find.
- **Peeking invalidates estimates**: a hypothesis picked by its test-set score needs a new test set, "too difficult" in practice.
- **Overfitting is universal**, striking even non-random targets; irrelevant attributes fake consistency.
- **Ensembles**: independence is unrealistic, and test accuracy declines after $M=137$; **PAC bounds are worst-case**.
- `[KHÔNG RÕ: mục 18.1 không in số hiệu trong raw; số 18.1 suy ra từ "Section 18.2" ở trang 680]`
- `[KHÔNG RÕ: cụm "inductive bias" không xuất hiện nguyên văn; nội dung tương ứng là ràng buộc không gian giả thuyết cộng Ockham's razor]`
- `[KHÔNG RÕ: các công thức I(...), Remainder, Gain, N ≥ (1/ε)(ln(1/δ)+ln|H|) mất ký hiệu khi trích xuất; dựng lại từ ngữ cảnh, dạng cuối suy từ |H|(1−ε)^N ≤ δ và 1−ε ≤ e^−ε]`

## Nguồn gốc (Provenance)

- AIMA 2nd edition, Chapter 18, book pp. 649–677 = PDF pp. 678–706.
- Raw: `raw/book/chapters/18_learning_from_observations.md`, read in full (1434 lines); Figures 18.1–18.15 and Exercises 18.1–18.15 supply pseudocode, tables, and numbers.
- Credited in the notes: Ockham, EPAM (Feigenbaum, 1961), ID3 (Quinlan, 1979), C4.5, CART, bagging (Breiman, 1996), boosting (Schapire, 1990; Freund & Schapire, 1996), PAC (Valiant, 1984), VC dimension (Vapnik & Chervonenkis, 1971).

## Chủ đề liên quan (Related topics)

- [19_knowledge_in_learning.md](19_knowledge_in_learning.md) — first-order inductive learning, prior knowledge, version space.
- [20_statistical_learning.md](20_statistical_learning.md) — Bayesian learning, neural networks, SVMs.
