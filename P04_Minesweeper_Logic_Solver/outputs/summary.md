# Bảng số liệu thí nghiệm (sinh tự động)

- Số bàn: **16** (SAT: 13, UNSAT: 3, TIMEOUT: 0)
- Tổng số ô chưa mở: **269**
- DPLL kết luận đúng: **164** ô, kết luận sai: **0**
- Luật cục bộ kết luận: **152** ô, kết luận sai: **0**
- Trên 3 bàn mâu thuẫn: DPLL đưa ra **0** kết luận, luật cục bộ đưa ra **5** kết luận
- Tổng SAT calls: **280**, thời gian trung vị **6.0 ms**, cực đại **9771.4 ms**
- RAM đỉnh lớn nhất: **31.5 MB**

## 1. Kết quả từng bàn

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

## 2. Kích thước cơ sở tri thức

| Bàn | Biến | Mệnh đề | Biến phụ | Ô chưa mở |
|---|---|---|---|---|
| b01_4x4_chac_chan | 16 | 27 | 0 | 3 |
| b02_3x2_mau_1_2_1 | 6 | 15 | 0 | 3 |
| b03_4x4_vung_0_khong_T | 16 | 25 | 0 | 2 |
| b04_4x4_vung_0_co_T_mau_thuan | 16 | 27 | 0 | 2 |
| b05_2x2_co_F_mau_thuan | 4 | 5 | 0 | 1 |
| b06_2x2_so_mau_thuan | 4 | 8 | 0 | 2 |
| b07_4x4_ngau_nhien | 16 | 95 | 0 | 8 |
| b08_5x5_ngau_nhien | 115 | 226 | 90 | 10 |
| b09_6x6_ngau_nhien | 36 | 157 | 0 | 8 |
| b10_7x7_ngau_nhien | 511 | 1037 | 462 | 22 |
| b11_8x8_ngau_nhien | 616 | 1278 | 552 | 24 |
| b12_9x9_ngau_nhien | 1721 | 3478 | 1640 | 41 |
| b13_10x10_ngau_nhien | 1222 | 2521 | 1122 | 34 |
| b14_10x10_co_co_F | 520 | 1044 | 420 | 21 |
| b15_9x9_T_giup_suy_luan | 587 | 1182 | 506 | 23 |
| b16_10x10_nhieu_o_chua_mo | 4260 | 8522 | 4160 | 65 |

## 3. Kiểm chứng tính đúng đắn (soundness)

| Phương pháp | Số ô kết luận | Kết luận sai | Kết luận trên bàn mâu thuẫn |
|---|---|---|---|
| dpll_T | 164 | 0 | 0 |
| dpll_noT | 160 | 0 | 2 |
| local_T | 152 | 0 | 5 |
| local_noT | 145 | 0 | 4 |
| exhaustive | 147 | 0 | 0 |

## 4. DPLL so với backtracking đầy đủ

| Bàn | Ô chưa mở | Số nghiệm | DPLL (ms) | Vét cạn (ms) | Tỉ lệ | Kết luận khớp |
|---|---|---|---|---|---|---|
| b01_4x4_chac_chan | 3 | 1 nghiệm | 2.54 | 0.53 | 4.77× | có |
| b02_3x2_mau_1_2_1 | 3 | 1 nghiệm | 0.86 | 0.48 | 1.79× | có |
| b03_4x4_vung_0_khong_T | 2 | 1 nghiệm | 1.53 | 0.61 | 2.52× | có |
| b04_4x4_vung_0_co_T_mau_thuan | 2 | 0 nghiệm (mâu thuẫn) | 1.31 | 0.67 | — | — |
| b05_2x2_co_F_mau_thuan | 1 | 0 nghiệm (mâu thuẫn) | 0.79 | 0.45 | — | — |
| b06_2x2_so_mau_thuan | 2 | 0 nghiệm (mâu thuẫn) | 0.57 | 0.40 | — | — |
| b07_4x4_ngau_nhien | 8 | 1 nghiệm | 2.91 | 0.50 | 5.85× | có |
| b08_5x5_ngau_nhien | 10 | 3 nghiệm | 6.46 | 0.66 | 9.79× | có |
| b09_6x6_ngau_nhien | 8 | 1 nghiệm | 5.60 | 0.61 | 9.20× | có |
| b10_7x7_ngau_nhien | 22 | 9 nghiệm | 60.65 | 1.05 | 57.82× | có |
| b11_8x8_ngau_nhien | 24 | 4 nghiệm | 97.60 | 1.58 | 61.68× | có |
| b12_9x9_ngau_nhien | 41 | 1330 nghiệm | 722.08 | 82.96 | 8.70× | có |
| b13_10x10_ngau_nhien | 34 | 12 nghiệm | 265.46 | 2.42 | 109.51× | có |
| b14_10x10_co_co_F | 21 | 3 nghiệm | 70.64 | 2.07 | 34.09× | có |
| b15_9x9_T_giup_suy_luan | 23 | 1 nghiệm | 82.20 | 1.23 | 66.98× | có |

## 5. Khôi phục thí nghiệm

```bash
python tools/run_experiments.py
```
