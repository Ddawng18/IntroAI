# P04 — Minesweeper Logic Solver

**Course:** CSC14003 — Introduction to Artificial Intelligence  
**Project:** P04 — Propositional KB, CNF, DPLL, and Safe Entailment  
**Team:** Ddawng18, congbao2006, Phunguyen11-02  
**Declared contribution:** all three members contributed equally, 100% each.  
**Student IDs / full names:** `[STUDENT_ID_1]` `[FULL_NAME_1]`, `[STUDENT_ID_2]` `[FULL_NAME_2]`, `[STUDENT_ID_3]` `[FULL_NAME_3]` (to be supplied).  
**Instructor / class:** `[INSTRUCTOR_NAME]`, `[CLASS_CODE]`  
**Demo video:** `[DEMO_VIDEO_URL]`  
**Environment:** Python 3.12.5, Windows 11 (10.0.26200), Intel64; experiments use 30 s and 256 MB.  
**Final report language:** Vietnamese (`Report.pdf`); this file is the English working draft.

> Individual contribution verification is at the instructor’s discretion under P04 §7. No per-person code ownership is claimed.

---

## Abstract

Minesweeper is a constraint-reasoning problem: each opened number fixes the number of mines in its neighbouring cells, and every unopened cell is either safe or a mine. This project models the observation as a propositional knowledge base (KB), encodes each clue as an `ExactlyK` cardinality constraint in CNF, and uses a self-implemented DPLL solver to decide what is logically entailed. A cell is `SAFE` only when `KB ∧ M_x` is UNSAT, and `MINE` only when `KB ∧ ¬M_x` is UNSAT; if both are SAT, it remains `UNKNOWN`. One satisfying model is never treated as a proof.

The project also implements exhaustive backtracking and local rules. Local rules are deliberately incomplete; a single full-KB DPLL consistency gate prevents them from presenting a false proof on an UNSAT input. An independent validator checks every SAT witness against clues, flags, and the optional total-mine count.

On the final 16-board benchmark (4×4 to 10×10, 30 s per algorithm), DPLL solves 10 SAT, 4 UNSAT, and times out on 2; backtracking solves 11 SAT, 4 UNSAT, and times out on 1; the gated local baseline finds 12 SAT and 4 UNSAT but is incomplete and leaves many cells `UNKNOWN`. Two boards (`bench_02`, `bench_06`) show cells that local rules cannot deduce but SAT can.

---

## 1. Introduction

Minesweeper combines a simple observation language with a real inference problem. A visible number does not directly say where the mines are; it constrains the hidden assignment. A correct agent must distinguish “there is a model with a mine here” from “every model has a mine here”. The first is not a proof; the second is entailment.

The project follows this principle:

- `SAFE`: `KB ⊨ ¬M_x`, checked as `KB ∧ M_x` UNSAT.
- `MINE`: `KB ⊨ M_x`, checked as `KB ∧ ¬M_x` UNSAT.
- `UNKNOWN`: both queries SAT.
- `UNSAT`: the base KB has no model; the tool reports UNSAT and classifies no cells.
- `TIMEOUT`/`OUT_OF_MEMORY`: resource limits; never converted to UNSAT.

The main contributions are a complete CNF construction, a from-scratch DPLL solver with trace, two-query entailment for every unknown cell, two baselines, an independent validator, 16 deterministic boards, and a local web GUI.

---

## 2. Problem model and KB

### 2.1 Variables and observations

For each cell `(r,c)` of an `H×W` board, `M_r_c` is true iff the cell contains a mine. Input characters:

| Character | Meaning | KB contribution |
|---|---|---|
| `?` | unopened | variable only |
| `F` | verified flag | unit `(M_r_c)` |
| `0..8` | opened clue | unit `(¬M_r_c)` and `ExactlyK(N(r,c),k)` |

`N(r,c)` has 3 cells at a corner, 5 on an edge, 8 in the interior. The KB is the conjunction of units, clue constraints, and optional total-mine constraint.

### 2.2 ExactlyK by subset enumeration

For `X` of size `n`:

- `AtMostK(X,k)`: every subset of size `k+1` has at least one false literal.
- `AtLeastK(X,k)`: every subset of size `n−k+1` has at least one true literal.
- `ExactlyK = AtLeastK ∧ AtMostK`.

For local scopes `n ≤ 8`, the largest encoding is `C(8,5)+C(8,5)=112` clauses.

**Worked example.** `ExactlyK([M00,M01,M02],1)`:

1. `(M00 ∨ M01 ∨ M02)`
2. `(¬M00 ∨ ¬M01)`
3. `(¬M00 ∨ ¬M02)`
4. `(¬M01 ∨ ¬M02)`

Proof: exactly one true literal satisfies all four; zero fails clause 1; two or more fail at least one of clauses 2–4. The CNF has exactly the models with one mine.

### 2.3 Total mines and sequential counter

With `T`, add `ExactlyK(U_all, T−|F|)` over all `?` cells. For more than 8 unknowns, use the Sinz (2005) sequential counter with `s[i][j]` meaning “at least `j` of the first `i` literals are true”; `AtLeastK(X,k)` is `AtMostK(¬X,n−k)`. The counter is `O(n·k)` clauses instead of `C(n,k)` and is equisatisfiable; auxiliary variables are existentially quantified. The test suite checks this by truth tables.

If `T` is absent, no global constraint is added; isolated `?` cells remain `UNKNOWN`. If `T` conflicts with flags or clues, the KB is UNSAT and no cell is classified.

### 2.4 Example run

Input `tests/sample_mine.json`:

```json
{"board": ["1?"], "total_mines": 1}
```

The KB contains `(¬M_0_0)`, `(M_0_1)`, and `ExactlyK([M_0_1],1)`, so `(0,1)` is MINE. DPLL returns `status="SAT"`, `conclusion="MINE"`, `query_mine="SAT"`, `query_safe="UNSAT"`. With `{"board":["0?"]}`, the result is SAFE; with `{"board":["1?"],"total_mines":0}`, DPLL and the gated local baseline both return UNSAT with no inferences.

---

## 3. DPLL

`Source/dpll.py` implements:

1. Batch unit propagation with contradiction detection and simplification to fixpoint.
2. Pure literal elimination (optional, default on).
3. MOMs-style branching on shortest clauses, deterministic tie-break.
4. Chronological backtracking.
5. Deadline and optional `tracemalloc` memory limit; overflow returns TIMEOUT/OUT_OF_MEMORY, never UNSAT.

```text
DPLL(clauses, assignment, depth):
    check_limits()
    (clauses, assignment) = UNIT_PROPAGATE(clauses, assignment)
    if conflict: return UNSAT
    if clauses empty: return SAT(assignment)
    if use_pure_literal:
        (clauses, assignment) = ELIMINATE_PURE_LITERALS(clauses, assignment)
        if clauses empty: return SAT(assignment)
    lit = CHOOSE_MOST_FREQUENT_IN_SHORTEST_CLAUSES(clauses)
    for candidate in (lit, -lit):
        next = SIMPLIFY(clauses, candidate)
        if next != conflict:
            result = DPLL(next, assignment ∪ {candidate}, depth+1)
            if result is SAT: return result
    return UNSAT
```

A SAT result is a partial assignment; variables absent from the remaining clauses are unconstrained and may be defaulted to false during primary-cell extraction. Every witness is validated against the original board.

---

## 4. Entailment

For every `?` cell `x`:

| `KB ∧ M_x` | `KB ∧ ¬M_x` | Result |
|---|---|---|
| UNSAT | SAT | SAFE |
| SAT | UNSAT | MINE |
| SAT | SAT | UNKNOWN |
| UNSAT | UNSAT | defensive UNSAT |

The base KB is checked first. UNSAT → no inferences; TIMEOUT/OOM → same status, no inferences. This avoids ex falso and prevents a timeout from being reported as UNSAT. A single SAT model is never used to claim SAFE/MINE. Evidence for each cell contains the two query statuses and, with `--trace`, the UNSAT query trace.

---

## 5. Baselines and validator

### 5.1 Exhaustive backtracking

Enumerates assignments over constrained unknown cells, prunes with per-clue bounds and `T`, and classifies a cell only if all valid models agree. Complete but exponential; returns TIMEOUT/OOM without conclusions.

### 5.2 Local rules (gated, incomplete)

Applies exactly two P04 rules:

1. clue needs 0 more mines → unknown neighbours SAFE;
2. clue needs as many mines as unknown neighbours → all MINE;
3. count outside `[0, |unknown neighbours|]` → local contradiction.

Local rules alone cannot decide SAT/UNSAT. Before inference, one full-KB DPLL base check runs:

- UNSAT → local returns UNSAT, no inferences;
- TIMEOUT/OOM → same status, no inferences;
- SAT → local rules run; remaining cells UNKNOWN.

Local does not use `T` to infer cells. It is incomplete: `scope="clue_only"`, `complete=false` for SAT, `evidence.kind="LOCAL_RULE"`, `query_mine/query_safe="N/A"`. The gate's one DPLL call is included in local timing and `sat_calls`. This keeps the baseline safe without turning it into a second complete solver.

### 5.3 Validator

`validate_assignment` checks opened cells false, flags true, every clue count, and `T`. `validate_run` returns true only for a SAT run with checked witnesses; UNSAT, TIMEOUT, OUT_OF_MEMORY, and local runs are `valid=null` (N/A). This prevents “Valid ✓” on a run that never produced a model.

---

## 6. Architecture

```text
main.py
└── Source/cli.py
    ├── models.py       schema, Status, output serialization
    ├── cnf.py          VariableManager, subset/sequential ExactlyK
    ├── kb.py           build_kb, scopes, isolated unknowns, T
    ├── dpll.py         DPLL, UP, pure literal, branching, trace, limits
    ├── entailment.py   base check + two queries per unknown
    ├── baselines.py    backtracking + gated local rules
    ├── validator.py    assignment validation / N/A policy
    └── metrics.py      time and tracemalloc peak

benchmark.py           16-board runner (JSON/CSV/MD/SVG)
gui.py + gui_static/   local web GUI, same solver functions
generate_tests.py      deterministic board generator
generate_report.py     Markdown → HTML → PDF
tests/                 unit, oracle, CLI, benchmark, GUI tests
outputs/               current results and charts
```

CLI, benchmark, and GUI use the same solver functions; the GUI has no inference logic. The three layers use the same `validate_run` policy.

---

## 7. Experiments

### 7.1 Design

The 16 boards cover 4×4 to 10×10, local-partial, SAT-only, ambiguous, mixed flags, large frontier, isolated cells, with/without `T`, indirect UNSAT, contradictory flags, and `T=0`. All algorithms receive the same files; DPLL/backtracking use 30 s/256 MB, and local uses the same gate limits but is reported as incomplete.

### 7.2 Status summary

| Algorithm | SAT | UNSAT | TIMEOUT | Note |
|---|---:|---:|---:|---|
| DPLL | 10 | 4 | 2 | complete; T-heavy boards timeout |
| Backtracking | 11 | 4 | 1 | complete; 10×10 T board timeout |
| Local (gated) | 12 | 4 | 0 | incomplete; N/A validation |

Board-level results (`S/M/U` = SAFE/MINE/UNKNOWN):

| Board | T | DPLL | Backtracking | Local |
|---|---:|---|---|---|
| 01 4×4 local partial | — | SAT 3/0/3 | SAT 3/0/3 | SAT 2/0/4 |
| 02 4×4 SAT-only 1-2-1 | — | SAT 3/2/0 | SAT 3/2/0 | SAT 1/0/4 |
| 03 4×4 indirect UNSAT | — | UNSAT | UNSAT | UNSAT |
| 04 5×5 ambiguous | — | SAT 5/1/8 | SAT 5/1/8 | SAT 4/1/9 |
| 05 5×5 total-mines deduction | 2 | SAT 17/0/4 | SAT 17/0/4 | SAT 0/0/21 |
| 06 5×5 SAT-only 1-2-2-1 | — | SAT 4/2/10 | SAT 4/2/10 | SAT 1/0/15 |
| 07 6×6 mixed flags | — | SAT 6/0/12 | SAT 6/0/12 | SAT 5/0/13 |
| 08 6×6 with T | 5 | SAT 5/4/11 | SAT 5/4/11 | SAT 0/0/20 |
| 09 7×7 SAT frontier | — | SAT 5/2/23 | SAT 5/2/23 | SAT 4/2/24 |
| 10 7×7 UNSAT from T | 2 | UNSAT | UNSAT | UNSAT |
| 11 8×8 no T | — | SAT 6/2/33 | SAT 6/2/33 | SAT 5/2/34 |
| 12 8×8 with T | 9 | TIMEOUT | SAT 8/3/22 | SAT 8/3/22 |
| 13 10×10 no T | — | SAT 9/5/52 | SAT 9/5/52 | SAT 7/3/56 |
| 14 10×10 with T + flags | 12 | TIMEOUT | TIMEOUT | SAT 9/2/43 |
| 15 4×4 contradictory flag | — | UNSAT | UNSAT | UNSAT |
| 16 4×4 T=0 | 0 | UNSAT | UNSAT | UNSAT |

### 7.3 Analysis

**DPLL vs backtracking.** Backtracking is faster on most SAT boards because it propagates clue bounds directly and stops after enumerating a small frontier; DPLL pays for repeated SAT calls, clause copying, and sequential-counter auxiliaries. On `bench_05`, DPLL takes about 4.29 s vs 0.010 s; on `bench_08`, about 6.09 s vs 0.008 s. Backtracking is exponential: on `bench_14` it explores 1,021,610 nodes and times out at 30 s. DPLL also times out on `bench_12`/`bench_14`; the counter creates 1,120/2,210 and 2,962/5,854 variables/clauses. Neither complete solver is uniformly better.

**Effect of T.** Adding `T` is the largest performance factor. `bench_04` (no T, 8 unknown) takes DPLL about 11 ms; `bench_05` (T=2) about 4.29 s; `bench_08` (T=5) about 6.09 s. The sequential counter avoids combinatorial clauses but adds thousands of auxiliaries. It also enables global deductions: DPLL proves 17 SAFE cells on `bench_05`; local proves 0.

**Effect of unknown count.** More unknowns mean more queries (`1+2|U|` for DPLL) and a larger search. `bench_13` has 52 unknown cells, about 0.41 s; `bench_11` has 33, about 0.19 s; `bench_12` has 55 and times out. The relation is not monotonic because `T` and frontier structure matter more.

**Why cells remain UNKNOWN.** Three reasons: (1) genuine ambiguity (`bench_04`); (2) incomplete local rules (`bench_02`: local 1 SAFE vs DPLL 5 cells; `bench_06`: local 1 vs DPLL 6); (3) a complete solver hits a limit (`bench_12`, `bench_14`), reported as TIMEOUT, not UNSAT.

**SAT-only examples.** `bench_02`: local only `(2,3)=SAFE`; DPLL proves five frontier cells. `bench_06`: local only `(1,4)=SAFE`; DPLL proves 4 SAFE + 2 MINE. These are concrete cases where SAT reasoning is strictly stronger.

**UNSAT and TIMEOUT.** `bench_03`, `bench_10`, `bench_15`, `bench_16` are UNSAT with no cell inferences. `bench_10` is globally UNSAT only because of `T`; the local gate now returns UNSAT. `bench_15` covers a flag next to 0; `bench_16` covers `T=0` with clue 1. `bench_12`/`bench_14` are TIMEOUT for DPLL; `bench_14` is TIMEOUT for backtracking. No timeout is reported as UNSAT.

### 7.4 Charts

![Runtime comparison](outputs/charts/runtime_comparison.svg)

*Figure 1. Runtime by board and algorithm (30 s timeout).*

![Inferred cells](outputs/charts/inferred_cells_comparison.svg)

*Figure 2. SAFE + MINE cells inferred by DPLL and local rules. Local is incomplete.*

![Branch comparison](outputs/charts/branches_comparison.svg)

*Figure 3. Branching nodes: DPLL decisions vs backtracking recursive nodes.*

### 7.5 Complexity

For `N=H·W`, `U` unknown, `U_c` constrained unknown:

- KB: `O(N·112)` local clauses; `O(|U|·T)` for the counter.
- DPLL: worst `O(2^V·C)` per call; one base call + up to `2|U|` queries.
- Backtracking: `O(2^{|U_c|})`.
- Local: `O(I·N)` for `I` passes.

### 7.6 Test suite

The suite has 46 tests: CNF truth tables, DPLL random oracle, entailment, baselines, validator, CLI, benchmark, GUI, and Phase-1 safety. `python -m unittest discover -s tests -p "test_*.py" -v` prints `OK`.

| Area | Tests | What is verified |
|---|---:|---|
| CNF subset | 2 | worked example, truth table `n ≤ 7`, edge `k` |
| Sequential counter | 1 | existential auxiliary equivalence, `n ≤ 6` |
| KB construction | 4 | units, scope, direct contradictions, sequential `T` |
| DPLL | 2 | SAT/UNSAT basics, models, random CNFs vs brute force |
| Entailment | 7 | PDF examples, 1-2-1, ambiguous, indirect UNSAT, `T`, timeout, save-sat |
| Baselines | 3 | local rules, validator, cross-check |
| CLI | 8 | sample, invalid, all, save-sat, timeout, memory, invalid UTF-8 |
| Benchmark | 1 | temporary 3-board suite, N/A, files/charts |
| GUI backend | 5 | presets, trace, compare, invalid, local T=0 |
| Phase-1 safety | 13 | local gate, N/A, zero limits, input errors |

### 7.7 Additional discussion

**Data stability.** Statuses at 30 s are stable on this machine, but absolute times vary with CPU load. `bench_05` and `bench_08` are in the 4–6 s range, far below the 30 s timeout; `bench_12` and `bench_14` still time out because of the sequential counter. The report therefore uses status as the conclusion and timing only for relative comparison; one millisecond value is not a proof.

**Cost of the local gate.** Before the fix, local rules were very fast but could claim a false MINE on `T=0`. After adding the full-KB gate, local timing includes one base DPLL call. On small boards the gate costs a few ms; on `bench_14` it costs about 10.23 s and local returns 9 SAFE + 2 MINE but is still incomplete. This is deliberate: safety is more important than keeping a “local is very fast” number by skipping the full check.

**Fair comparison.** The table is not a one-dimensional contest. DPLL is complete but calls SAT many times; backtracking is complete but exponential; local is fast but weak and gated. Each column answers a different question: can DPLL derive it, how many small models does backtracking enumerate, and how far do simple rules go?

**Why 16 boards.** `bench_02`/`bench_06` show SAT stronger than local rules; `bench_05`/`bench_08` show `T` creates global deductions but slows DPLL; `bench_10`/`bench_15`/`bench_16` test UNSAT and the gate; `bench_12`/`bench_14` test TIMEOUT. The set covers the required P04 cases, not only easy boards.

### 7.8 Reproducibility protocol

All reported results are produced by three commands from the project root:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
python Source/generate_tests.py
python -m Source.benchmark
```

`generate_tests.py` writes 17 JSON files (16 valid boards plus `invalid_board.json`). `benchmark.py` runs DPLL, backtracking, and local on the same files and writes:

| File | Content |
|---|---|
| `outputs/experiment_summary.json` | 16 boards, 3 algorithms, metrics, validation |
| `outputs/experiment_summary.csv` | flat table |
| `outputs/experiment_summary.md` | Markdown table |
| `outputs/per_board/*.json` | 48 per-board results |
| `outputs/charts/*.svg` | 3 Vietnamese-labelled charts |

The environment block records Python, OS, timeout, memory, and board count. Status at 30 s is the reproducible conclusion; milliseconds vary by machine. If the benchmark is rerun elsewhere, regenerate the JSON and rebuild the PDF; do not combine old tables with new charts.

`Report.pdf` is built from `Report_VI.md` by `Source/generate_report.py`; the script replaces the results-table placeholder with a table generated from JSON and prints HTML with Chrome/Edge. `Report_EN.md` is the English working draft, not the submitted report.

---

## 8. Correctness

**Lemma 1 (subset encoding).** The AtMost clauses forbid every `k+1` true subset; the AtLeast clauses forbid every `n−k+1` false subset. The conjunction is satisfied exactly by assignments with `k` true literals. Tested exhaustively for `n ≤ 8`.

**Lemma 2 (sequential counter).** By induction, `s[i][j]` is forced true exactly when the prefix has at least `j` true literals; overflow clauses prevent `k+1`, the final clause prevents the last literal from exceeding `k`. Existential projection gives exactly `k` true literals.

**Theorem 1 (DPLL).** Unit propagation and pure-literal elimination preserve satisfiability; branching enumerates both polarities and backtracks on conflict. DPLL returns SAT iff a model exists, and every model satisfies the original CNF. Resource overflow is TIMEOUT/OOM, not UNSAT.

**Theorem 2 (entailment).** `KB ⊨ M_x` iff `KB ∧ ¬M_x` UNSAT; `KB ⊨ ¬M_x` iff `KB ∧ M_x` UNSAT. The two-query table follows. A single SAT model is not a proof; UNSAT base returns no classifications.

**Local baseline.** The two rules are sound consequences of a clue. The full-KB gate ensures the clue set is part of a satisfiable KB before conclusions are presented. Local remains incomplete and reports N/A validation.

**Validator.** `validate_assignment` checks the model against the original board, not solver internals. `validate_run` only reports true for SAT with checked witnesses.

---

## 9. GUI and demo

The local GUI (`python main.py --gui`) provides board editing, presets, DPLL/backtracking/local/Compare All 3, replay of build/check/infer events, cell proof inspection, validator status, and INVALID/TIMEOUT/UNSAT states. It calls the same solver functions. Local evidence is labelled `LOCAL_RULE (incomplete; not a SAT query)`; validation N/A is shown when no witness exists.

![GUI layout](outputs/charts/gui_screenshot.png)

*Figure 4. Local GUI: 4×4 board, algorithm selection, metrics/validation, replay, and proof inspector.*

### 9.1 Relation to the theory

Minesweeper can be viewed as a CSP (cell variables, domain {mine, safe}, count constraints) or as a propositional SAT problem. This project chooses SAT because P04 requires a propositional KB, CNF, and DPLL; it also makes entailment a direct proof-by-contradiction check. The local rules correspond to constraint propagation/forward checking in CSP: they are sound but incomplete, exactly as the CSP lecture notes that local propagation can miss contradictions. DPLL is therefore the decision procedure; local rules are the baseline.

Compared with a packaged SAT solver, the project implements DPLL, `ExactlyK`, and validation itself. Minimax and A* are not used because P04 does not ask for them and they do not fit this static inference problem.

### 9.2 Demo (3–5 minutes)

| Run | Board | Show | Expected |
|---|---|---|---|
| 1 | `sample_mine` | KB build, unit propagation, two queries | SAT, `(0,1)=MINE` |
| 2 | `bench_02` | Compare All 3; local misses 1-2-1 | DPLL 3 SAFE + 2 MINE; local 1 SAFE |
| 3 | `bench_10` | global UNSAT from T; no cells | UNSAT all three; no inferences |

Also show one TIMEOUT (`bench_12` or `bench_14`) and state it is not UNSAT.

---

## 10. Threats to validity and limitations

**Internal validity.** All algorithms see the same boards/limits; statuses come from JSON; SAT witnesses are validated. Timing is machine-dependent; 30 s statuses are stable, but milliseconds vary.

**Construct validity.** Metrics differ: DPLL counts SAT calls/unit propagations; backtracking counts recursive nodes; local counts a gate call plus rule firings. `peak_ram_kb` is tracemalloc, not RSS.

**External validity.** The 16 boards are synthetic and small; they cover P04 cases, not human-play difficulty.

Limitations: plain Python DPLL (no watched literals/CDCL); exponential backtracking; incomplete local rules; no process RSS; GUI is a local demo; `--save-sat` is DPLL-only; benchmark timings vary.

---

## 11. Team, AI, references

**Team:** Ddawng18, congbao2006, Phunguyen11-02. All three contributed equally, 100% each. Student IDs/full names are placeholders. Verification is at the instructor’s discretion under P04 §7. No per-person code ownership is claimed.

AI was used for study support, theory lookup (Sinz counter), test design, code review, and language editing. The running log is in `AI_USAGE_NOTES.md`. The team should be able to re-derive the CNF, explain DPLL branches, and defend the local gate.

1. Russell & Norvig (2020), *AIMA* 4th ed., Chapter 7.
2. Sinz (2005), CP 2005, LNCS 3709, 827–831.
3. Wikipedia, *DPLL algorithm*.
4. Wikipedia, *Minesweeper (video game)*.

---

## 12. Conclusion

The project meets the core P04 requirements: propositional KB, exact `ExactlyK` CNF, self-implemented DPLL, two-query entailment, two baselines, an independent validator, and a reproducible 16-board experiment. The implementation is conservative about truth: SAFE/MINE requires the opposite query to be UNSAT; a single model is not a proof; UNSAT stops inference; TIMEOUT/OOM are propagated; local rules are gated and labelled incomplete; validation is N/A when there is no witness.

The experiments show the limits honestly: DPLL is complete but can time out on T-heavy boards; backtracking is fast on small constrained frontiers but exponential; local rules are fast and weak. The SAT formulation gives a sound, explainable decision procedure; the baselines show exactly where incomplete reasoning stops.

---

## Appendix A — Full result table

Generated from `outputs/experiment_summary.json` (30 s, 256 MB, Python 3.12.5 / Windows 11):

{{FULL_RESULTS_TABLE}}

## Appendix B — Reproduce

```bash
python -m unittest discover -s tests -p "test_*.py" -v
python Source/generate_tests.py
python -m Source.benchmark
python main.py --input tests/bench_02_4x4_sat_only_121.json --algo all --trace
python main.py --gui
```

## Appendix C — Demo video

`[DEMO_VIDEO_URL]`
