---
name: design-supervised-learning-experiment
description: Design and defend a supervised classification/regression experiment — data protocol, representation, evaluation metric, noise and overfitting controls, ensembling, and the stated inductive bias. Use when labelled examples (x, f(x)) exist and someone must pick a learner and an accuracy measurement.
---

# Mục tiêu (Objective)

Convert a labelled dataset into a **defensible experiment design**: data protocol, one hypothesis representation plus the rejects, a named metric, noise/overfitting controls, an ensembling decision, and an explicit inductive-bias statement (AIMA 2e ch. 18–20). Deliverable: the design plus traceable evidence — never an accuracy number without the protocol behind it.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when:** labelled examples $(x,f(x))$ exist with discrete (**classification**) or continuous (**regression**) output; the representation is open among decision tree, naive Bayes, neural net, instance-based, SVM or ensemble; an accuracy claim must survive review; attributes may be irrelevant or missing.

**Do NOT use when:** no correct output values exist — unsupervised learning finds patterns only, and "a purely unsupervised agent cannot learn what to do" (PDF 678); feedback is reward, not a label — go to `../train-rl-agent/SKILL.md`; first-order prior knowledge should shrink the hypothesis space (EBL/RBL/ILP), the ch. 19 route: [19_knowledge_in_learning.md](../../knowledge_base/topics/19_knowledge_in_learning.md).

# Đầu vào cần có (Required inputs)

- Examples with descriptions, classifications and output type ($p$ positive, $n$ negative) — stop if absent.
- Attribute inventory and types (boolean, multivalued, continuous, missing) — else treat all as nominal, record it.
- Noise and prior knowledge: contradictory examples, determinations? Else assume clean and none, flag the risk.
- Budget (training, inference, memory) and the baseline to beat (else majority class).

# Quy trình từng bước (Step-by-step procedure)

1. **Classify the task in writing**: feedback, output type, attribute types, example count, stationarity assumption.
2. **Fix the data protocol first.** Split examples **disjointly** into training and test sets, learn on training only, report the fraction correct on test, and plot a **learning curve** over training size (source: 100 examples, 20 trials). For small data use **cross-validation**: hold out $1/k$ per run and average ($k=5$ or 10; $k=n$ leave-one-out).
3. **Build an interpretable baseline: decision-tree induction.** Test attributes at internal nodes, decisions at leaves; recurse on four cases — mixed (best attribute), one class (answer it), no examples (parent's majority default), no attributes (**noise** → majority vote). Choose the largest **information gain**, $\mathrm{Gain}(A)=I\!\left(\frac{p}{p+n},\frac{n}{p+n}\right)-\mathrm{Remainder}(A)$; on the restaurant data $p=n=6$ (1 bit) and $\mathrm{Gain}(\text{Patrons})=0.541$ bits, the highest, so Patrons is the root.
4. **Choose the representation** and record the rejects: **decision tree** (discrete attributes, readable rules, all Boolean functions; parity needs exponential trees); **naive Bayes** (many attributes, few examples, probabilities; $2n+1$ parameters; independence false for the restaurant domain); **neural net** (continuous inputs, abundant data; fits 100 restaurant examples; large weights memorise); **instance-based** (no training, irregular boundaries; stores all instances; width $b=(k/N)^{1/d}$ shrinks with dimension); **SVM** (high-dimensional, margin matters; only support vectors have $a_i>0$); **ensemble** (weak base learner; independence unrealistic, accuracy can fall after the peak).
5. **Name the metric and acceptance threshold**; keep train and test scores separate.
6. **Neutralise noise.** Contradictory examples cannot be fitted consistently: leaves report the majority class or relative frequencies.
7. **Control overfitting.** Irrelevant attributes have gain near zero, so test that null hypothesis: expected counts $\hat p_i=p(p_i+n_i)/(p+n)$ are $\chi^2$-distributed with $v-1$ degrees of freedom, a 5%-unlikely deviation revealing a pattern (**$\chi^2$ pruning**). Add cross-validation; use the **gain ratio** for multivalued attributes (RestaurantName would otherwise maximise gain); pick the highest-gain **split point** for continuous inputs; prefer **MAP/MDL** to pure ML, which makes a Bayes net fully connected and gives unobserved events zero probability.
8. **Decide ensembling.** With $M=5$ at least three must err, so independent errors below $1/10$ fall below $1/100$. **Boosting** keeps a weighted training set, $z_m=\log\frac{1-\text{error}_m}{\text{error}_m}$, multiplies correct weights by $\text{error}/(1-\text{error})$, and votes by weight. Stumps on 100 restaurant examples: 81% unboosted versus 93% at $M=5$; test accuracy peaks at 0.98 at $M=137$, then falls to 0.95.
9. **State the inductive bias and data requirement.** Ockham's razor plus a restricted hypothesis space is what makes generalisation possible; PAC needs **stationarity** and $N\ge\frac{1}{\epsilon}(\ln\frac{1}{\delta}+\ln|H|)$ examples for an $\epsilon$-approximately correct hypothesis with probability $1-\delta$.
10. **Validate and hand over** the report in *Acceptance criteria*.

# Quy tắc & ràng buộc (Rules & constraints)

1. **Never evaluate on training data**; a test-selected hypothesis needs fresh data.
2. **Consistency ≠ correctness**: fitting all 12 examples can still err unseen.
3. **Overfitting afflicts every learner**, non-random targets included; name the control.
4. **Smooth before predicting** — ML gives unobserved events zero probability; naive Bayes independence is an assumption.
5. **Ensembles need diversity and a stopping rule**; report accuracy against $M$.
6. **PAC bounds are worst case** ($|H|=2^{2^n}$ grows as $2^n$); an inductive bias the source never names must be marked `[KHÔNG RÕ: ...]`.

# Ví dụ (input → output)

**A. Restaurant domain.** Input: 12 examples, 10 Boolean/nominal attributes, WillWait, $p=n=6$. Output: supervised classification, stationary, noise risk; tree with Patrons at the root (gain 0.541); metric = test accuracy plus learning curve; controls = $\chi^2$ pruning, 10-fold cross-validation; rejected — perceptron (best plane 65%), naive Bayes (slightly below trees), k-NN (stores all 12); ensemble = boosted stumps, 81% → 93% at $M=5$.

**B. Handwritten digits.** Input: 60,000 labelled $20\times20$ images. Output: representation chosen by cost as well as error — 3-NN 2.4% at 1000 ms and 12 MB, a 400–300–10 net 1.6% at 10 ms, SVM 1.1%, humans 0.2%.

# Lỗi thường gặp & cách xử lý (Common errors)

1. Accuracy from the training set → hold out a disjoint test set; cross-validate when $n$ is small.
2. Tuning $k$, kernel width or layers on the test set → cross-validate only.
3. Consistent tree assumed correct / plain gain with an identifier attribute → $\chi^2$-prune, gain ratio, held-out scores.
4. Zero-probability ML estimates → virtual counts or priors.
5. Boosting past the peak → track accuracy against $M$.

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Task classified: feedback, output type, attribute types, stationarity.
- [ ] Split sizes and cross-validation $k$ fixed before modelling.
- [ ] One representation chosen, two rejected with reasons; metric and threshold named, train and test scores separate.
- [ ] Noise handling, overfitting control, ensemble decision (base learner, $M$, trend) and inductive bias recorded or marked `[KHÔNG RÕ: ...]`; no unfinished markers; figures traceable.

# Tham chiếu knowledge base (KB references)

- [Chapter 18 — Learning from Observations](../../knowledge_base/topics/18_learning_from_observations.md) — trees, gain, overfitting, boosting, PAC.
- [Chapter 19 — Knowledge in Learning](../../knowledge_base/topics/19_knowledge_in_learning.md) — entailment constraint, version space, inductive bias.
- [Chapter 20 — Statistical Learning Methods](../../knowledge_base/topics/20_statistical_learning.md) — MAP/ML, naive Bayes, instance-based, neural nets, SVMs.
- [Skill: train-rl-agent](../train-rl-agent/SKILL.md) — when feedback is reward rather than a label.

# Nguồn gốc (Provenance)

- Russell & Norvig, *AIMA*, 2nd ed., ch. 18 (PDF 678–706), ch. 19 (PDF 707–740), ch. 20 (PDF 741–791); book page = PDF page − 29.
- Anchors: feedback and unsupervised limit (678); Ockham (679); recursion (684–686); gain, Patrons 0.541 (688–689); overfitting, $\chi^2$, cross-validation (690–692); boosting 81/93, peak 0.98 at $M=137$ (693–696); PAC (697–699); naive Bayes (747–748); instance-based (762–765); neural nets (769–776); SVM (778–780); digits (780–783).
- `[KHÔNG RÕ: cụm "inductive bias" không xuất hiện nguyên văn trong ch. 18; nội dung tương ứng là ràng buộc không gian giả thuyết cộng Ockham's razor]`. `[KHÔNG RÕ: các công thức $I$, Remainder, Gain và $N\ge\frac{1}{\epsilon}(\ln\frac{1}{\delta}+\ln|H|)$ mất ký hiệu khi trích xuất; dựng lại từ ngữ cảnh, khớp topic 18]`.
- Out-of-source note: the representation checklist, input list and acceptance list are editorial.

# Phụ lục: bảng chọn nhanh (Appendix: quick selection table)

- Readable rules, discrete attributes → tree.
- Few examples, probabilities → naive Bayes.
- Continuous, large data → neural net or SVM.
- No training budget → k-NN.
- Weak base learner → boosted ensemble.
