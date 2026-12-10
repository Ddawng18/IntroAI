---
source: np.pdf (Kaye 2000), 7 pages
topics: [FAQ, hỏi đáp, câu hỏi thường gặp]
last_processed: 2026-12-10
---

# FAQ — Minesweeper is NP-complete

**1. What exactly does Kaye prove?**
That the *general Minesweeper problem* — given a rectangular grid partially marked with numbers and/or mines and some blank squares, is there a mine pattern in the blanks producing the numbers seen? — is **NP-complete** (trang 4, trang 7).

**2. Why is the problem in NP?**
"To determine if an incomplete description is consistent, it suffices to guess the positions of the mines and then verify that these mines produce the numbers seen" (trang 4).

**3. Is the complement — deciding inconsistency — also in NP?**
"It is not at all clear whether the complementary problem … is in NP, for what might we guess to show inconsistency?" (trang 4). The paper leaves this open.

**4. Which direction of reduction is the hard part?**
Two directions appear. **Minesweeper → SAT** is "reasonably straightforward" (Figure 5, trang 4). The hard direction, **SAT → Minesweeper**, is the constructive work of trang 5–7 and is what yields NP-hardness.

**5. Which gates does the paper actually build?**
NOT (Figure 9, trang 5), AND (Figure 13, analysed in detail on trang 6), and XOR (Figure 12, "made out of AND and NOT gates", trang 6). OR is available by De Morgan: $A \lor B = \lnot(\lnot A \land \lnot B)$ (trang 5). Cross-overs are simulated with "three splitters and three XOR gates" (Figure 11, trang 6).

**6. Why are cross-overs needed at all?**
Because "crossing two wires over is clearly not going to be possible in the plane" (trang 6), yet a Boolean circuit's wiring may need it. The simulated crossing is a planar routing device (trang 6).

**7. What is the "centre 1s" convention?**
A wire's value is read relative to a chosen direction: "if the squares just behind the centre 1s are mines … then the value carried is true" (trang 5). Truth is therefore **not** an absolute property of a cell pattern; it depends on the wire's direction and on where the centre 1s sit (trang 5).

**8. How large is the constructed grid?**
"Each gate, terminator, and crossover can be put inside an $N \times N$ box … and the overall size of the configuration is therefore of the order of $N^2n^2$, where $n$ is the number of symbols in the boolean formula" (trang 7).

**9. What is $N$?**
"Some fixed value of $N$ that can be predetermined" — no number is given anywhere in the paper (trang 7).

**10. Are the star-marked mines part of the input?**
No: "no \*s need be given … because the position of these mines can rapidly be deduced from the numbers in neighbouring squares" (trang 7). On trang 5 the paper already says the \*s need not be marked.

**11. Does Microsoft Minesweeper's automatic clearing of 0-neighbourhoods defeat the construction?**
No: the configurations "may be taken to satisfy the condition that all squares neighbouring one marked 0 are uncovered", so auto-clear "does not give any significant help" (trang 7). The observation is credited to the anonymous referee.

**12. Does this mean the copy of Minesweeper on my machine is hard to play?**
No. "The configurations you can get in an actual game (where the mines are set at random by a computer) are unlikely to be like any of these boolean circuit configurations, so there remains a considerable art to playing the game" (trang 7).

**13. Could a fast algorithm for practical boards still exist?**
Yes — "it may even be that some polynomial-time algorithm is 'good enough' at solving the sort of Minesweeper problems that occur in practice, even though (assuming $P \ne NP$) it cannot actually solve all theoretically possible configurations" (trang 7).

**14. What would an efficient algorithm for Minesweeper imply?**
"Finding it could solve one of mathematics's most important open problems" — the $P = NP$ question (trang 7, trang 2).

**15. Does the paper treat infinite boards or game variants?**
No. It treats one finite rectangular grid and one decision problem (trang 4). Infinite-board versions and variants are outside this 7-page paper `[KHÔNG RÕ: nguồn không đề cập]`.

**16. How does Figure 5 encode one square?**
Each square gets $a_m$ ("mine at $a$") and $a_j$ for $0 \le j \le 8$ ("no mine at $a$ and precisely $j$ neighbouring mines"). The centre square's rules are (i) precisely one of $e_m, e_0, \ldots, e_8$ true, and (ii) if $e_k$ is true then precisely $k$ of the eight neighbours are mines (trang 4). The paper's "90 inputs" matches 9 squares × 10 states (compiler's arithmetic).

**17. Does the reduction give the grid's numbers or only blanks?**
It gives a **partial** grid (numbers plus blank squares), exactly the input format of the decision problem on trang 4 — not a fully numbered board.

**18. Is the proof verified anywhere in the paper?**
Only the AND gate gets a full case analysis (trang 6). Figures 11 and 12 are asserted, not proved `[KHÔNG RÕ: chứng minh Figure 11/12 không có trong bài]`.

**19. What is Figure 1 doing in a paper about Minesweeper?**
It illustrates **certificates**: Pratt's nondeterministic algorithm for primality shows what "guess and verify" means when the "yes" answer is the hard one (trang 2). It is background for the NP discussion, not part of the reduction.

**20. Who is the referee thanked?**
An anonymous referee, whose remarks produced the 0-neighbour strengthening (trang 7).
