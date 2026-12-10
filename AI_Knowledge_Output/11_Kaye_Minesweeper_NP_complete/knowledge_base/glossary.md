---
source: np.pdf (Kaye 2000), 7 pages
topics: [glossary, thuật ngữ, định nghĩa, ký hiệu]
last_processed: 2026-12-10
---

# Glossary — Minesweeper is NP-complete

Terms are in English, as in the source. Each entry gives the paper's own wording where it exists, followed by the page.

## A. Complexity terms

| Term | Meaning in this paper | Page |
|---|---|---|
| **P** | "the collection, P, of Polynomial-time computable problems": solvable on a normal computer in time of order $n$, $n^2$, $n^3$, $n^4$, … where $n$ is the number of symbols in the input | trang 1 |
| **NP** | "the class of Nondeterministic Polynomial-time computable problems" | trang 2 |
| **Nondeterministic algorithm** | an algorithm with an extra instruction that "instructs the computer to guess a number"; the machine "always to make a correct guess if one is available", and must verify the guess | trang 2 |
| **Certificate** | what a nondeterministic machine guesses and then verifies; e.g. "a 'certificate of primality'" (Pratt, 1975) | trang 2 |
| **Reduction** | $B$ reduces to $A$ when a deterministic polynomial-time program converts every instance $x$ of $B$ into $f(x)$ of $A$ with the same answer | trang 3 |
| **NP-complete** | $A$ is NP-complete when every NP problem reduces to it; equivalently it "includes" all other NP problems as special cases | trang 3 |
| **SAT** | "Given a boolean circuit C, is there some combination of true/false values for the inputs of C so that the output of C is true?" — NP-complete (Figure 2) | trang 3 |
| **Complement** | the yes/no-flipped version of a problem; "it is not always true that the complement of a problem solvable using nondeterminism is as easy to solve nondeterministically" | trang 2 |
| **$P = NP$ question** | whether some NP problem is provably not in **P**; "one of the most important open problems in mathematics" | trang 2 |
| **Heuristic algorithm** | an algorithm "not guaranteed to work, but [that] do[es] seem to work in most cases of interest" | trang 7 |

## B. The problem and the game

| Term | Meaning in this paper | Page |
|---|---|---|
| **Consistency** | a partial grid is consistent when some pattern of mines in the blank squares "give[s] rise to the numbers seen" | trang 4 |
| **Minesweeper problem** | "Given a rectangular grid partially marked with numbers and/or mines, some squares being left blank, to determine if there is some pattern of mines in the blank squares that give rise to the numbers seen" | trang 4 |
| **Number** | the 0–8 shown by a revealed square: "the number of mines in the eight immediately neighbouring squares" | trang 3 |
| **Star (\*)** | a square marked on a figure as containing a mine; "it is not necessary to do so" because the position is deducible | trang 5, trang 7 |
| **Auto-clear** | "the action of the Microsoft Minesweeper program to automatically clear all such squares" (squares neighbouring a 0) | trang 7 |
| **0-condition** | the referee's restriction: "all squares neighbouring one marked 0 are uncovered" | trang 7 |

## C. Gadgets and devices

The paper calls them "configurations", "devices" and (once) "gadgets"; all are Minesweeper cell patterns that simulate a circuit element. Names below are the paper's.

| Term | Meaning in this paper | Page |
|---|---|---|
| **Gadget** | a fixed Minesweeper configuration simulating a circuit element; "all the gadgets in the figures satisfy this restriction" (the 0-condition) | trang 7 |
| **Wire** (Figure 6) | unrevealed squares labelled $x$ and $x'$; exactly one of the two labels carries mines, so the wire carries one Boolean value | trang 5 |
| **Centre 1s** | the 1s at the middle of a wire; signal truth is defined relative to "the position of the centre 1s" | trang 5 |
| **Behind** | relative to the wire's chosen direction: "if the squares just behind the centre 1s are mines … then the value carried is true" | trang 5 |
| **Bend** (Figure 7a) | "a simple $90^\circ$ bend in the wire" | trang 5 |
| **Terminator** (Figure 7b) | a piece that ends a wire; the $T$-terminator forces the value "true" | trang 5, trang 6 |
| **Splitter** (Figure 8) | splits a wire into "two signals $X$ and an inverted signal $X'$"; caption calls it "a three-way splitter" | trang 5 |
| **NOT gate** (Figure 9) | inverts a signal; "similar to part of the splitter in Figure 8" | trang 5 |
| **Phase-changer** (Figure 10) | "made from two NOT gates"; changes "the alignment of the 1s in three-by-three blocks" so a wire can feed a device elsewhere on the grid | trang 5 |
| **Cross-over** (Figure 11) | a simulated wire crossing: "three splitters and three XOR gates" | trang 6 |
| **AND gate** (Figure 13) | inputs $U, V$, output $T$, internal wires $R, S$, central square containing a 4, helpers $a_1,a_2,a_3$ and $b_1,b_2,b_3$ | trang 6 |
| **XOR gate** (Figure 12) | "made out of AND and NOT gates" | trang 6 |
| **Central 4** | "a central square at the heart of the gate (containing a 4) which is where the signals are combined" | trang 6 |
| **$N \times N$ box** | the constant-size box holding "each gate, terminator, and crossover"; $N$ is "some fixed value … that can be predetermined" | trang 7 |
| **$T$-terminator** | the terminator "marked $T$ [which] forces this wire to have the value 'true'", by cutting a left-to-right wire "just after a vertical row of three 1s" | trang 6 |

## D. Symbols used in this KB

| Symbol | Meaning | Source |
|---|---|---|
| $n$ | number of symbols in the input / in the boolean formula | trang 1, trang 7 |
| $N$ | side of the constant gadget box | trang 7 |
| $x$, $x'$ | the two labels of a wire's squares | trang 5 |
| $X$, $X'$ | the splitter's two outputs | trang 5 |
| $U$, $V$ | the AND gate's input wires | trang 6 |
| $T$ | the AND gate's output wire; also the forced-true terminator | trang 6 |
| $R$, $S$ | the AND gate's internal wires | trang 6 |
| $a_1,a_2,a_3$ / $b_1,b_2,b_3$ | the AND gate's two three-element helper devices | trang 6 |
| $a_m$, $a_j$ | "there is a mine at $a$"; "no mine at $a$ and precisely $j$ neighbouring mines" | trang 4 |
| $C$ | the SAT circuit built from all per-square circuits | trang 4 |
