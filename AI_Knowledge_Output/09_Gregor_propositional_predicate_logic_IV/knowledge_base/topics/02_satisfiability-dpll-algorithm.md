---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, page 4
topics: [DPLL, pure literal, unit propagation, branching, CNF satisfiability, exponential time]
last_processed: 2026-12-10
---

# 02 — The DPLL algorithm

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 4 | Definition of a pure literal; `Algorithm DPLL(φ)` with five steps (unit propagation, pure literal elimination, empty clause, empty formula, branching); Note on worst-case time |

## Tóm tắt (Summary)

Slide 4 gives the second satisfiability procedure of the deck, `DPLL(φ)`, for a CNF formula φ: exhaust unit propagation (assign 1 to a unit literal, delete satisfied clauses, delete the complementary literal from the rest); exhaust pure literal elimination (assign 1 to a literal that occurs in one polarity only); fail on an empty clause; succeed when no clause remains; otherwise pick an unassigned letter `p` and recurse on `φ ∧ p` and `φ ∧ ¬p` (p. 4). The only remarks are worst-case exponential time and "correctness is easy to verify" (p. 4): no termination proof, no bound, and no restriction on how `p` is chosen — which is why DPLL is a family of algorithms.

## Nội dung chi tiết (Detailed content)

### 2.1 Pure literals

Purity is defined syntactically and relatively to the *current* clause set: `l` is pure when `l` occurs and its opposite does not (p. 4). Assigning a pure literal 1 can only satisfy clauses and never falsify another one, since the complementary literal is absent. The slide gives no separate justification for this step — it is listed as step (2) and nothing more.

### 2.2 The five steps

Steps (1) and (2) are while-loops that run to exhaustion **before** the tests; the tests run **before** branching. Step (5) recurses on the formula *conjoined* with a unit clause, so each recursive call immediately enters unit propagation at step (1). Neither the evaluation order of the two recursive calls nor their search strategy (depth-first or breadth-first) is specified, and both are immaterial to the result. (p. 4)

Two details matter for faithful implementation: in step (1) `l` may itself be negative (e.g. `¬r`), so "assign 1 to `l`" means "set the underlying letter to the value that makes `l` true"; and φ denotes the current clause set, which the loops mutate, while `φ ∧ p` denotes the branching formula.

### 2.3 Claims and silences

The Note is the whole metatheory: "The algoritm runs in exponentional time in the worst case. Its correctness is easy to verify." (p. 4, spelling as printed). No bound is expressed in the number of variables or clauses, the size of the search tree is not discussed, and soundness/completeness against `|=` is never stated. Termination is not argued, although each recursive call fixes one more letter: `[KHÔNG RÕ: nguồn không nêu lập luận dừng, chỉ nêu "correctness is easy to verify"]`.

### 2.4 Relation to Horn-SAT

Unit propagation is the same operation as step (2) of the Horn algorithm (p. 2); pure literal elimination is new. The Horn procedure can conclude success by assigning 0 to all remaining variables, whereas DPLL concludes success only when no clause remains and otherwise branches. The deck states no formal relation between the two; the parallel is structural (p. 2, p. 4).

## Định nghĩa & định lý (Definitions & theorems)

**Definition (pure literal, p. 4).** "A literal l is pure in a CNF formula φ if l occurs in φ and l does not occur in φ." (p. 4) — printed as shown; see warning 1.

**Algorithm (p. 4).** "Algorithm DPLL(φ)
(1) while φ contains a unit clause l, assign 1 to l, remove all clauses containing l, remove l from all clauses, and repeat, (unit propagation)
(2) while φ contains a pure literal l, assign 1 to l, remove all clauses containing l and repeat, (pure literal elimination)
(3) if φ contains an empty clause, then it is not satisfiable,
(4) if φ does not contain any clause, then it is satisfiable,
(5) choose an unassigned propositional letter p and run DPLL(φ ∧ p) and DPLL(φ ∧ ¬p). (branching)" (p. 4)

**Note (p. 4).** "The algoritm runs in exponentional time in the worst case. Its correctness is easy to verify." (p. 4)

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **The purity definition as printed is self-contradictory** — "l occurs in φ and l does not occur in φ" (p. 4). Read literally, no literal is pure and step (2) never fires: `[KHÔNG RÕ: literal thứ hai trong định nghĩa pure literal bị mất dấu phủ định; phải đọc là l và ¬l]`.
2. **`φ` is overloaded**: mutated clause set inside steps (1)–(2), branching formula in `φ ∧ p`. Only the purity definition says φ is CNF.
3. **`l` is a literal, not a letter** — it may be negative in step (1).
4. **No termination or complexity argument**; "exponential time" has no stated parameter (p. 4). Any bound must come from outside this deck.
5. **Spelling artifacts** "algoritm", "exponentional" (p. 4); content unaffected.
6. **DPLL is not the deck's proof system** — the proof system is the tableau method (p. 5–22) and DPLL is never shown sound or complete there.

## Nguồn gốc (Provenance)

- `raw/pdf/gregor_logic_IV.md`, trang 4 (dòng 53–69); header mục: "Satisfiability DPLL algorithm".
- Định nghĩa pure literal, Algorithm DPLL(φ) và Note chép nguyên văn, giữ `φ ∧ p`, `φ ∧ ¬p`.

## Chủ đề liên quan (Related topics)

- [01 — Horn-SAT and unit propagation](01_satisfiability-horn-sat.md): nguồn gốc bước unit propagation; trường hợp đặc biệt không branching.
- [03 — Formal proof systems](03_formal-proof-systems.md): thủ tục quyết định vs hệ chứng minh.
- [05 — Tableau proofs and systematic tableaux](05_tableau-proofs-and-systematic-tableaux.md): thủ tục tìm phản ví dụ có cấu trúc cây.
- [../facts_and_data.md](../facts_and_data.md): bảng số bước của hai thuật toán.
