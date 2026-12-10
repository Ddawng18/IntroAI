---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [analysis, argument chain, gap register, consistency checks]
last_processed: 2026-12-10
---

# Analysis Notes — Ghi chú phân tích

Internal, working notes for this KB. They distinguish what the paper **states** (with page citations) from what this KB **inferred, recomputed or could not find**.

## 1. Cấu trúc lập luận (Argument chain)

The paper is a five-page chain of four moves:

1. **Problem + baseline** (trang 1). $\le_k(x_1,\dots,x_n)$ cannot be written down compactly by excluding $(k+1)$-subsets: $\binom{n}{k+1}$ clauses, worst case $O(2^{n}/\sqrt{n/2})$ at $k=\lceil n/2\rceil-1$. The alternative pattern is to "build a count-and-compare hardware circuit and then translate this circuit to CNF", allowing auxiliary variables $s_1,\dots,s_m$ (trang 1).
2. **Correctness contract** (trang 2). Definition 1 fixes what "encoding" means: per-assignment equisatisfiability with existential auxiliary variables.
3. **Two circuits, two encodings.** A *sequential* unary counter, $O(n\cdot k)$ clauses, unit-propagation-decidable (trang 2–3, Theorem 1). A *parallel* binary counter with comparator, $\le 7n-3\lfloor\log n\rfloor-6$ clauses, search-decidable (trang 3–4, Theorem 2).
4. **Positioning** (trang 4–5). Three criteria; Table 1 against the naive encoding, Bailleux–Boufkhad [3] and Warners [4]; a quoted $n$-clause lower bound; calls for better lower bounds and for experiments.

The rhetorical structure matters: the paper sells *two* encodings on *different* axes — $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ on clause count, $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ on decision cost. Neither dominates, and the paper says so (trang 5).

## 2. Điểm mạnh về phương pháp (Methodological strengths)

- Both encodings are derived from a *circuit*, so the clause generation is systematic (units, adders, comparator), not ad hoc (trang 2, 3).
- The paper exploits polarity to drop one implication direction twice (trang 2, 4) — this is what makes the constants small, and it is the reason the encodings are not definitional.
- Counts are given in closed form, not only asymptotically: $2nk+n-3k-1$ (trang 2), $3n-4$ (trang 2), $7n-3\lfloor\log n\rfloor-6$ (trang 4), $8n$ for Warners (trang 5). Closed forms make the results checkable.
- The two behavioural claims about unit propagation (trang 3) are the practically decisive ones for CDCL solving, and they are stated precisely.

## 3. Kiểm tra nhất quán (Consistency checks)

All checks below are *this KB's arithmetic*, not statements printed in the paper.

| Check | Result |
|---|---|
| $\mathrm{LT}^{\mathrm{SEQ}}$ closed form at $k=1$ | $2n+n-3-1=3n-4$ — matches the explicit $k=1$ formula (trang 2) ✔ |
| Sum of printed clause groups, general $k$ | $(n-2)(2k+1)+1+(k-1)+1=2nk+n-3k-1$ ✔ |
| Per-step clause count inside $1<i<n$ | $2+2(k-1)+1=2k+1$ ✔ |
| $\mathrm{LT}^{\mathrm{PAR}}$: adders + comparator | $\left(7n-4\lfloor\log n\rfloor-7\right)+\left(\lfloor\log n\rfloor+1\right)=7n-3\lfloor\log n\rfloor-6$ ✔ |
| Abstract vs Theorem 2 | "only $7n$ clauses and $2n$ auxiliary variables" (trang 1) is the rounded form of $7n-3\lfloor\log n\rfloor-6$ and $2n-2$ (trang 4) ✔ |
| $k=1$ vs naive crossover | $3n-4<\binom{n}{2}=n(n-1)/2$ iff $n>5$ — matches the paper's "for all $n>5$" (trang 2) ✔ |
| Gate counts vs clause bound | $7(n-\lfloor\log n\rfloor-1)+3\lfloor\log n\rfloor = 7n-4\lfloor\log n\rfloor-7$ — exactly the paper's "at most $7n-4\lfloor\log n\rfloor-7$" (trang 3, 4) ✔ |

No internal contradiction was found. The seven checks above are why the KB reproduces the closed forms in `facts_and_data.md` with confidence.

## 4. Kiểm tra tính đầy đủ của phát biểu hình thức (Completeness of formal statements)

The paper's complete formal inventory is:

- **Definition 1** — clausal encoding (trang 2).
- **Theorem 1** — $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ is a clausal encoding of $\le_k$, $O(n\cdot k)$ clauses and variables (trang 3).
- **Theorem 2** — $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ is a clausal encoding of $\le_k$, $\le 7n-3\lfloor\log n\rfloor-6$ clauses, $2n-2$ variables (trang 4).
- **One unnumbered claim** — $\ge n$ clauses lower bound for all $n\in\mathbb{N}$, $0\le k<n-1$ (trang 5).

There is **no** lemma, corollary, proposition, or numbered claim beyond these; the grep of the raw text for "Lemma|Corollary|Proposition|Theorem|Definition|Claim" returns exactly Definition 1, Theorem 1, Theorem 2 (plus "Definition" inside prose). All four items above appear verbatim in `facts_and_data.md`, and Theorems 1–2 also appear in their own topic files.

## 5. Sổ tay khoảng trống (Gap register — `[KHÔNG RÕ]`)

| # | Gap | Why it is a gap | Marker |
|---|---|---|---|
| G1 | Proofs of Theorem 1, Theorem 2 and the lower bound | Abstract says "we prove" (trang 1); §4 says "we have shown elsewhere" (trang 5); footnote 1 defers proofs to a URL (trang 2) | `[KHÔNG RÕ: chứng minh không có trong bài]` |
| G2 | Case $k=0$ | Clause set introduced "for $k>0$ and $n>1$" (trang 2); no $k=0$ instance | `[KHÔNG RÕ: bài không nêu trường hợp k=0]` |
| G3 | Cases $n=1$, $k\ge n$ | Never discussed; the lower bound even excludes $k=n-1$ (trang 5) | `[KHÔNG RÕ: không thảo luận biên]` |
| G4 | At-least-$k$ clause set | "resp. at least" in abstract/definition (trang 1) but only $\le_k$ encodings are written | `[KHÔNG RÕ: không có mã hoá ≥k]` |
| G5 | Exactly-$k$ | Absent from the paper | `[KHÔNG RÕ: bài không đề cập đúng k]` |
| G6 | Meaning of "decided by search" | Table 1 asserts it (trang 5); no definition, no complexity bound | `[KHÔNG RÕ: không định nghĩa hình thức]` |
| G7 | Exact comparator size | Only "at most $m+1$ clauses" (trang 4); exact value depends on the bits of $k$ | `[KHÔNG RÕ: chỉ có cận trên]` |
| G8 | SEQ vs Bailleux–Boufkhad crossover | "small values of $k$" vs "large bounds" (trang 5); no threshold | `[KHÔNG RÕ: không có ngưỡng]` |
| G9 | Derivation of $O(2^{n}/\sqrt{n/2})$ | Asserted (trang 1); no asymptotics shown | `[KHÔNG RÕ: không dẫn chứng]` |
| G10 | Does the $n$-clause bound cover encodings *with* auxiliary variables? | Wording "each clausal (CNF) encoding" (trang 5) matches Definition 1 only by implication | `[KHÔNG RÕ: phạm vi cận dưới không nêu rõ]` |
| G11 | Mapping overflow bits $v_i$ to clauses | "all overflow bits have to be zero" (trang 2) but no clause names $v_i$ in the printed set | `[KHÔNG RÕ: bài không chỉ rõ clause nào sinh từ v_i]` |
| G12 | Asymmetry of the half-adder clause set | The three clauses treat $a$ and $b$ differently (trang 3); the paper does not justify the choice beyond polarity | `[KHÔNG RÕ: không giải thích bất đối xứng]` |
| G13 | Constants behind $O(n^2)$ / $O(n\log n)$ for Bailleux–Boufkhad and $8n$/$2n$ for Warners | Table 1 only (trang 5); the papers are not reproduced here | `[KHÔNG RÕ: hằng số không có trong bài]` |
| G14 | Solver-level performance | No experiment in the paper; the author asks for one (trang 5) | `[KHÔNG RÕ: không có dữ liệu thực nghiệm]` |

## 6. Lỗi trích xuất trong raw (Extraction artifacts, not paper errors)

- Diaeresis glyphs: "na¨ıve", "ﬁnal", "efﬁciency", "⌈n/2⌉" split across lines — pypdf ligature artefacts (trang 1–5).
- "reconstructing images form computer tomographs" (trang 1) — clearly "from".
- "we prove ... for any such encoding" vs "we have shown elsewhere" — likely the paper generalising its own earlier result; do **not** read this as a contradiction of mathematics, only of provenance.
- The naive encoding formula is split over four display lines with the quantifier/matrix interleaved; the KB reassembles it as $\bigwedge_{M}\bigvee_{i\in M}\neg x_i$ (trang 1).
- In the full-adder list, "$\neg a\vee\neg c\vee c_{out}$" and "$\neg b\vee\neg c\vee c_{out}$" share the symbol $c$ for the third input and $c_{out}$ for carry — do not confuse them.
- Fig. 1 and Fig. 2 come through as loose token streams (gate labels "≥1", "&"); the KB does not reconstruct netlists beyond what the captions state.

## 7. Điều KB cố ý KHÔNG khẳng định (Deliberate non-claims)

- No claim that $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ or $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ is size-optimal — the paper claims no such thing (trang 5 invites better lower bounds).
- No claim about arc consistency or propagation completeness beyond the two statements on trang 3.
- No claim that $3n-4$ is optimal for at-most-one.
- No performance ranking beyond the clause-count and decision-mode statements of Table 1.
- No reconciliation of the abstract's "$7n$" with Theorem 2's exact bound is attributed to the paper; it is this KB's arithmetic (Section 3).

## 8. Cách KB này được tạo (Method)

1. Read the full raw extraction (5 pages, 252 lines) end to end.
2. Enumerated every formal statement and every number; cross-referenced pages.
3. Recomputed all closed forms from the printed clause groups (Section 3).
4. Registered every silence as a gap instead of filling it from the literature.
5. Wrote six topics of 600–1200 words, then the root files, then the skills, then this note.

## Nguồn gốc (Provenance)

Base text: [raw/pdf/sinz_2005_cnf_cardinality.md](raw/pdf/sinz_2005_cnf_cardinality.md). Inventory: [_inventory.md](_inventory.md). Nothing in this file is a claim of the paper unless it carries a `(trang N)` citation.
