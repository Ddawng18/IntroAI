---
source: np.pdf (Kaye 2000), pp. 1–3
topics: [P vs NP, nondeterminism, certificate, Pratt primality, reduction, NP-completeness, SAT, Cook, Levin]
last_processed: 2026-12-10
---

# 01 — Complexity background: P, NP, certificates and NP-completeness

## Bản đồ tiết mục (Section map)

| Paper section | PDF page | Raw lines | Content |
|---|---|---|---|
| *NP-completeness* — opening | trang 1 | 14–46 | running time vs input length; $17$, $n = 5$ |
| *NP-completeness* — P | trang 1 | 47–80 | **P**; memory; alphabet |
| *NP-completeness* — robustness | trang 2 | 81–96 | model independence |
| *NP-completeness* — NP | trang 2 | 97–141 | guess instruction; compositeness |
| *NP-completeness* — Figure 1 | trang 2 | 142–193 | Pratt's primality algorithm |
| *NP-completeness* — NP-complete | trang 2–3 | 245–283 | reduction; Cook–Levin |

## Tóm tắt

Kaye fixes the vocabulary the rest of the paper uses. A decision problem asks "yes" or "no" on each input, and running time is measured against the number of symbols $n$ needed to write the input, not its numerical value (trang 1). **P** is the class of problems solvable in time of order $n$, $n^2$, $n^3$, $n^4$, … (trang 1). **NP** is introduced operationally: an extra instruction lets the machine *guess* a number, with the machine assumed to guess correctly whenever a correct guess exists, and the guess must then be verified (trang 2). NP-completeness is defined by polynomial-time reduction: $B$ reduces to $A$ when a deterministic polynomial-time program converts each instance $x$ of $B$ into an instance $f(x)$ of $A$ with the same answer (trang 3). Cook and, independently, Levin first showed that NP-complete problems exist, SAT being the exemplar (trang 3).

## Nội dung chi tiết

### 1.1 P and its two modelling assumptions

**P** is "the collection, P, of Polynomial-time computable problems", and the bound is polynomial "in the length of the input, not the input itself" (trang 1). Two assumptions make the class well defined: computers have **unlimited memory**, and one step processes one character from a **fixed finite alphabet** (trang 1). Hence multiplying two arbitrary natural numbers is not one step, because the machine works character by character (trang 1).

Kaye gives the model-independence claim as *heuristic evidence*, not a theorem, and reads **P** as "precisely those problems that are soluble in practice on an ordinary computer" (trang 2).

### 1.3 NP: guessing plus verification

**NP** is "the class of Nondeterministic Polynomial-time computable problems" (trang 2). The extra instruction "instructs the computer to guess a number"; the machine has "the very special ability always to make a correct guess if one is available", and after guessing it "is required to verify that the guess was indeed a correct one" (trang 2).

His example is compositeness: guess $y, z > 1$, compute $yz$; if $yz = x$ the answer is "yes, composite"; if $yz \ne x$ the machine may answer "no", being allowed to assume no better guess existed (trang 2). Two caveats follow. The machine "is not allowed to guess the answer ('yes' or 'no') to the problem and output that, because the machine would not have verified this guess" (trang 2). And "it is not always true that the complement of a problem solvable using nondeterminism is as easy to solve nondeterministically" (trang 2).

### 1.4 Certificates: Pratt's algorithm (Figure 1)

For primality the difficulty is what to guess — "what should we guess?" Kaye answers: "a 'certificate of primality', as was first observed by Pratt" (trang 2). Figure 1 gives the algorithm, based on $x > 2$ being prime iff there is $y$ with $y^{x-1} \equiv 1 \bmod x$ and $y^q \not\equiv 1 \bmod x$ for all $q < x-1$ (trang 2):

1. On input $x$, if $x = 2$ answer "yes," and if $x = 1$ answer "no." Otherwise continue.
2. Guess $y$ and verify $y^{x-1} \equiv 1 \bmod x$; if this fails, answer "no" and stop.
3. Guess a prime factorisation $a_1 a_2 \cdots a_n$ of $x-1$ and recursively check that each $a_i$ is prime.
4. Verify $2^{(x-1)/a_i} \not\equiv 1 \bmod x$ for each prime factor $a_i$ of $x-1$; if any fails answer "no," otherwise "yes."

The footnote cites V. R. Pratt, "Every prime has a succinct certificate," *SIAM J. Comput.* **4** (1975), 214–220 (trang 2).

### 1.5 Reduction and NP-completeness

$A$ is shown NP-complete by proving every other NP problem $B$ "can be solved by a deterministic polynomial-time program which converts its input, $x$, for the problem $B$ to an input, $f(x)$, for the problem $A$, with the property that the answer to problem $B$ for input $x$ is the same as the answer to problem $A$ for input $f(x)$" (trang 3). Loosely, $B$ reduces to $A$ when $A$ "includes" all instances of $B$, and $A$ is NP-complete when it includes all other NP problems in that sense (trang 3).

The payoff: if an NP-complete $A$ were in **P**, every problem in NP would be, i.e. $P = NP$ (trang 3). Footnote 2 adds the usual technical point — the algorithm for $A$ is polynomial in $|f(x)|$, not $|x|$, but $|f(x)|$ is polynomially bounded because $f$ is (trang 3). Cook 1971 and Levin 1973 are credited with the existence of NP-complete problems, with SAT (Figure 2) as the example (trang 3); cryptosystems have been designed around the assumption that such problems stay hard (trang 3).

## Số liệu & cấu trúc

| Item | Value | Page |
|---|---|---|
| Time orders defining **P** | $n$, $n^2$, $n^3$, $n^4$, … | trang 1 |
| Worked instance | input $17$ = binary $10001$, $n = 5$ | trang 1 |
| Pratt reference | *SIAM J. Comput.* **4** (1975), 214–220 | trang 2 |
| Cook reference | *Proc. 3rd Annual ACM Symp. Theory of Computing* (1971), 151–158; Levin, *Problems of Information Transmission* **9** (1973), 265–266 | trang 3 |
| Brute force for SAT | $2^n$ combinations | trang 3 |

## Ngoại lệ & cảnh báo

1. **The model is deliberately informal**: only unlimited memory and a fixed alphabet are fixed (trang 1).
2. **Model robustness is "heuristic evidence"**, and **P** as "soluble in practice" is "strong evidence", not a theorem (trang 2).
3. **OCR damage in Figure 1**: raw line 147 reads "if $x$ -- 1", so the comparison with $1$ is inferred. `[KHÔNG RÕ: "if x -- 1"]`
4. **No proof that NP $\ne$ P**: "no one has managed to find an NP problem and prove it is not in P" (trang 2).
5. **Complements need not be in NP** (trang 2) — see topic 02's inconsistency question.
6. Figure 1 survives only because its caption block was typeset as text (trang 2).

## Nguồn gốc

- `raw/pdf/kaye_minesweeper_np_complete.md`, trang 1–3 (raw lines 10–308), section *NP-completeness*.
- PDF page $N$ = journal page $N+8$; running head "VOLUME 22, NUMBER 2, 2000" (trang 1–7).

## Chủ đề liên quan

- [02 — The Minesweeper game and its decision problem](02_minesweeper-game-and-decision-problem.md) — the vocabulary applied.
- [05 — Reduction from Boolean circuits to Minesweeper](05_reduction-from-boolean-circuits.md) — the reduction itself.
- [06 — Strengthened result and consequences](06_strengthened-result-and-consequences.md) — $P$ vs $NP$ at the end.
