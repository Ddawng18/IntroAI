---
name: implement-minesweeper-game
description: Cài đặt một game Minesweeper đúng luật (3 trạng thái ô, đánh số 8 lân cận, mở lan ô rỗng, minecount, chording, ba độ khó, đồng hồ) dựa trên luật chơi trong nguồn. Kích hoạt khi cần viết một bản Minesweeper, khi cần đặc tả luật cho lập trình viên, hoặc khi cần kiểm tra một bản Minesweeper có đúng luật không.
---

# Mục tiêu (Objective)

Tạo ra một hiện thực Minesweeper **đúng luật**, **kiểm thử được**, với cấu trúc dữ liệu và thuật toán sinh bàn rõ ràng, kèm bộ test cho từng quy tắc của nguồn.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cần viết bản Minesweeper (console, web, mobile).
- Cần **đặc tả luật** để người khác cài đặt.
- Cần **audit** một bản Minesweeper hiện có xem có đúng luật không.

**KHÔNG dùng khi:**
- Chỉ cần **chơi/giải** một bàn có sẵn — dùng `deduce-safe-cells-in-minesweeper`.
- Cần đánh giá độ khó lý thuyết — dùng `assess-minesweeper-complexity`.
- Cần chọn biến thể/phần mềm — dùng `select-minesweeper-variant`.
- Muốn làm biến thể đổi cấu trúc lưới (lục giác, 3D, tam giác) — luật đánh số thay đổi, phải thiết kế lại (nguồn chỉ nêu tên biến thể, **không** cho luật).

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Kích thước bàn (số cột × số hàng) | ✔ | mặc định theo độ khó |
| 2 | Số mìn | ✔ | mặc định theo độ khó |
| 3 | Có bảo đảm an toàn lần bấm đầu không | ✔ | nguồn: chỉ "some variants"; phải chọn rõ |
| 4 | Có hỗ trợ chording không | ✔ | nguồn: chỉ "some versions" |
| 5 | Có đặt cờ được không (hoặc chế độ không cờ) | ✖ | nguồn có nêu người chơi không cắm cờ |
| 6 | Có seed ngẫu nhiên để tái lập không | ✖ | khuyến nghị **có** |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Mô hình dữ liệu

1. Bàn là **lưới hai chiều** `rows × cols` (nguồn: "a grid of clickable tiles").
2. Mỗi ô lưu:
   - `has_mine: bool` (bí mật)
   - `adjacent_count: int` (0–8) — số mìn trong 8 ô lân cận (dọc, ngang, chéo)
   - `state ∈ {UNOPENED, OPENED, FLAGGED}` — **đúng 3 trạng thái** theo nguồn
3. Lưu thêm: `total_mines`, `flags_placed`, `start_time`, `game_state ∈ {READY, PLAYING, WON, LOST}`.

**Tuyệt đối không** dùng 4 trạng thái (ví dụ thêm "question mark") nếu muốn trung thành với nguồn — nguồn ghi **ba** trạng thái.

## Bước 2 — Sinh bàn (đặt mìn)

1. Nếu **có** first-click safety: **hoãn** đặt mìn cho tới lần bấm đầu tiên.
2. Khi người chơi bấm ô đầu tiên:
   - Nếu bảo đảm **ô đó** an toàn: loại ô đó khỏi tập ứng viên.
   - Nếu bảo đảm **cả 8 ô lân cận** an toàn: loại cả vùng 3×3 quanh ô đó.
3. Đặt ngẫu nhiên `total_mines` mìn vào các ô còn lại.
4. Tính `adjacent_count` cho **mọi** ô: đếm mìn trong 8 ô lân cận.
5. **Kiểm tra:** tổng số ô có `has_mine = true` **bằng đúng** `total_mines`.

## Bước 3 — Mở ô (reveal)

1. Nếu ô **đã mở** hoặc **đã cắm cờ** → bỏ qua (nguồn không nói rõ, nhưng đây là hệ quả của luật `[KHÔNG RÕ: nguồn không mô tả thao tác trên ô đã mở/đã cờ]`).
2. Nếu ô **có mìn** → `game_state = LOST`; hiển thị toàn bộ mìn. (nguồn: "If a player opens a cell containing a mine, the game ends.")
3. Nếu ô **không có mìn**:
   - Đặt `state = OPENED`.
   - Nếu `adjacent_count > 0` → hiển thị **số**; dừng.
   - Nếu `adjacent_count == 0` → hiển thị **"0"/trống** và **mở lan** (flood fill) tới **tất cả ô lân cận không có mìn** (nguồn: "all adjacent non-mined cells will automatically be opened").
4. Sau khi mở lan, kiểm tra điều kiện thắng.

> **Chi tiết quan trọng:** flood fill phải **đệ quy/quy hoạch**: mở ô 0 → mở 8 ô lân cận → ô nào cũng là 0 thì tiếp tục lan. Nếu chỉ mở 1 lớp, bàn sẽ hiển thị sai.

## Bước 4 — Cắm cờ (flag)

1. Nếu ô **đã mở** → không cho cắm.
2. Nếu ô **chưa mở** → đảo trạng thái `UNOPENED ↔ FLAGGED`.
3. Cập nhật `flags_placed`.
4. Tính lại **minecount** = `total_mines − flags_placed` (nguồn: "total number of mines subtracted by the number of flagged cells").
5. **Cho phép minecount âm** — không được clamp về 0.

## Bước 5 — Chording

**Điều kiện kích hoạt (đúng theo nguồn):** "when the number of adjacent mines is equal to the number of adjacent flagged cells".

1. Đếm `adjacent_mines` = `adjacent_count` của ô đang xét.
2. Đếm `adjacent_flags` = số ô **FLAGGED** trong 8 ô lân cận.
3. Nếu `adjacent_mines == adjacent_flags` → mở **tất cả ô lân cận chưa cắm cờ và chưa mở**.
4. Nếu trong số đó có mìn → **thua** (vì cờ đã đặt sai).

> Nếu không hỗ trợ chording, ghi rõ trong đặc tả — nguồn nói chording chỉ có ở **some versions**.

## Bước 6 — Điều kiện thắng

1. Đếm số ô **chưa mở và không có mìn**.
2. Nếu **bằng 0** → `game_state = WON`.
3. **Không** yêu cầu phải cắm cờ hết mìn — nguồn: "To win a game of Minesweeper, all non-mine cells must be opened without opening a mine."
4. **Không** có điểm số — nguồn: "There is no score".
5. Ghi lại **thời gian** hoàn thành (đồng hồ bắt đầu từ lần bấm đầu tiên).

## Bước 7 — Cấu hình độ khó

| Mức | Cột × Hàng | Mìn |
|---|---|---|
| Beginner | 8×8 **hoặc** 9×9 | 10 |
| Intermediate | 16×16 | 40 |
| Expert | 30×16 | 99 |
| Custom | tuỳ | tuỳ |

> Nguồn ghi "30×16" mà không nói chiều — chọn **30 cột × 16 hàng** là quy ước phổ biến, nhưng phải **ghi chú rõ** đây là giả định.

## Bước 8 — Viết kiểm thử

| # | Test | Kỳ vọng |
|---|---|---|
| 1 | Bàn 9×9, 10 mìn | đếm được đúng 10 ô có mìn |
| 2 | `adjacent_count` | tổng kiểm tra khớp với đếm thủ công trên bàn nhỏ |
| 3 | Mở ô mìn | `game_state = LOST`, mọi mìn hiện ra |
| 4 | Mở ô "0" | mọi ô trong vùng liên thông không mìn đều mở |
| 5 | Cắm cờ | `minecount` giảm 1; cắm 11 cờ trên bàn 10 mìn → `minecount = -1` |
| 6 | Chording đúng | mở được các ô lân cận |
| 7 | Chording sai cờ | thua |
| 8 | Thắng | mở hết ô không mìn → `WON`, đồng hồ dừng |
| 9 | First click safety | lần bấm đầu không bao giờ là mìn (nếu bật) |
| 10 | Seed cố định | hai lần chơi cùng seed cho cùng bàn |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | **Đúng 3 trạng thái ô** | nguồn: "Cells have three states: unopened, opened, and flagged" |
| 2 | Số trên ô = số mìn trong **8 ô** lân cận (dọc, ngang, chéo) | nguồn |
| 3 | Ô "0" mở lan tới **mọi** ô lân cận không mìn | nguồn |
| 4 | Mở phải mìn → **kết thúc ván** | nguồn |
| 5 | Chording chỉ khi `số mìn lân cận == số cờ lân cận` | nguồn |
| 6 | `minecount = total_mines − flags_placed`, **cho phép âm** | nguồn |
| 7 | Thắng khi **mọi ô không mìn đã mở**; **không** cần cắm cờ hết | nguồn |
| 8 | **Không có điểm số**, có đồng hồ | nguồn |
| 9 | First-click safety là **tuỳ chọn**, không mặc định | nguồn: "In some variants" |
| 10 | Chording là **tuỳ chọn** | nguồn: "In some versions" |

# Ví dụ (input → output)

**Input:**
```text
Bàn 9×9, 10 mìn, first-click safety = bật (chỉ ô đầu), chording = bật.
Người chơi bấm ô (4,4).
```

**Output (trạng thái sau lần bấm đầu):**
```text
game_state = PLAYING
minecount = 10
Revealed: ô (4,4) cùng toàn bộ vùng liên thông các ô adjacent_count = 0 và biên của chúng.
Ví dụ nếu (4,4) có adjacent_count = 0 → mở lan có thể lộ ~25–30 ô (tuỳ bàn).
Đồng hồ: bắt đầu đếm.
```

**Ví dụ chording:**
```text
Ô X đang mở, adjacent_count = 2.
Hai ô lân cận của X đang FLAGGED.
→ Điều kiện 2 == 2 thoả → mở tất cả ô lân cận của X chưa cờ và chưa mở.
```

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Triệu chứng | Cách xử lý |
|---|---|---|---|
| 1 | Đếm lân cận chỉ 4 hướng | Số trên ô sai | Đếm **8** hướng (kể cả chéo) |
| 2 | Flood fill chỉ 1 lớp | Vùng "0" không mở hết | Dùng BFS/DFS đệ quy |
| 3 | Clamp minecount về 0 | Không phát hiện được đặt cờ sai | Cho phép âm |
| 4 | Đặt mìn trước khi biết first click | Mất first-click safety | Hoãn đặt mìn |
| 5 | Kiểm tra thắng bằng "đã cắm hết cờ" | Không thắng được khi không cắm cờ | Kiểm tra **số ô không mìn chưa mở == 0** |
| 6 | Chording mở cả ô đã cắm cờ | Mở ô mìn oan | Chỉ mở ô **chưa cờ và chưa mở** |
| 7 | Thêm trạng thái "question mark" | Lệch nguồn | Giữ 3 trạng thái |
| 8 | Bàn không tái lập được | Không debug được | Thêm seed |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] 10/10 test của Bước 8 pass.
- [ ] Đếm lân cận đúng 8 hướng, kiểm chứng trên bàn 5×5 đặt mìn thủ công.
- [ ] Flood fill mở đúng toàn bộ vùng liên thông (không thừa, không thiếu).
- [ ] `minecount` âm được khi cắm quá nhiều cờ.
- [ ] Thắng được **khi không cắm cờ nào**.
- [ ] Chording chỉ hoạt động khi số cờ == số mìn lân cận.
- [ ] Ba độ khó đúng tham số (8×8/9×9-10; 16×16-40; 30×16-99).
- [ ] Đồng hồ bắt đầu từ lần bấm đầu, dừng khi thắng/thua.
- [ ] Có seed; hai lần chạy cùng seed cho cùng bàn.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/01_gameplay-rules-and-objective.md`](../../knowledge_base/topics/01_gameplay-rules-and-objective.md) — luật đầy đủ
- [`../knowledge_base/topics/03_variants.md`](../../knowledge_base/topics/03_variants.md) — các biến thể cần luật khác
- [`../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — mục 1–2 (tham số luật, độ khó)
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — unopened/opened/flagged, chording, minecount
- [`../knowledge_base/faq.md`](../../knowledge_base/faq.md) — mục A

# Nguồn gốc (Provenance)

- `Minesweeper (video game) - Wikipedia.html`, mục *Gameplay* (raw dòng 17–19) và *Objective and strategy* (raw dòng 24–26).
- Bản trích xuất thô: [`../knowledge_base/raw/wikipedia/minesweeper_video_game_wikipedia.md`](../../knowledge_base/raw/wikipedia/minesweeper_video_game_wikipedia.md).
