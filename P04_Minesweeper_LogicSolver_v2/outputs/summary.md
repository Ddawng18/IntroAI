# Tổng hợp kết quả thực nghiệm

Sinh bởi `tools/run_experiments.py`. Mọi thời gian tính bằng mili giây, bộ nhớ đỉnh đo bằng tracemalloc.

## Bảng 1. Kết quả DPLL trên từng bảng

| Bảng | Kích thước | Ô chưa biết | Tổng mìn | Mệnh đề | SAT calls | Quyết định | Lan truyền | Quay lui | SAFE | MINE | Chưa rõ | Thời gian | Bộ nhớ đỉnh |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| b01_4x4_chac_chan | 4x4 | 3 | không | 27 | 7 | 0 | 112 | 0 | 0 | 3 | 0 | 2.64 ms | 0.020 MB |
| b02_4x4_chac_chan_T | 4x4 | 6 | 4 | 100 | 13 | 0 | 432 | 0 | 2 | 4 | 0 | 8.94 ms | 0.044 MB |
| b03_4x5_con_o_chua_biet | 4x5 | 10 | không | 18 | 9 | 0 | 126 | 0 | 0 | 4 | 6 | 2.87 ms | 0.016 MB |
| b04_4x5_chi_sat_suy_ra | 4x5 | 7 | không | 60 | 15 | 5 | 285 | 0 | 3 | 4 | 0 | 6.94 ms | 0.023 MB |
| b05_4x4_mau_thuan_co | 4x4 | 13 | không | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 0.28 ms | 0.004 MB |
| b06_4x4_mau_thuan_T | 4x4 | 12 | 0 | 28 | 1 | 0 | 6 | 0 | 0 | 0 | 12 | 0.78 ms | 0.011 MB |
| b07_5x5_ngau_nhien | 5x5 | 14 | không | 88 | 21 | 11 | 412 | 0 | 1 | 5 | 8 | 12.25 ms | 0.040 MB |
| b08_5x5_ngau_nhien_T | 5x5 | 13 | 7 | 394 | 27 | 49 | 3975 | 0 | 2 | 4 | 7 | 133.60 ms | 0.211 MB |
| b09_6x6_ngau_nhien | 6x6 | 20 | không | 82 | 31 | 14 | 859 | 0 | 6 | 7 | 7 | 19.73 ms | 0.037 MB |
| b10_6x6_ngau_nhien_T | 6x6 | 20 | 10 | 833 | 41 | 77 | 12202 | 0 | 7 | 6 | 7 | 666.36 ms | 0.495 MB |
| b11_7x7_ngau_nhien | 7x7 | 28 | không | 197 | 47 | 24 | 1808 | 0 | 12 | 8 | 8 | 41.34 ms | 0.066 MB |
| b12_7x7_ngau_nhien_T | 7x7 | 21 | 12 | 990 | 43 | 100 | 15199 | 0 | 4 | 8 | 9 | 1102.52 ms | 0.541 MB |
| b13_8x8_ngau_nhien | 8x8 | 32 | không | 177 | 53 | 102 | 2731 | 0 | 11 | 9 | 12 | 59.21 ms | 0.077 MB |
| b14_8x8_ngau_nhien_T | 8x8 | 21 | 14 | 967 | 43 | 78 | 14654 | 0 | 5 | 10 | 6 | 804.40 ms | 0.488 MB |
| b15_9x9_ngau_nhien | 9x9 | 27 | không | 226 | 53 | 25 | 3970 | 0 | 6 | 14 | 7 | 78.08 ms | 0.075 MB |
| b16_10x10_ngau_nhien | 10x10 | 29 | không | 236 | 55 | 59 | 5196 | 0 | 4 | 18 | 7 | 94.73 ms | 0.110 MB |

## Bảng 2. So sánh DPLL với hai baseline

| Bảng | Trạng thái | DPLL SAFE | DPLL MINE | DPLL chưa rõ | Luật cục bộ SAFE | Luật cục bộ MINE | Luật cục bộ chưa rõ | Duyệt đủ SAFE | Duyệt đủ MINE | Duyệt đủ chưa rõ | Số mô hình |
|---|---|---|---|---|---|---|---|---|---|---|---|
| b01_4x4_chac_chan | SAT | 0 | 3 | 0 | 0 | 3 | 0 | 0 | 3 | 0 | 1 |
| b02_4x4_chac_chan_T | SAT | 2 | 4 | 0 | 2 | 4 | 0 | 2 | 4 | 0 | 1 |
| b03_4x5_con_o_chua_biet | SAT | 0 | 4 | 6 | 0 | 4 | 6 | 0 | 4 | 6 | 64 |
| b04_4x5_chi_sat_suy_ra | SAT | 3 | 4 | 0 | 1 | 3 | 3 | 3 | 4 | 0 | 1 |
| b05_4x4_mau_thuan_co | UNSAT | 0 | 0 | 13 | 0 | 0 | 13 | 0 | 0 | 0 | 0 |
| b06_4x4_mau_thuan_T | UNSAT | 0 | 0 | 12 | 0 | 0 | 12 | 0 | 0 | 12 | 0 |
| b07_5x5_ngau_nhien | SAT | 1 | 5 | 8 | 1 | 5 | 8 | 1 | 5 | 8 | 64 |
| b08_5x5_ngau_nhien_T | SAT | 2 | 4 | 7 | 1 | 4 | 8 | 2 | 4 | 7 | 10 |
| b09_6x6_ngau_nhien | SAT | 6 | 7 | 7 | 6 | 6 | 8 | 6 | 7 | 7 | 64 |
| b10_6x6_ngau_nhien_T | SAT | 7 | 6 | 7 | 7 | 6 | 7 | 7 | 6 | 7 | 21 |
| b11_7x7_ngau_nhien | SAT | 12 | 8 | 8 | 12 | 8 | 8 | - | - | - | - |
| b12_7x7_ngau_nhien_T | SAT | 4 | 8 | 9 | 4 | 8 | 9 | - | - | - | - |
| b13_8x8_ngau_nhien | SAT | 11 | 9 | 12 | 11 | 9 | 12 | - | - | - | - |
| b14_8x8_ngau_nhien_T | SAT | 5 | 10 | 6 | 5 | 10 | 6 | - | - | - | - |
| b15_9x9_ngau_nhien | SAT | 6 | 14 | 7 | 5 | 13 | 9 | - | - | - | - |
| b16_10x10_ngau_nhien | SAT | 4 | 18 | 7 | 4 | 18 | 7 | - | - | - | - |

## Bảng 3. Kiểm chứng

| Bảng | Khớp với duyệt đủ | Khớp vị trí mìn thật | Ghi chú |
|---|---|---|---|
| b01_4x4_chac_chan | có | có | Bảng 4x4, 3 mìn, sinh từ ván chơi với seed 1. |
| b02_4x4_chac_chan_T | có | có | Bảng 4x4, 4 mìn, sinh từ ván chơi với seed 7. |
| b03_4x5_con_o_chua_biet | có | có | Bảng 4x5, 5 mìn, sinh từ ván chơi với seed 40. |
| b04_4x5_chi_sat_suy_ra | có | có | Bảng 4x5, 4 mìn, sinh từ ván chơi với seed 100. |
| b05_4x4_mau_thuan_co | có | không có tệp | Ô (0,1) ghi 1 nhưng có 2 cờ kề. |
| b06_4x4_mau_thuan_T | có | không có tệp | KB vô nghiệm, không có cách đặt mìn nào khớp các con số. |
| b07_5x5_ngau_nhien | có | có | Bảng 5x5, 6 mìn, sinh từ ván chơi với seed 78. |
| b08_5x5_ngau_nhien_T | có | có | Bảng 5x5, 7 mìn, sinh từ ván chơi với seed 4. |
| b09_6x6_ngau_nhien | có | có | Bảng 6x6, 9 mìn, sinh từ ván chơi với seed 20. |
| b10_6x6_ngau_nhien_T | có | có | Bảng 6x6, 10 mìn, sinh từ ván chơi với seed 10. |
| b11_7x7_ngau_nhien | bỏ qua | có | Bảng 7x7, 11 mìn, sinh từ ván chơi với seed 4. |
| b12_7x7_ngau_nhien_T | bỏ qua | có | Bảng 7x7, 12 mìn, sinh từ ván chơi với seed 7. |
| b13_8x8_ngau_nhien | bỏ qua | có | Bảng 8x8, 14 mìn, sinh từ ván chơi với seed 2. |
| b14_8x8_ngau_nhien_T | bỏ qua | có | Bảng 8x8, 14 mìn, sinh từ ván chơi với seed 85. |
| b15_9x9_ngau_nhien | bỏ qua | có | Bảng 9x9, 17 mìn, sinh từ ván chơi với seed 5. |
| b16_10x10_ngau_nhien | bỏ qua | có | Bảng 10x10, 20 mìn, sinh từ ván chơi với seed 11. |
