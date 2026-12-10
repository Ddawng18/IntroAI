---
name: verify-minesweeper-consistency
description: Decide whether a partially revealed Minesweeper grid is consistent — build the 0–8 neighbour constraints, test a candidate mine placement as a certificate, answer "is this square safe/mined?" by forcing the square and re-testing, and report what remains open. Use when checking a board description, validating a solver's answer, or explaining why inconsistency is hard to certify.
---

# Mục tiêu (Objective)

Answer the Minesweeper decision problem for a concrete partial grid — "is there some pattern of mines in the blank squares that give rise to the numbers seen?" (trang 4) — and, when asked about a specific square, decide whether forcing a mine there leaves the grid inconsistent. Return a verdict plus a certificate (a mine placement) when the grid is consistent.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when:**
- You have a partial grid and must say whether it is consistent.
- You must check a solver's proposed mine placement.
- You must decide whether one square is safe or mined, using consistency as the oracle.
- You must explain why an inconsistent grid is hard to certify.

**Do NOT use when:**
- You must build a grid from a circuit — use `reduce-boolean-circuit-to-minesweeper`.
- You need the NP-hardness argument — use `prove-np-hardness-by-construction`.
- You need a polynomial algorithm: none is known to the source (trang 7).

# Đầu vào cần có (Required inputs)

| # | Input | Required | Note |
|---|---|---|---|
| 1 | Grid dimensions and coordinates | ✔ | rectangular grid (trang 4) |
| 2 | Revealed squares and their numbers | ✔ | each 0–8, "the number of mines in the eight immediately neighbouring squares" (trang 3) |
| 3 | Squares already identified as mines | ✔ or "none" | may be marked or deducible (trang 3, trang 5) |
| 4 | Blank/unrevealed squares | ✔ | the search space |
| 5 | Candidate mine placement (if checking) | optional | becomes the certificate |

# Quy trình từng bước (Step-by-step procedure)

1. **Normalise the input.** Give every cell a coordinate; classify it as revealed (with a number 0–8), known-mine, or blank (trang 3–4).
2. **Build one constraint per revealed number.** For a revealed square $s$ with number $k$, require: the number of mined cells among the eight neighbours of $s$ equals $k$ (trang 3).
3. **Add known-mine facts.** A flagged or deduced mine fixes that cell to mined (trang 3, trang 5). If a known mine lies in the neighbourhood of $s$, subtract it from $k$ and drop it from the variables.
4. **If a candidate placement is supplied, verify it directly** — count, for every revealed square, the mines among its eight neighbours and compare with the displayed number. This is exactly the paper's verifier: "guess the positions of the mines and then verify that these mines produce the numbers seen" (trang 4). Accept or reject; a rejection should name the first square whose count is wrong.
5. **If no candidate is supplied, search for one.** Branch on blank cells (mined / clear) and propagate the constraints of step 2; stop at the first full assignment that satisfies every constraint. This is exponential in general — the paper gives no polynomial method (trang 7).
6. **Answer the square query.** To test whether square $q$ is safe, build the variant with $q$ marked as a mine and test consistency; "if the computer says this pattern is inconsistent, then there is no mine at the square in question and it is safe to reveal it, otherwise there may be a mine" (trang 4).
7. **Identify a mine at a square, if asked.** "By changing the description of the square in question to one containing a '0', then a '1', and so on up to '8', we may determine if it is correct to identify a mine at that square" (trang 4). Run the test for each label and report which labels are feasible.
8. **Report the verdict.** `consistent` + certificate; `inconsistent` + the violated constraint; or `unknown` if the search was truncated. Never hedge a verdict into "probably".
9. **State the epistemic limit.** Inconsistency has no known short certificate: "what might we guess to show inconsistency?" (trang 4). Do not claim a co-NP certificate.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Constraint |
|---|---|
| 1 | Numbers are 0–8 and count **eight** neighbours, diagonals included (trang 3) |
| 2 | A candidate placement is accepted only if every revealed number is reproduced exactly (trang 4) |
| 3 | Do not confuse "consistent" with "solvable by logical deduction alone": a consistent grid may still require guessing |
| 4 | Do not claim the complement (inconsistency) is in NP; the paper says it is not clear (trang 4) |
| 5 | Do not claim a polynomial-time algorithm; the source leaves this open (trang 7) |
| 6 | Known mines may be absent from the input because they are deducible (trang 5, trang 7) |
| 7 | Report certificates explicitly — a bare "consistent" is not an answer |
| 8 | If the grid is a reduction output, it is partial by design; blanks are expected (trang 4) |

# Ví dụ (input → output)

> Compiler's illustration (not from the source): a $1 \times 3$ grid, cells $c_1, c_2, c_3$; $c_1$ is revealed with number **1**; $c_2, c_3$ are blank.

| Step | Result |
|---|---|
| Constraints | $c_1$'s only neighbour is $c_2$, so $c_2$ is mined |
| Certificate | mines = $\{c_2\}$; count at $c_1$ = 1 ✔ |
| Verdict | **consistent**; certificate $\{c_2\}$ |
| Query "$c_3$ safe?" | force $c_3$ mined: still consistent → "there may be a mine" (trang 4) |
| Query "$c_2$ safe?" | force $c_2$ clear: $c_1$ would count 0 ≠ 1 → inconsistent → $c_2$ **is** mined (trang 4) |

The last two rows show the asymmetry the paper relies on: forcing a mine and getting inconsistency proves safety; getting consistency only proves "may be a mine".

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Error | Fix |
|---|---|---|
| 1 | Counting four neighbours instead of eight | Include diagonals (trang 3) |
| 2 | Accepting a placement that matches only some numbers | Check every revealed square (trang 4) |
| 3 | Saying "inconsistent, so not in NP" | The certificate question is open (trang 4) |
| 4 | Treating consistency as solvability | Consistency is existence of a pattern; play may still need guesses |
| 5 | Forgetting deducible mines not marked in the input | Derive them, or test both possibilities (trang 5) |
| 6 | Answering a square query with one test | Do both: force-mine test and label tests (trang 4) |
| 7 | Reporting a numeric success probability | The paper gives no probability model here |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Every revealed number turned into one eight-neighbour constraint.
- [ ] Known mines accounted for, including deducible ones.
- [ ] Candidate placements verified against every revealed square.
- [ ] Verdict is one of consistent / inconsistent / unknown, with a certificate or a violated constraint.
- [ ] Square queries answered by the force-and-retest procedure.
- [ ] No claim that inconsistency is in NP or that a polynomial algorithm is known.
- [ ] Compiler-made examples are marked as such.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/02_minesweeper-game-and-decision-problem.md`](../../knowledge_base/topics/02_minesweeper-game-and-decision-problem.md) — rules, consistency, NP membership, the square-test procedure
- [`../../knowledge_base/topics/01_complexity-background-p-np-reductions.md`](../../knowledge_base/topics/01_complexity-background-p-np-reductions.md) — certificates and complements
- [`../../knowledge_base/topics/06_strengthened-result-and-consequences.md`](../../knowledge_base/topics/06_strengthened-result-and-consequences.md) — why practical boards differ from worst cases
- [`../../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — consistency, certificate, auto-clear
- [`../../knowledge_base/faq.md`](../../knowledge_base/faq.md) — questions 2, 3, 16

# Nguồn gốc (Provenance)

- `np.pdf` (Kaye 2000), pp. 3–4: rules, the decision problem, NP membership, the "try a mine / try a 0–8" procedure.
- Raw extraction: [`../../knowledge_base/raw/pdf/kaye_minesweeper_np_complete.md`](../../knowledge_base/raw/pdf/kaye_minesweeper_np_complete.md), `## [trang 3]`–`## [trang 4]`.

# Phụ lục: bảng tra nhanh (Appendix: quick reference)

| Observation | Conclusion |
|---|---|
| a revealed number ≠ neighbour mine count | inconsistent |
| a full pattern reproduces all numbers | consistent, certificate = pattern |
| forcing a mine at $q$ gives inconsistency | $q$ is safe (trang 4) |
| forcing a mine at $q$ stays consistent | $q$ may be mined (trang 4) |
| every label 0–8 at $q$ is infeasible except one | that label is forced (trang 4) |
| grid is inconsistent | no known short certificate (trang 4) |
