# DEMO_SCRIPT.md — P04 Minesweeper Logic Solver

Target: **3–5 minutes** inside the 15-minute presentation. Run from the project root (`main.py` directory). Environment: Python 3.12.5, Windows 11.

## Before recording

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Expected: `Ran 58 tests ... OK`. If this fails, stop and fix it.

Check the GUI once:

```bash
python main.py --gui
```

Open `http://127.0.0.1:8765`; press Ctrl+C to stop if using CLI for the recording.

## Run 1 — immediate SAFE/MINE and trace (45–60 s)

```bash
python main.py --input tests/sample_mine.json --algo dpll --trace
```

Show `status: "SAT"`, `(0,1): "MINE"`, `query_mine="SAT"`, `query_safe="UNSAT"`, `kind="SAT_QUERY"`, and the contradiction trace.

```bash
python main.py --input tests/sample_safe.json --algo dpll
```

Expected: `(0,1): "SAFE"`, `query_mine="UNSAT"`, `query_safe="SAT"`.

Talking point: one satisfying model is not a proof; MINE requires the opposite query to be UNSAT.

## Run 2 — SAT beats local rules (60–90 s)

```bash
python main.py --input tests/bench_02_4x4_sat_only_121.json --algo all --trace
```

Expected:

- DPLL: `SAT`, 3 SAFE + 2 MINE, 0 UNKNOWN.
- Backtracking: `SAT`, 3 SAFE + 2 MINE.
- Local: `SAT`, 1 SAFE + 0 MINE, 4 UNKNOWN; `kind="LOCAL_RULE"`, query fields `N/A`, `sat_calls=1` (gate).

In the GUI, load `bench_02`, click **So sánh 3 thuật toán**, and inspect a DPLL cell proof. Local stops at a clue whose remaining count is neither 0 nor `|U|`; DPLL proves the 1-2-1 pattern by contradiction.

Optional:

```bash
python main.py --input tests/bench_06_5x5_sat_only_1221.json --algo all
```

Expected: DPLL 4 SAFE + 2 MINE; local only 1 SAFE. This is a true SAT-only 1-2-2-1 board.

## Run 3 — UNSAT and TIMEOUT are not confused (60–90 s)

```bash
python main.py --input tests/bench_10_7x7_unsat_total_mines.json --algo all
```

Expected: all three `UNSAT`, no inferences. The local gate stops instead of reporting SAT/MINE.

```bash
python main.py --input tests/bench_12_8x8_with_T.json --algo dpll
```

Expected: `TIMEOUT`, `inferences={}`; error mentions the timed-out query. It is **not** UNSAT. In the GUI, validation says `N/A`, not PASS.

```bash
python main.py --input tests/bench_15_4x4_contradictory_flag.json --algo all
python main.py --input tests/bench_16_4x4_zero_total_mines.json --algo all
```

Expected: both UNSAT, no inferences.

## Close (15 s)

“DPLL is the complete solver; the baselines are controls. We only claim SAFE/MINE when the opposite query is UNSAT, and we never turn TIMEOUT or OUT_OF_MEMORY into UNSAT.”

## GUI alternative

1. `sample_mine` → Solve & Replay → show MINE and the cell proof.
2. `bench_02` → **So sánh 3 thuật toán** → local 1 SAFE vs DPLL 5 cells.
3. `bench_10` → UNSAT, no cells; `bench_12` → TIMEOUT, `inferences={}`.

Also show **Mở tệp JSON** (load a board) and **Tải JSON kết quả** (download the last result).

Do not run `bench_14` live (30 s).
