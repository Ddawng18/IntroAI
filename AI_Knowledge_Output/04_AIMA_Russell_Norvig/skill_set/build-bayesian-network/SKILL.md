---
name: build-bayesian-network
description: Design a Bayesian network (DAG topology plus one CPT per node), verify its factorisation semantics, then choose exact (enumeration, variable elimination) or approximate (rejection, likelihood weighting, MCMC) inference and state its cost. Use when an uncertain domain has many variables with sparse direct influences and posterior queries must be answered at scale.
---

# Mục tiêu (Objective)

Produce a **Bayesian network** — "a directed graph in which each node is annotated with quantitative probability information" — plus a defended posterior: a DAG whose parent sets are the argued **direct influencers**; one conditional distribution per node; a numeric check of $P(x_1,\dots,x_n)=\prod_i P(x_i\mid parents(X_i))$; a named inference algorithm with cost; the normalised posterior, or an explicit `[KHÔNG RÕ: missing quantity]` marker.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when:** many variables make the full joint ($2^n$) unusable; influences are **locally structured** so $n2^k \ll 2^n$; an expert can name direct influencers; a posterior over a few variables is needed given evidence.

**Do NOT use when:** only three or four variables exist — the Chapter 13 full joint is easier to audit; the domain is deterministic; no direct-influence knowledge exists, so every edge would be invented (`[KHÔNG RÕ: no independence knowledge]`); the question is *what to do* (needs a decision node); the process changes over time (HMM/DBN, Chapter 15).

# Đầu vào cần có (Required inputs)

| # | Input | If missing |
|---|---|---|
| 1 | Query $P(X\mid e)$ and evidence set $e$ | stop — a vague query cannot be scored |
| 2 | Variables with domains (Boolean / discrete / continuous) | stop — no table possible |
| 3 | Direct-influence judgements | `[KHÔNG RÕ]`; never invent edges |
| 4 | Root priors and child conditionals | do not fabricate; leave the symbol unbound |
| 5 | Exactness requirement, else a sample budget | default: exact if polytree |

# Quy trình từng bước (Step-by-step procedure)

1. **Name the variables.** Capitalise names (`Burglary`, `JohnCalls`), lowercase values, make each domain mutually exclusive and exhaustive, and mark Boolean / discrete / continuous — continuous nodes cannot be tabulated.
2. **Fix a node ordering before drawing edges,** so $Parents(X_i)\subseteq\{X_{i-1},\dots,X_1\}$; the chain rule then collapses to $P(X_i\mid X_{i-1},\dots,X_1)=P(X_i\mid Parents(X_i))$ (Eq. 14.2). Parents are the **direct influencers** — the minimal set screening the node from the earlier prefix. A reversed ordering inflates this badly (the alarm network needs **31 probabilities** where a good order needs 5), so re-order first.
3. **Write one distribution per node,** $P(X_i\mid Parents(X_i))$. With $k$ Boolean parents there are $2^k$ free values; each CPT row is "a miniature atomic event" and must **sum to 1**. At $n=30,k=5$ the network needs **960** numbers against over a billion.
4. **Verify the semantics numerically** by multiplying CPT elements along one complete assignment: $P(j,m,a,\neg b,\neg e)=P(j\mid a)P(m\mid a)P(a\mid\neg b,\neg e)P(\neg b)P(\neg e)=0.000628$. Disagreement means a wrong edge or row.
5. **Audit only what the topology licenses.** A node is conditionally independent of its **non-descendants given its parents**, and of everything else given its **Markov blanket** (parents, children, children's parents). d-separation is omitted in this edition; do not cite it.
6. **Replace exploding tables with canonical families.** Deterministic nodes fix the child exactly. **Noisy-OR**: all causes listed, a leak node, independent inhibition ⇒ $P(\neg child)=\prod_{i\in\text{true parents}}q_i$; CPCS needs **8,254** values instead of **133,931,430**. Continuous nodes use a **linear Gaussian** $P(c\mid h)=N(a_t h+b_t,\sigma_t^2)(c)$ or conditional Gaussian; a discrete child of a continuous parent uses **probit** $\Phi((-c+\mu)/\sigma)$ or **logit** $1/(1+\exp(-a\cdot c+b))$. Discretisation is lossy — say so.
7. **Prune non-ancestors of query and evidence, then choose inference.** **Enumeration:** $P(X\mid e)=\alpha\sum_Y P(X,e,y)$, each term a CPT product — linear space, $O(2^n)$ time. **Variable elimination:** one factor per variable, combine by **pointwise product** over the union of variables, then **sum out** hidden ones (e.g. $\sum_m P(m\mid a)=1$ eliminates `MaryCalls`); the **largest factor** dominates cost. **Clustering:** merge to a polytree and message-pass for $O(n)$, at exponential CPT-construction cost.
8. **Check tractability honestly.** In a **polytree** ("at most one undirected path between any two nodes") inference is **linear in network size**; **multiply connected** networks can be exponential — **NP-hard**, indeed **#P-hard**, "strictly harder than NP-complete problems". If exact inference fails there, go Monte Carlo:
 - **Rejection sampling:** discard samples inconsistent with $e$, normalise the rest — consistent, but acceptance falls exponentially in evidence-variable count.
 - **Likelihood weighting:** fix the evidence, sample the rest, weight by $w(z,e)=\prod_{i=1}^{m}P(e_i\mid parents(E_i))$; $S_{ws}(z,e)w(z,e)=P(z,e)$ makes it consistent, but weights collapse under much evidence.
 - **MCMC (Gibbs):** resample one non-evidence variable from $P(Z_i\mid mb(Z_i))$ — its CPT row times its children's rows; detailed balance $\pi(x)q(x\to x')=\pi(x')q(x'\to x)$ implies stationarity, **ergodicity** gives uniqueness.
9. **Report cost with the answer:** sample count, estimate, and the limit — consistency holds only as $N\to\infty$ and no polynomial-time approximation scheme exists (Dagum and Luby 1993).

# Quy tắc & ràng buộc (Rules & constraints)

- The query variable is **not** evidence (a point mass) and is **single**; joint queries extend easily. $P(e)$ denotes both $P(E=\text{true})$ and $P(E=e)$ — declare which.
- No independence claim without a parent set or Markov blanket licensing it.
- A number the source does not supply stays a symbol with `[KHÔNG RÕ: no data]`; never fill a CPT to make arithmetic work. Every posterior sums to 1, with the normalising factor shown.

# Ví dụ (input → output)

**Input.** "Burglary, Earthquake, Alarm, JohnCalls, MaryCalls; a phone call can also trip the alarm; both callers ring when they hear it. How likely is a burglary given both calls?"

**Output.** $B,E$ roots; $A$ child of $B,E$; $J,M$ children of $A$. Semantics $P(b,e,a,j,m)=P(b)P(e)P(a\mid b,e)P(j\mid a)P(m\mid a)$ — 10 free values against $2^5-1=31$. Callers are conditionally independent given `Alarm`. Query $P(Burglary\mid j,m)=\alpha\,P(B,j,m)=\mathbf{(0.284,0.716)}$: the calls **explain each other away**, so the posterior is far below either single call. Polytree ⇒ exact elimination is linear.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Error | Fix |
|---|---|---|
| 1 | Bad ordering yields a near-complete DAG | Re-order causally; re-check $n2^k$ |
| 2 | CPT rows not summing to 1 | Normalise each row and re-audit |
| 3 | Confusing a parent with an ancestor | Parents are **direct** influencers only |
| 4 | Claiming independence where only conditional independence holds | Independence must be *given the parents* |
| 5 | Treating a sampled estimate as exact | Report $N$, the estimate, the caveat |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Variables capitalised, values lowercase, domains declared; every edge justified as a direct influence; ordering stated.
- [ ] One distribution per node; CPT rows sum to 1; $n2^k$ versus $2^n$ reported; Eq. 14.1 verified on one joint entry.
- [ ] Independence claims limited to parents / Markov blanket, stated as assumptions.
- [ ] Algorithm justified by structure or exactness need; cost given with the NP-hard/#P-hard caveat.
- [ ] Posterior normalised, sums to 1, traceable; no placeholders, no invented probability.

# Tham chiếu knowledge base (KB references)

- [Chapter 14 — Probabilistic reasoning](../../knowledge_base/topics/14_probabilistic_reasoning.md) — primary source: DAG+CPT, Eq. 14.1, ordering, Markov blanket, canonical and continuous distributions, enumeration, variable elimination, complexity, sampling, MCMC.
- [Chapter 13 — Uncertainty](../../knowledge_base/topics/13_uncertainty.md) — notation, product rule, normalisation, conditional independence and naive Bayes behind every CPT.
- [Chapter 15 — Probabilistic reasoning over time](../../knowledge_base/topics/15_probabilistic_reasoning_over_time.md) — the same net unrolled per time slice.

# Nguồn gốc (Provenance)

- Russell & Norvig, *AIMA*, 2nd ed., **Ch. 14**, book pp. 492–536 / PDF pp. 521–565 (book = PDF − 29); raw: `knowledge_base/raw/book/chapters/14_probabilistic_reasoning.md`.
- Quoted: $0.000628$; $(0.284,0.716)$; 960 vs $>10^9$; CPCS 8,254 vs 133,931,430.
- Carried gaps: PDF 564 has no text layer; PDF 530's noisy-OR table and Figure 14.4(b) are damaged.
