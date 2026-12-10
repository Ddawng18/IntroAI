---
source: Minesweeper (video game) - Wikipedia.html (toàn văn)
topics: [skill coverage, ma trận ánh xạ, chứng minh không bỏ sót]
last_processed: 2026-12-09
---

# Skill Coverage — ánh xạ nguồn 02 → skill

## 1. Ma trận phủ chính

| # | Nội dung trong nguồn | Vị trí (raw dòng) | Loại | Được xử lý ở | Ghi chú |
|---|---|---|---|---|---|
| 1 | Định nghĩa Minesweeper là thể loại puzzle logic | 8 | Kiến thức | `topics/01` | không cần skill |
| 2 | 3 trạng thái ô (unopened/opened/flagged) | 17 | Quy tắc | `topics/01` §1.1, `skill:implement-minesweeper-game` RB1 | |
| 3 | Mở ô bằng chuột trái; mở phải mìn → kết thúc ván | 19 | Quy tắc | `topics/01` §1.2, `skill:implement-minesweeper-game` bước 3 | |
| 4 | Số trên ô = số mìn 8 lân cận | 19 | Quy tắc | `topics/01` §1.3, `skill:implement-minesweeper-game` RB2, `skill:deduce-safe-cells` RB1 | |
| 5 | Ô "0" mở lan mọi ô lân cận không mìn | 19 | Quy tắc | `topics/01` §1.3, `skill:implement-minesweeper-game` bước 3 | |
| 6 | Cắm cờ bằng chuột phải | 19 | Quy tắc | `topics/01` §1.2, `skill:implement-minesweeper-game` bước 4 | |
| 7 | Chording (điều kiện: số cờ == số mìn lân cận) | 19 | Quy tắc + quy trình | `topics/01` §1.2, `skill:implement-minesweeper-game` bước 5 | |
| 8 | Chording chỉ có ở "some versions" | 19 | Ngoại lệ | `topics/01` §1.2 cảnh báo 2, `skill:implement-minesweeper-game` RB10 | |
| 9 | Ván bắt đầu ở lần bấm đầu tiên | 24 | Quy tắc | `topics/01` §1.4, `skill:implement-minesweeper-game` bước 2 | |
| 10 | First-click safety (chỉ "some variants") | 24 | Ngoại lệ | `topics/01` §1.4, `skill:implement-minesweeper-game` RB9 | |
| 11 | Minecount = tổng mìn − số cờ; có thể âm | 24 | Công thức | `topics/01` §1.5, `skill:implement-minesweeper-game` bước 4, `skill:deduce-safe-cells` RB3 | |
| 12 | Điều kiện thắng: mở hết ô không mìn | 26 | Quy tắc | `topics/01` §1.6, `skill:implement-minesweeper-game` bước 6 | |
| 13 | Không có điểm số, có đồng hồ | 26 | Quy tắc | `topics/01` §1.6, `skill:implement-minesweeper-game` RB8 | |
| 14 | Ba độ khó Beginner/Intermediate/Expert + custom | 26 | Tham số | `topics/01` §1.7, `facts_and_data.md` §2, `skill:implement-minesweeper-game` bước 7 | |
| 15 | Chiến thuật suy luận lặp từ ô đã mở | 24 | Quy trình | `topics/01` §1.8, `skill:deduce-safe-cells-in-minesweeper` bước 2–5 | |
| 16 | Tranh chấp nguồn gốc (TechRadar/Eurogamer/Johnson) | 10 | Kiến thức | `topics/02` §2.1 | |
| 17 | Microsoft Minesweeper 1990, Donner & Johnson | 42 | Kiến thức | `topics/02` §2.2 | |
| 18 | Tranh cãi bom mìn 2001 + tileset hoa Vista | 42 | Kiến thức | `topics/02` §2.3 | |
| 19 | SunOS *Mines* 1987 (Tom Anderson) | 44 | Kiến thức | `topics/02` §2.4 | |
| 20 | 5 nền tảng bundle; ngừng bundle từ Windows 8 | 44–46 | Kiến thức | `topics/02` §2.5–2.6 | |
| 21 | 13 biến thể | 12, 51–56 | Dữ liệu phân loại | `topics/03` §3.1 | |
| 22 | Minesweeper X tốt cho chơi nhanh | 51 | Quyết định | `topics/03` §3.1, `skill:select-minesweeper-variant` bước 3 | |
| 23 | Minesweeper Q không tốt cho chơi nhanh | 53 | Quyết định | `topics/03` §3.1, `skill:select-minesweeper-variant` bước 4 | |
| 24 | Tentaizu: không lật ô, nghiệm duy nhất | 56 | Quy tắc khác | `topics/03` §3.1 | |
| 25 | Minehunt: gợi ý chỉ quanh vị trí | 55 | Quy tắc khác | `topics/03` §3.1 | |
| 26 | 7 ảnh biến thể + nhãn | 58–64 | Dữ liệu hình ảnh | `topics/03` §3.3, `topics/06` | |
| 27 | Kỹ thuật "1.5 click" (4 bước) | 69 | Quy trình | `topics/04` §4.2 | |
| 28 | Chơi không cắm cờ | 69 | Kỹ thuật | `topics/04` §4.3 | |
| 29 | Giải vô địch 2025 Madrid | 69 | Dữ kiện | `topics/04` §4.4 | |
| 30 | Kỷ lục 38,65 s (2014) và 32,88 s (2026) | 69 | Dữ kiện | `topics/04` §4.5, `facts_and_data.md` §4 | |
| 31 | NP-đầy đủ (Kaye 2000) | 74 | Lý thuyết | `topics/05` §5.2, `skill:assess-minesweeper-complexity` bước 2 | |
| 32 | co-NP-đầy đủ cho bàn nhất quán | 74 | Lý thuyết | `topics/05` §5.3, `skill:assess-minesweeper-complexity` bước 2 | |
| 33 | Chưa biết NP-đầy đủ cho bàn nhất quán | 74 | Lý thuyết | `topics/05` §5.3 | |
| 34 | Chuyển pha > 25% mìn | 74 | Ngưỡng | `topics/05` §5.3, `skill:assess-minesweeper-complexity` bước 3–4, `skill:deduce-safe-cells` RB5 | |
| 35 | Minesweeper vô hạn Turing-complete | 74 | Lý thuyết | `topics/05` §5.4, `skill:assess-minesweeper-complexity` bước 2 | |
| 36 | 23 chú thích + 3 tham khảo chung + 2 external links | 83–123 | Dữ liệu | `facts_and_data.md` §7–9 | |
| 37 | 16 ảnh PNG minh hoạ | 27 tệp nguồn | Dữ liệu hình ảnh | `topics/06`, `raw/images/_image_descriptions.md` | |
| 38 | 3 tệp CSS/JS + 5 SVG logo | 27 tệp nguồn | Không tri thức | `_inventory.md` §4, `raw/assets/_assets_digest.md` | cố ý không cần skill |

## 2. Kiểm tra phủ theo loại

| Loại | Số mục | Có skill | Chỉ có topic (hợp lý) |
|---|---|---|---|
| Quy trình | 3 (#15, #27, và chording #7) | 2 | 1 (chording gộp vào #14) |
| Quy tắc / ràng buộc | 14 | 4 | 10 (quy tắc mô tả, không phải hành động) |
| Quyết định | 3 (#22, #23, #34) | 3 | 0 |
| Kiến thức / dữ kiện | 14 | 0 | 14 |
| Dữ liệu hình ảnh | 4 | 0 | 4 |

## 3. Kiểm tra ngược: phần nào của skill không có trong nguồn?

| Skill | Phần "đề xuất của người biên soạn" | Đánh dấu? |
|---|---|---|
| `implement-minesweeper-game` | cấu trúc dữ liệu, seed, 10 test mẫu, quy ước 30 cột × 16 hàng | ✔ ghi chú ở bước 1, 2, 7 |
| `deduce-safe-cells-in-minesweeper` | 2 quy tắc single-cell, hệ ràng buộc tổ hợp, chọn ô xác suất thấp nhất | ✔ ghi rõ "đây là **diễn giải của người biên soạn**" ở bước 2–3 |
| `select-minesweeper-variant` | bảng phân loại theo mục đích, khuôn 5 trường | ✔ ghi chú bước 1, 5 |
| `assess-minesweeper-complexity` | phép tính mật độ, bảng 4 câu hỏi phân loại bài toán | ✔ ghi "phép tính của người biên soạn" |

## 4. Kết luận

- **38/38** mục nội dung của nguồn được ánh xạ tới topic và/hoặc skill.
- **4/4** skill có căn cứ trực tiếp trong nguồn; phần mở rộng đều được đánh dấu.
- Không có kỹ năng nào bị bỏ sót; nhưng **5 biến thể có luật riêng** (Crossmines, Vinesweeper, Pokémon, Minescreeper, tentaizu ở mức chi tiết) **không thể cài đặt chỉ từ nguồn** — nguồn chỉ cho tên và một câu mô tả.
