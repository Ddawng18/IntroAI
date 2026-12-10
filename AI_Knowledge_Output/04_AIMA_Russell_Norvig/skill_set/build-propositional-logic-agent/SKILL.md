---
name: build-propositional-logic-agent
description: Build a knowledge-based agent on propositional logic — encode domain knowledge as sentences, pick the right inference algorithm (truth table, resolution, forward/backward chaining, DPLL, WALKSAT), and verify soundness/completeness against ground truth. Use when a task needs a rule-based reasoner, a logical agent, SAT-based constraint solving, or a proof that a query follows from a knowledge base.
---

# Mục tiêu (Objective)

Deliver a **working, verified propositional-logic agent**: a knowledge base (KB) of sentences in a fixed vocabulary, a TELL/ASK agent loop, and an inference algorithm chosen on explicit grounds, with tests that prove (a) the encoding says what you think, (b) the algorithm only derives entailed sentences (**soundness**), and (c) the algorithm finds every entailed sentence your queries need (**completeness**, where the chosen algorithm has it).

Concretely, the deliverable mirrors AIMA 2e Chapter 7:

1. `KB-AGENT` (Figure 7.1) — TELL percept, ASK action, TELL action;
2. a KB of sentences with `⇔` for "physics" rules and time-indexed propositions where needed;
3. one or more of `TT-ENTAILS?` (Fig. 7.10), `PL-RESOLUTION` (Fig. 7.12), `PL-FC-ENTAILS?` (Fig. 7.14), DPLL (Fig. 7.16), `WALKSAT` (Fig. 7.17), or backward chaining (Section 7.5.7);
4. a query protocol: **provably safe** = `ASK(KB, ¬P ∧ ¬W)` true, **possibly safe** = `ASK(KB, P ∨ W)` false;
5. documented complexity and a test suite.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when**

- The domain is naturally described by **definite, true/false** facts and rules (safety rules, configuration constraints, puzzles, planning preconditions, hardware verification, Minesweeper/Wumpus-style grids).
- You need **guaranteed** conclusions: the answer must follow from the KB (sound inference), not merely be likely.
- You need a **proof** or a **counter-model**: "can this state violate the invariant?" is a satisfiability question.
- You can afford to **propositionalise** the domain: finitely many objects, times and squares.
- You need any of: entailment checking, SAT solving, Horn-rule engines (logic programming / Datalog style), CNF-based constraint solving.

**Do NOT use when**

- Knowledge is **uncertain** (noisy sensors, probabilities). Propositional logic has no degree of belief; use probability (Chapters 13–16). The book is explicit: "Logic cannot represent this uncertainty well."
- The domain has **unbounded objects, relations or time**: propositional logic cannot say "all squares are breezy iff a neighbour has a pit" in one sentence; it needs one sentence per square, and per time step — use first-order logic (Chapters 8–10).
- You need to detect **unsatisfiability** at scale but only have local search: `WALKSAT` cannot prove unsatisfiability, so it cannot decide entailment.
- The query requires **counting** or optimisation rather than yes/no (use model counting / MaxSAT / CSP optimisation).
- You need explanations in terms of objects and relations (use FOL), or nonmonotonic conclusions (defaults, "normally"), which violate monotonicity (Section 10.7).

# Đầu vào cần có (Required inputs)

| Input | Required? | Notes |
|---|---|---|
| Domain description in words + the questions the agent must answer | **required** | Determines the vocabulary and the query form (atomic vs arbitrary sentence). |
| Vocabulary decision: one proposition symbol per fact, with a naming scheme | **required** | E.g. $P_{i,j}$ = "pit in [i,j]", $B_{i,j}$ = "breeze in [i,j]"; add time indices $L^t_{x,y}$ if the world changes. |
| Ground truth / oracle for tests | **required** | Small hand-computed tables, exhaustive model counts, or a reference brute-force checker. |
| Whether the KB is **Horn** (≤1 positive literal per clause) | required for chaining | If yes, forward/backward chaining are linear-time options. |
| Number of symbols $n$ and expected clause count | required for algorithm choice | Truth-table enumeration is $O(2^n)$: 7 symbols → 128 rows (fine); 64 symbols → $2^{64}$ rows (impossible). |
| Percept/action interface | required for an agent | Which percepts map to which sentences; which actions correspond to which queries. |
| Time budget and whether proofs or just answers are needed | required for algorithm choice | Proof search can ignore irrelevant propositions; enumeration cannot. |

# Quy trình từng bước (Step-by-step procedure)

1. **Fix the vocabulary before writing any sentence.** One symbol per distinguishable fact, uppercase with mnemonic subscripts ($P_{1,2}$, $B_{2,1}$, $W_{1,3}$). Symbols are **atomic**: in $W_{1,3}$ the parts W, 1 and 3 carry no meaning. If a fact changes over time, index it by time ($L^t_{x,y}$, $Alive^t$) from the start — retrofitting time indices is the classic failure (Section 7.7.2).
2. **Write the "physics" with biconditionals, not implications.** "A square is breezy **if and only if** a neighbour has a pit": $B_{1,1}\Leftrightarrow(P_{1,2}\vee P_{2,1})$. The one-way implication is true in the world but **incomplete** — it does not exclude a pit with no breeze. Use $\Leftrightarrow$ for definitions, $\Rightarrow$ only for genuine one-way rules (e.g. $(L_{1,1}\wedge Breeze)\Rightarrow B_{1,1}$).
3. **State exactly-one constraints explicitly.** For "exactly one wumpus": at least one ($W_{1,1}\vee\dots\vee W_{4,4}$) plus at most one ($n(n-1)/2$ sentences such as $\neg W_{1,1}\vee\neg W_{1,2}$; for 4×4 that is 120 sentences, giving 155 sentences over 64 symbols in total). Expect this to dominate KB size.
4. **Implement `PL-TRUE?(s, m)` first.** A recursive evaluator over the five connectives, linear in sentence size. It is the semantic ground truth for every other algorithm and the basis of your tests. Verify it against the **Figure 7.8 truth table** explicitly, including the two surprises: $P\Rightarrow Q$ is true when P is false (no causation required), and $P\vee Q$ is inclusive.
5. **Choose the inference algorithm with an explicit rule, not by habit:**

   | Situation | Algorithm | Guarantees | Cost |
   |---|---|---|---|
   | $n$ small (≤ ~20–25 symbols), any sentence, need certainty | `TT-ENTAILS?` (Fig. 7.10) | sound **and** complete | $O(2^n)$ time, $O(n)$ space |
   | General CNF, need a proof/refutation | `PL-RESOLUTION` (Fig. 7.12) | **refutation** complete (cannot enumerate consequences) | resolution closure finite but can blow up; every known algorithm exponential worst case |
   | KB in **Horn form**, data-driven derivation from percepts, atomic query | `PL-FC-ENTAILS?` (Fig. 7.14) | sound and complete for atomic queries | **linear** in KB size |
   | KB in Horn form, specific goal query, KB much larger than the relevant facts | backward chaining (§7.5.7) | sound and complete for atomic queries | often **much less than linear** (touches only relevant facts) |
   | Many symbols, structured CNF, need SAT/UNSAT | DPLL (Fig. 7.16) | sound and complete | exponential worst case, fast in practice (unit propagation) |
   | Expect a solution to exist; only need a model, not a proof | `WALKSAT` (Fig. 7.17) | finds models only; **cannot detect unsatisfiability** | fast, incomplete |

   Mixing is normal: forward chaining to generate likely-relevant facts from percepts, backward chaining for the queries.
6. **Convert to CNF when using resolution or DPLL.** Four steps (Section 7.5.2): eliminate $\Leftrightarrow$; eliminate $\Rightarrow$ ($\neg\alpha\vee\beta$); move $\neg$ inwards (double negation, De Morgan) so negations sit on literals only; distribute $\vee$ over $\wedge$. Keep clauses as **sets of literals** so the factoring rule (no duplicate literals) is automatic. Verify the conversion on a known case: R2 becomes exactly three clauses.
7. **Implement resolution by refutation.** `PL-RESOLUTION(KB, α)`: clause set = CNF of $(KB\wedge\neg\alpha)$; repeatedly resolve complementary-literal pairs, add new clauses; return **true** when the **empty clause** appears, **false** when no new clause can be added. Discard any clause containing complementary literals (it is True and useless). Prove: $KB\models\alpha$ iff $(KB\wedge\neg\alpha)$ unsatisfiable.
8. **Implement forward chaining with an agenda and a count table.** `count[c]` = number of still-unknown premises of clause c; `inferred[p]` prevents redundant work and **infinite loops from $P\Rightarrow Q$, $Q\Rightarrow P$**. Push the head when `count` hits 0. Test on the Figure 7.15 KB: from A, B it must derive L (via $A\wedge B\Rightarrow L$), then M, P, Q, in linear time.
9. **Implement DPLL with the three improvements.** Early termination (a clause true as soon as one literal is true; a clause false as soon as all literals are false), pure-symbol heuristic (assign pure symbols to make their literals true; ignore clauses already true), unit-clause heuristic (**unit propagation**), then branch on a symbol trying `true` before `false`. Remember that DPLL on a Horn CNF essentially replicates forward chaining.
10. **Build the agent loop.** `KB-AGENT(percept)`: TELL a percept sentence with the current time/position, ASK the action query, TELL the action sentence, increment t. For a wumpus-style exploration agent: TELL the positive or negated percept ($S_{x,y}$ or $\neg S_{x,y}$, $B_{x,y}$ or $\neg B_{x,y}$); ask, for each **fringe** square (adjacent to a visited square), whether $(\neg P_{i,j}\wedge\neg W_{i,j})$ is entailed (**provably safe**) or whether $(P_{i,j}\vee W_{i,j})$ is **not** entailed (**possibly safe**); navigate with a search algorithm and fall back to a random move. Note that finding a path is not a logical problem — use A\*.
11. **Control the propositionalisation blow-up.** Count sentences and symbols: physics per square, per time step, plus exactly-one constraints. 155 sentences / 64 symbols is fine; time-indexed location sentences reach tens of thousands even for 100 steps, and the 64-symbol KB would need $2^{64}$ truth-table rows. If the counts grow with the number of objects rather than staying constant, **stop and switch to first-order logic** (Chapter 8) instead of micro-optimising.
12. **Verify, in this order:** (a) `PL-TRUE?` against the Figure 7.8 table; (b) the KB against an exhaustive model count on a small vocabulary (the wumpus KB must be true in exactly 3 of 128 models, and must entail $\neg P_{1,2}$ but neither $P_{2,2}$ nor $\neg P_{2,2}$); (c) **cross-check every algorithm against the truth table** on random small sentences — this catches almost all completeness/soundness bugs; (d) forward vs backward chaining agreement on random Horn KBs; (e) DPLL vs truth table on random CNFs.
13. **Record the audit trail:** vocabulary, sentence list with labels (R1, R2, …), the algorithm chosen and why, measured model counts / rounds / nodes, and the exact test command.

A runnable reference implementation of steps 4–10 plus 20 acceptance tests is bundled at `assets/pl_agent.py` and `assets/test_pl_agent.py`.

# Quy tắc & ràng buộc (Rules & constraints)

- **Soundness is non-negotiable**: never TELL a derived sentence that is not entailed. Check each new inference rule for soundness once (as the book does for Modus Ponens and And-Elimination) instead of enumerating models each time.
- **Know which guarantee your algorithm has.** Truth table: sound + complete. Resolution: sound, **refutation** complete only — it can neither enumerate consequences (from A it cannot generate $A\vee B$) nor be used to *generate* new true sentences. Forward/backward chaining: complete for **atomic** queries over **Horn** KBs. DPLL: complete for satisfiability. WALKSAT: **incomplete**, cannot establish unsatisfiability.
- **Horn restrictions are hard**: at most one positive literal per clause; integrity constraints (no positive literal) are outside the chaining algorithms as presented; the book assumes KBs "in Horn form" = definite clauses only.
- **Resolution and DPLL need CNF.** Never feed an arbitrary sentence to `PL-RESOLVE`; convert first, and keep clauses as sets (factoring).
- **Monotonicity**: adding sentences can never invalidate a previous conclusion. If your domain needs retraction (defeasible rules, defaults), propositional logic is the wrong tool.
- **Three epistemic states, one bit problem**: propositional logic represents true, false and **unknown** by the *absence* of a sentence; an encoding that stores a truth value for every symbol has no way to say "unknown". If you build a hardware/circuit agent, use two knowledge propositions $K(B)$ and $K(\neg B)$.
- **Distinguish "not entailed" from "false".** `KB ⊭ α` does not mean `KB ⊨ ¬α`; the agent must report "unknown" and act cautiously (the book's *possibly safe* squares).
- **Complexity must be stated**: $O(2^n)$ for enumeration, co-NP-completeness of entailment, NP-completeness of satisfiability, linear time for Horn chaining. Do not promise polynomial behaviour for general propositional inference.
- **Quantify and bound recursion**: resolution must terminate because the closure over finitely many symbols is finite; backward chaining needs a cycle guard ($P\Rightarrow Q$, $Q\Rightarrow P$).
- **No silent approximations.** If you use WALKSAT for speed, record that failures are not proofs and that the agent should "think twice before staking its life on it".

# Ví dụ (input → output)

**Example 1 — the Chapter 7 wumpus KB (R1–R5, p.208).** Input sentences:

- R1 $\neg P_{1,1}$; R2 $B_{1,1}\Leftrightarrow(P_{1,2}\vee P_{2,1})$; R3 $B_{2,1}\Leftrightarrow(P_{1,1}\vee P_{2,2}\vee P_{3,1})$; R4 $\neg B_{1,1}$; R5 $B_{2,1}$.

Outputs (all produced by the bundled code):

- `count_models(KB, 7 symbols)` = **3** of **128** models → the compressed truth table has exactly three KB-true rows.
- `TT-ENTAILS?(KB, ¬P_{1,2})` = **True** (visited $2^7 = 128$ models); `TT-ENTAILS?(KB, ¬P_{2,2})` = **False**; `TT-ENTAILS?(KB, P_{2,2})` = **False** → the square is "possibly safe", not "provably safe".
- `PL-RESOLUTION(KB, ¬P_{1,2})` = **True after 2 rounds** (refutation by the empty clause); `PL-RESOLUTION(KB, P_{2,2})` = **False** (no new clauses).
- `dpll_satisfiable(KB ∧ P_{1,2})` = **False** (because KB entails $\neg P_{1,2}$); `dpll_satisfiable(KB ∧ P_{2,2})` = **True**.
- CNF of R2 = exactly $\{(\neg B_{1,1}\vee P_{1,2}\vee P_{2,1}),\ (\neg P_{1,2}\vee B_{1,1}),\ (\neg P_{2,1}\vee B_{1,1})\}$ — 3 clauses.

**Example 2 — Horn KB of Figure 7.15 (p.249).** Input: $P\Rightarrow Q$; $L\wedge M\Rightarrow P$; $B\wedge L\Rightarrow M$; $A\wedge P\Rightarrow L$; $A\wedge B\Rightarrow L$; facts $A$, $B$. Output: `PL-FC-ENTAILS?(KB, Q)` = **True**, agenda order $B, A, L, M, P, L, Q$ (the second L comes from $A\wedge P\Rightarrow L$ and is not reprocessed, thanks to the `inferred` table); `PL-FC-ENTAILS?(KB, Z)` = **False**; backward chaining from Q = **True** (proof: Q ← P ← L,M ← A,B,L …).

**Example 3 — agent decision (Figure 7.19 pattern).** Input: percept `[Stench, Breeze, Glitter, None, None]` in [2,3], KB of physics + all percepts so far. Output: `glitter` → action `Grab` (the game ends, +1000). If no glitter: for each fringe square ask $\neg P\wedge\neg W$; on success plan a route through visited squares and `POP(plan)`; else ask $P\vee W$ and accept the "possibly safe" square; else pick a random move.

**Example 4 — an unsatisfiability proof (why SAT solving is useful).** Input: `KB ∧ ¬(safe invariant)`. Output: `dpll_satisfiable` = **False** → the invariant holds; equivalently, by the deduction theorem, $(KB\Rightarrow invariant)$ is valid. Report the model when satisfiable: that model *is* the counterexample trace.

# Lỗi thường gặp & cách xử lý (Common errors)

| Symptom | Root cause | Fix |
|---|---|---|
| Agent believes a square is safe and dies | used $\Rightarrow$ instead of $\Leftrightarrow$ for the physics, so absence of a breeze constrains nothing | Rewrite definitions as biconditionals; retest with `TT-ENTAILS?` on a small case |
| Entailment succeeds but the conclusion is wrong | unsound "rule" invented in the encoding (e.g. treating "no stench" as "no wumpus adjacent" while forgetting diagonals) | Check the sentence against the informal reading; use model counting to confirm the KB excludes the bad models |
| Resolution never terminates / explodes | not keeping clauses as **sets** (factoring missing), or no dedup of new clauses | Store frozensets of literals; stop when `new ⊆ clauses`; discard clauses with complementary literals |
| Resolution says "not entailed" but the query is entailed | resolution is only **refutation** complete and you asked it to generate consequences; or CNF conversion dropped a step | Always negate the query and look for the empty clause; unit-test the CNF converter on R2 |
| Chaining loops forever | implications such as $P\Rightarrow Q$ and $Q\Rightarrow P$ | `inferred` table (forward) / proof-stack check `q in assumed` (backward) |
| Forward chaining answers but backward chaining fails on the same query | query is **non-atomic**, or the KB is not in Horn form (a clause with two positive literals) | Chaining answers atomic queries only; use resolution/TT/DPLL for arbitrary sentences, or rewrite the KB |
| Truth-table inference "hangs" | vocabulary too large ($2^n$) | Count symbols first; 20+ symbols ⇒ switch to DPLL/resolution; 64 symbols ⇒ first-order logic |
| WALKSAT returns "no model" and the agent concludes "unsafe"/"satisfiable" | local search cannot detect unsatisfiability | Treat failure as "unknown"; only use WALKSAT where a model is expected and a wrong "unknown" is tolerable |
| Time-indexed KB becomes unmanageable | physics restated per square **and** per time step | Bound the horizon explicitly, use circuit/register style (two bits per indeterminate proposition), or move to FOL |
| Conclusions from a "circuit" agent are weaker than expected | acyclic circuits cannot reason from absence of percepts (e.g. breeze in [1,1] implying breeze in [2,2]) | Accept the incompleteness or build the (much larger) complete circuit; do not claim the acyclic version is complete |
| Different algorithms disagree | a bug in one of them (commonly CNF conversion, or the branching order in DPLL) | Cross-check all algorithms against `PL-TRUE?` on random small sentences; that test is cheap and decisive |
| `KB ⊭ α` used as `KB ⊨ ¬α` | confusing "not entailed" with "false" | Report three-valued status: proved-safe / proved-unsafe / unknown |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Vocabulary is documented, with a naming scheme and a symbol inventory count $n$.
- [ ] `PL-TRUE?` reproduces all four rows of the Figure 7.8 truth table for all five connectives.
- [ ] The KB is validated by **exhaustive model counting** on a reduced vocabulary (wumpus KB: 3 of 128 models), and the expected entailments/non-entailments hold.
- [ ] The chosen inference algorithm matches the promised guarantee: truth table → sound+complete; resolution → empty clause found iff the sentence is entailed; chaining → only on Horn KBs and atomic queries.
- [ ] At least two independent algorithms agree on every query in the test suite (e.g. TT vs resolution, TT vs DPLL, forward vs backward chaining).
- [ ] CNF conversion is unit-tested against a known result (R2 → 3 clauses) and preserves models (checked on random sentences).
- [ ] The agent loop is tested end-to-end: a percept sequence produces the expected TELLs and the expected action, including the Grab-on-glitter case.
- [ ] Safety queries follow the two-level protocol: `¬P∧¬W` entailed = provably safe; `P∨W` not entailed = possibly safe; otherwise do not enter.
- [ ] Complexity is stated and the observed cost is measured (models enumerated, resolution rounds, DPLL nodes, chaining steps).
- [ ] Known incompleteness is written down where it exists (WALKSAT, acyclic circuits, chaining on non-Horn KBs).
- [ ] No test relies on unseeded randomness; the suite is green with one command.

# Kiểm thử đi kèm (Bundled tests)

```
cd skill_set/build-propositional-logic-agent/assets
python -m unittest test_pl_agent -v
```

Expected tail of the output: `Ran 20 tests in ...` followed by `OK`.

Measured on this reference code: the wumpus KB is true in **3 of 128** models; `TT-ENTAILS?` visits all $2^7$ models; `PL-RESOLUTION` refutes $\neg P_{1,2}$ in **2 rounds**; R2 converts to exactly **3 clauses**; forward and backward chaining agree on 40 random Horn KBs; DPLL agrees with the truth table on 80 random CNFs; resolution agrees with `TT-ENTAILS?` on 60 random sentences.

# Tham chiếu knowledge base (KB references)

- [07_logical_agents.md](../../knowledge_base/topics/07_logical_agents.md) — full chapter notes: Section map, truth tables, inference rules, resolution, CNF, chaining, DPLL/WALKSAT, circuit agents.
- [07_logical_agents.md §7.2](../../knowledge_base/topics/07_logical_agents.md) — Wumpus world PEAS description and the percept/inference walkthrough.
- [07_logical_agents.md §7.3](../../knowledge_base/topics/07_logical_agents.md) — syntax/semantics/models, entailment, soundness, completeness, grounding.
- [07_logical_agents.md §7.4](../../knowledge_base/topics/07_logical_agents.md) — connectives, BNF grammar, Figure 7.8 truth tables, R1–R5, `TT-ENTAILS?`, equivalence/validity/satisfiability.
- [07_logical_agents.md §7.5](../../knowledge_base/topics/07_logical_agents.md) — inference rules, proof, monotonicity, resolution, CNF, ground resolution theorem, chaining.
- [07_logical_agents.md §7.6](../../knowledge_base/topics/07_logical_agents.md) — DPLL (early termination, pure symbol, unit propagation), WALKSAT, hard satisfiability problems.
- [07_logical_agents.md §7.7](../../knowledge_base/topics/07_logical_agents.md) — `PL-WUMPUS-AGENT`, time-indexed propositions, circuit agents, comparison table.
- [07_logical_agents.md §Số liệu & dữ kiện](../../knowledge_base/topics/07_logical_agents.md) — 155 sentences / 64 symbols, $2^{64}$, 3 of 128 models, critical ratio 4.3, CHAFF scale.
- [topics/08_first_order_logic.md](../../knowledge_base/topics/08_first_order_logic.md) and [topics/09_inference_fol.md](../../knowledge_base/topics/09_inference_fol.md) — the escalation path when propositional logic does not scale.
- [topics/05_constraint_satisfaction.md](../../knowledge_base/topics/05_constraint_satisfaction.md) — CSPs as satisfiability; `MIN-CONFLICTS` (the ancestor of WALKSAT's min-conflicts step).
- [topics/13_uncertainty.md](../../knowledge_base/topics/13_uncertainty.md) — what to use instead when the knowledge is uncertain.

# Nguồn gốc (Provenance)

- AIMA 2nd edition, Stuart Russell & Peter Norvig, **Chapter 7 "Logical Agents"**, book p.194–239 / PDF p.223–268.
- Algorithm shapes from **Figure 7.1** (`KB-AGENT`, PDF p.225), **Figure 7.10** (`TT-ENTAILS?`, PDF p.238), **Figure 7.12** (`PL-RESOLUTION`, PDF p.245), **Figure 7.14** (`PL-FC-ENTAILS?`, PDF p.248), **Figure 7.16** (DPLL, PDF p.251), **Figure 7.17** (`WALKSAT`, PDF p.252), and **Figure 7.19** (`PL-WUMPUS-AGENT`, PDF p.255); backward chaining follows the description in Section 7.5.7 (PDF p.249), where the book leaves the detailed algorithm as an exercise.
- Raw extract: `../../knowledge_base/raw/book/chapters/07_logical_agents.md` (OCR damage and every reconstruction are documented in the KB topic's "Ngoại lệ & cảnh báo" §18).
- Reference implementation and tests in `assets/` were written for this skill and validated with Python 3.14 (`python -m unittest`, 20 tests, exit code 0); the reported numbers (3 of 128 models, 2 resolution rounds, 3 clauses from R2) come from that run.
