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
| `bench_01_4x4_local_easy` | 4x4 | - | `dpll` | `SAT` | 3 | 0 | 3 | 13 | 171 | 5 | 108.09 | 31.3 | True |
| `bench_01_4x4_local_easy` | 4x4 | - | `backtracking` | `SAT` | 3 | 0 | 3 | N/A | N/A | 9 | 0.99 | 11.1 | True |
| `bench_01_4x4_local_easy` | 4x4 | - | `local` | `SAT` | 2 | 0 | 4 | 1 | 17 | 1 | 0.94 | 10.3 | N/A |
| `bench_02_4x4_sat_only_121` | 4x4 | - | `dpll` | `SAT` | 3 | 2 | 0 | 11 | 156 | 3 | 2.98 | 20.2 | True |
| `bench_02_4x4_sat_only_121` | 4x4 | - | `backtracking` | `SAT` | 3 | 2 | 0 | N/A | N/A | 7 | 0.70 | 7.3 | True |
| `bench_02_4x4_sat_only_121` | 4x4 | - | `local` | `SAT` | 1 | 0 | 4 | 1 | 16 | 1 | 0.86 | 9.4 | N/A |
| `bench_03_4x4_unsat_indirect` | 4x4 | - | `dpll` | `UNSAT` | — | — | — | 1 | 11 | 0 | 0.42 | 7.8 | N/A |
| `bench_03_4x4_unsat_indirect` | 4x4 | - | `backtracking` | `UNSAT` | — | — | — | N/A | N/A | 4 | 0.39 | 3.7 | N/A |
| `bench_03_4x4_unsat_indirect` | 4x4 | - | `local` | `UNSAT` | — | — | — | 1 | 11 | 0 | 0.61 | 8.1 | N/A |
| `bench_04_5x5_ambiguous_unknown` | 5x5 | - | `dpll` | `SAT` | 5 | 1 | 8 | 29 | 478 | 19 | 12.39 | 68.9 | True |
| `bench_04_5x5_ambiguous_unknown` | 5x5 | - | `backtracking` | `SAT` | 5 | 1 | 8 | N/A | N/A | 10 | 2.28 | 13.1 | True |
| `bench_04_5x5_ambiguous_unknown` | 5x5 | - | `local` | `SAT` | 4 | 1 | 9 | 1 | 23 | 1 | 4.67 | 14.0 | N/A |
| `bench_05_5x5_total_mines_deduction` | 5x5 | 2 | `dpll` | `SAT` | 17 | 0 | 4 | 43 | 11777 | 61 | 8762.19 | 555.0 | True |
| `bench_05_5x5_total_mines_deduction` | 5x5 | 2 | `backtracking` | `SAT` | 17 | 0 | 4 | N/A | N/A | 102 | 5.85 | 20.5 | True |
| `bench_05_5x5_total_mines_deduction` | 5x5 | 2 | `local` | `SAT` | 0 | 0 | 21 | 1 | 374 | 2 | 156.42 | 219.5 | N/A |
| `bench_06_5x5_sat_only_1221` | 5x5 | - | `dpll` | `SAT` | 4 | 2 | 10 | 33 | 472 | 23 | 33.01 | 77.1 | True |
| `bench_06_5x5_sat_only_1221` | 5x5 | - | `backtracking` | `SAT` | 4 | 2 | 10 | N/A | N/A | 9 | 3.86 | 11.8 | True |
| `bench_06_5x5_sat_only_1221` | 5x5 | - | `local` | `SAT` | 1 | 0 | 15 | 1 | 15 | 1 | 3.15 | 13.0 | N/A |
| `bench_07_6x6_mixed_flags` | 6x6 | - | `dpll` | `SAT` | 6 | 0 | 12 | 37 | 825 | 27 | 39.71 | 105.6 | True |
| `bench_07_6x6_mixed_flags` | 6x6 | - | `backtracking` | `SAT` | 6 | 0 | 12 | N/A | N/A | 10 | 4.43 | 15.1 | True |
| `bench_07_6x6_mixed_flags` | 6x6 | - | `local` | `SAT` | 5 | 0 | 13 | 1 | 30 | 1 | 2.69 | 18.2 | N/A |
| `bench_08_6x6_with_total_mines` | 6x6 | 5 | `dpll` | `SAT` | 5 | 4 | 11 | 41 | 11471 | 111 | 5547.37 | 453.6 | True |
| `bench_08_6x6_with_total_mines` | 6x6 | 5 | `backtracking` | `SAT` | 5 | 4 | 11 | N/A | N/A | 174 | 9.09 | 26.3 | True |
| `bench_08_6x6_with_total_mines` | 6x6 | 5 | `local` | `SAT` | 0 | 0 | 20 | 1 | 321 | 5 | 155.94 | 237.3 | N/A |
| `bench_09_7x7_sat_frontier` | 7x7 | - | `dpll` | `SAT` | 5 | 2 | 23 | 61 | 1672 | 100 | 134.09 | 247.9 | True |
| `bench_09_7x7_sat_frontier` | 7x7 | - | `backtracking` | `SAT` | 5 | 2 | 23 | N/A | N/A | 25 | 5.71 | 26.3 | True |
| `bench_09_7x7_sat_frontier` | 7x7 | - | `local` | `SAT` | 4 | 2 | 24 | 1 | 34 | 2 | 4.96 | 24.9 | N/A |
| `bench_10_7x7_unsat_total_mines` | 7x7 | 2 | `dpll` | `UNSAT` | — | — | — | 1 | 147 | 1 | 96.69 | 244.5 | N/A |
| `bench_10_7x7_unsat_total_mines` | 7x7 | 2 | `backtracking` | `UNSAT` | — | — | — | N/A | N/A | 29 | 3.04 | 11.4 | N/A |
| `bench_10_7x7_unsat_total_mines` | 7x7 | 2 | `local` | `UNSAT` | — | — | — | 1 | 147 | 1 | 96.22 | 245.7 | N/A |
| `bench_11_8x8_mixed_no_T` | 8x8 | - | `dpll` | `SAT` | 6 | 2 | 33 | 83 | 2682 | 70 | 157.20 | 383.9 | True |
| `bench_11_8x8_mixed_no_T` | 8x8 | - | `backtracking` | `SAT` | 6 | 2 | 33 | N/A | N/A | 21 | 6.00 | 27.5 | True |
| `bench_11_8x8_mixed_no_T` | 8x8 | - | `local` | `SAT` | 5 | 2 | 34 | 1 | 40 | 1 | 4.52 | 26.8 | N/A |
| `bench_12_8x8_with_T` | 8x8 | 9 | `dpll` | `TIMEOUT` | — | — | — | 28 | 22340 | 127 | 30006.76 | 1329.1 | N/A |
| `bench_12_8x8_with_T` | 8x8 | 9 | `backtracking` | `SAT` | 8 | 3 | 22 | N/A | N/A | 127408 | 3620.04 | 107.8 | True |
| `bench_12_8x8_with_T` | 8x8 | 9 | `local` | `SAT` | 8 | 3 | 22 | 1 | 941 | 6 | 1380.88 | 976.0 | N/A |
| `bench_13_10x10_frontier_no_T` | 10x10 | - | `dpll` | `SAT` | 9 | 5 | 52 | 133 | 6180 | 116 | 411.94 | 1014.3 | True |
| `bench_13_10x10_frontier_no_T` | 10x10 | - | `backtracking` | `SAT` | 9 | 5 | 52 | N/A | N/A | 17 | 10.64 | 40.4 | True |
| `bench_13_10x10_frontier_no_T` | 10x10 | - | `local` | `SAT` | 7 | 3 | 56 | 1 | 57 | 1 | 8.81 | 46.0 | N/A |
| `bench_14_10x10_with_T_flags` | 10x10 | 12 | `dpll` | `TIMEOUT` | — | — | — | 4 | 5596 | 22 | 30007.41 | 5107.1 | N/A |
| `bench_14_10x10_with_T_flags` | 10x10 | 12 | `backtracking` | `TIMEOUT` | — | — | — | N/A | N/A | 902996 | 30000.36 | 220.4 | N/A |
| `bench_14_10x10_with_T_flags` | 10x10 | 12 | `local` | `SAT` | 9 | 2 | 43 | 1 | 2351 | 10 | 11383.50 | 4844.0 | N/A |
| `bench_15_4x4_contradictory_flag` | 4x4 | - | `dpll` | `UNSAT` | — | — | — | 0 | 0 | 0 | 0.28 | 4.6 | N/A |
| `bench_15_4x4_contradictory_flag` | 4x4 | - | `backtracking` | `UNSAT` | — | — | — | N/A | N/A | 0 | 0.00 | 0.0 | N/A |
| `bench_15_4x4_contradictory_flag` | 4x4 | - | `local` | `UNSAT` | — | — | — | 0 | 0 | 0 | 0.54 | 5.4 | N/A |
| `bench_16_4x4_zero_total_mines` | 4x4 | 0 | `dpll` | `UNSAT` | — | — | — | 1 | 16 | 0 | 0.87 | 8.1 | N/A |
| `bench_16_4x4_zero_total_mines` | 4x4 | 0 | `backtracking` | `UNSAT` | — | — | — | N/A | N/A | 5 | 1.57 | 4.6 | N/A |
| `bench_16_4x4_zero_total_mines` | 4x4 | 0 | `local` | `UNSAT` | — | — | — | 1 | 16 | 0 | 1.08 | 8.7 | N/A |

## Kiểm thử trạng thái biên (INVALID / TIMEOUT / OUT_OF_MEMORY)

- `invalid_board.json`: `INVALID`
- `timeout_check` (`timeout=0.0s`): `TIMEOUT`
- `oom_check` (`memory_limit=0.0001MB`): `OUT_OF_MEMORY`
