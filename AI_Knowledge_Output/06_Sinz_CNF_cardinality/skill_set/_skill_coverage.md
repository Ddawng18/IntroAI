---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [skill coverage, matrix, gaps]
last_processed: 2026-12-10
---

# Skill Coverage — Độ bao phủ

Which part of Sinz (2005) each skill actually uses, and which parts no skill covers (with the reason).

## 1. Ma trận skill × chủ đề KB (Skill × KB topic)

| KB topic | encode | verify | choose |
|---|---|---|---|
| `cardinality-constraints-and-applications` | ◐ (constraint form, naive baseline) | ● (semantics of $\le_k$) | ● (naive row of Table 1) |
| `sequential-counter-encoding` | ● (main construction) | ● (counts, propagation tests) | ● ($O(n\cdot k)$ row) |
| `parallel-counter-encoding` | ● (alternative construction) | ● (counts, comparator) | ● ($7n$ row) |
| `at-least-k-exactly-k-and-duality` | ◐ (dualisation step) | ◐ (scope check) | ◐ (size flips) |
| `size-complexity-and-lower-bound` | ◐ (count check) | ◐ (count check) | ● (criteria) |
| `encoding-comparison` | ○ | ○ | ● (main source) |

● primary source · ◐ partial use · ○ not used

## 2. Ma trận skill × trang nguồn (Skill × source page)

| Page | Content | encode | verify | choose |
|---|---|---|---|---|
| 1 | Constraint definition, applications, naive cost | ◐ | ● | ● |
| 2 | Definition 1, $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$, counts, $k=1$ | ● | ● | ◐ |
| 3 | Fig. 1, Theorem 1, unit propagation, adder clauses | ● | ● | ◐ |
| 4 | Comparator, Theorem 2, criteria | ● | ● | ● |
| 5 | Table 1, verdicts, lower bound | ○ | ◐ | ● |

## 3. Phần không được skill nào bao phủ (Uncovered parts)

| Part of the paper | Why uncovered |
|---|---|
| At-least-$k$ clause set | Does not exist in the paper; only the dualisation step is offered (`[KHÔNG RÕ]`) |
| Exactly-$k$ | Never mentioned; derived composition only (`[KHÔNG RÕ]`) |
| Proofs of Theorems 1–2 | Omitted by the author, deferred to a web page (trang 2) |
| Empirical evaluation | Not in the paper; explicitly called future work (trang 5) |
| Lower-bound proof | "shown elsewhere" (trang 5); not reproduced |
| Bailleux–Boufkhad and Warners constructions | Only their Table 1 rows are available (trang 5) |

## 4. Điều kiện tiên quyết (Prerequisites between skills)

- `encode` → `verify`: verify is the mandatory follow-up of encode; never ship an encoding unchecked.
- `choose` → `encode`: the encoding choice (SEQ vs PAR) is an input to encode, not a decision inside it.
- `verify` alone: usable on third-party encodings without running `encode` first.

## 5. Kiểm tra chất lượng (Quality checks applied to all three)

1. Every numeric claim traceable to a page (trang 1–5).
2. Every derived step labelled **(derived)**.
3. Every gap labelled `[KHÔNG RÕ: ...]` rather than filled from other literature.
4. No runtime, no benchmark, no solver-specific claim.
5. Acceptance criteria are observable (clause counts, exhaustive equivalence, propagation outcomes), not subjective.

## 6. Ghi chú (Notes)

- Coverage was mapped after the KB was written, so the matrix reflects what each skill *quotes*, not what it *could* quote.
- The `verify` skill is the only one that consumes Definition 1 in full; the other two use it as a constraint on their outputs.
- If a fourth skill is ever added (e.g. "explain the lower bound"), it must stay inside the $n$-clause statement of trang 5 and must not invent a proof.

## Nguồn gốc (Provenance)

- Base text: [../knowledge_base/raw/pdf/sinz_2005_cnf_cardinality.md](../knowledge_base/raw/pdf/sinz_2005_cnf_cardinality.md), pages 1–5.
- Topic files: [../knowledge_base/topics/](../knowledge_base/topics/).
- Processed: `last_processed: 2026-12-10`.
