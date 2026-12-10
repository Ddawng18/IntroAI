---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [index, file map, topic map, reading order]
last_processed: 2026-12-10
---

# Index — 06_Sinz_CNF_cardinality

## Bản đồ tệp (File map)

| Tệp (File) | Loại | Nội dung ngắn (Short content) |
|---|---|---|
| [README.md](README.md) | entry point | Scope, structure, conventions, provenance |
| [index.md](index.md) | index | This file: file map, topic map, reading order |
| [glossary.md](glossary.md) | reference | 36 terms with page-anchored definitions |
| [facts_and_data.md](facts_and_data.md) | reference | All formulas, counts, Table 1, formal statements |
| [faq.md](faq.md) | reference | 20 Q/A pairs, including trade-offs and pitfalls |
| [_analysis_notes.md](_analysis_notes.md) | analysis | Argument chain, consistency checks, gap register |
| [_inventory.md](_inventory.md) | metadata | Supplied source inventory (1 PDF, 5 pages) |
| [raw/pdf/sinz_2005_cnf_cardinality.md](raw/pdf/sinz_2005_cnf_cardinality.md) | raw | Verbatim extraction, markers `## [trang N]` |

## Bản đồ chủ đề (Topic map)

| # | Topic file | Trang nguồn (Source pages) | Tóm tắt một dòng (One-line summary) |
|---|---|---|---|
| 1 | [topics/cardinality-constraints-and-applications.md](topics/cardinality-constraints-and-applications.md) | 1–2 | Definition of $\le_k(x_1,\dots,x_n)$, motivating applications, the $\binom{n}{k+1}$ naive encoding and its collapse at $k=\lceil n/2\rceil-1$ |
| 2 | [topics/sequential-counter-encoding.md](topics/sequential-counter-encoding.md) | 2–3 | Unary partial sums, clause set $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$, the $k=1$ special case, Theorem 1, unit-propagation behaviour |
| 3 | [topics/parallel-counter-encoding.md](topics/parallel-counter-encoding.md) | 3–4 | Muller–Preparata counter, half/full-adder clauses, the recursive comparator $L$, Theorem 2 |
| 4 | [topics/at-least-k-exactly-k-and-duality.md](topics/at-least-k-exactly-k-and-duality.md) | 1, 2 | "at most (resp. at least)" in the abstract vs. the $\le_k$ only treatment; duality and $=_{\!k}$ composition |
| 5 | [topics/size-complexity-and-lower-bound.md](topics/size-complexity-and-lower-bound.md) | 1, 4–5 | Size criteria, $O(n\cdot k)$ vs $O(n^2)$ vs $7n$, the $n$-clause lower bound, stated open problems |
| 6 | [topics/encoding-comparison.md](topics/encoding-comparison.md) | 4–5 | Table 1 in full, decision-by-unit-propagation vs decision-by-search, which encoding wins when |

## Bản đồ khái niệm (Concept map)

- **Constraint** $\le_k(x_1,\dots,x_n)$ → three encodings: naive (trang 1), $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ (trang 2), $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ (trang 3–4).
- **Encoding correctness** is fixed by Definition 1: an assignment to $x_1,\dots,x_n$ is extendable to the auxiliary variables $s_1,\dots,s_m$ iff it satisfies the constraint (trang 2).
- **Two optimisation axes**: number of clauses; number of auxiliary variables. A third axis, decision time, splits encodings into "by unit propagation" and "by search" (trang 4).
- **Lower bound**: $\ge n$ clauses for every clausal encoding, reported as shown elsewhere (trang 5).

## Thứ tự đọc (Reading order)

1. `README.md` → `index.md` (this file).
2. `topics/cardinality-constraints-and-applications.md` — the problem and the baseline.
3. `topics/sequential-counter-encoding.md` — the practical encoding and the paper's most-quoted result.
4. `topics/parallel-counter-encoding.md` — the clause-count-optimal encoding.
5. `topics/size-complexity-and-lower-bound.md` → `topics/encoding-comparison.md` — the trade-off picture.
6. `topics/at-least-k-exactly-k-and-duality.md` — read last: it mostly marks what the paper does *not* spell out.
7. `facts_and_data.md`, `glossary.md`, `faq.md` as look-up tables; `_analysis_notes.md` for caveats.

## Liên kết chéo (Cross-links)

- Formal statements live in one place: [facts_and_data.md](facts_and_data.md), section "Định lý & định nghĩa (Theorems & definitions)".
- Every quantitative claim is also traceable from the topic files back to `raw/pdf/sinz_2005_cnf_cardinality.md`.
- Skills that consume this KB: `../skill_set/encode-cardinality-constraint-into-cnf/SKILL.md`, `../skill_set/verify-cnf-encoding-equivalence/SKILL.md`, `../skill_set/choose-cardinality-encoding/SKILL.md`.

## Ghi chú (Notes)

- All six topic files carry front-matter `source`, `topics`, `last_processed: 2026-12-10` and follow the same seven-section skeleton.
- The paper has no numbered lemma, corollary or proposition; the formal apparatus is Definition 1, Theorem 1, Theorem 2, plus one unnumbered lower-bound claim (trang 5). See `_analysis_notes.md § Kiểm tra tính đầy đủ (Completeness check)`.
- Where the paper is silent, the KB says so instead of filling the gap: see the `[KHÔNG RÕ]` register in `_analysis_notes.md`.
