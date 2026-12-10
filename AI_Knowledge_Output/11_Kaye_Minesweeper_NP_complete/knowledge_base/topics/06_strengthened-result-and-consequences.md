---
source: np.pdf (Kaye 2000), p. 7
topics: [strengthened result, star-free configurations, 0-squares condition, Microsoft auto-clear, practical play, P vs NP, limitations]
last_processed: 2026-12-10
---

# 06 — Strengthened result, practical scope and consequences

## Bản đồ tiết mục (Section map)

| Paper section | PDF page | Raw lines | Content |
|---|---|---|---|
| Strengthening 1 | trang 7 | 650–656 | no **\*** mines needed |
| Strengthening 2 (referee) | trang 7 | 656–663 | squares neighbouring a 0 are uncovered |
| Practice vs theory | trang 7 | 664–670 | random boards; "considerable art" |
| Heuristics and open problem | trang 7 | 670–689 | "good enough" algorithms; $P \ne NP$ |
| Acknowledgment | trang 7 | 690–693 | the anonymous referee |

## Tóm tắt

After the proof, Kaye records that "the NP-completeness proof just given is slightly stronger than originally stated" (trang 7), in two respects. First, "no \*s need be given … because the position of these mines can rapidly be deduced from the numbers in neighbouring squares" (trang 7). Second — "more interestingly perhaps", credited to the referee — "the configurations may be taken to satisfy the condition that all squares neighbouring one marked 0 are uncovered. (Certainly all the gadgets in the figures satisfy this restriction.)" (trang 7). Hence Microsoft Minesweeper's automatic clearing of squares around a 0 "does not give any significant help for solving the Minesweeper problem" (trang 7). He then separates theory from play: real boards, with mines set at random, "are unlikely to be like any of these boolean circuit configurations, so there remains a considerable art to playing the game" (trang 7); a polynomial-time algorithm might still be "good enough" in practice, though, "assuming $P \ne NP$", it cannot solve all theoretically possible configurations (trang 7). The article ends by noting that finding an efficient algorithm could solve "one of mathematics's most important open problems" (trang 7).

## Nội dung chi tiết

### 6.1 Strengthening 1: the star mines are dispensable

The constructions of topics 03–05 mark some squares with **\*** as mines. The paper now says this is a convenience, not a requirement: "no \*s need be given … because the position of these mines can rapidly be deduced from the numbers in neighbouring squares" (trang 7). This was anticipated on trang 5, where the \*s were said to be deducible from the numbers (the "1221" and "12321" patterns).

### 6.2 Strengthening 2: the 0-neighbour condition

The referee's observation is stronger: "the configurations may be taken to satisfy the condition that all squares neighbouring one marked 0 are uncovered. (Certainly all the gadgets in the figures satisfy this restriction.)" (trang 7). Kaye draws the algorithmic consequence at once: "This means that the action of the Microsoft Minesweeper program to automatically clear all such squares does not give any significant help for solving the Minesweeper problem" (trang 7).

The shape of the argument is worth stating: auto-clearing squares adjacent to a revealed 0 is a rule of the commercial game; if every gadget already has all such squares uncovered, the rule fires vacuously or harmlessly on the reduced instances, so a solver exploiting auto-clear gains nothing there and the NP-hardness survives the rule.

### 6.3 Theory versus practice

Kaye is careful not to overclaim: "the configurations you can get in an actual game (where the mines are set at random by a computer) are unlikely to be like any of these boolean circuit configurations, so there remains a considerable art to playing the game, and there are many nuances and different kinds of deductions that one can make other than those used here" (trang 7).

From this he derives the standard heuristic-algorithm position: "it may even be that some polynomial-time algorithm is 'good enough' at solving the sort of Minesweeper problems that occur in practice, even though (assuming $P \ne NP$) it cannot actually solve all theoretically possible configurations. Many of the other NP-complete problems known are studied in the same way, with a view to finding algorithms that are not guaranteed to work, but do seem to work in most cases of interest" (trang 7).

The final sentence ties the game back to the opening: "it is nice to know that to current knowledge, there may still be an efficient algorithm for Minesweeper, and finding it could solve one of mathematics's most important open problems" (trang 7).

### 6.4 What the paper does *not* claim

Scope discipline matters here, because this is where readers tend to import outside results:

- The paper proves NP-completeness for the **finite rectangular grid** decision problem of trang 4. It does **not** discuss infinite boards, Turing-completeness, or any variant of the game `[KHÔNG RÕ: nguồn 7 trang không đề cập bàn vô hạn/biến thể]`.
- It does **not** claim real, randomly generated boards are hard; it says the opposite is likely (trang 7).
- It does **not** claim $P \ne NP$; the heuristic discussion is explicitly conditioned on "assuming $P \ne NP$" (trang 7).
- It does **not** give a lower bound for any restricted family of boards; the only lower bound is NP-hardness of the general problem.

### 6.5 Acknowledgment

"The author would like to thank the anonymous referee for particularly helpful remarks on the first draft of this paper, which have proved invaluable in its revision" (trang 7). The referee is the source of the 0-neighbour strengthening (trang 7).

## Số liệu & cấu trúc

| Quantity | Value | Page |
|---|---|---|
| Strengthenings listed | two | trang 7 |
| Star mines required | none | trang 7 |
| Extra condition | every square neighbouring a 0 is uncovered | trang 7 |
| Auto-clear effect on hardness | "no significant help" | trang 7 |
| Real boards resemble circuits | "unlikely" | trang 7 |
| Heuristic status | may be "good enough"; conditioned on "assuming $P \ne NP$" | trang 7 |
| Open problem invoked | $P = NP$ | trang 7 |

## Ngoại lệ & cảnh báo

1. **Both strengthenings are assertions without proof sketches** beyond the deducibility remark and the referee's claim (trang 7).
2. **"All the gadgets in the figures satisfy this restriction"** concerns the figures, which the extraction lost `[KHÔNG RÕ: không kiểm chứng được vì hình không trích xuất được]`.
3. **"No significant help"** is qualitative; no complexity statement is made about the auto-clear rule (trang 7).
4. **The heuristic paragraph is a possibility claim** ("it may even be that"), not a theorem (trang 7).
5. **The final sentence is rhetorical**: an efficient algorithm *might* exist to current knowledge, not that one does (trang 7).
6. **Scope is narrow**: one game, finite grid, one decision problem; claims about infinite boards or variants do not come from this source.

## Nguồn gốc

- `raw/pdf/kaye_minesweeper_np_complete.md`, trang 7 (raw lines 650–694).
- Strengthening 1: 651–656; strengthening 2: 656–663; practice/heuristics: 664–689; acknowledgment: 690–693.

## Chủ đề liên quan

- [05 — Reduction from Boolean circuits to Minesweeper](05_reduction-from-boolean-circuits.md)
- [02 — The Minesweeper game and its decision problem](02_minesweeper-game-and-decision-problem.md)
- [01 — Complexity background](01_complexity-background-p-np-reductions.md)
