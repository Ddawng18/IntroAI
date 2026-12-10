---
name: prove-np-hardness-by-construction
description: Structure and audit an NP-hardness proof that builds gadgets inside a target problem — decision problem, membership certificate, reduction from SAT, gadget correctness in both directions, constant-box layout and polynomial size bound. Use when writing or reviewing a "problem X is NP-complete" argument of the constructive kind, or when checking Kaye's Minesweeper proof step by step.
---

# Mục tiêu (Objective)

Produce a defensible NP-completeness argument of the constructive kind: define the decision problem exactly, establish membership in NP with a certificate, reduce a known NP-complete problem (SAT) to the target by building gadgets, prove each gadget correct in **both** directions, bound the construction polynomially, and separate what is proved from what is merely asserted.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when:**
- You must write or review a gadget-based NP-hardness proof.
- You must check whether a claimed reduction is polynomial and answer-preserving.
- You must locate the weakest link in a published proof.

**Do NOT use when:**
- You only need to build the grid — use `reduce-boolean-circuit-to-minesweeper`.
- You need to test one instance — use `verify-minesweeper-consistency`.
- The task is about practical difficulty of real instances: NP-hardness says nothing about those (trang 7).

# Đầu vào cần có (Required inputs)

| # | Input | Required | Note |
|---|---|---|---|
| 1 | Target decision problem, with exact input format | ✔ | e.g. the partial-grid consistency question (trang 4) |
| 2 | Source NP-complete problem | ✔ | SAT in the paper (trang 3) |
| 3 | Gadget inventory of the target | ✔ | what can the target encode? |
| 4 | Planarity/geometry constraints of the target | ✔ | wires cannot cross in the plane (trang 6) |
| 5 | Claimed size bound | ✔ | must be polynomial in the input length (trang 3) |

# Quy trình từng bước (Step-by-step procedure)

1. **Write the decision problem as a yes/no question.** Kaye's model: "Given a rectangular grid partially marked with numbers and/or mines, some squares being left blank, to determine if there is some pattern of mines in the blank squares that give rise to the numbers seen" (trang 4). Name the input objects and the question.
2. **Establish membership in NP.** Exhibit the certificate and the polynomial-time verifier: "it suffices to guess the positions of the mines and then verify that these mines produce the numbers seen" (trang 4).
3. **State the complement's status honestly.** For Minesweeper: "It is not at all clear whether the complementary problem … is in NP" (trang 4). Do not silently upgrade this to co-NP.
4. **Choose the source problem.** SAT is NP-complete by Cook (1971) and Levin (1973) (trang 3); "as SAT is NP-complete, this suffices" (trang 5).
5. **Reduce SAT → target.** Give a polynomial-time program $f$ mapping each formula to a target instance, with "the answer … the same" (trang 3).
6. **Design one gadget per circuit element.** In the paper: wire (Figure 6), bend/terminator (Figure 7), splitter (Figure 8), NOT (Figure 9), phase-changer (Figure 10), cross-over (Figure 11), XOR (Figure 12), AND (Figure 13).
7. **Solve the geometry problem.** If the target is planar, crossings must be simulated: "three splitters and three XOR gates" (trang 6). Note the attribution to Goldschlager's planar circuits (trang 6).
8. **Prove each gadget in both directions.** Pattern from the AND gate: (a) output true ⇒ every other square forced and inputs true; (b) at least one input false ⇒ output false and **each** sub-case consistent (trang 6). Both halves are mandatory.
9. **Assemble with constant-size boxes.** "Each gate, terminator, and crossover can be put inside an $N \times N$ box" (trang 7).
10. **Bound the size.** "the overall size … is therefore of the order of $N^2n^2$, where $n$ is the number of symbols in the boolean formula" (trang 7); hence the program is polynomial-time.
11. **Conclude.** SAT reduces to the target and the target is in NP, "hence so is the Minesweeper problem" (trang 7) — i.e. the target is NP-complete.
12. **Report the conditional honestly.** If the target were in **P**, then $P = NP$ (trang 3). Do not present the conditional as a separation.
13. **List strengthenings and limits separately.** Strengthenings: no star mines required, 0-neighbour condition (trang 7). Limits: practical instances are unlike the construction, heuristics may be "good enough" (trang 7).

# Quy tắc & ràng buộc (Rules & constraints)

| # | Constraint |
|---|---|
| 1 | **Direction matters**: to prove the target hard you reduce *from* a known hard problem *to* the target, never the reverse |
| 2 | Membership in NP plus NP-hardness, both, are required for "NP-complete" |
| 3 | The polynomial bound must be in the **length of the input**, not in the number it encodes (trang 1) |
| 4 | Every gadget needs both directions; one direction is only half a proof |
| 5 | Geometry constraints (planarity) must be discharged explicitly, not waved away |
| 6 | Separate proved statements from asserted ones; the paper proves only the AND gate (trang 6) |
| 7 | Never convert "not known to be in NP" into "not in NP" (trang 4) |
| 8 | Never claim real-world hardness from NP-hardness (trang 7) |

# Ví dụ (input → output)

**Input:** "Show Minesweeper is NP-complete."

**Output (proof skeleton):**

| Step | Content | Page |
|---|---|---|
| Problem | partial grid + numbers; is there a mine pattern producing them? | trang 4 |
| In NP | guess mines, verify numbers | trang 4 |
| Source | SAT is NP-complete (Cook, Levin) | trang 3 |
| Reduction | build wires, gates, cross-overs from the formula | trang 5–6 |
| Correctness | AND gate proved by cases; other gadgets asserted | trang 6 |
| Size | $N \times N$ boxes ⇒ $N^2n^2$ ⇒ polynomial | trang 7 |
| Conclusion | SAT $\le_p$ Minesweeper, Minesweeper $\in$ NP ⇒ NP-complete | trang 7 |
| Strengthenings | no \* mines; 0-neighbour condition | trang 7 |
| Limits | practical boards differ; heuristics may exist | trang 7 |

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Error | Fix |
|---|---|---|
| 1 | Reducing the target **to** SAT and calling the target hard | That gives membership only (trang 4) |
| 2 | Proving only "satisfiable ⇒ pattern exists" | Also prove the converse (trang 6) |
| 3 | Bounding $N^2n^2$ in the wrong parameter | $n$ = symbols of the formula (trang 7) |
| 4 | Ignoring that wires cannot cross in the plane | Add the simulated cross-over (trang 6) |
| 5 | Treating asserted gadgets as proved | Flag them (Figures 11, 12) |
| 6 | Claiming $P \ne NP$ | The paper only conditions on it (trang 7) |
| 7 | Claiming practical Minesweeper boards are hard | The paper says the opposite is likely (trang 7) |
| 8 | Giving a numeric $N$ | It is never computed (trang 7) |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Decision problem stated as a yes/no question with an exact input format.
- [ ] Certificate and verifier for membership in NP given.
- [ ] Reduction direction explicit and correct.
- [ ] Every gadget has a two-direction correctness statement, or is flagged as asserted.
- [ ] Geometry constraint discharged (planarity/cross-over).
- [ ] Size bound polynomial, with the parameter identified.
- [ ] Conclusion states NP-completeness, not merely hardness or membership.
- [ ] Strengthenings and practical limits reported separately.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/01_complexity-background-p-np-reductions.md`](../../knowledge_base/topics/01_complexity-background-p-np-reductions.md) — P, NP, reduction, NP-completeness
- [`../../knowledge_base/topics/02_minesweeper-game-and-decision-problem.md`](../../knowledge_base/topics/02_minesweeper-game-and-decision-problem.md) — the decision problem and membership
- [`../../knowledge_base/topics/05_reduction-from-boolean-circuits.md`](../../knowledge_base/topics/05_reduction-from-boolean-circuits.md) — assembly and size bound
- [`../../knowledge_base/topics/06_strengthened-result-and-consequences.md`](../../knowledge_base/topics/06_strengthened-result-and-consequences.md) — strengthenings and limits
- [`../../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — claim inventory, footnotes

# Nguồn gốc (Provenance)

- `np.pdf` (Kaye 2000), pp. 1–7; argument structure at trang 3–4 (reduction), trang 5–7 (construction and bound).
- Raw extraction: [`../../knowledge_base/raw/pdf/kaye_minesweeper_np_complete.md`](../../knowledge_base/raw/pdf/kaye_minesweeper_np_complete.md).

# Phụ lục: bảng tra nhanh (Appendix: quick reference)

| Proof obligation | One-line test |
|---|---|
| Problem well defined | could two readers disagree on the answer for one input? |
| In NP | is there a short certificate a poly-time verifier accepts? |
| Hard direction | does a **known hard** problem reduce **to** the target? |
| Gadget soundness | true output forces true inputs? |
| Gadget completeness | false output stays consistent in every sub-case? |
| Polynomial | is the constructed instance size bounded by a polynomial in the input length? |
| Conclusion | NP-complete = in NP + NP-hard |
