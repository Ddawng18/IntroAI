---
name: reduce-boolean-circuit-to-minesweeper
description: Build a Minesweeper partial grid that simulates a Boolean circuit (wire, bend, terminator, splitter, NOT, cross-over, AND), then check whether a proposed mine configuration satisfies it — following Kaye's construction. Use when you must turn a Boolean formula/circuit into a Minesweeper instance, audit such a construction, or explain how the gadgets fit together.
---

# Mục tiêu (Objective)

Turn a Boolean formula or circuit into a Minesweeper **partial grid** in Kaye's style, and decide whether a given mine pattern is a valid solution of that grid. The output is a construction plan plus a consistency check, not a picture: the source's diagrams are lost, so every layout decision must be justified from the paper's prose or marked as the implementer's own.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when:**
- You must encode a circuit as Minesweeper cells and need the paper's gadget vocabulary.
- You must check an existing construction for the right gate inventory.
- You must explain the path from formula to grid, including the size bound.

**Do NOT use when:**
- You only need the proof skeleton — use `prove-np-hardness-by-construction`.
- You only need to test a grid for consistency or check one mine placement — use `verify-minesweeper-consistency`.
- You want the actual cell coordinates of Figures 6–14: they are not in the source.

# Đầu vào cần có (Required inputs)

| # | Input | Required | Note |
|---|---|---|---|
| 1 | The Boolean formula or circuit | ✔ | gates limited to AND, OR, XOR, NOT |
| 2 | The chosen wire direction convention | ✔ | left-to-right in the paper (trang 5) |
| 3 | Whether star-marked mines may be used | ✔ | the source says they are not needed (trang 7) |
| 4 | The value of $N$ for the $N \times N$ boxes | ✔ | the source gives no value (trang 7) |
| 5 | The proposed mine configuration to check (if any) | optional | otherwise the task is construct-only |

# Quy trình từng bước (Step-by-step procedure)

1. **Normalise the formula.** Rewrite OR using De Morgan: $A \lor B = \lnot(\lnot A \land \lnot B)$ (trang 5). Keep AND, NOT, XOR as gates; the paper builds exactly these (Figures 12, 13).
2. **Fix the direction convention.** Choose a wire direction (the paper uses left-to-right) and define truth as "the squares just behind the centre 1s are mines" (trang 5). Record the convention; reversing it flips every wire's meaning.
3. **Lay out the inputs as wires** (Figure 6): two labels $x$ and $x'$ per wire, exactly one of which is mined (trang 5).
4. **Route the wires**: insert $90^\circ$ bends where needed (Figure 7a) and terminators (Figure 7b). Terminators may be replaced by deducible star mines, or by nothing at all (trang 5, trang 7).
5. **Fan out signals** with the splitter (Figure 8), remembering that the outputs are $X$ and the inverted $X'$, not two copies of $X$ (trang 5). Compose splitters with bends to obtain any number of outputs (trang 5).
6. **Insert NOT gates** (Figure 9) where inversion is required (trang 5).
7. **Re-align the 1s** with the phase-changer (two NOT gates, Figure 10) or the three-bent-pieces alternative so a wire can feed any device (trang 5).
8. **Add cross-overs** where wires must pass: three splitters plus three XOR gates (Figure 11), XOR itself built from AND and NOT (Figure 12) (trang 6).
9. **Place each AND gate** (Figure 13) with its inventory: inputs $U, V$; output $T$; internal wires $R, S$; a central square showing **4**; a splitter at the output; helpers $a_1,a_2,a_3$ and $b_1,b_2,b_3$ (trang 6).
10. **Force input values** where required: the $T$-terminator is made "by simply cutting a wire going from left-to-right just after a vertical row of three 1s" (trang 6).
11. **Wrap every gate, terminator and cross-over in a constant $N \times N$ box** and compute the total size as order $N^2n^2$, where $n$ is the number of symbols in the formula (trang 7).
12. **Verify the two correctness directions** for each gadget you reuse: output-true ⇒ inputs-true, and inputs-false ⇒ output-false with all sub-cases consistent (the pattern of trang 6). Only the AND gate is proved in the source; state that the others are asserted.
13. **Check a proposed mine configuration** by the rule of trang 4: every revealed number equals the count of mines in its eight neighbours, and every square has a determined state.
14. **Report**: construction plan, convention, size bound, which gadgets are source-backed vs asserted, and the consistency verdict.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Constraint |
|---|---|
| 1 | Never invent cell coordinates for Figures 6–14; the diagrams are not in the source |
| 2 | Do not claim the splitter emits two copies of $X$ — one output is inverted (trang 5) |
| 3 | Define truth relative to direction and centre 1s; do not treat a wire as absolutely true/false (trang 5) |
| 4 | Do not require star-marked mines; they are deducible and strengthenings remove them (trang 5, trang 7) |
| 5 | Never state a numeric $N$: the paper fixes only "some fixed value … that can be predetermined" (trang 7) |
| 6 | Keep the size claim as order $N^2n^2$, not an exact count (trang 7) |
| 7 | Mark every gadget whose correctness the paper does not prove (Figures 7–12, 14) |
| 8 | The output grid is partial (numbers + blanks), never a fully numbered board (trang 4) |

# Ví dụ (input → output)

**Input:** the formula $(P \lor Q) \land (R \lor \lnot Q)$ of Figure 14.

**Output (plan):**

| Step | Decision |
|---|---|
| Gates | two ORs (via De Morgan), two ANDs, one NOT for $\lnot Q$ |
| Inputs | $P, Q, R$ as wires; $T$-terminator forces the output wire true (trang 6) |
| Routing | cross-overs wherever $Q$ feeds both an OR and the NOT (trang 6) |
| Size | $O(N^2n^2)$ with $n$ = symbols of the formula (trang 7) |
| Check | a mine pattern exists iff the formula is satisfiable (trang 6–7) |

**Output (verdict form):** "According to the source's convention, the grid is consistent iff the formula is satisfiable; the box count is $N^2n^2$; only the AND gate's correctness is proved in the paper."

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Error | Fix |
|---|---|---|
| 1 | Drawing a cell pattern from imagination to fill a lost figure | Refuse; mark `[KHÔNG RÕ]` and give the prose behaviour only |
| 2 | Using OR directly as a gate | Rewrite with De Morgan (trang 5) |
| 3 | Forgetting inversion at the splitter | Outputs are $X$ and $X'$ (trang 5) |
| 4 | Treating the $T$-terminator as a gate | It only forces a value (trang 6) |
| 5 | Claiming a specific $N$ | Cite "predeterminable" and stop (trang 7) |
| 6 | Checking only the satisfiable direction | Check both: true ⇒ inputs true, and false ⇒ consistent (trang 6) |
| 7 | Reporting a consistency verdict without the eight-neighbour rule | Apply the rule of trang 3–4 |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Every gadget used is named with the paper's name and page.
- [ ] Wire direction convention stated explicitly.
- [ ] Splitter inversion and $T$-terminator role stated correctly.
- [ ] Size bound given as order $N^2n^2$ with the meaning of $n$.
- [ ] Gadgets without a source proof are flagged.
- [ ] No invented coordinates; lost figures marked `[KHÔNG RÕ]`.
- [ ] Consistency check uses the 0–8 neighbour rule and covers all squares.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/03_wires-splitters-not-gate.md`](../../knowledge_base/topics/03_wires-splitters-not-gate.md) — wire, bend, terminator, splitter, NOT, phase-changer
- [`../../knowledge_base/topics/04_and-gate-and-planar-gate-library.md`](../../knowledge_base/topics/04_and-gate-and-planar-gate-library.md) — cross-over, XOR, AND gate analysis
- [`../../knowledge_base/topics/05_reduction-from-boolean-circuits.md`](../../knowledge_base/topics/05_reduction-from-boolean-circuits.md) — Figure 14, boxes, size bound
- [`../../knowledge_base/topics/02_minesweeper-game-and-decision-problem.md`](../../knowledge_base/topics/02_minesweeper-game-and-decision-problem.md) — the 0–8 rule and the decision problem
- [`../../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — centre 1s, splitter, terminator, $N \times N$ box

# Nguồn gốc (Provenance)

- `np.pdf` (Kaye 2000), pp. 5–7, section *Boolean Circuits in Minesweeper*.
- Raw extraction: [`../../knowledge_base/raw/pdf/kaye_minesweeper_np_complete.md`](../../knowledge_base/raw/pdf/kaye_minesweeper_np_complete.md), `## [trang 5]`–`## [trang 7]`.

# Phụ lục: bảng tra nhanh (Appendix: quick reference)

| Need | Gadget | Figure | Page |
|---|---|---|---|
| carry a value | wire ($x$, $x'$) | 6 | trang 5 |
| turn a corner | $90^\circ$ bend | 7(a) | trang 5 |
| end a wire | terminator | 7(b) | trang 5 |
| fan out | splitter ($X$, $X'$) | 8 | trang 5 |
| invert | NOT gate | 9 | trang 5 |
| re-align | phase-changer | 10 | trang 5 |
| cross wires | 3 splitters + 3 XOR | 11 | trang 6 |
| XOR | AND + NOT | 12 | trang 6 |
| AND | $U,V \to T$, central 4 | 13 | trang 6 |
| force true | $T$-terminator | — | trang 6 |
