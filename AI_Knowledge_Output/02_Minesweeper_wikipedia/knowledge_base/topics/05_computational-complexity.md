---
source: Minesweeper (video game) - Wikipedia.html (mục "Computational complexity")
topics: [NP-complete, co-NP-complete, phase transition, Turing-complete, Kaye, Boolean circuit]
last_processed: 2026-12-09
---

# 05 — Độ phức tạp tính toán của Minesweeper

## Tóm tắt (Summary)

Năm **2000**, **Kaye** công bố chứng minh rằng *Minesweeper* là **NP-đầy đủ** khi xét bài toán: cho một lưới gồm các ô **đã lộ**, các ô **đã cắm cờ đúng**, và các ô **chưa biết** (nhãn của các ô đã lộ cũng được cho), hỏi có tồn tại **một cách bố trí mìn** thoả mãn luật chơi hay không. Lập luận **mang tính xây dựng** (constructive): một phương pháp chuyển **bất kỳ mạch Boolean** nào thành một lưới như vậy, **khả thi khi và chỉ khi mạch đó thoả mãn được**; việc **thuộc NP** được thiết lập bằng cách dùng **cách bố trí mìn làm chứng chỉ** (certificate).

Nếu bàn **đã được bảo đảm nhất quán**, việc giải **không được biết** là NP-đầy đủ, nhưng **đã được chứng minh là co-NP-đầy đủ**. Trong trường hợp này, Minesweeper thể hiện một **chuyển pha (phase transition) tương tự k-SAT**: khi **hơn 25% số ô là mìn**, việc giải một bàn **đòi hỏi phải đoán một tập mìn có xác suất cực nhỏ (giảm theo hàm mũ)**. Kaye cũng chứng minh **Minesweeper vô hạn là Turing-complete**.

## Nội dung chi tiết (Detailed content)

### 5.1 Phát biểu bài toán quyết định (theo nguồn)

**Đầu vào:** một lưới gồm:

| Loại ô | Ý nghĩa |
|---|---|
| **uncovered** (đã lộ) | đã mở, có nhãn số |
| **correctly flagged** (đã cắm cờ đúng) | đã đánh dấu và đánh dấu **đúng** |
| **unknown** (chưa biết) | chưa xác định |
| **nhãn của các ô đã lộ** | được cho |

**Câu hỏi:** có tồn tại **một cách bố trí mìn** sao cho **khả thi trong luật chơi** hay không?

### 5.2 Kết quả NP-đầy đủ (Kaye 2000)

| Thành phần chứng minh | Nội dung |
|---|---|
| **Tính đúng (constructive reduction)** | phương pháp chuyển nhanh **bất kỳ mạch Boolean** nào thành một lưới Minesweeper như trên, sao cho lưới **khả thi khi và chỉ khi** mạch **thoả mãn được** |
| **Thuộc NP** | dùng **cách bố trí mìn** (arrangement of mines) làm **chứng chỉ** (certificate) |
| **Kết luận** | bài toán là **NP-đầy đủ** |

> Trực giác: mỗi cổng logic (AND, OR, NOT) được mô phỏng bằng một mẫu ô Minesweeper; dây nối được mô phỏng bằng hành lang ô. (Đây là diễn giải của người biên soạn về "Boolean circuit" — nguồn chỉ nói "convert any Boolean circuit into such a grid".)

### 5.3 Trường hợp bàn đã bảo đảm nhất quán

| Khẳng định | Nội dung nguyên văn (dịch) |
|---|---|
| **Không biết** có NP-đầy đủ | "If, however, a minesweeper board is already guaranteed to be consistent, **solving it is not known to be NP-complete**" |
| **Đã chứng minh** co-NP-đầy đủ | "but it has been proven to be **co-NP-complete**" |
| **Chuyển pha** | "minesweeper exhibits a **phase transition analogous to k-SAT**" |
| **Ngưỡng** | "**when more than 25% of squares are mines**, solving a board requires **guessing an exponentially-unlikely set of mines**" |

> **Ý nghĩa thực hành:** dưới ngưỡng 25% mìn, bàn thường giải được bằng suy luận; trên ngưỡng đó, người chơi **buộc phải đoán**, và xác suất đoán đúng **giảm theo hàm mũ**.

### 5.4 Minesweeper vô hạn

- **Kaye** cũng chứng minh **Minesweeper vô hạn (infinite Minesweeper) là Turing-complete**.
- Hệ quả: một bàn Minesweeper vô hạn có thể **mô phỏng một máy Turing bất kỳ** → bài toán trên bàn vô hạn **không thể giải quyết tổng quát** (undecidable) `[đây là suy luận của người biên soạn; nguồn chỉ nêu "Turing-complete"]`.

### 5.5 Bảng tổng hợp kết quả độ phức tạp

| Bài toán | Kết quả | Trạng thái chứng minh | Năm |
|---|---|---|---|
| Cho lưới (đã lộ + cờ đúng + chưa biết + nhãn), hỏi có bố trí mìn khả thi | **NP-đầy đủ** | **đã chứng minh** | 2000 |
| Bàn **đã bảo đảm nhất quán** | **co-NP-đầy đủ** | **đã chứng minh** | — (nêu trong mục) |
| Bàn đã bảo đảm nhất quán có phải NP-đầy đủ? | **chưa biết** ("not known") | mở | — |
| Minesweeper **vô hạn** | **Turing-complete** | **đã chứng minh** | 2007 (bài báo) |
| Ngưỡng chuyển pha | **> 25% ô là mìn** | kết quả thực nghiệm/lý thuyết của bài báo 2020 | 2020 |

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị |
|---|---|
| Năm công bố chứng minh NP-đầy đủ | **2000** |
| Ngưỡng chuyển pha | **> 25%** số ô là mìn |
| Tên tác giả trong nội dung bài | **"Sadie Kaye"** (xem cảnh báo dưới) |
| Tên tác giả trong thư mục tham khảo | **"Kaye, Richard"** |
| Tạp chí | *Mathematical Intelligencer* **22**(2): 9–15, tháng 3/2000, doi:10.1007/BF03025367, ISSN 1866-7414, S2CID 122435790 |
| Bài báo co-NP | Scott, Allan; Stege, Ulrike; van Rooij, Iris (12/2011), *The Mathematical Intelligencer* **33**(4): 5–17, doi:10.1007/s00283-011-9256-x, S2CID 122506352 |
| Bài báo phase transition | Dempsey, Ross; Guinn, Charles (2020), "A Phase Transition in Minesweeper", arXiv:2008.04116 [cs.AI] |
| Bài báo Turing-complete | Kaye, Richard (31/05/2007), "Infinite versions of minesweeper are Turing complete" (PDF) |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Tên tác giả mâu thuẫn trong nguồn:** phần nội dung ghi **"Sadie Kaye"**, còn thư mục tham khảo ghi **"Kaye, Richard"**. Đây là **lỗi của nguồn** (tên riêng). KB ghi cả hai; xem [`_analysis_notes.md`](../_analysis_notes.md) mâu thuẫn M2.
2. **"NP-complete" và "co-NP-complete" áp cho hai bài toán KHÁC NHAU.** Không được gộp: bài toán thứ nhất có **lưới tuỳ ý** (kể cả không nhất quán); bài toán thứ hai giả định **bàn đã nhất quán**.
3. **"Not known to be NP-complete" ≠ "không phải NP-đầy đủ".** Đây là **câu hỏi mở**.
4. **Ngưỡng 25% là "more than"**, tức **> 25%**, không phải **≥ 25%**.
5. **"Exponentially-unlikely set of mines"** không có nghĩa "không thể giải" — chỉ nói **cần đoán** và **xác suất giảm theo hàm mũ**.
6. **Nguồn không nêu** định nghĩa hình thức của "consistent board" `[KHÔNG RÕ: nguồn dùng "guaranteed to be consistent" mà không định nghĩa]`.

## Nguồn gốc (Provenance)

- `Minesweeper (video game) - Wikipedia.html` — mục *Computational complexity* (dòng 74 của bản chuyển đổi).
- Chú thích: `[kaye00-20]` (Kaye 2000), `[21]` (Scott/Stege/van Rooij 2011), `[22]` (Dempsey & Guinn 2020, arXiv:2008.04116), `[23]` (Kaye 2007).
- Bản trích xuất thô: [`raw/wikipedia/minesweeper_video_game_wikipedia.md`](../raw/wikipedia/minesweeper_video_game_wikipedia.md).

## Chủ đề liên quan (Related)

- [01 — Luật chơi (vì sao có đoán)](01_gameplay-rules-and-objective.md)
- [04 — Thi đấu (kỷ lục bị ảnh hưởng bởi yếu tố may mắn)](04_competitive-play.md)
- [06 — Mô tả hình minh hoạ](06_visual-illustrations.md)
