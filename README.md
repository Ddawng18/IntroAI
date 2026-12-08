# P04 — Minesweeper Logic Solver

A self-contained propositional-logic Minesweeper solver for **CSC14003 — Introduction to AI, Project P04**. It builds a propositional knowledge base (KB), encodes `ExactlyK` as CNF, implements **DPLL from scratch**, and compares DPLL with **exhaustive backtracking** and **local rules**. Local rules are deliberately incomplete and are gated by one full-KB satisfiability check, so they cannot present a false proof on an UNSAT input.

No packaged SAT solver (PySAT, pycosat, Z3, etc.) is used for primary results. Core runtime code uses the Python standard library only.

---

## 1. Logical model

For each cell `(r, c)`, `M_r_c` is true iff the cell contains a mine. Input characters:

| Character | Meaning | KB contribution |
|---|---|---|
| `?` | unopened | variable only |
| `F` | verified flag | unit `(M_r_c)` |
| `0`..`8` | opened clue | unit `(¬M_r_c)` + `ExactlyK(neighbours, k)` |

Only valid in-board neighbours count: 3 at a corner, 5 on an edge, 8 in the interior.

### 1.1 ExactlyK

For scope `X` of size `n`:

- `AtMostK(X,k)` = for every subset of size `k+1`, at least one literal is false.
- `AtLeastK(X,k)` = for every subset of size `n−k+1`, at least one literal is true.
- `ExactlyK = AtLeastK ∧ AtMostK`.

For `ExactlyK([M00,M01,M02],1)`:

1. `(M00 ∨ M01 ∨ M02)`
2. `(¬M00 ∨ ¬M01)`
3. `(¬M00 ∨ ¬M02)`
4. `(¬M01 ∨ ¬M02)`

Exactly one true literal satisfies all four; zero fails clause 1; two or more fail one of clauses 2–4.

**Scope reduction in the implementation.** `build_kb` defaults to
`reduce_known_neighbors=True`. For each clue it subtracts the flagged neighbours and
removes the opened neighbours from the scope, then encodes
`ExactlyK(unknown_neighbours, clue − |flags|)`. This is logically equivalent to the
literal `ExactlyK(N(r,c), clue)` under the observation units: opened cells have
`¬M_r_c` and flags have `M_r_c`, so they contribute a fixed 0 or 1 to the count. The
alternative `build_kb(..., reduce_known_neighbors=False)` produces the literal full
scope (larger CNF, same models). The test suite checks the two satisfying sets are
identical.

### 1.2 Total mines and sequential counter

When `total_mines=T` is supplied, add `ExactlyK(U_all, T−|F|)` over all `?` cells. For
more than 8 unknowns, use the Sinz (2005) sequential counter with `s[i][j]` = “at least
`j` of the first `i` literals are true”.

For literals `x1..xn`, the `AtMostK(X,k)` clauses are:

1. Base: `(¬x1 ∨ s[1][1])`, and `(¬s[1][j])` for `j = 2..k`.
2. For `i = 2..n−1`: `(¬xi ∨ s[i][1])`, `(¬s[i−1][1] ∨ s[i][1])`,
   `(¬xi ∨ ¬s[i−1][j−1] ∨ s[i][j])` and `(¬s[i−1][j] ∨ s[i][j])` for `j = 2..k`,
   plus `(¬xi ∨ ¬s[i−1][k])`.
3. Final: `(¬xn ∨ ¬s[n−1][k])`.

`AtLeastK(X,k)` is encoded as `AtMostK(¬X, n−k)`; `ExactlyK` conjoins both bounds.
Correctness: `s[i][j]` is forced true whenever the prefix `x1..xi` has at least `j`
true literals (base, then the inductive clauses); the overflow clauses prevent
`s[i][j]` from being set spuriously beyond the count, and the final clause forbids
`k+1` true literals. The auxiliary variables are existentially quantified, so
projecting them out leaves exactly the assignments with `k` true literals. The counter
is `O(n·k)` clauses; the test suite checks the projection with truth tables.

If `T` is absent, no global cardinality constraint is added; isolated `?` cells remain
`UNKNOWN`. If `T` conflicts with flags/clues, the KB is UNSAT and no cell is classified.

---

## 2. Architecture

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
    └── metrics.py      time / tracemalloc peak

Source/benchmark.py             16-board runner (JSON/CSV/MD/SVG)
Source/gui.py + gui_static/     local web GUI, same solver functions
Source/generate_tests.py        deterministic board generator
Source/generate_report.py       local report builder (report sources are not public)
tests/                          unit, oracle, CLI, benchmark, GUI tests
outputs/                        current results and charts
DEMO_SCRIPT.md                  3–5 minute demo
```

The public repository contains the solver, tests, outputs, README, and demo script. The
report sources/PDF, internal audit, roadmap, AI notes, and submission ZIP are kept local
and are deliberately not part of this repository.

---

## 3. Input schema

```json
{
  "board": ["1?"],
  "total_mines": 1
}
```

- `board` (required): non-empty list of equal-length strings over `?`, `F`, `0..8`.
- `total_mines` (optional): integer in `[0, H*W]`, or `null`/omitted.
- Invalid JSON/UTF-8, missing/ragged/empty board, bad char, directory path, or out-of-range `T` → `status="INVALID"`.

---

## 4. Output schema

A single run returns:

```json
{
  "algorithm": "dpll",
  "status": "SAT",
  "error": null,
  "board_size": [1, 2],
  "total_mines": 1,
  "inferences": {
    "(0,1)": {
      "row": 0, "col": 1, "conclusion": "MINE",
      "evidence": {
        "query_mine": "SAT", "query_safe": "UNSAT",
        "kind": "SAT_QUERY",
        "reason": "KB ∧ ¬M_0_1 is UNSAT (proved mine by contradiction)."
      }
    }
  },
  "summary": {
    "safe_count": 0, "mine_count": 1, "unknown_count": 0,
    "classified": true, "board_unknown_count": 1
  },
  "metrics": {"num_variables": 2, "num_clauses": 2, "sat_calls": 3,
              "propagations": 4, "branches": 0, "time_ms": 0.3, "peak_ram_kb": 6.8},
  "validation": {"checked": true, "valid": true, "details": "..."},
  "scope": "full_kb",
  "complete": true
}
```

- `status ∈ {SAT, UNSAT, TIMEOUT, OUT_OF_MEMORY, INVALID}`. P04's base set is
  `{SAT, UNSAT, TIMEOUT, INVALID}`; `OUT_OF_MEMORY` is the explicit P04 §7 overflow
  status and is never converted to UNSAT.
- `conclusion ∈ {SAFE, MINE, UNKNOWN}`.
- `evidence.kind ∈ {SAT_QUERY, ENUMERATION, LOCAL_RULE}`. Local uses `LOCAL_RULE`,
  `query_mine/query_safe="N/A"`, `scope="clue_only"`, `complete=false` for SAT.
- `summary.board_unknown_count` is the number of `?` cells in the input; it is present
  even when the status is UNSAT/TIMEOUT. `safe_count/mine_count/unknown_count` are
  classification counts and are meaningful only when `classified=true`.
- `metrics.sat_calls` and `metrics.propagations` are `null` (N/A) when the metric does
  not apply, e.g. for exhaustive backtracking, which does not call SAT.
- `validation.valid` is true/false only when witnesses were checked. UNSAT/TIMEOUT/OOM/
  local runs are `null` (N/A), not PASS. For a SAT run the validator checks every
  returned witness and requires every SAFE/MINE conclusion to agree with all of them.
- `--algo all` returns `{"results": [dpll, backtracking, local]}`.
- `--save-sat PATH` writes the DPLL base model and per-query assignments. The standard
  output gives the proof-by-contradiction trace; the optional file gives the assignment
  (P04 allows either).

---

## 5. DPLL

`Source/dpll.py` implements:

1. Batch unit propagation, conflict detection, simplification to fixpoint.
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

Every returned witness is checked by the validator against all clues, flags, and `T`;
the validator also checks that every SAFE/MINE conclusion agrees with those witnesses.

---

## 6. Entailment

For every `?` cell `x`:

| `KB ∧ M_x` | `KB ∧ ¬M_x` | Result |
|---|---|---|
| UNSAT | SAT | SAFE |
| SAT | UNSAT | MINE |
| SAT | SAT | UNKNOWN |
| UNSAT | UNSAT | defensive UNSAT |

The base KB is checked first. UNSAT → no inferences; TIMEOUT/OOM → same status, no inferences. This avoids ex falso and prevents a timeout from being reported as UNSAT. A single SAT model is never used to claim SAFE/MINE.

---

## 7. Baselines and validator

### 7.1 Exhaustive backtracking

Enumerates assignments over constrained unknown cells, prunes with per-clue bounds and `T`, and classifies a cell only if all valid models agree. Complete but exponential; returns TIMEOUT/OOM without conclusions.

### 7.2 Local rules (gated, incomplete)

Applies exactly two P04 rules:

1. clue needs 0 more mines → unknown neighbours SAFE;
2. clue needs as many mines as unknown neighbours → all MINE;
3. count outside `[0, |unknown neighbours|]` → local contradiction.

Before local inference, one full-KB DPLL base check runs:

- UNSAT → local returns UNSAT, no inferences;
- TIMEOUT/OOM → same status, no inferences;
- SAT → local rules run; remaining cells UNKNOWN.

Local does not use `T` to infer cells. It is incomplete, `scope="clue_only"`, `complete=false` for SAT, `evidence.kind="LOCAL_RULE"`, query fields `N/A`. The gate's one DPLL call is included in local timing and `sat_calls`.

### 7.3 Validator

`validate_assignment` checks opened cells false, flags true, every clue count, and `T`. `validate_run` returns true only for a SAT run with checked witnesses; it also requires every SAFE/MINE conclusion to agree with every returned witness. UNSAT/TIMEOUT/OOM/local runs are N/A.

---

## 8. Metrics

| Metric | DPLL | Backtracking | Local (gated) |
|---|---|---|---|
| `num_variables` | CNF variables + aux | constrained search cells | full-KB CNF variables |
| `num_clauses` | CNF clauses | clue constraints | full-KB CNF clauses |
| `sat_calls` | base + 2 per unknown | **N/A (`null`)** | 1 gate call (0 if direct contradiction) |
| `propagations` | unit assignments | **N/A (`null`)** | gate propagations + rule firings |
| `branches` | branch decisions | recursive nodes | gate branch decisions |
| `time_ms` | build + all queries | search | build + gate + local loop |
| `peak_ram_kb` | tracemalloc peak | tracemalloc peak | tracemalloc peak |

`peak_ram_kb` is not process RSS. `num_variables`/`num_clauses` have different meanings
per algorithm; do not compare raw columns without these definitions. `board_unknown_count`
in `summary` is the number of `?` cells in the input, independent of the status.

---

## 9. Install, run, test, benchmark, GUI

Requires Python 3.10+ (verified on Python 3.12.5, Windows 11). Core/tests use the standard library. The local report build (not part of this public repository) optionally needs `markdown` plus Chrome/Edge.

```bash
pip install -r requirements.txt

python -m unittest discover -s tests -p "test_*.py" -v

python main.py --input tests/sample_mine.json --algo dpll --trace
python main.py --input tests/sample_safe.json --algo dpll
python main.py --input tests/invalid_board.json --algo dpll
python main.py --input tests/bench_05_5x5_total_mines_deduction.json --algo all
python main.py --input tests/bench_02_4x4_sat_only_121.json --algo dpll --trace --save-sat outputs/sat_log.json --output outputs/result.json
python main.py --gui
```

`--timeout` and `--memory-limit` reject non-finite/negative values; `--output` and
`--save-sat` reject a directory path. The GUI is Vietnamese, uses a 30 s / 256 MB
default, opens `http://127.0.0.1:8765` (or the actual port for `--port 0`), and can
open an arbitrary board JSON plus download the last result JSON. Use `--port 8766` if
the port is busy.

On Linux/macOS, `python3` may replace `python`.

```bash
python Source/generate_tests.py      # 16 boards + invalid fixture
python -m Source.benchmark           # 30 s / 256 MB, 16 boards
```

The report builder and its screenshot asset are local-only; they are not required to run
the solver, tests, or benchmark.

---

## 10. Current experiments

Environment: **Python 3.12.5, Windows 11 (10.0.26200), Intel64**, timeout **30 s**, memory **256 MB**, 16 valid boards.

| Algorithm | SAT | UNSAT | TIMEOUT | Note |
|---|---:|---:|---:|---|
| DPLL | 10 | 4 | 2 | complete; T-heavy boards timeout |
| Backtracking | 11 | 4 | 1 | complete; 10×10 T board timeout |
| Local (gated) | 12 | 4 | 0 | incomplete; N/A validation |

Key examples:

| Board | T | DPLL | Backtracking | Local | Lesson |
|---|---:|---|---|---|---|
| `bench_02` | — | SAT 3/2 | SAT 3/2 | SAT 1/0 | true SAT-only 1-2-1 |
| `bench_06` | — | SAT 4/2 | SAT 4/2 | SAT 1/0 | true SAT-only 1-2-2-1 |
| `bench_05` | 2 | SAT 17/0 (≈5–9 s) | SAT 17/0 (≈0.006 s) | SAT 0/0 (≈0.16 s) | T unlocks global SAFE |
| `bench_08` | 5 | SAT 5/4 (≈5.5–7 s) | SAT 5/4 (≈0.009 s) | SAT 0/0 (≈0.16 s) | counter overhead |
| `bench_10` | 2 | UNSAT | UNSAT | UNSAT | global T contradiction |
| `bench_12` | 9 | TIMEOUT | SAT 8/3 | SAT 8/3 | backtracking wins |
| `bench_14` | 12 | TIMEOUT | TIMEOUT | SAT 9/2 (≈11–14 s) | both complete solvers time out |
| `bench_15` | — | UNSAT | UNSAT | UNSAT | contradictory flag |
| `bench_16` | 0 | UNSAT | UNSAT | UNSAT | T=0 with clue 1 |

Full results: `outputs/experiment_summary.md` (the report is kept local).

---

## 11. Limitations

- DPLL is plain Python (no watched literals/CDCL); T-heavy instances can time out.
- Backtracking is exponential and times out on `bench_14`.
- Local rules are incomplete and do not use `T` to infer cells.
- `peak_ram_kb` is tracemalloc, not RSS.
- SAT calls/propagations have different semantics per algorithm; backtracking reports them as `null` (N/A).
- `num_variables`/`num_clauses` have different meanings per algorithm.
- GUI is a local demo, not hardened.
- `--save-sat` is DPLL-only; the standard output gives the proof trace, the file gives the model.
- Benchmark timings are machine-dependent; statuses at 30 s are the reproducible result.

---

## 12. Team, AI, references

**Team:** Ddawng18 — Nguyễn Huỳnh Đăng; congbao2006 — Lê Công Bảo; Phunguyen11-02 — Nguyễn Lâm Sỹ Phú. All three contributed equally, 100% each. Student IDs, instructor/class, the submitted report, and the demo video are kept in the local submission package. Verification is at the instructor’s discretion under P04 §7. No per-person code ownership is claimed.

AI was used for study support, theory lookup (Sinz counter), test design, code review, and language editing. The detailed log and the submitted Vietnamese report are kept locally and are not part of this public repository.

References: Russell & Norvig (2020) Chapter 7; Sinz (2005) CP 2005; Wikipedia DPLL; Wikipedia Minesweeper.

---

## 13. Public repository scope

This repository contains the solver, tests, outputs, README, and demo script. The report
sources/PDF, internal audit, roadmap, AI notes, and submission ZIP are deliberately kept
local. Public results are in `outputs/experiment_summary.md`.
