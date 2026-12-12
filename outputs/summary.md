# Tổng hợp kết quả thực nghiệm

Sinh bởi `tools/run_experiments.py`. Mọi thời gian tính bằng mili giây, bộ nhớ đỉnh đo bằng tracemalloc.

## Bảng 1. Kết quả DPLL trên từng bảng

| Bảng | Kích thước | Ô chưa biết | Tổng mìn | Mệnh đề | SAT calls | Quyết định | Lan truyền | Quay lui | SAFE | MINE | Chưa rõ | Thời gian | Bộ nhớ đỉnh |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| b01_4x4_chac_chan | 4x4 | 3 | không | 27 | 7 | 0 | 112 | 0 | 0 | 3 | 0 | 1.58 ms | 0.019 MB |
| b02_4x4_chac_chan_T | 4x4 | 6 | 4 | 100 | 13 | 0 | 432 | 0 | 2 | 4 | 0 | 3.58 ms | 0.042 MB |
| b03_4x5_con_o_chua_biet | 4x5 | 10 | không | 18 | 21 | 0 | 306 | 0 | 0 | 4 | 6 | 2.48 ms | 0.017 MB |
| b04_4x5_chi_sat_suy_ra | 4x5 | 7 | không | 60 | 15 | 5 | 285 | 0 | 3 | 4 | 0 | 2.83 ms | 0.021 MB |
| b05_4x4_mau_thuan_co | 4x4 | 13 | không | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 0.12 ms | 0.004 MB |
| b06_4x4_mau_thuan_T | 4x4 | 12 | 0 | 28 | 1 | 0 | 6 | 0 | 0 | 0 | 12 | 0.38 ms | 0.009 MB |
| b07_5x5_ngau_nhien | 5x5 | 14 | không | 88 | 29 | 19 | 588 | 0 | 1 | 5 | 8 | 7.64 ms | 0.043 MB |
| b08_5x5_ngau_nhien_T | 5x5 | 13 | 7 | 394 | 27 | 49 | 3975 | 0 | 2 | 4 | 7 | 58.18 ms | 0.201 MB |
| b09_6x6_ngau_nhien | 6x6 | 20 | không | 82 | 41 | 24 | 1179 | 0 | 6 | 7 | 7 | 9.58 ms | 0.036 MB |
| b10_6x6_ngau_nhien_T | 6x6 | 20 | 10 | 833 | 41 | 77 | 12202 | 0 | 7 | 6 | 7 | 291.63 ms | 0.464 MB |
| b11_7x7_ngau_nhien | 7x7 | 28 | không | 197 | 57 | 34 | 2258 | 0 | 12 | 8 | 8 | 21.12 ms | 0.067 MB |
| b12_7x7_ngau_nhien_T | 7x7 | 21 | 12 | 990 | 43 | 100 | 15199 | 0 | 4 | 8 | 9 | 575.78 ms | 0.509 MB |
| b13_8x8_ngau_nhien | 8x8 | 32 | không | 177 | 65 | 150 | 3439 | 0 | 11 | 9 | 12 | 31.39 ms | 0.077 MB |
| b14_8x8_ngau_nhien_T | 8x8 | 21 | 14 | 967 | 43 | 78 | 14654 | 0 | 5 | 10 | 6 | 530.47 ms | 0.457 MB |
| b15_9x9_ngau_nhien | 9x9 | 27 | không | 226 | 55 | 27 | 4132 | 0 | 6 | 14 | 7 | 92.12 ms | 0.068 MB |
| b16_10x10_ngau_nhien | 10x10 | 29 | không | 236 | 59 | 67 | 5592 | 0 | 4 | 18 | 7 | 121.99 ms | 0.103 MB |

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
