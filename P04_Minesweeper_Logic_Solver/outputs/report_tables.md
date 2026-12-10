# Bảng dùng cho Report.pdf

## Bảng 1 — Kết quả từng bàn

| Bàn | Kích thước | T | Ô chưa mở | DPLL SAT/MINE/UNK | Luật cục bộ SAFE/MINE/UNK | SAT calls | Branches | Thời gian (ms) | RAM đỉnh (MB) |
|---|---|---|---|---|---|---|---|---|---|
| b01_4x4_chac_chan | 4×4 | 3 | 3 | 0/3/0 | 0/3/0 | 4 | 0 | 2.54 | 24.7 |
| b02_3x2_mau_1_2_1 | 2×3 | 2 | 3 | 1/2/0 | 0/0/3 | 4 | 2 | 0.86 | 24.7 |
| b03_4x4_vung_0_khong_T | 4×4 | ? | 2 | 2/0/0 | 2/0/0 | 3 | 0 | 1.53 | 24.7 |
| b04_4x4_vung_0_co_T_mau_thuan | 4×4 | 1 | 2 | 0/0/2 | 2/0/0 | 1 | 0 | 1.31 | 24.7 |
| b05_2x2_co_F_mau_thuan | 2×2 | 2 | 1 | 0/0/1 | 1/0/0 | 1 | 0 | 0.79 | 24.7 |
| b06_2x2_so_mau_thuan | 2×2 | 1 | 2 | 0/0/2 | 0/2/0 | 1 | 0 | 0.57 | 24.7 |
| b07_4x4_ngau_nhien | 4×4 | 2 | 8 | 6/2/0 | 6/2/0 | 9 | 0 | 2.91 | 24.7 |
| b08_5x5_ngau_nhien | 5×5 | 4 | 10 | 4/3/3 | 4/3/3 | 11 | 2 | 6.46 | 24.8 |
| b09_6x6_ngau_nhien | 6×6 | 5 | 8 | 3/5/0 | 3/5/0 | 9 | 0 | 5.60 | 24.8 |
| b10_7x7_ngau_nhien | 7×7 | 7 | 22 | 7/6/9 | 7/6/9 | 23 | 2 | 60.65 | 25.3 |
| b11_8x8_ngau_nhien | 8×8 | 10 | 24 | 10/8/6 | 5/6/13 | 25 | 13 | 97.60 | 25.8 |
| b12_9x9_ngau_nhien | 9×9 | 12 | 41 | 11/9/21 | 11/9/21 | 42 | 48 | 722.08 | 27.6 |
| b13_10x10_ngau_nhien | 10×10 | 15 | 34 | 13/13/8 | 13/13/8 | 35 | 11 | 265.46 | 27.5 |
| b14_10x10_co_co_F | 10×10 | 18 | 21 | 3/13/5 | 2/13/6 | 22 | 4 | 70.64 | 26.8 |
| b15_9x9_T_giup_suy_luan | 9×9 | 12 | 23 | 11/12/0 | 11/12/0 | 24 | 0 | 82.20 | 26.8 |
| b16_10x10_nhieu_o_chua_mo | 10×10 | 15 | 65 | 9/8/48 | 5/6/54 | 66 | 2215 | 9771.41 | 31.5 |

## Bảng 2 — Soundness

| Phương pháp | Số ô kết luận | Kết luận sai | Kết luận trên bàn mâu thuẫn |
|---|---|---|---|
| dpll_T | 164 | 0 | 0 |
| dpll_noT | 160 | 0 | 2 |
| local_T | 152 | 0 | 5 |
| local_noT | 145 | 0 | 4 |
| exhaustive | 147 | 0 | 0 |

## Bảng 3 — DPLL so với vét cạn

| Bàn | Ô chưa mở | Số nghiệm | DPLL (ms) | Vét cạn (ms) | Hoàn tất | Kết luận khớp |
|---|---|---|---|---|---|---|
| b01_4x4_chac_chan | 3 | 1 nghiệm | 2.5 | 0.5 | có | có |
| b02_3x2_mau_1_2_1 | 3 | 1 nghiệm | 0.9 | 0.5 | có | có |
| b03_4x4_vung_0_khong_T | 2 | 1 nghiệm | 1.5 | 0.6 | có | có |
| b04_4x4_vung_0_co_T_mau_thuan | 2 | 0 nghiệm (mâu thuẫn) | 1.3 | 0.7 | có (0 nghiệm) | KHÔNG |
| b05_2x2_co_F_mau_thuan | 1 | 0 nghiệm (mâu thuẫn) | 0.8 | 0.5 | có (0 nghiệm) | KHÔNG |
| b06_2x2_so_mau_thuan | 2 | 0 nghiệm (mâu thuẫn) | 0.6 | 0.4 | có (0 nghiệm) | KHÔNG |
| b07_4x4_ngau_nhien | 8 | 1 nghiệm | 2.9 | 0.5 | có | có |
| b08_5x5_ngau_nhien | 10 | 3 nghiệm | 6.5 | 0.7 | có | có |
| b09_6x6_ngau_nhien | 8 | 1 nghiệm | 5.6 | 0.6 | có | có |
| b10_7x7_ngau_nhien | 22 | 9 nghiệm | 60.7 | 1.0 | có | có |
| b11_8x8_ngau_nhien | 24 | 4 nghiệm | 97.6 | 1.6 | có | có |
| b12_9x9_ngau_nhien | 41 | 1330 nghiệm | 722.1 | 83.0 | có | có |
| b13_10x10_ngau_nhien | 34 | 12 nghiệm | 265.5 | 2.4 | có | có |
| b14_10x10_co_co_F | 21 | 3 nghiệm | 70.6 | 2.1 | có | có |
| b15_9x9_T_giup_suy_luan | 23 | 1 nghiệm | 82.2 | 1.2 | có | có |
| b16_10x10_nhieu_o_chua_mo | 65 | vượt giới hạn số nghiệm/nút | 9771.4 | 22812.7 | không | — |

## Bảng 4 — Ablation

| Cấu hình | Ô kết luận | SAT calls | Branches | Propagations | Thời gian (ms) |
|---|---|---|---|---|---|
| mặc định (T, pure, static) | 101 | 137 | 23 | 14779 | 414.16 |
| tắt pure literal | 101 | 137 | 18 | 15930 | 418.39 |
| không dùng T | 97 | 139 | 14 | 1965 | 53.00 |
| heuristic jw (động) | 101 | 137 | 28 | 14788 | 451.95 |
| heuristic first | 101 | 137 | 23 | 14820 | 449.25 |

## Bảng 5 — Minh hoạ TIMEOUT

| Bàn | Ngân sách | Trạng thái | SAFE | MINE | UNKNOWN | Thời gian (ms) |
|---|---|---|---|---|---|---|
| b16_10x10_nhieu_o_chua_mo | 5 s | TIMEOUT | 0 | 0 | 65 | 5084 |
