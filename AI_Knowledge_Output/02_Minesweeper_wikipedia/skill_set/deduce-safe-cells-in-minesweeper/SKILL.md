---
name: deduce-safe-cells-in-minesweeper
description: Suy luận trên một bàn Minesweeper đang chơi để xác định ô nào chắc chắn an toàn, ô nào chắc chắn có mìn, và khi nào buộc phải đoán — dựa trên nguyên tắc "dùng thông tin từ các ô đã mở để suy ra ô an toàn" của nguồn. Kích hoạt khi cần giải một bàn Minesweeper, khi cần kiểm tra một nước đi có an toàn không, hoặc khi cần viết bộ giải tự động.
---

# Mục tiêu (Objective)

Từ trạng thái bàn hiện tại (ô đã mở + nhãn số + ô đã cắm cờ), đưa ra **danh sách ô chắc chắn an toàn**, **danh sách ô chắc chắn có mìn**, và **kết luận có buộc phải đoán hay không** — mỗi kết luận đều chỉ ra **ô nào, số nào** làm căn cứ.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cần chơi/giải một bàn Minesweeper bất kỳ.
- Cần kiểm tra một nước đi trước khi bấm (tránh thua).
- Cần viết bot giải Minesweeper.

**KHÔNG dùng khi:**
- Cần **cài đặt** game (sinh bàn, hiển thị) — dùng `implement-minesweeper-game`.
- Cần **đánh giá độ khó tính toán** của bàn — dùng `assess-minesweeper-complexity`.
- Bàn không cho biết `minecount` và không có ô nào đã mở — không có thông tin để suy luận; phải mở ô đầu (xem điều kiện first-click safety của nguồn).

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Kích thước bàn (cột × hàng) | ✔ | |
| 2 | Toạ độ + nhãn số của mọi ô **đã mở** | ✔ | nhãn ∈ 0..8 |
| 3 | Danh sách ô **đã cắm cờ** | ✔ | có thể rỗng |
| 4 | `minecount` hiện tại | ✔ | = tổng mìn − số cờ |
| 5 | Tổng số mìn | ✔ | để kiểm tra nhất quán |
| 6 | Ô nào là "biên" (giáp ít nhất một ô chưa mở) | ✖ | tự tính được |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Kiểm tra tính nhất quán của đầu vào

1. Mọi nhãn số phải **≤ số ô lân cận chưa mở + số ô lân cận đã cắm cờ**.
2. Nếu một ô đã mở có nhãn `n` mà số ô **cờ + chưa mở** lân cận `< n` → **dữ liệu đầu vào sai**, dừng và báo lỗi. Không suy luận tiếp trên dữ liệu vô lý.
3. `minecount` có thể **âm** — nếu âm, nghĩa là đã cắm **quá nhiều** cờ, nên gỡ bớt trước khi suy luận.

## Bước 2 — Suy luận cơ bản (single-cell rules)

Với mỗi ô đã mở có nhãn `n`:
1. Đếm `f` = số ô lân cận **đã cắm cờ**.
2. Đếm `u` = số ô lân cận **chưa mở và chưa cờ**.
3. Nếu `f == n` → **mọi ô trong `u` đều an toàn** (vì đã đủ mìn). → Thêm vào danh sách *SAFE*.
4. Nếu `f + u == n` → **mọi ô trong `u` đều là mìn** (vì cần thêm đúng `u` mìn). → Thêm vào danh sách *MINE*.

> Đây là **hai quy tắc duy nhất** mà nguồn ngầm định qua câu "uses information given from the opened cells to deduce further cells that are safe to open". Nguồn **không** phát biểu hai quy tắc này tường minh; đây là **diễn giải của người biên soạn** từ định nghĩa "số trên ô = số mìn lân cận".

## Bước 3 — Suy luận theo ràng buộc tổ hợp (constraint reasoning)

1. Lập hệ ràng buộc: mỗi ô đã mở có nhãn `n` sinh một phương trình
   `Σ(mine_j for j ∈ lân cận chưa xác định) = n − f`.
2. Mỗi biến `mine_j ∈ {0, 1}`.
3. Tìm các biến **buộc phải bằng 1** trên **mọi** nghiệm của hệ → *MINE*.
4. Tìm các biến **buộc phải bằng 0** trên **mọi** nghiệm → *SAFE*.
5. Có thể dùng: liệt kê vét cạn nếu số biến chưa xác định ≤ ~20; hoặc hợp nhất các ràng buộc có cùng tập biến (subset rule).

## Bước 4 — Dùng minecount toàn cục

1. Nếu `minecount == 0` → **mọi ô chưa mở còn lại đều an toàn**.
2. Nếu `minecount ==` số ô chưa mở còn lại → **mọi ô đó đều là mìn**.
3. Nếu số ô *SAFE* đã tìm được lớn hơn `minecount` ở một vùng tách biệt → mâu thuẫn, xem lại bước 1.

## Bước 5 — Lan truyền (iterate)

1. Sau khi xác định thêm *MINE*, **cắm cờ** các ô đó (tăng `f`).
2. Sau khi xác định thêm *SAFE*, **mở** các ô đó (nếu là ô "0" thì mở lan).
3. **Quay lại Bước 2** và lặp cho tới khi không còn suy ra được gì mới.
4. Nguồn mô tả đúng vòng lặp này: "iteratively gaining more information to solve the board".

## Bước 6 — Kết luận về việc buộc phải đoán

1. Nếu còn ô chưa mở và **không** suy ra được SAFE/MINE nào → **buộc phải đoán**.
2. **Đối chiếu với ngưỡng của nguồn:** nếu **hơn 25% số ô là mìn**, nguồn nói việc giải **đòi hỏi đoán một tập mìn có xác suất cực nhỏ** → trong trường hợp này **đoán là bình thường**, không phải lỗi suy luận.
3. Nếu có thể đoán, chọn ô có **xác suất mìn thấp nhất** (đếm trên các nghiệm hợp lệ, chia đều).
4. Ghi rõ: "Bước này phải đoán; xác suất an toàn ước lượng = …".

## Bước 7 — Xuất kết quả

Xuất bảng:

| Ô | Kết luận | Căn cứ |
|---|---|---|
| (r, c) | SAFE | ô (r−1,c) nhãn 2, đã có 2 cờ lân cận |
| (r, c) | MINE | ô (r+1,c) nhãn 3, chỉ còn 3 ô chưa mở lân cận |

Kèm: danh sách nước đi **an toàn** (nên bấm), danh sách **cờ nên đặt**, và cờ `must_guess` nếu phải đoán.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Số trên ô = số mìn trong **8 ô** lân cận (dọc, ngang, chéo) | nguồn mục Gameplay |
| 2 | Chỉ suy luận trên **ô đã mở**; **không** dùng thông tin bí mật (vị trí mìn thật) | đây là trò chơi thông tin không đầy đủ |
| 3 | `minecount = tổng mìn − số cờ`; **có thể âm** | nguồn |
| 4 | Thắng khi **mọi ô không mìn đã mở** — không cần cắm cờ hết | nguồn |
| 5 | Khi suy luận bế tắc và mật độ mìn **> 25%**, việc đoán là **được dự đoán bởi lý thuyết**, không phải lỗi | nguồn mục Computational complexity |
| 6 | Không khẳng định một ô là SAFE nếu chỉ "có khả năng" an toàn | yêu cầu âm thanh (soundness) |
| 7 | Nếu đầu vào mâu thuẫn, **dừng** thay vì suy ra kết quả vô nghĩa | yêu cầu đúng đắn |

# Ví dụ (input → output)

**Input:**
```text
Bàn 5×5, tổng 5 mìn.
Đã mở: (1,1)=1, (1,2)=1, (2,1)=1
Đã cắm cờ: (0,0)
Chưa mở: các ô còn lại
minecount = 4
```

**Bước 2:**
- Ô (1,1) nhãn 1: lân cận chưa xác định gồm (0,0) [đã cờ] , (0,1), (0,2), (1,0), (2,0), (2,1) đã mở? … Giả sử `f = 1` (ô (0,0)), `u = 0` còn lại sau khi loại các ô đã mở → `f == n` → các ô `u` an toàn.

**Output (dạng bảng):**

| Ô | Kết luận | Căn cứ |
|---|---|---|
| (0,1) | SAFE | (1,1) nhãn 1, đã có 1 cờ lân cận tại (0,0) |
| (0,2) | SAFE | (1,1) nhãn 1, đã có 1 cờ lân cận |
| (1,0) | SAFE | (1,1) nhãn 1, đã có 1 cờ lân cận |

`must_guess = false`.

**Ví dụ buộc đoán:**
```text
Bàn 30×16, 99 mìn (Expert) → mật độ 20,6% < 25%.
Nếu mật độ > 25% (ví dụ bàn custom 10×10 với 30 mìn = 30%):
→ nguồn: "when more than 25% of squares are mines, solving a board requires
   guessing an exponentially-unlikely set of mines"
→ kết luận: phải đoán; chọn ô có xác suất mìn thấp nhất.
```

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Suy luận trên dữ liệu mâu thuẫn | Chạy bước 1 trước; dừng nếu nhãn không khả thi |
| 2 | Quên đếm ô đã cắm cờ là "đã biết mìn" | `f` phải tính cả ô FLAGGED |
| 3 | Cho rằng ô "0" chỉ mở 1 lớp | Mở lan toàn bộ vùng liên thông |
| 4 | Kết luận SAFE khi chỉ "có thể" an toàn | Chỉ kết luận khi **mọi** nghiệm đều cho giá trị đó |
| 5 | Clamp minecount về 0 | Cho phép âm để phát hiện đặt cờ sai |
| 6 | Dừng khi bế tắc mà không nói "phải đoán" | Luôn xuất cờ `must_guess` |
| 7 | Không lan truyền sau khi suy ra mìn mới | Quay lại bước 2 cho tới khi hội tụ |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Mọi ô kết luận **SAFE** thực sự không có mìn trong bàn thật (kiểm chứng bằng bàn đã biết đáp án).
- [ ] Mọi ô kết luận **MINE** thực sự có mìn.
- [ ] Không có kết luận nào sai trên ≥ 100 bàn ngẫu nhiên có đáp án.
- [ ] Khi bế tắc, `must_guess = true` được đặt và có ước lượng xác suất.
- [ ] Mỗi kết luận có **căn cứ** (ô nào, nhãn nào).
- [ ] Vòng lặp lan truyền hội tụ (không lặp vô hạn).
- [ ] Dữ liệu mâu thuẫn bị phát hiện, không sinh kết luận rác.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/01_gameplay-rules-and-objective.md`](../../knowledge_base/topics/01_gameplay-rules-and-objective.md) — số trên ô, mở lan, minecount, mục tiêu
- [`../knowledge_base/topics/05_computational-complexity.md`](../../knowledge_base/topics/05_computational-complexity.md) — ngưỡng 25% và vì sao phải đoán
- [`../knowledge_base/topics/04_competitive-play.md`](../../knowledge_base/topics/04_competitive-play.md) — chơi không cắm cờ, "1.5 click"
- [`../knowledge_base/faq.md`](../../knowledge_base/faq.md) — mục A và E

# Nguồn gốc (Provenance)

- `Minesweeper (video game) - Wikipedia.html`, mục *Gameplay* (raw dòng 17–19), *Objective and strategy* (raw dòng 24–26), *Computational complexity* (raw dòng 74).
- Bản trích xuất thô: [`../knowledge_base/raw/wikipedia/minesweeper_video_game_wikipedia.md`](../../knowledge_base/raw/wikipedia/minesweeper_video_game_wikipedia.md).
