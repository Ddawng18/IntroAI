---
source: Minesweeper (video game) - Wikipedia.html (mục lead + "Gameplay" + "Objective and strategy")
topics: [Minesweeper, luật chơi, trạng thái ô, chording, minecount, độ khó, chiến thuật]
last_processed: 2026-12-09
---

# 01 — Luật chơi, trạng thái ô và mục tiêu

## Tóm tắt (Summary)

*Minesweeper* là một **thể loại trò chơi giải đố logic** (logic puzzle video game genre) thường chơi trên máy tính cá nhân. Trò chơi có một **lưới các ô bấm được** (grid of clickable tiles), với các **"mìn" ẩn** (hidden "mines", được vẽ như thuỷ lôi trong phiên bản gốc) rải rác khắp bàn. **Mục tiêu là làm sạch bàn mà không kích nổ mìn nào**, dựa vào **các gợi ý về số mìn lân cận** ở mỗi ô.

## Nội dung chi tiết (Detailed content)

### 1.1 Ba trạng thái của một ô

| Trạng thái | Mô tả theo nguồn |
|---|---|
| **unopened** (chưa mở) | "blank and clickable" — trống và bấm được |
| **opened** (đã mở) | "exposed" — đã lộ ra |
| **flagged** (đã cắm cờ) | ô được người chơi đánh dấu để chỉ ra vị trí mìn tiềm năng |

### 1.2 Thao tác của người chơi

| Thao tác | Cách thực hiện | Kết quả |
|---|---|---|
| **Mở ô** | thường **chuột trái** | mở ô; nếu là mìn → **kết thúc ván** |
| **Cắm cờ** | thường **chuột phải** | đánh dấu ô là mìn tiềm năng |
| **Chording** | **giữ chuột trái + phải cùng lúc** khi số mìn lân cận **bằng** số ô đã cắm cờ lân cận | mở **tất cả** ô lân cận **chưa cắm cờ** và **chưa mở** |

### 1.3 Nội dung một ô khi được mở

Khi mở một ô **không** có mìn, ô đó hiển thị:

1. **Một con số** — số mìn nằm **theo hàng dọc, hàng ngang hoặc đường chéo** liền kề ô đó (8 ô lân cận trong lưới vuông).
2. **Hoặc một ô trống (hay "0")** — khi đó **tất cả các ô lân cận không có mìn sẽ tự động được mở**.

> Hệ quả: một ô "0" có thể mở lan (cascade) rất nhiều ô. Đây là cơ chế tạo ra "lỗ mở" đầu ván.

### 1.4 Bắt đầu ván

- Một ván *Minesweeper* **bắt đầu khi người chơi chọn ô đầu tiên** trên bàn.
- Ở **một số biến thể**, **lần bấm đầu tiên được bảo đảm an toàn**.
- Một số biến thể khác **còn bảo đảm mọi ô lân cận cũng an toàn**.
- Ghi chú từ tài liệu tham khảo [3]: "Windows Vista introduced guaranteed openings [a cell with no adjacent mines] on the first click..."

### 1.5 Minecount (số mìn còn lại)

- Người chơi được cho biết **số mìn còn lại trên bàn**, gọi là ***minecount***.
- Công thức: **minecount = tổng số mìn − số ô đã cắm cờ**.
- **Vì vậy minecount có thể ÂM** nếu người chơi cắm cờ quá nhiều.

### 1.6 Điều kiện thắng

- **Mọi ô không có mìn phải được mở** mà không mở phải mìn nào.
- **Không có điểm số** (there is no score).
- **Có đồng hồ đo thời gian** hoàn thành ván.

### 1.7 Ba cấu hình mặc định (độ khó)

| Mức | Kích thước bàn | Số mìn | Ghi chú |
|---|---|---|---|
| **Beginner** | **8×8 hoặc 9×9** | **10** | "usually" |
| **Intermediate** | **16×16** | **40** | "usually" |
| **Expert** | **30×16** | **99** | "usually" |

- Độ khó có thể tăng bằng cách **thêm mìn** hoặc **bắt đầu với lưới lớn hơn**.
- **Hầu hết** các biến thể không chơi trên bàn cố định đều cho **ba cấu hình mặc định** này, theo thứ tự độ khó tăng dần.
- "however, there is usually an option to customise board size and mine count" — thường có tuỳ chọn **tự đặt kích thước bàn và số mìn**.

### 1.8 Chiến thuật suy luận (theo nguồn)

1. Người chơi dùng **thông tin từ các ô đã mở** để **suy ra** những ô **an toàn** để mở tiếp.
2. Quá trình này **lặp đi lặp lại**, mỗi lần thu thêm thông tin, cho tới khi giải xong bàn: "iteratively gaining more information to solve the board".
3. Các mẫu (pattern) được người chơi ghi nhớ để giảm thời gian (xem [04](04_competitive-play.md)).

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị |
|---|---|
| Số trạng thái ô | 3 |
| Số ô lân cận được tính cho một ô (lưới vuông) | 8 (dọc, ngang, chéo) |
| Beginner | 8×8 hoặc 9×9, 10 mìn |
| Intermediate | 16×16, 40 mìn |
| Expert | 30×16, 99 mìn |
| Điểm số | không có |
| Đồng hồ | có |
| Minecount âm | có thể xảy ra |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **"30×16" của Expert** là **rộng × cao** hay **cao × rộng**? Nguồn ghi "30×16 board" — `[KHÔNG RÕ: nguồn không nói chiều nào là chiều nào; quy ước thông thường của Minesweeper là 30 cột × 16 hàng]`.
2. **Chording không phải luôn có**: nguồn ghi "In **some versions** of the game…". Không được giả định mọi biến thể đều hỗ trợ.
3. **Chording có thể gây thua**: nếu số cờ đặt sai, chording sẽ mở ô có mìn. Nguồn không nêu cảnh báo này `[KHÔNG RÕ: nguồn không mô tả trường hợp chording sai cờ]` — nhưng đây là hệ quả logic của luật.
4. **Minecount không phải số mìn thật còn lại** — nó là **tổng mìn trừ số ô đã cắm cờ**, nên là chỉ báo **tương đối**, có thể âm.
5. **Lần bấm đầu an toàn chỉ ở "some variants"** — không phải luật phổ quát.
6. **Không có điểm số** — nên mọi so sánh thành tích phải dùng **thời gian** (xem [04](04_competitive-play.md)).

## Nguồn gốc (Provenance)

- `Minesweeper (video game) - Wikipedia.html` — mục lead (dòng 8 của bản chuyển đổi), mục *Gameplay* (dòng 17–19), tiểu mục *Objective and strategy* (dòng 24–26), danh sách hình (dòng 28–37).
- Bản trích xuất thô: [`raw/wikipedia/minesweeper_video_game_wikipedia.md`](../raw/wikipedia/minesweeper_video_game_wikipedia.md).

## Chủ đề liên quan (Related)

- [02 — Lịch sử](02_history.md)
- [03 — Các biến thể](03_variants.md)
- [04 — Thi đấu và kỷ lục](04_competitive-play.md)
- [05 — Độ phức tạp tính toán](05_computational-complexity.md)
