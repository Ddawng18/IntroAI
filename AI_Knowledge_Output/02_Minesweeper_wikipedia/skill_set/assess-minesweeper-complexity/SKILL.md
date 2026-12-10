---
name: assess-minesweeper-complexity
description: Đánh giá độ khó tính toán của một bàn Minesweeper hoặc một bài toán dạng Minesweeper — xác định nó thuộc lớp NP-đầy đủ hay co-NP-đầy đủ, ước lượng mật độ mìn so với ngưỡng chuyển pha 25%, và kết luận có thể giải bằng suy luận hay buộc phải đoán. Kích hoạt khi cần trả lời "bài toán này khó đến đâu", khi cần thiết kế bàn có độ khó mong muốn, hoặc khi cần giải thích vì sao người chơi giỏi vẫn thua.
---

# Mục tiêu (Objective)

Phân loại một bài toán Minesweeper vào đúng lớp độ phức tạp mà nguồn đã chứng minh, **tính mật độ mìn** và so với ngưỡng **> 25%**, rồi đưa ra kết luận về khả năng giải bằng suy luận.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cần biết một biến thể/bài toán Minesweeper thuộc lớp nào.
- Cần thiết kế bàn có độ khó mong muốn (dưới/trên ngưỡng 25%).
- Cần giải thích vì sao phải đoán dù đã suy luận đúng.
- Cần phản biện một tuyên bố "Minesweeper là NP-đầy đủ" (phải hỏi: **bài toán nào**?).

**KHÔNG dùng khi:**
- Cần **giải** một bàn cụ thể — dùng `deduce-safe-cells-in-minesweeper`.
- Cần **cài đặt** game — dùng `implement-minesweeper-game`.
- Cần chứng minh lại định lý — nguồn chỉ tóm tắt, không có chứng minh đầy đủ.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Kích thước bàn (số ô) | ✔ | |
| 2 | Số mìn | ✔ | |
| 3 | Bàn **có được bảo đảm nhất quán** không | ✔ | quyết định NP vs co-NP |
| 4 | Bàn **hữu hạn hay vô hạn** | ✔ | vô hạn → Turing-complete |
| 5 | Thông tin cho trước (ô đã lộ, cờ đúng, ô chưa biết, nhãn) | ✔ | định nghĩa bài toán của Kaye |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Xác định **bài toán** trước khi nói "độ phức tạp"

Trả lời 4 câu:

1. Bàn **hữu hạn** hay **vô hạn**?
2. Bàn **được bảo đảm nhất quán** hay **có thể không nhất quán**?
3. Đầu vào có cho **nhãn của mọi ô đã lộ** không?
4. Có cho biết ô nào **đã cắm cờ đúng** không?

> Nếu không trả lời được 4 câu này, **không được** phát biểu "bài toán là NP-đầy đủ".

## Bước 2 — Tra bảng lớp độ phức tạp (theo nguồn)

| Trường hợp | Kết quả | Trạng thái |
|---|---|---|
| Lưới **hữu hạn**, cho ô đã lộ + nhãn + cờ đúng + ô chưa biết; hỏi có **bố trí mìn khả thi** | **NP-đầy đủ** | đã chứng minh (Kaye 2000) |
| Bàn **đã bảo đảm nhất quán**, hỏi giải được | **co-NP-đầy đủ** | đã chứng minh |
| Bàn đã bảo đảm nhất quán có phải **NP-đầy đủ**? | **chưa biết** (open) | — |
| **Minesweeper vô hạn** | **Turing-complete** | đã chứng minh (Kaye 2007) |

## Bước 3 — Tính mật độ mìn

1. `total_cells = rows × cols`
2. `density = mines / total_cells`
3. So với ngưỡng **> 25%** (nguồn: "when **more than 25%** of squares are mines").

> **Cẩn thận:** ngưỡng là **> 25%**, không phải **≥ 25%**. Bàn đúng 25,0% **không** thuộc trường hợp nguồn mô tả.

## Bước 4 — Diễn giải hệ quả

| Mật độ | Diễn giải theo nguồn |
|---|---|
| ≤ 25% | nguồn **không** nói phải đoán; bàn thường giải được bằng suy luận `[KHÔNG RÕ: nguồn không khẳng định "≤ 25% thì luôn suy luận được"]` |
| > 25% | "solving a board requires **guessing an exponentially-unlikely set of mines**" → **phải đoán**, xác suất giảm theo hàm mũ |

## Bước 5 — Kiểm tra với ba độ khó chuẩn

| Mức | Bàn | Mìn | Mật độ |
|---|---|---|---|
| Beginner (8×8) | 64 | 10 | **15,63%** |
| Beginner (9×9) | 81 | 10 | **12,35%** |
| Intermediate | 256 | 40 | **15,63%** |
| Expert | 480 | 99 | **20,63%** |

→ **Cả ba độ khó chuẩn đều dưới 25%.** (Phép tính của người biên soạn từ các con số của nguồn — nguồn không tự tính.)

## Bước 6 — Xuất kết luận

| Trường | Nội dung |
|---|---|
| Bài toán | phát biểu lại chính xác (hữu hạn/vô hạn, nhất quán/không) |
| Lớp độ phức tạp | NP-đầy đủ / co-NP-đầy đủ / Turing-complete / chưa biết |
| Trạng thái chứng minh | đã chứng minh / câu hỏi mở |
| Mật độ mìn | …% |
| So ngưỡng 25% | dưới / bằng / trên |
| Kết luận thực hành | suy luận được / phải đoán |
| Nguồn | Kaye 2000 / Scott-Stege-van Rooij 2011 / Dempsey-Guinn 2020 / Kaye 2007 |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc |
|---|---|
| 1 | **Luôn** nêu rõ bài toán trước khi nêu lớp độ phức tạp |
| 2 | Không nói "Minesweeper là NP-đầy đủ" mà không nêu điều kiện |
| 3 | Phân biệt "**not known** to be NP-complete" với "**không phải** NP-complete" |
| 4 | Ngưỡng là **> 25%**, không phải **≥ 25%** |
| 5 | "Exponentially-unlikely set of mines" **không** có nghĩa "không thể giải" |
| 6 | Không tự phát biểu lại chứng minh của Kaye chi tiết hơn mức nguồn — nguồn chỉ tóm tắt (constructive + Boolean circuit + certificate) |
| 7 | Ghi rõ phép tính mật độ là của người biên soạn nếu nguồn không tự tính |

# Ví dụ (input → output)

**Input:** Bàn Expert 30×16 với 99 mìn, hỏi "bàn này khó đến đâu về mặt tính toán?"

**Output:**

| Trường | Nội dung |
|---|---|
| Bài toán | Bàn hữu hạn, người chơi chỉ thấy ô đã mở; không cho trước cờ đúng |
| Lớp độ phức tạp | Bài toán quyết định tương ứng (cho ô đã lộ + cờ đúng + ô chưa biết) là **NP-đầy đủ**; nếu bàn được bảo đảm nhất quán → **co-NP-đầy đủ** |
| Trạng thái | đã chứng minh (Kaye 2000; Scott et al. 2011) |
| Mật độ | 99 / 480 = **20,63%** |
| So ngưỡng | **dưới** 25% |
| Kết luận thực hành | Về lý thuyết vẫn có thể phải đoán ở một số thế cờ cục bộ, nhưng nguồn chỉ nêu ngưỡng toàn cục > 25% cho hiện tượng "phải đoán hàng loạt" |
| Nguồn | raw dòng 74 |

**Ví dụ 2 (bàn mật độ cao):** 10×10 với 30 mìn → `30/100 = 30% > 25%` → theo nguồn: "solving a board requires guessing an exponentially-unlikely set of mines" → **phải đoán**.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Nói "Minesweeper là NP-đầy đủ" không kèm điều kiện | Nêu rõ bài toán (Bước 1) |
| 2 | Gộp NP-đầy đủ và co-NP-đầy đủ | Là **hai bài toán khác nhau** |
| 3 | Đọc "not known to be NP-complete" thành "không phải NP-đầy đủ" | Đó là **câu hỏi mở** |
| 4 | Dùng "≥ 25%" | Nguồn: "**more than** 25%" |
| 5 | Nói "trên 25% là không giải được" | Nguồn: chỉ nói phải **đoán** |
| 6 | Quên trường hợp vô hạn → Turing-complete | Kiểm tra Bước 1 câu 1 |
| 7 | Tự mô tả chi tiết chứng minh Kaye | Nguồn chỉ có 3 ý: constructive, Boolean circuit, certificate |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Bảng kết luận có đủ 7 trường của Bước 6.
- [ ] Bài toán được phát biểu rõ trước khi nêu lớp.
- [ ] Mật độ tính đúng và so đúng ngưỡng **>** 25%.
- [ ] Phân biệt rõ NP-đầy đủ / co-NP-đầy đủ / chưa biết / Turing-complete.
- [ ] Không có tuyên bố vượt quá nội dung nguồn (đặc biệt về chứng minh).
- [ ] Phép tính của người biên soạn được đánh dấu.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/05_computational-complexity.md`](../../knowledge_base/topics/05_computational-complexity.md) — toàn bộ phần độ phức tạp
- [`../knowledge_base/topics/01_gameplay-rules-and-objective.md`](../../knowledge_base/topics/01_gameplay-rules-and-objective.md) — tham số độ khó
- [`../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — mục 2 và 5
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — NP-complete, co-NP-complete, phase transition, Turing-complete
- [`../knowledge_base/_analysis_notes.md`](../../knowledge_base/_analysis_notes.md) — mâu thuẫn M2 (tên tác giả)

# Nguồn gốc (Provenance)

- `Minesweeper (video game) - Wikipedia.html`, mục *Computational complexity* (raw dòng 74), mục *Objective and strategy* (raw dòng 26, cho tham số độ khó).
- Bản trích xuất thô: [`../knowledge_base/raw/wikipedia/minesweeper_video_game_wikipedia.md`](../../knowledge_base/raw/wikipedia/minesweeper_video_game_wikipedia.md).
