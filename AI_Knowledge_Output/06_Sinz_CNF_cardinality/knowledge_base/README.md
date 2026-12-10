---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [overview, CNF encoding, cardinality constraints, SAT]
last_processed: 2026-12-10
---

# README — Sinz (2005), *Towards an Optimal CNF Encoding of Boolean Cardinality Constraints*

## Giới thiệu (Introduction)

This knowledge base documents a single 5-page conference paper: Carsten Sinz, *Towards an Optimal CNF Encoding of Boolean Cardinality Constraints*, CP 2005, Institute for Formal Models and Verification, Johannes Kepler University Linz, Austria (trang 1).

The paper studies how to translate a Boolean cardinality constraint — "at most $k$ of the $n$ propositional variables $x_1,\dots,x_n$ are true", written $\le_k(x_1,\dots,x_n)$ — into conjunctive normal form (CNF), the input language of modern SAT solvers (trang 1). Three results define the paper's contribution (trang 1):

1. A **sequential-counter** encoding $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ using $O(n\cdot k)$ clauses and $O(n\cdot k)$ auxiliary variables, decided by unit propagation alone (trang 2–3).
2. A **parallel-counter** encoding $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ using at most $7n - 3\lfloor\log n\rfloor - 6$ clauses and $2n-2$ auxiliary variables, decided by search (trang 3–4).
3. A **linear lower bound**: every clausal encoding of $\le_k(x_1,\dots,x_n)$ requires at least $n$ clauses, reported as shown elsewhere (trang 5).

> **Scope note.** The paper is a short conference abstract of results; the full proofs are *not* printed in it. Footnote 1 states: "Due to space limitations we do not give proofs here" (trang 2). See `_analysis_notes.md` for the resulting provenance caveats and the `[KHÔNG RÕ]` markers.

## Cấu trúc KB (KB structure)

| Path | Vai trò (Role) |
|---|---|
| `README.md` | This entry point: scope, structure, how to use |
| `index.md` | File map, topic map, reading order, cross-links |
| `glossary.md` | Terms needed to read the paper (CNF, unit propagation, counters, ...) |
| `facts_and_data.md` | Every quantitative claim, formula and table of the paper, with page references |
| `faq.md` | Question/answer pairs on the encoding and its trade-offs |
| `_analysis_notes.md` | Argument chain, internal consistency checks, gaps, `[KHÔNG RÕ]` register |
| `topics/*.md` | Six topic files, 600–1200 words each (see `index.md`) |
| `_inventory.md` | Source inventory supplied with the extraction (not rewritten here) |
| `raw/pdf/sinz_2005_cnf_cardinality.md` | Verbatim text extraction, page markers `## [trang N]` |

## Chủ đề (Topics)

1. `topics/cardinality-constraints-and-applications.md` — what a cardinality constraint is, where it arises, the naive encoding.
2. `topics/sequential-counter-encoding.md` — unary sequential counter, clause set $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$, Theorem 1.
3. `topics/parallel-counter-encoding.md` — Muller–Preparata counter, adder clauses, comparator, Theorem 2.
4. `topics/at-least-k-exactly-k-and-duality.md` — the $\ge_k$ / $=_k$ cases and how far the paper actually covers them.
5. `topics/size-complexity-and-lower-bound.md` — clause/auxiliary-variable counts, the $n$-clause lower bound, open problems.
6. `topics/encoding-comparison.md` — Table 1, decision cost, which encoding to pick.

## Cách dùng (How to use)

- For a quick fact or a number, start at `facts_and_data.md`; every row carries a page reference.
- For the derivation of a clause set, read the topic file and cross-check the verbatim text in `raw/pdf/sinz_2005_cnf_cardinality.md`.
- For a task recipe (encode a constraint, verify an encoding), use the skills in `../skill_set/`.
- The paper's own claim is about *optimality of size*; do not read Table 1 as a claim about solver runtime (trang 4–5, and see `_analysis_notes.md`).

## Quy ước (Conventions)

- **Language**: body text English; headings bilingual Vietnamese–English; Vietnamese labels kept where the KB template requires them.
- **Page citations**: `(trang N)` refers to the PDF page number, identical to the marker `## [trang N]` in the raw file.
- **Formulas**: kept as LaTeX in `$...$`, symbols preserved rather than paraphrased.
- **Uncertainty**: any statement the source does not support is marked `[KHÔNG RÕ: ...]`; derived-but-not-printed statements are labelled *derived* or *outside the source*.
- **No invented content**: no numbers, no theorems, no experimental results beyond what appears in the 5 pages.

## Nguồn (Provenance)

- Paper: Carsten Sinz, *Towards an Optimal CNF Encoding of Boolean Cardinality Constraints*, CP 2005, 5 pages (trang 1–5).
- Raw extraction: [raw/pdf/sinz_2005_cnf_cardinality.md](raw/pdf/sinz_2005_cnf_cardinality.md) (canonical relative path `raw/pdf/sinz_2005_cnf_cardinality.md`).
- Inventory: [_inventory.md](_inventory.md) — 1 file, 5 pages, 12,063 extracted characters, text layer on all 5 pages.
- Processed: `last_processed: 2026-12-10`.
