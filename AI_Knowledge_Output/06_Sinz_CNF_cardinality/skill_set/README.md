---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [skill set, CNF encoding, verification, encoding selection]
last_processed: 2026-12-10
---

# Skill Set — 06_Sinz_CNF_cardinality

## Mục đích (Purpose)

Three executable skills built on the knowledge base of Sinz (2005). They turn the paper's two encodings, its correctness contract (Definition 1) and its comparison table into repeatable procedures: generate an encoding, verify one, and choose among them.

## Danh sách skill (Skill list)

| Skill | Vai trò (Role) | Đầu ra (Output) | Trang nguồn (Source pages) |
|---|---|---|---|
| `encode-cardinality-constraint-into-cnf` | Sinh CNF cho "at most $k$ of $n$" bằng sequential counter (hoặc parallel counter), kèm kiểm tra số clause | Clause set có tên biến, số clause/biến phụ trợ, DIMACS | 2–4 |
| `verify-cnf-encoding-equivalence` | Kiểm chứng một clause set có đúng là clausal encoding theo Definition 1 | Báo cáo pass/fail theo từng thuộc tính, phản ví dụ | 2, 3, 4 |
| `choose-cardinality-encoding` | Chọn mã hoá theo 3 tiêu chí của bài (clause, biến, thời gian quyết định) | Khuyến nghị + bảng số liệu + cảnh báo | 4–5 |

## Cách phối hợp (How the skills chain)

1. `choose-cardinality-encoding` — decide *whether* sequential or parallel (or naive) fits the clause/auxiliary/propagation requirements.
2. `encode-cardinality-constraint-into-cnf` — build the clause set with the chosen encoding, and check the closed-form counts.
3. `verify-cnf-encoding-equivalence` — prove the result is an encoding per Definition 1 (exhaustive for small $n$, structural argument for general $n$).

The three are deliberately separated: choosing is a modelling decision (criteria, trade-offs), encoding is a mechanical construction (clause groups, counts), verification is an adversarial check (counterexamples, definition compliance). Mixing them is the most common source of overclaiming.

## Nguyên tắc chung (Shared rules)

- **Definition 1 is the contract** (trang 2): an encoding is correct iff every assignment of $x_1,\dots,x_n$ extends to a model exactly when it satisfies $\le_k$. Auxiliary variables are existential, never part of the answer.
- **Only implications are encoded.** Sinz drops one direction of each gate equation by polarity (trang 2, 4). Never report the encoding as definitional.
- **Counts are checkable.** $2nk+n-3k-1$ (trang 2), $3n-4$ at $k=1$ (trang 2), $7n-3\lfloor\log n\rfloor-6$ and $2n-2$ (trang 4). A produced clause set whose size misses the closed form is a bug, not an improvement.
- **At-most only.** $\ge_k$ and $=_{\!k}$ are not encoded in the paper; any use must go through the complementation identity and be labelled as derived.
- **No performance claims.** The paper has no experiments (trang 5); never report runtime, speedups or solver wins on its authority.

## Bản đồ bao phủ (Coverage map)

See `_skill_coverage.md` for the skill × KB-topic matrix, including the parts of the paper deliberately left uncovered (at-least-$k$ clause sets, empirical evaluation).

## Nguồn gốc (Provenance)

- Paper: Carsten Sinz, *Towards an Optimal CNF Encoding of Boolean Cardinality Constraints*, CP 2005, 5 pages.
- KB: [../knowledge_base/README.md](../knowledge_base/README.md), raw text [../knowledge_base/raw/pdf/sinz_2005_cnf_cardinality.md](../knowledge_base/raw/pdf/sinz_2005_cnf_cardinality.md).
- Processed: `last_processed: 2026-12-10`.
