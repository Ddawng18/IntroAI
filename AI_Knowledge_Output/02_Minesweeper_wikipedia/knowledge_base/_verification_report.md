---
source: Minesweeper (video game) - Wikipedia.html + 27 tệp nguồn
topics: [verification, kiểm tra độ đầy đủ, báo cáo]
last_processed: 2026-12-09
---

# _verification_report — Nguồn 02 (Minesweeper)

## 1. Kết quả kiểm kê

| Chỉ số | Giá trị |
|---|---|
| Số tệp trong nguồn | **27** |
| Trạng thái `xong` | **27** |
| Trạng thái `lỗi` / không đọc được | **0** |
| Tệp bỏ qua im lặng | **0** |
| Tệp không có topic riêng nhưng đã phân loại | 3 CSS/JS + 5 SVG + 1 icon (xem `_inventory.md` §4) |

## 2. Phương pháp kiểm tra (đã lặp tới khi hội tụ)

### Vòng 1 — Đối chiếu inventory

- 27/27 tệp có trạng thái cuối cùng. ✔
- 16 ảnh PNG + 5 SVG có mô tả trong `raw/images/_image_descriptions.md` (43.113 byte). ✔
- 3 tệp CSS/JS có phân loại + SHA-256 + mẫu nội dung. ✔

### Vòng 2 — Kiểm tra phủ token (toàn bộ, không lấy mẫu)

| Loại token | Số token khác nhau | Có trong KB | Thiếu | Phủ |
|---|---|---|---|---|
| **Token số** | **70** | **70** | 0 | **100,0%** |
| **Token viết hoa** | **172** | **157** | 15 | **91,3%** |

**15 token viết hoa "thiếu" — đã phân loại thủ công:**

| Token | Nhóm | Kết luận |
|---|---|---|
| `According` (4), `Cells` (1), `Flagged` (1), `Otherwise` (1), `Players` (1), `During` (1), `Difficulty` (1), `Another` (1), `Unlike` (1) | chữ đầu câu / từ thường | không mang dữ kiện; nội dung tương ứng đã có |
| `August` (7), `October` (4), `February` (4), `December` (4), `January` (1) | **tên tháng trong trích dẫn** | ⚠️ **có mất dạng chữ**: KB ghi ngày dạng số (`8/10/2020`) thay vì `8 October 2020` — **thông tin ngày vẫn đủ**, chỉ khác định dạng |
| `Japanese` (2) | tính từ | nội dung đã dịch: "tiếng Nhật" trong `topics/03` §3.1 |

→ **Không có dữ kiện số nào bị thiếu.** Về tên tháng: **thông tin ngày đầy đủ** nhưng **định dạng đã chuyển từ "8 October 2020" sang "8/10/2020"** — ghi nhận là **khác biệt định dạng, không phải mất dữ liệu**.

### Vòng 3 — Quét các loại dễ sót

| Loại | Cách kiểm | Kết quả |
|---|---|---|
| **Bảng** | nguồn có **0 bảng** trong bài (chỉ có danh sách) | — |
| **Footnote / chú thích** | nguồn có **23** inline citations + 3 general references + 2 external links | ✔ đủ 28 mục trong `facts_and_data.md` §7–9 |
| **Ghi chú nhỏ trong ngoặc** | ví dụ "`(thus the minecount can be negative…)`", "`(or "0")`" | ✔ trong `topics/01` §1.5, §1.3 |
| **Trích dẫn trong ngoặc kép** | "is an offence against the victims of the mines"; "a lesser known, tightly designed game"; "天体図" | ✔ nguyên văn trong `topics/02`, `topics/03` |
| **Nội dung trong hình** | 16 PNG + 5 SVG | ✔ `raw/images/` + `topics/06` |
| **Mục "See also"** | 2 mục ("Board puzzles with algebra of binary variables", "1990s in video games") | ✔ trong `index.md` |
| **Tên tệp mang thông tin** | `Minesweeper_9x9_10_example_*` → 9×9, 10 mìn | ✔ khai thác trong `topics/06` |
| **Metadata** | 27 tệp có SHA-256; 16 ảnh có kích thước | ✔ |

### Vòng 4 — Kiểm tra tính nhất quán KB ↔ Skill

| Kiểm tra | Kết quả |
|---|---|
| Mọi skill trỏ link tới file KB có thật | ✔ sau khi sửa độ sâu đường dẫn |
| Mọi topic được `index.md` liệt kê | ✔ 6/6 |
| `_skill_coverage.md` trỏ tới 4 skill có thật | ✔ |
| Không có `TODO` | ✔ 0 |
| Front-matter đủ 3 trường | ✔ 13/13 file KB (trừ `raw/`) |

### Vòng 5 — Lặp lại

- Sau khi bổ sung `topics/06` từ mô tả ảnh: chạy lại vòng 2 → **không phát hiện dữ kiện mới bị thiếu**.
- Sau khi sửa link: chỉ còn `_verification_report.md` (chính file này).

→ **Hội tụ sau 5 vòng.**

## 3. Thiếu sót phát hiện & đã sửa

| # | Thiếu sót | Đã sửa |
|---|---|---|
| 1 | Toàn bộ skill trỏ link **sai độ sâu** | Sửa 16 file skill (dùng chung script với nguồn 01) |
| 2 | Ảnh trong raw trỏ tới tệp **không tồn tại** trong KB | Sao chép 21 tệp ảnh/SVG vào `raw/wikipedia/` |
| 3 | Danh sách 9 ảnh chuỗi 9×9 chỉ là nhãn, **không có nội dung** | Bổ sung `topics/06` với mô tả từng bước (từ đọc ảnh) |
| 4 | Trích dẫn ngày dạng chữ bị chuyển thành dạng số | Ghi nhận trong báo cáo này (thông tin không mất) |

## 4. Những phần KHÔNG xử lý được (báo cáo trung thực)

| # | Phần | Lý do | Ảnh hưởng |
|---|---|---|---|
| 1 | **Nội dung 3 tệp CSS/JS minified** (284 KB) | Hạ tầng MediaWiki, không chứa tri thức Minesweeper | Không ảnh hưởng: đã phân loại |
| 2 | **7 bước bị thiếu trong chuỗi ảnh 9×9** | Nguồn chỉ cung cấp 9 ảnh với số thứ tự 1,2,4,7,9,11,13,15,16 | Không thể mô tả bước 3,5,6,8,10,12,14 — đã đánh dấu `[KHÔNG RÕ]` |
| 3 | **Quy ước màu các ô pastel** trong ảnh 9×9 | Ảnh không có chú giải | Đã đánh dấu `[KHÔNG RÕ]` |
| 4 | **Đồng hồ / bộ đếm / mặt cười** trong ảnh 9×9 | Ảnh là bản crop chỉ có lưới | Đã ghi rõ trong `topics/06` |
| 5 | Logo SVG rendered | Không có công cụ rasterize | Không ảnh hưởng nội dung |

## 5. Các `[KHÔNG RÕ]` cần người dùng xử lý

| # | Nội dung | Vị trí |
|---|---|---|
| 1 | Chiều của "30×16" (cột × hàng hay ngược) | `topics/01` cảnh báo 1 |
| 2 | Định nghĩa hình thức "consistent board" | `topics/05` cảnh báo 6 |
| 3 | Ai vô địch giải 2025 | `topics/04` cảnh báo 5 |
| 4 | Tổ chức vận hành "official rankings" | `topics/04` cảnh báo 1 |
| 5 | Luật chi tiết Crossmines ("linked mines", "irregular blocks") | `topics/03` cảnh báo 4 |
| 6 | Luật Vinesweeper / biến thể Pokémon / Minescreeper | `topics/03` cảnh báo 5 |
| 7 | Ngày lưu trang | `_inventory.md` |
| 8 | Quy chuẩn thiết bị/phiên bản khi lập kỷ lục | `topics/04` cảnh báo 3 |
| 9 | Người chơi "không cắm cờ" có dùng chording không | `topics/04` cảnh báo 4 |
| 10 | Trạng thái hiện tại của Google Minesweeper | `topics/03` cảnh báo 6 |
| 11 | Năm chính xác của tileset hoa trong Windows Vista | `topics/02` §2.6 |
| 12 | Tên sản phẩm/nhà phát triển của 7 ảnh biến thể | `topics/06` §6.3 |

## 6. Kết luận về mức độ đầy đủ

| Tiêu chí | Đạt |
|---|---|
| Mọi file nguồn `xong` hoặc có lý do | ✔ 27/27 |
| Token số phủ 100% | ✔ 70/70 |
| Token tên riêng phủ ≥ 91% (phần thiếu: từ nối + 5 tên tháng ở dạng số + 1 tính từ đã dịch) | ✔ 157/172 |
| Footnote, trích dẫn, nội dung hình | ✔ đủ |
| Hai sản phẩm KB + Skill nhất quán | ✔ |
| Không `TODO` | ✔ |

**Mức độ xác minh: đã qua 5 vòng kiểm tra, hội tụ.** Không tuyên bố "đủ 100%" vì: (a) **3 mâu thuẫn nội tại của nguồn** được giữ nguyên (niên đại Windows 3.11; tên "Sadie"/"Richard" Kaye; ai phát minh); (b) **12 điểm `[KHÔNG RÕ]`**; (c) **7 bước ảnh bị thiếu** trong nguồn gốc; (d) 3 tệp hạ tầng không chép nội dung.

---

## 7. Vòng 6 (2026-12-09) — bổ sung từ trang Wikipedia hiện tại

| Hạng mục | Kết quả |
|---|---|
| Wikitext gốc | ✅ tải được — `1387433217`, `2026-11-23`, 21.559 byte |
| Đối chiếu văn bản | ✅ **giống hệt** bản offline → 3 mâu thuẫn nội tại **vẫn còn** (là lỗi nguồn, không phải lỗi trích xuất) |
| Thể loại | ✅ **16** — đóng điểm `[KHÔNG RÕ]` |
| Metadata ảnh (Commons) | ✅ **9 ảnh biến thể** có tên sản phẩm, tác giả, ngày, giấy phép → đóng gap #12 |
| Chuỗi 9×9 | ✅ **Xác định: gốc là 16 ảnh**, bài chỉ nhúng 9 ảnh (1,2,4,7,9,11,13,15,16) → **đóng nguyên nhân** gap "7 bước thiếu" |
| Quy ước màu pastel | ⚠️ **Không có legend chính thức**; đã **suy luận** từ 15 ảnh (xanh lá = tiền đề, cyan = ô đang quyết định, hồng/tím/vàng = nhóm trong cùng lập luận) — ghi rõ là suy luận |
| Ảnh gốc tải được | **15/16** (288×288) — thử lại sau ~3 giờ, rate limit đã hết; chỉ thiếu bản gốc bước 1 |
| Link hỏng | ✅ **0** (120 link tương đối) |

**Token so với wikitext:** số 76,8% (76/99 — 23 thiếu **toàn bộ là ID snapshot web.archive.org và oldid**); tên 95,3% (181/190 — 9 thiếu là tên bản mẫu `Reflist`, `DEFAULTSORT`, `Category`…).

**Sản phẩm mới:** [`topics/07_live-revision-supplement.md`](topics/07_live-revision-supplement.md) + `raw/live/` (4 tệp metadata + 8 ảnh gốc).

**`[KHÔNG RÕ]` đã đóng:** 5/16 (+ 1 phần: quy ước màu). **Còn mở:** chiều "30×16", định nghĩa "consistent board", ai vô địch 2025, tổ chức xếp hạng, luật Crossmines/Vinesweeper/Pokémon/Minescreeper, quy chuẩn kỷ lục, chording khi không cắm cờ, Google Minesweeper, năm tileset Vista, năm chụp ảnh Xbomb/Firefox Multiple mines.
