# Kết quả thực nghiệm P04 -- Minesweeper Logic Solver

## Cấu hình thực nghiệm đồng nhất
- **Python:** `3.12.5`
- **Hệ điều hành:** `Windows-11-10.0.26200-SP0`
- **Giới hạn thời gian:** `30.0s` / thuật toán
- **Giới hạn bộ nhớ:** `256.0 MB`
- **Số bảng benchmark:** `16` (từ `4x4` đến `10x10`)

## Bảng tổng hợp kết quả (DPLL vs Backtracking vs Local Rules)

| Benchmark | Size | T | Algo | Status | SAFE | MINE | UNK | SAT Calls | Prop | Branches | Time (ms) | Peak RAM (KB) | Valid |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `bench_01_4x4_local_easy` | 4x4 | - | `dpll` | `SAT` | 3 | 0 | 3 | 13 | 171 | 5 | 4.08 | 30.6 | True |
| `bench_01_4x4_local_easy` | 4x4 | - | `backtracking` | `SAT` | 3 | 0 | 3 | 0 | 0 | 9 | 0.81 | 10.9 | True |
| `bench_01_4x4_local_easy` | 4x4 | - | `local` | `SAT` | 2 | 0 | 4 | 1 | 17 | 1 | 0.97 | 10.3 | N/A |
| `bench_02_4x4_sat_only_121` | 4x4 | - | `dpll` | `SAT` | 3 | 2 | 0 | 11 | 156 | 3 | 2.88 | 20.2 | True |
| `bench_02_4x4_sat_only_121` | 4x4 | - | `backtracking` | `SAT` | 3 | 2 | 0 | 0 | 0 | 7 | 0.70 | 7.3 | True |
| `bench_02_4x4_sat_only_121` | 4x4 | - | `local` | `SAT` | 1 | 0 | 4 | 1 | 16 | 1 | 0.99 | 9.4 | N/A |
| `bench_03_4x4_unsat_indirect` | 4x4 | - | `dpll` | `UNSAT` | 0 | 0 | 0 | 1 | 11 | 0 | 0.46 | 7.8 | N/A |
| `bench_03_4x4_unsat_indirect` | 4x4 | - | `backtracking` | `UNSAT` | 0 | 0 | 0 | 0 | 0 | 4 | 0.53 | 3.5 | N/A |
| `bench_03_4x4_unsat_indirect` | 4x4 | - | `local` | `UNSAT` | 0 | 0 | 0 | 1 | 11 | 0 | 0.47 | 8.1 | N/A |
| `bench_04_5x5_ambiguous_unknown` | 5x5 | - | `dpll` | `SAT` | 5 | 1 | 8 | 29 | 478 | 19 | 10.75 | 69.1 | True |
| `bench_04_5x5_ambiguous_unknown` | 5x5 | - | `backtracking` | `SAT` | 5 | 1 | 8 | 0 | 0 | 10 | 1.29 | 13.1 | True |
| `bench_04_5x5_ambiguous_unknown` | 5x5 | - | `local` | `SAT` | 4 | 1 | 9 | 1 | 23 | 1 | 1.22 | 14.0 | N/A |
| `bench_05_5x5_total_mines_deduction` | 5x5 | 2 | `dpll` | `SAT` | 17 | 0 | 4 | 43 | 11777 | 61 | 4293.14 | 554.7 | True |
| `bench_05_5x5_total_mines_deduction` | 5x5 | 2 | `backtracking` | `SAT` | 17 | 0 | 4 | 0 | 0 | 102 | 10.02 | 20.5 | True |
| `bench_05_5x5_total_mines_deduction` | 5x5 | 2 | `local` | `SAT` | 0 | 0 | 21 | 1 | 374 | 2 | 185.76 | 219.5 | N/A |
| `bench_06_5x5_sat_only_1221` | 5x5 | - | `dpll` | `SAT` | 4 | 2 | 10 | 33 | 472 | 23 | 40.10 | 77.1 | True |
| `bench_06_5x5_sat_only_1221` | 5x5 | - | `backtracking` | `SAT` | 4 | 2 | 10 | 0 | 0 | 9 | 3.75 | 11.8 | True |
| `bench_06_5x5_sat_only_1221` | 5x5 | - | `local` | `SAT` | 1 | 0 | 15 | 1 | 15 | 1 | 3.12 | 13.0 | N/A |
| `bench_07_6x6_mixed_flags` | 6x6 | - | `dpll` | `SAT` | 6 | 0 | 12 | 37 | 825 | 27 | 45.55 | 105.6 | True |
| `bench_07_6x6_mixed_flags` | 6x6 | - | `backtracking` | `SAT` | 6 | 0 | 12 | 0 | 0 | 10 | 3.88 | 15.3 | True |
| `bench_07_6x6_mixed_flags` | 6x6 | - | `local` | `SAT` | 5 | 0 | 13 | 1 | 30 | 1 | 5.50 | 18.2 | N/A |
| `bench_08_6x6_with_total_mines` | 6x6 | 5 | `dpll` | `SAT` | 5 | 4 | 11 | 41 | 11471 | 111 | 6086.02 | 453.5 | True |
| `bench_08_6x6_with_total_mines` | 6x6 | 5 | `backtracking` | `SAT` | 5 | 4 | 11 | 0 | 0 | 174 | 8.17 | 26.3 | True |
| `bench_08_6x6_with_total_mines` | 6x6 | 5 | `local` | `SAT` | 0 | 0 | 20 | 1 | 321 | 5 | 179.97 | 237.3 | N/A |
| `bench_09_7x7_sat_frontier` | 7x7 | - | `dpll` | `SAT` | 5 | 2 | 23 | 61 | 1672 | 100 | 114.42 | 247.9 | True |
| `bench_09_7x7_sat_frontier` | 7x7 | - | `backtracking` | `SAT` | 5 | 2 | 23 | 0 | 0 | 25 | 7.10 | 26.3 | True |
| `bench_09_7x7_sat_frontier` | 7x7 | - | `local` | `SAT` | 4 | 2 | 24 | 1 | 34 | 2 | 7.16 | 24.9 | N/A |
| `bench_10_7x7_unsat_total_mines` | 7x7 | 2 | `dpll` | `UNSAT` | 0 | 0 | 0 | 1 | 147 | 1 | 106.55 | 244.5 | N/A |
| `bench_10_7x7_unsat_total_mines` | 7x7 | 2 | `backtracking` | `UNSAT` | 0 | 0 | 0 | 0 | 0 | 29 | 2.97 | 11.4 | N/A |
| `bench_10_7x7_unsat_total_mines` | 7x7 | 2 | `local` | `UNSAT` | 0 | 0 | 0 | 1 | 147 | 1 | 125.86 | 245.7 | N/A |
| `bench_11_8x8_mixed_no_T` | 8x8 | - | `dpll` | `SAT` | 6 | 2 | 33 | 83 | 2682 | 70 | 190.63 | 383.9 | True |
| `bench_11_8x8_mixed_no_T` | 8x8 | - | `backtracking` | `SAT` | 6 | 2 | 33 | 0 | 0 | 21 | 5.84 | 27.5 | True |
| `bench_11_8x8_mixed_no_T` | 8x8 | - | `local` | `SAT` | 5 | 2 | 34 | 1 | 40 | 1 | 6.68 | 26.8 | N/A |
| `bench_12_8x8_with_T` | 8x8 | 9 | `dpll` | `TIMEOUT` | 0 | 0 | 0 | 29 | 23401 | 135 | 30006.26 | 1329.0 | N/A |
| `bench_12_8x8_with_T` | 8x8 | 9 | `backtracking` | `SAT` | 8 | 3 | 22 | 0 | 0 | 127408 | 3241.49 | 107.8 | True |
| `bench_12_8x8_with_T` | 8x8 | 9 | `local` | `SAT` | 8 | 3 | 22 | 1 | 941 | 6 | 1283.27 | 976.0 | N/A |
| `bench_13_10x10_frontier_no_T` | 10x10 | - | `dpll` | `SAT` | 9 | 5 | 52 | 133 | 6180 | 116 | 412.75 | 1014.4 | True |
| `bench_13_10x10_frontier_no_T` | 10x10 | - | `backtracking` | `SAT` | 9 | 5 | 52 | 0 | 0 | 17 | 20.12 | 40.4 | True |
| `bench_13_10x10_frontier_no_T` | 10x10 | - | `local` | `SAT` | 7 | 3 | 56 | 1 | 57 | 1 | 9.07 | 46.0 | N/A |
| `bench_14_10x10_with_T_flags` | 10x10 | 12 | `dpll` | `TIMEOUT` | 0 | 0 | 0 | 4 | 5749 | 25 | 30009.60 | 5107.1 | N/A |
| `bench_14_10x10_with_T_flags` | 10x10 | 12 | `backtracking` | `TIMEOUT` | 0 | 0 | 0 | 0 | 0 | 1021610 | 30000.81 | 220.8 | N/A |
| `bench_14_10x10_with_T_flags` | 10x10 | 12 | `local` | `SAT` | 9 | 2 | 43 | 1 | 2351 | 10 | 10234.91 | 4843.9 | N/A |
| `bench_15_4x4_contradictory_flag` | 4x4 | - | `dpll` | `UNSAT` | 0 | 0 | 0 | 0 | 0 | 0 | 0.60 | 4.6 | N/A |
| `bench_15_4x4_contradictory_flag` | 4x4 | - | `backtracking` | `UNSAT` | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.0 | N/A |
| `bench_15_4x4_contradictory_flag` | 4x4 | - | `local` | `UNSAT` | 0 | 0 | 0 | 0 | 0 | 0 | 0.39 | 5.4 | N/A |
| `bench_16_4x4_zero_total_mines` | 4x4 | 0 | `dpll` | `UNSAT` | 0 | 0 | 0 | 1 | 16 | 0 | 0.83 | 8.0 | N/A |
| `bench_16_4x4_zero_total_mines` | 4x4 | 0 | `backtracking` | `UNSAT` | 0 | 0 | 0 | 0 | 0 | 5 | 0.72 | 4.6 | N/A |
| `bench_16_4x4_zero_total_mines` | 4x4 | 0 | `local` | `UNSAT` | 0 | 0 | 0 | 1 | 16 | 0 | 0.73 | 8.7 | N/A |

## Kiểm thử trạng thái biên (INVALID / TIMEOUT / OUT_OF_MEMORY)

- `invalid_board.json`: `INVALID`
- `timeout_check` (`timeout=0.0s`): `TIMEOUT`
- `oom_check` (`memory_limit=0.0001MB`): `OUT_OF_MEMORY`
