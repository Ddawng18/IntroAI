---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, pages 2–3
topics: [Horn-SAT, Horn clause, Horn formula, unit clause, unit propagation, satisfiability, complexity]
last_processed: 2026-12-10
---

# 01 — Satisfiability, Horn-SAT and unit propagation

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 2 | Four definitions (unit clause, Horn clause, Horn formula, Horn-SAT); three-step Horn-SAT algorithm; the name "unit propagation" for step (2) |
| 3 | Worked unit-propagation trace; Observation; Corollary with proof; Note on implementation cost |

## Tóm tắt (Summary)

Slides 2–3 carve out a fragment of propositional logic — Horn formulas — for which satisfiability (Horn-SAT) is decided by three steps built on **unit propagation**: a unit clause holds a single literal; a Horn clause holds at most one positive literal, rendered as `(p1 ∧ ··· ∧ pn) → q`; a Horn formula is a conjunction of Horn clauses; Horn-SAT is the satisfiability problem for such formulas (p. 2). The procedure rejects contradictory unit clauses, repeatedly propagates a unit literal by assigning it 1 and simplifying, and finally assigns 0 to all remaining variables. Correctness rests on the Observation that unit propagation preserves satisfiability (p. 3).

## Nội dung chi tiết (Detailed content)

### 1.1 The fragment

The four definitions chain into each other: unit clause (trigger of the algorithm), Horn clause (at most one positive literal), Horn formula (conjunction of Horn clauses), Horn-SAT (the decision problem) (p. 2). The correspondence mark `∼` in `¬p1 ∨ ··· ∨ ¬pn ∨ q ∼ (p1 ∧ ··· ∧ pn) → q` is printed but never defined.

### 1.2 The procedure and the trace

Step (1) is a syntactic contradiction test, computing no assignment. Step (2) is the only rewriting step: assign 1 to the unit literal, delete every clause containing it, delete its complement from the rest, and **repeat from the start** — a restart loop, not a queue. Step (3) is terminal: no unit clause left, so all remaining variables are set to 0 and the formula is declared satisfied (p. 2). The trace of p. 3 shows the three lines:

```text
(¬p ∨ q) ∧ (¬p ∨ ¬q ∨ r) ∧ (¬r ∨ ¬s) ∧ (¬t ∨ s) ∧ s     v(s) = 1
(¬p ∨ q) ∧ (¬p ∨ ¬q ∨ r) ∧ ¬r                             v(¬r) = 1
(¬p ∨ q) ∧ (¬p ∨ ¬q)                                      v(p) = v(q) = v(t) = 0
```

Line 1 propagates `s` (consuming `s` and reducing `(¬r ∨ ¬s)` to `¬r`); line 2 propagates `¬r`, i.e. `r = 0`, reducing the second clause to `(¬p ∨ ¬q)`; line 3 finds no unit clause and sets `p, q, t` to 0, under which the residual formula is true because both clauses are satisfied by `¬p` (p. 3).

### 1.3 Correctness and cost

The deck isolates one semantic fact — unit propagation preserves satisfiability — and derives correctness per step: (1) obviously, (2) by that Observation, (3) "from the Horn form since every remaining clause contains at least one negative literal" (p. 3). There is no termination proof and no proof that the assignment is total. The only complexity statement is the Note: quadratic for a direct implementation, linear "with an appropriate representation in memory" (p. 3); no data structure is named.

## Định nghĩa & định lý (Definitions & theorems)

**Definitions (p. 2).** "A unit clause is a clause containing a single literal, a Horn clause is a clause containing at most one positive literal, ¬p1 ∨ ··· ∨ ¬pn ∨ q ∼ (p1 ∧ ··· ∧ pn) → q, a Horn formula is a conjunction of Horn clauses, Horn-SAT is the problem of satisfiability of a given Horn formula." (p. 2)

**Algorithm (p. 2).** "(1) if φ contains a pair of unit clauses l and l, then it is not satisfiable, (2) if φ contains a unit clause l, then assign 1 to l, remove all clauses containing l, remove l from all clauses, and repeat from the start, (3) if φ does not contain a unit clause, then it is satisfied by assigning 0 to all remaining propositional variables. Step (2) is called unit propagation." (p. 2)

**Observation (p. 3).** "Let φl be the proposition obtained from φ by unit propagation. Then φl is satisfiable if and only if φ is satisfiable." (p. 3)

**Corollary (p. 3).** "The algorithm is correct (it solves Horn-SAT)." Proof: "The correctness in Step (1) is obvious, in Step (2) it follows from the observation, in Step (3) it follows from the Horn form since every remaining clause contains at least one negative literal." (p. 3)

**Note (p. 3).** "A direct implementation requires quadratic time, but with an appropriate representation in memory, one can achieve linear time (w.r.t. the length of φ)." (p. 3)

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Step (1) is printed with two identical literals** — "a pair of unit clauses l and l" (p. 2). Two unit clauses with the *same* literal are not contradictory; a mark was lost in extraction: `[KHÔNG RÕ: literal thứ hai bị mất dấu phủ định; phải đọc là l và ¬l]`.
2. **The algorithm presumes clause form** — it speaks of clauses and of removing clauses; nothing is said about arbitrary formulas, and clause-form conversion is not in this deck.
3. **Step (3) is sound only under the Horn restriction** (p. 3). On `p ∨ q`, assigning 0 to all remaining variables falsifies the clause, so the three steps do not decide general CNF.
4. **"Repeat from the start" is literal**, which is exactly what makes the naive implementation quadratic (p. 3).
5. **`φl` is flattened by extraction**: `[KHÔNG RÕ: ký hiệu "φl" ở trang 3 — không rõ φ′ hay φ với chỉ số l]`.

## Nguồn gốc (Provenance)

- `raw/pdf/gregor_logic_IV.md`, trang 2 (dòng 18–34) và trang 3 (dòng 36–51); header mục: "Satisfiability Horn-SAT".
- Định nghĩa, thuật toán, Observation, Corollary, Note chép nguyên văn, giữ ký hiệu `¬`, `∧`, `∨`, `→`.

## Chủ đề liên quan (Related topics)

- [02 — DPLL algorithm](02_satisfiability-dpll-algorithm.md): cùng unit propagation, thêm pure literal và branching.
- [03 — Formal proof systems](03_formal-proof-systems.md): thủ tục quyết định vs hệ chứng minh.
- [05 — Tableau proofs and systematic tableaux](05_tableau-proofs-and-systematic-tableaux.md): thủ tục quyết định khác cho SAT.
- [../glossary.md](../glossary.md): unit clause, Horn clause, unit propagation.
