# AI_USAGE_NOTES.md

Running log for P04 — Minesweeper Logic Solver. This records assistance, not authorship claims. The team is responsible for understanding and defending every item in an oral exam.

## 2026-12-06 — Phase 0 audit

- Read `P04.pdf`, source, tests, outputs, README, roadmap, report, and lecture PDFs (`05_Suy_luan_chac_chan.pdf`, `04_CSP.pdf`).
- Independently checked CNF, DPLL, entailment, baselines, validator, CLI, GUI API, and benchmark data.
- Findings: local rules could claim MINE on an UNSAT `T` board; validator returned PASS with no witnesses; resource guards incomplete; benchmark metadata/coverage false; report data stale/hard-coded; missing report pipeline/AI notes/demo/ZIP.

## 2026-12-06 — Phase 1 fixes

Assistance provided:

- Designed the local safety gate: build the full KB, run one base DPLL check, return UNSAT/TIMEOUT/OOM with no inferences, then run the two P04 local rules. Local remains clue-only and incomplete; evidence is `LOCAL_RULE`, query fields `N/A`.
- Changed validation to tri-state: `valid=null` (N/A) for UNSAT/TIMEOUT/OOM and local runs with no witnesses.
- Made DPLL memory limits start `tracemalloc` and check at the first recursive entry; made backtracking check the deadline every node and memory at the first node.
- Converted invalid UTF-8/directory input to `INVALID`; made CLI stdout UTF-8.
- Fixed benchmark metadata: `bench_01` is local-partial; `bench_06` is a true SAT-only 1-2-2-1 board (local proves one SAFE cell); added `bench_15` (contradictory flag) and `bench_16` (`T=0`).
- Added tests for these cases, CLI, benchmark, random DPLL oracle, and GUI errors.

Team should study before the oral exam:

1. Re-derive the `ExactlyK` CNF and the Sinz counter; explain why auxiliaries can be existentially quantified.
2. Trace DPLL on `bench_02` or `bench_06`, including a conflict and backtrack.
3. Explain why `KB ⊨ M_x` is equivalent to `KB ∧ ¬M_x` UNSAT, and why one model is not proof.
4. Explain the local gate: sound but incomplete rules; why `T=0`/`bench_10` requires the gate.
5. Explain why UNSAT/TIMEOUT/local runs are `valid=N/A`, not PASS.

## 2026-12-06 — Phase 2 experiments and reports

Assistance provided:

- Added the 16-board generator and 30 s / 256 MB configuration.
- Regenerated `outputs/experiment_summary.{json,csv,md}`, per-board JSON, and Vietnamese-labelled SVG charts from the same JSON.
- Wrote `Report_EN.md`, translated it to `Report_VI.md`, and built `Report.pdf` from the Vietnamese Markdown only. The appendix table is generated from JSON.
- Wrote the English `README.md` and portable `Source/generate_report.py` (Chrome/Edge, verifies `%PDF-`).

Team should rewrite/check:

- Replace all placeholders: `[STUDENT_ID_*]`, `[FULL_NAME_*]`, `[INSTRUCTOR_NAME]`, `[CLASS_CODE]`, `[DEMO_VIDEO_URL]`.
- Record the demo video and verify the three demo runs.
- Re-run tests/benchmark on the final presentation machine; if the environment changes, regenerate JSON and PDF.
- Be ready to explain why local rules still include a DPLL gate: the gate checks consistency; inference remains the two local rules.

## 2026-12-06 — GUI translation and cleanup

- Replaced the dark dashboard styling with a light academic layout, removed emoji/gradient/neon elements, and translated all visible GUI labels to Vietnamese.
- Fixed a missing `btnReset/btnEnd/btnPrev/btnNext` binding that caused the board to render empty and presets not to load.
- Added Vietnamese `description_vi` metadata for all 17 JSON fixtures and displayed it in the preset description.
- Set the GUI default timeout to 30 s, added a 256 MB memory field, improved error/loading states, and made Play reset to step 0 immediately.
- Replaced the report screenshot with the current Vietnamese GUI and rechecked the UI with Selenium (board cells, solve, compare, proof inspector, no JS errors).
- Re-ran 46 tests; all pass.



## What AI did not do

- It did not invent student IDs, names, contributions, or a video link.
- It did not fabricate benchmark numbers; the report table is generated from `outputs/experiment_summary.json`.
- It did not replace DPLL with a packaged SAT solver or CDCL.
- It did not claim TIMEOUT/OOM is UNSAT.

## Academic-integrity note

P04 allows AI as study/coding support but forbids submitting an AI-generated prototype without understanding it. The team should reproduce the code, explain the design, and answer questions on CNF, DPLL, entailment, baselines, validator, and experiments. If any part is not understood, rewrite or simplify it before submission.
