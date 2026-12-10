---
name: select-minesweeper-variant
description: Chọn đúng biến thể/phần mềm Minesweeper cho một mục đích cụ thể (lập kỷ lục thời gian, chơi trên mobile, chơi puzzle giấy, chơi trong game khác, dạo chơi nhanh) dựa trên danh sách 13 biến thể và đặc điểm của chúng trong nguồn. Kích hoạt khi được hỏi "nên chơi bản nào", "bản nào tốt cho speedrun", hoặc khi cần phân loại một biến thể Minesweeper.
---

# Mục tiêu (Objective)

Từ mục đích của người dùng, chọn **một** biến thể/phiên bản phù hợp và **giải thích bằng đặc điểm có trong nguồn**, kèm cảnh báo về biến thể **không** phù hợp.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Người dùng hỏi nên dùng bản Minesweeper nào.
- Cần phân loại một biến thể (clone / đổi cơ chế / minigame / puzzle giấy).
- Cần giải thích vì sao một bản không phù hợp để lập kỷ lục.

**KHÔNG dùng khi:**
- Cần **hướng dẫn chơi** — dùng `deduce-safe-cells-in-minesweeper`.
- Cần **viết** một bản Minesweeper — dùng `implement-minesweeper-game`.
- Cần đánh giá độ khó lý thuyết — dùng `assess-minesweeper-complexity`.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Mục đích | ✔ | speedrun / mobile / puzzle giấy / trong game khác / chơi giải trí |
| 2 | Nền tảng | ✔ | PC, iOS, máy tính đồ thị, trình duyệt, giấy |
| 3 | Có cần bàn lưới khác thường không (lục giác, 3D, tam giác, không chữ nhật) | ✖ | |
| 4 | Có cần nhiều mìn trong một ô không | ✖ | |
| 5 | Có cần giao diện thay được (hoa, mây, emoji) không | ✖ | |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Phân loại mục đích

| Mục đích | Nhóm biến thể phù hợp (theo nguồn) |
|---|---|
| **Lập kỷ lục / chơi nhanh** | *Minesweeper X*, *Arbiter*, *Viennasweeper* |
| **Chơi trên mobile/tablet** | *Minesweeper Q* |
| **Puzzle giấy, có nghiệm duy nhất** | *tentaizu* |
| **Bàn lưới khác thường** | bàn không chữ nhật, 3D, lục giác, tam giác |
| **Nhiều mìn một ô** | biến thể "multiple mines in cells" |
| **Chơi trong game khác** | *Vinesweeper* (RuneScape), *Minescreeper* (Minecraft), biến thể *Pokémon HG/SS* |
| **Mục tiêu khác (đi từ A tới B)** | *Minehunt* (HP-48G) |
| **Chơi nhanh trên web** | Google Search, các direct clone |

## Bước 2 — Áp ràng buộc nền tảng

1. Nếu nền tảng là **iOS/tablet** → *Minesweeper Q* (nhưng xem cảnh báo ở Bước 4).
2. Nếu nền tảng là **máy tính đồ thị HP-48G** → *Minehunt*.
3. Nếu nền tảng là **giấy** → *tentaizu*.
4. Nếu nền tảng là **PC** và cần chơi nhanh → *Minesweeper X* / *Arbiter* / *Viennasweeper*.
5. Nếu nền tảng là **trình duyệt** → Google Search hoặc direct clone.

## Bước 3 — Kiểm tra "có phù hợp chơi nhanh không"

Đây là **tiêu chí phân biệt quan trọng nhất** mà nguồn cung cấp:

| Biến thể | Nguồn nói gì về chơi nhanh |
|---|---|
| Minesweeper X | "popular with players of the game intending to reach a fast time" → **phù hợp** |
| Arbiter, Viennasweeper | "used similarly to *Minesweeper X*" → **phù hợp** |
| Minesweeper Q | "Because this version is limited to use on mobile and iPad, it may not be ideal for players aiming to reach a fast time." → **KHÔNG phù hợp** |
| Các biến thể khác | nguồn **không nêu** `[KHÔNG RÕ]` |

## Bước 4 — Nêu cảnh báo

1. **Minesweeper Q**: không phù hợp speedrun; nhưng có **quick flagging**, **quick open mode**, và đổi được giao diện (hoa/mây).
2. **Tentaizu**: **không được lật ô** — hoàn toàn khác Minesweeper chuẩn; chỉ đánh dấu mìn. Nhưng **thường có nghiệm duy nhất**.
3. **Minehunt**: gợi ý **chỉ là số mìn quanh vị trí hiện tại** → thông tin ít hơn nhiều; không so sánh được với Minesweeper chuẩn.
4. **Crossmines**: có **linked mines** và **irregular blocks** → luật khác, nguồn không định nghĩa chi tiết.
5. **BeTrapped**: là **mystery game** — khác thể loại.

## Bước 5 — Xuất khuyến nghị

Xuất bảng:

| Trường | Nội dung |
|---|---|
| Mục đích | … |
| Biến thể khuyến nghị | … |
| Lý do (trích đặc điểm nguồn) | … |
| Biến thể nên tránh | … + lý do |
| Giới hạn | `[KHÔNG RÕ]` nếu nguồn không nêu |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc |
|---|---|
| 1 | Chỉ khuyến nghị biến thể **có trong danh sách 13** của nguồn; không tự thêm phần mềm khác |
| 2 | Không khẳng định biến thể nào "tốt nhất" nói chung — chỉ tốt **cho mục đích X** |
| 3 | Nếu nguồn không nêu đặc điểm (ví dụ hiệu năng của Crossmines), ghi `[KHÔNG RÕ]` |
| 4 | Luôn nêu ít nhất một **biến thể nên tránh** kèm lý do |
| 5 | Phân biệt rõ **clone** (giữ luật) vs **biến thể cơ chế** (đổi luật) |
| 6 | Không khẳng định tentaizu "dễ hơn" — nó **khác** (không lật ô) |

# Ví dụ (input → output)

**Input:** "Tôi muốn luyện speedrun trên PC, bản nào?"

**Output:**

| Trường | Nội dung |
|---|---|
| Mục đích | speedrun trên PC |
| Khuyến nghị | **Minesweeper X** (hoặc **Arbiter**, **Viennasweeper**) |
| Lý do | Nguồn: Minesweeper X là "a clone of the Microsoft version with improved randomization and more statistics", và "is popular with players of the game intending to reach a fast time"; Arbiter và Viennasweeper "are used similarly to Minesweeper X" |
| Nên tránh | **Minesweeper Q** — "limited to use on mobile and iPad, it may not be ideal for players aiming to reach a fast time" |
| Giới hạn | Nguồn không nêu yêu cầu cấu hình, độ trễ, hay quy chuẩn thiết bị cho kỷ lục → `[KHÔNG RÕ]` |

**Ví dụ 2:** "Tôi muốn một puzzle có nghiệm duy nhất để chơi trên máy bay."
→ **tentaizu**: "usually have a unique solution"; appeared in Southwest Airlines' *Spirit* magazine 2008–2009; chơi trên giấy; **không được lật ô**.
→ Cảnh báo: khác Minesweeper chuẩn, không dùng chiến thuật mở ô.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Khuyến nghị Minesweeper Q cho speedrun | Đọc lại cảnh báo của nguồn |
| 2 | Gộp tentaizu với Minesweeper chuẩn | Nhấn mạnh: không lật ô, mục tiêu khác |
| 3 | Nói Crossmines "khó hơn" mà không có căn cứ | Nguồn chỉ nói "more complex … adding linked mines and irregular blocks" |
| 4 | Thêm phần mềm không có trong nguồn | Chỉ dùng 13 biến thể đã liệt kê |
| 5 | Không nêu biến thể nên tránh | Luôn nêu |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Bảng khuyến nghị có đủ 5 trường của Bước 5.
- [ ] Mọi lý do **trích được** từ nguồn (có thể chỉ ra dòng raw).
- [ ] Có ít nhất một biến thể nên tránh, kèm lý do.
- [ ] Không có phần mềm/biến thể ngoài danh sách 13.
- [ ] Điểm `[KHÔNG RÕ]` được nêu nếu nguồn thiếu thông tin.
- [ ] Phân biệt clone vs biến thể cơ chế.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/03_variants.md`](../../knowledge_base/topics/03_variants.md) — bảng 13 biến thể + phân loại
- [`../knowledge_base/topics/04_competitive-play.md`](../../knowledge_base/topics/04_competitive-play.md) — yêu cầu của chơi nhanh
- [`../knowledge_base/topics/01_gameplay-rules-and-objective.md`](../../knowledge_base/topics/01_gameplay-rules-and-objective.md) — luật chuẩn
- [`../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — mục 3 (mốc thời gian) và 6 (số đếm)
- [`../knowledge_base/faq.md`](../../knowledge_base/faq.md) — mục C

# Nguồn gốc (Provenance)

- `Minesweeper (video game) - Wikipedia.html`, mục *Variants* (raw dòng 51–56), lead đoạn 3 (raw dòng 12), mục *Competitive play* (raw dòng 69).
- Bản trích xuất thô: [`../knowledge_base/raw/wikipedia/minesweeper_video_game_wikipedia.md`](../../knowledge_base/raw/wikipedia/minesweeper_video_game_wikipedia.md).
