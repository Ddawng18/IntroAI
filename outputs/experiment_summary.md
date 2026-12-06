# Kết quả thực nghiệm P04 -- Minesweeper Logic Solver

## Cấu hình thực nghiệm đồng nhất
- **Python:** `3.15.1`
- **Hệ điều hành:** `macOS-27.2.1-arm64-arm-64bit-Mach-O`
- **Giới hạn thời gian:** `5.0s` / thuật toán
- **Giới hạn bộ nhớ:** `256.0 MB`
- **Số bảng benchmark:** `14` (từ `4x4` đến `10x10`)

## Bảng tổng hợp kết quả (DPLL vs Backtracking vs Local Rules)

| Benchmark | Size | T | Algo | Status | SAFE | MINE | UNK | SAT Calls | Prop | Branches | Time (ms) | Peak RAM (KB) | Valid |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `bench_01_4x4_local_easy` | 4x4 | - | `dpll` | `SAT` | 3 | 0 | 3 | 13 | 171 | 5 | 2.77 | 30.5 | True |
| `bench_01_4x4_local_easy` | 4x4 | - | `backtracking` | `SAT` | 3 | 0 | 3 | 0 | 0 | 9 | 0.62 | 11.3 | True |
| `bench_01_4x4_local_easy` | 4x4 | - | `local` | `SAT` | 2 | 0 | 4 | 0 | 2 | 0 | 0.21 | 4.3 | True |
| `bench_02_4x4_sat_only_121` | 4x4 | - | `dpll` | `SAT` | 3 | 2 | 0 | 11 | 156 | 3 | 1.91 | 19.1 | True |
| `bench_02_4x4_sat_only_121` | 4x4 | - | `backtracking` | `SAT` | 3 | 2 | 0 | 0 | 0 | 7 | 0.52 | 7.3 | True |
| `bench_02_4x4_sat_only_121` | 4x4 | - | `local` | `SAT` | 1 | 0 | 4 | 0 | 1 | 0 | 0.17 | 2.6 | True |
| `bench_03_4x4_unsat_indirect` | 4x4 | - | `dpll` | `UNSAT` | 0 | 0 | 0 | 1 | 11 | 0 | 0.23 | 7.3 | True |
| `bench_03_4x4_unsat_indirect` | 4x4 | - | `backtracking` | `UNSAT` | 0 | 0 | 0 | 0 | 0 | 4 | 0.25 | 3.8 | True |
| `bench_03_4x4_unsat_indirect` | 4x4 | - | `local` | `UNSAT` | 0 | 0 | 0 | 0 | 4 | 0 | 0.13 | 1.6 | True |
| `bench_04_5x5_ambiguous_unknown` | 5x5 | - | `dpll` | `SAT` | 5 | 1 | 8 | 29 | 478 | 19 | 7.37 | 67.6 | True |
| `bench_04_5x5_ambiguous_unknown` | 5x5 | - | `backtracking` | `SAT` | 5 | 1 | 8 | 0 | 0 | 10 | 0.92 | 13.7 | True |
| `bench_04_5x5_ambiguous_unknown` | 5x5 | - | `local` | `SAT` | 4 | 1 | 9 | 0 | 5 | 0 | 0.41 | 6.4 | True |
| `bench_05_5x5_total_mines_deduction` | 5x5 | 2 | `dpll` | `SAT` | 17 | 0 | 4 | 43 | 11777 | 61 | 1904.41 | 529.3 | True |
| `bench_05_5x5_total_mines_deduction` | 5x5 | 2 | `backtracking` | `SAT` | 17 | 0 | 4 | 0 | 0 | 102 | 1.54 | 20.8 | True |
| `bench_05_5x5_total_mines_deduction` | 5x5 | 2 | `local` | `SAT` | 0 | 0 | 21 | 0 | 0 | 0 | 0.39 | 7.9 | True |
| `bench_06_5x5_sat_only_1221` | 5x5 | - | `dpll` | `SAT` | 3 | 2 | 5 | 21 | 384 | 0 | 4.46 | 46.7 | True |
| `bench_06_5x5_sat_only_1221` | 5x5 | - | `backtracking` | `SAT` | 3 | 2 | 5 | 0 | 0 | 8 | 0.74 | 9.8 | True |
| `bench_06_5x5_sat_only_1221` | 5x5 | - | `local` | `SAT` | 3 | 2 | 5 | 0 | 5 | 0 | 0.42 | 4.7 | True |
| `bench_07_6x6_mixed_flags` | 6x6 | - | `dpll` | `SAT` | 6 | 0 | 12 | 37 | 825 | 27 | 10.31 | 101.9 | True |
| `bench_07_6x6_mixed_flags` | 6x6 | - | `backtracking` | `SAT` | 6 | 0 | 12 | 0 | 0 | 10 | 1.31 | 15.3 | True |
| `bench_07_6x6_mixed_flags` | 6x6 | - | `local` | `SAT` | 5 | 0 | 13 | 0 | 5 | 0 | 0.49 | 7.6 | True |
| `bench_08_6x6_with_total_mines` | 6x6 | 5 | `dpll` | `SAT` | 5 | 4 | 11 | 41 | 11471 | 111 | 1034.26 | 385.2 | True |
| `bench_08_6x6_with_total_mines` | 6x6 | 5 | `backtracking` | `SAT` | 5 | 4 | 11 | 0 | 0 | 174 | 2.11 | 26.7 | True |
| `bench_08_6x6_with_total_mines` | 6x6 | 5 | `local` | `SAT` | 0 | 0 | 20 | 0 | 0 | 0 | 0.41 | 7.6 | True |
| `bench_09_7x7_sat_frontier` | 7x7 | - | `dpll` | `SAT` | 5 | 2 | 23 | 61 | 1672 | 100 | 26.30 | 237.9 | True |
| `bench_09_7x7_sat_frontier` | 7x7 | - | `backtracking` | `SAT` | 5 | 2 | 23 | 0 | 0 | 25 | 1.82 | 27.2 | True |
| `bench_09_7x7_sat_frontier` | 7x7 | - | `local` | `SAT` | 4 | 2 | 24 | 0 | 6 | 0 | 0.76 | 12.5 | True |
| `bench_10_7x7_unsat_total_mines` | 7x7 | 2 | `dpll` | `UNSAT` | 0 | 0 | 0 | 1 | 147 | 1 | 20.61 | 226.7 | True |
| `bench_10_7x7_unsat_total_mines` | 7x7 | 2 | `backtracking` | `UNSAT` | 0 | 0 | 0 | 0 | 0 | 29 | 0.71 | 11.6 | True |
| `bench_10_7x7_unsat_total_mines` | 7x7 | 2 | `local` | `SAT` | 0 | 0 | 24 | 0 | 0 | 0 | 0.50 | 9.9 | True |
| `bench_11_8x8_mixed_no_T` | 8x8 | - | `dpll` | `SAT` | 6 | 2 | 33 | 83 | 2682 | 70 | 41.91 | 379.0 | True |
| `bench_11_8x8_mixed_no_T` | 8x8 | - | `backtracking` | `SAT` | 6 | 2 | 33 | 0 | 0 | 21 | 2.11 | 28.1 | True |
| `bench_11_8x8_mixed_no_T` | 8x8 | - | `local` | `SAT` | 5 | 2 | 34 | 0 | 7 | 0 | 0.99 | 16.0 | True |
| `bench_12_8x8_with_T` | 8x8 | 9 | `dpll` | `TIMEOUT` | 0 | 0 | 0 | 26 | 20501 | 118 | 5000.58 | 1274.2 | True |
| `bench_12_8x8_with_T` | 8x8 | 9 | `backtracking` | `SAT` | 8 | 3 | 22 | 0 | 0 | 127408 | 127.38 | 108.4 | True |
| `bench_12_8x8_with_T` | 8x8 | 9 | `local` | `SAT` | 8 | 3 | 22 | 0 | 11 | 0 | 0.94 | 14.2 | True |
| `bench_13_10x10_frontier_no_T` | 10x10 | - | `dpll` | `SAT` | 9 | 5 | 52 | 133 | 6180 | 116 | 96.96 | 995.7 | True |
| `bench_13_10x10_frontier_no_T` | 10x10 | - | `backtracking` | `SAT` | 9 | 5 | 52 | 0 | 0 | 17 | 3.30 | 41.2 | True |
| `bench_13_10x10_frontier_no_T` | 10x10 | - | `local` | `SAT` | 7 | 3 | 56 | 0 | 10 | 0 | 1.65 | 26.0 | True |
| `bench_14_10x10_with_T_flags` | 10x10 | 12 | `dpll` | `TIMEOUT` | 0 | 0 | 0 | 4 | 5558 | 21 | 5000.87 | 5358.2 | True |
| `bench_14_10x10_with_T_flags` | 10x10 | 12 | `backtracking` | `TIMEOUT` | 0 | 0 | 0 | 0 | 0 | 3712592 | 5000.16 | 220.2 | True |
| `bench_14_10x10_with_T_flags` | 10x10 | 12 | `local` | `SAT` | 9 | 2 | 43 | 0 | 11 | 0 | 1.37 | 22.7 | True |

## Kiểm thử trạng thái biên (INVALID / TIMEOUT / OUT_OF_MEMORY)

- `invalid_board.json`: `INVALID`
- `timeout_check` (`timeout=0.0s`): `TIMEOUT`
- `oom_check` (`memory_limit=0.0001MB`): `OUT_OF_MEMORY`
