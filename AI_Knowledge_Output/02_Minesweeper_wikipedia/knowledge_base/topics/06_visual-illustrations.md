---
source: 16 tệp PNG trong thư mục Minesweeper (video game) + mục "Objective and strategy"/"Variants" của Minesweeper (video game) - Wikipedia.html
topics: [minh hoạ trực quan, bàn 9x9, Kmines, tentaizu, 3D, lục giác, tam giác, nhiều mìn, emoji]
last_processed: 2026-12-09
---

# 06 — Mô tả nội dung các hình minh hoạ

## Tóm tắt (Summary)

Nguồn có **16 ảnh PNG** chia 4 nhóm: **1 ảnh lead** (ván Expert KMines hoàn thành), **9 ảnh chuỗi ván Beginner 9×9/10 mìn** từ trạng thái trống tới giải xong, **7 ảnh biến thể**, và **1 biểu tượng Wikipedia** (không liên quan nội dung). Mô tả đầy đủ từng ảnh nằm ở [`raw/images/_image_descriptions.md`](../raw/images/_image_descriptions.md) (43.113 byte).

> **Phương pháp:** ảnh được đọc trực tiếp và phóng to; toạ độ/màu được lấy từ pixel. Chỗ không đọc được đánh dấu `[KHÔNG RÕ]`.
> **Quan trọng:** 9 ảnh chuỗi 9×9 là **ảnh crop chỉ có lưới**, **không có đồng hồ, bộ đếm mìn hay mặt cười** → **không thể** đọc các chỉ số đó từ ảnh.

## Nội dung chi tiết (Detailed content)

### 6.1 Ảnh lead — `Kmines_Expert_Game_with_Numbers_1-8.png`

| Khía cạnh | Nội dung |
|---|---|
| **Chú thích trong bài** | "A completed expert game of *KMines*, a free and open-source variant of *Minesweeper*" |
| **Nội dung** | Ván **Expert 30×16** đã hoàn thành; bàn phủ kín số và cờ |
| **Mục đích tên tệp** | chứng minh trên bàn Expert **có thể xuất hiện đủ các số từ 1 đến 8** |
| **Quy ước màu số (KMines)** | 1 = xanh dương đậm; 2 = xanh lá; 3 = vàng ô-liu/nâu vàng; 4 = tím; 5 = đỏ tươi; 6 = xanh mòng két; 7 = cam; 8 = xám đen |
| **Chi tiết đáng chú ý** | Ở vùng giữa bàn (khoảng cột 16–17) có **một ô số "8" màu xám đen được bao quanh kín bởi cờ** — ô "8" hiếm gặp mà tên tệp muốn nhấn mạnh; số "7" màu cam ở nửa trên bên phải |
| **UI** | Không có (ảnh crop), không có tiêu đề cửa sổ, không có bộ đếm, không có đồng hồ |

### 6.2 Chuỗi 9 ảnh: ván Beginner 9×9 / 10 mìn

**Chú thích chung của thư viện:** "An example beginner (9×9) difficulty *Minesweeper* game from **start to solved state**".

**Ký hiệu dùng trong bảng đọc ảnh:**

| Ký hiệu | Nghĩa |
|---|---|
| `.` | ô xám trơn (chưa mở) |
| `p.` | ô nền **hồng nhạt** |
| `c1` | ô nền **xanh lơ nhạt** chứa số |
| `g.` | ô nền **xanh lá nhạt** (trống) |
| `F` | ô có **cờ đỏ** |
| chữ số | số trên ô đã mở |

> **Cảnh báo:** các ô tô nền pastel là do **tác giả ảnh** tô để giải thích lập luận tại bước đó (theo mô tả trên Commons). Ảnh **không kèm chú giải màu chính thức** — xem bảng suy luận (có ghi rõ là suy luận) ở mục "Toàn bộ 16 bước" bên dưới.

#### Bước 1 — `..._1.png`: trạng thái bắt đầu

- Lưới **9×9 = 81 ô**; mỗi ô vuông xám nhạt (191,191,191) có gờ nổi, rãnh lưới xám đậm (127,127,127), viền ngoài trắng.
- **Toàn bộ 81 ô xám trơn**, không số, không cờ.
- **Duy nhất ô (hàng 1, cột 1) được tô nền hồng nhạt** (255,191,191) — ô được đánh dấu cho **lần nhấp đầu tiên**.

```text
h1  p.  .   .   .   .   .   .   .   .
h2  .   .   .   .   .   .   .   .   .
h3  .   .   .   .   .   .   .   .   .
h4  .   .   .   .   .   .   .   .   .
h5  .   .   .   .   .   .   .   .   .
h6  .   .   .   .   .   .   .   .   .
h7  .   .   .   .   .   .   .   .   .
h8  .   .   .   .   .   .   .   .   .
h9  .   .   .   .   .   .   .   .   .
```

**Thống kê:** 0 ô số, 0 cờ, 1 ô hồng, 80 ô xám.

#### Bước 2 — `..._2.png`: sau lần nhấp đầu

- **Hàng 2, cột 1–4: bốn ô đã mở, đều là số "1"** màu xanh dương.
- **Hàng 1, cột 4**: ô nền **xanh lơ nhạt** chứa số "1" — vừa có số vừa được tô nền để làm nổi bật.
- **2 ô nền hồng**: (1,5) và (2,5), đều trống.
- **3 ô nền xanh lá**: (3,3), (3,4), (3,5), đều trống.

```text
h1  .   .   .   c1  p.  .   .   .   .
h2  1   1   1   1   p.  .   .   .   .
h3  .   .   g.  g.  g.  .   .   .   .
h4  .   .   .   .   .   .   .   .   .
... (h5–h9 trống)
```

**Thống kê:** 5 ô số (đều "1"), 0 cờ, 6 ô tô nền.
**So với bước 1:** bàn từ trắng trơn chuyển sang có 5 ô "1"; ô hồng (1,1) không còn được tô.

#### Bước 4 — `..._4.png`: cờ đầu tiên và số "2" đầu tiên

- Hàng 1: cột 4 = "1".
- Hàng 2: cột 1 = "1", **cột 2 = "1" trên nền xanh lơ**, cột 3 = "1", cột 4 = "1".
- Hàng 3: **cột 1 = ô nền hồng (trống)**; **cột 2 = ô có CỜ ĐỎ** (cờ **đầu tiên** trên bàn); **cột 3 = số "2" màu xanh lá** (số 2 **đầu tiên**); cột 4 = "1"; cột 5 = "1".
- Hàng 4–9: 54 ô xám.

```text
h1  .   .   .   1   .   .   .   .   .
h2  1   c1  1   1   .   .   .   .   .
h3  p.  F   2   1   1   .   .   .   .
... (h4–h9 trống)
```

#### Toàn bộ 16 bước của chuỗi gốc (bổ sung 2026-12-09)

Chuỗi gốc trên Wikimedia Commons gồm **16 ảnh** (`Image N out of 16`), bài Wikipedia chỉ nhúng **9**. Nay KB đã đọc được **15/16** (chỉ thiếu bản gốc của bước 1 — bàn trống, đã có bản offline).

| Bước | Trong bài? | Trạng thái bàn (đọc từ ảnh gốc 288×288) |
|---|---|---|
| **1** | ✅ | Bàn **9×9 trống hoàn toàn**; ô `(1,1)` tô hồng = ô bấm đầu tiên |
| **2** | ✅ | Mở 5 ô "1": `(2,1)`, `(2,2)`, `(2,3)`, `(2,4)`, `(1,4)`; highlight: cyan `(1,4)`, hồng `(1,5)`/`(2,5)`, xanh lá `(3,3)–(3,5)` |
| **3** | ➕ **mới** | Thêm ô "1" ở `(3,4)`, `(3,5)`; **cyan** `(2,3)`; **hồng** `(3,2)`; **xanh lá "2"** `(3,3)` |
| **4** | ✅ | Xuất hiện **cờ đầu tiên** ở `(3,2)` và **số "2" đầu tiên** ở `(3,3)` |
| **5** | ➕ **mới** | Ô `(3,2)` hiện **biểu tượng mìn/cờ**; **cyan "1"** `(3,1)`; **hồng** `(4,1)`, `(4,2)` |
| **6** | ➕ **mới** | Bàn mở thêm: `(4,1)`="1", **cyan "1"** `(4,2)`, **hồng** `(4,3)`, `(5,1)–(5,3)` |
| **7** | ✅ | Vùng mở rộng thành khối lớn; bắt đầu có **cột số dọc theo biên** |
| **8** | ➕ **mới** | Mở tới **cột 6–7**; xuất hiện **"4"** ở `(7,3)`; **xanh lá** `(5,3)–(5,5)`; hồng `(1,5)`, `(4,5)` |
| **9** | ✅ | Bàn tiếp tục mở sang phải; có **"4"** và **"3"** |
| **10** | ➕ **mới** | Mở tới **cột 7–8**; xuất hiện **"3" đỏ** ở `(5,3)`, `(5,4)`; **"4"** `(7,3)`; cyan "2" `(1,6)` |
| **11** | ✅ | Bàn mở tới **cột 7**, lộ vùng bên phải |
| **12** | ➕ **mới** | Mở thêm **cột 8**; **hồng** `(1,7)`, **tím nhạt "1"** `(2,7)`, **xanh lá nhạt** `(1,9)`, `(2,9)`, `(3,9)` |
| **13** | ✅ | Mở gần hết nửa trên; lộ **dải số ở biên phải** |
| **14** | ➕ **mới** | Gần kín bàn; **"4" tím** `(7,3)`, `(7,4)`; **hồng** `(5,7)`; **cyan** `(6,6)`, `(6,7)`, `(6,8)`; **vàng** `(7,8)`, `(7,9)`; **tím nhạt** `(8,9)`; xanh lá `(8,5)` |
| **15** | ✅ | Gần như toàn bàn đã mở, còn vài ô góc dưới-trái và cột 9 |
| **16** | ✅ | **Ván giải xong** |

**Ảnh gốc đã tải:** `raw/live/img/MS_Minesweeper_9x9_10_example_{2,3,4,5,6,7,8,9,10,11,12,13,14,15,16}.png` (15/16 — thiếu bước 1).

> **Quy ước màu — đã cập nhật nhận định.** Trước đây KB ghi `[KHÔNG RÕ: ảnh không có chú giải]`. Sau khi đọc đủ 15 bước, có thể **suy luận có căn cứ** (nhưng **vẫn chưa có legend chính thức**):
>
> | Màu | Suy luận từ chuỗi |
> |---|---|
> | **Xanh lá** | ô/số **đã biết** được dùng làm **tiền đề** cho lập luận ở bước đó |
> | **Cyan** | ô **đang được quyết định** ở bước đó |
> | **Hồng / tím / vàng** | các **nhóm ô khác nhau trong cùng một lập luận** — bằng chứng: bước 14 dùng **đồng thời** hồng, cyan, vàng, tím nhạt cho các nhóm khác nhau. |
>
> ⚠️ Đây là **suy luận của người biên soạn từ 15 ảnh**, **không phải** quy ước do nguồn công bố. Mô tả Commons chỉ nói: "Some cells are highlighted so explanations of the logic used to solve the board from that point can be in terms of those cells" — **không** định nghĩa từng màu.

### 6.3 Bảy ảnh biến thể

| Tệp | Nhãn trong bài | Nội dung đọc được |
|---|---|---|
| `Tentaizu_puzzle.png` | "A tentaizu puzzle" | Lưới **6×6** nền **nâu đỏ**, **số trắng**, có **sao vàng** |
| `Minesweeper_games2relaxnet.png` | "Online, non-rectangular" | Ảnh chụp web: bàn **vàng hình bí ngô**, ô đen khoét mắt/miệng |
| `Cube_Minesweeper_3D.png` | "3D" | Bàn **khối lập phương 3D**; **mìn hình cầu gai**; có **vụ nổ** |
| `Firefox_Hexagon_Minesweeper_-_fr.png` | "Hexagonal" | Bàn **lục giác**, **giao diện tiếng Pháp "DéMineur"**; có **mặt cười**, bộ đếm **"12"** và **"1 7"** |
| `Xbomb_triangles.png` | "Triangular" | Bàn **tam giác**, tiêu đề **"Xbomb V2.1a"**, **"Time : 38"**, ký hiệu **UXB** |
| `Firefox_Multiple_mines.png` | "Multiple mines in cells" | **Nhiều mìn trong một ô**, số hiển thị **tới 17**, tiêu đề **"Mines"**, bộ đếm **"378"**, **chú giải 9/6/4/3/1/0** |
| `Emoji_Minesweeper.png` | "Emoji minesweeper" | Bàn **emoji 9×9**, **bom tím**, nút **NEW**; bộ đếm **000 / 037 / 029** |

### 6.4 Ảnh/biểu tượng KHÔNG thuộc nội dung bài

| Tệp | Nội dung |
|---|---|
| `Symbol_support_vote.svg.png` | Biểu tượng "**good article**" của Wikipedia (vòng xanh + dấu cộng) ở góc tiêu đề — **không liên quan Minesweeper** |
| `enwiki-25.svg` | Logo Wikipedia **kỷ niệm 25 năm** — icon quả địa cầu, 50×50 |
| `wikipedia-wordmark-en-25.svg` | Wordmark "**WIKIPEDIA 25**", rộng 8.75em |
| `wikipedia-tagline-en-25.svg` | Tagline "**The Free Encyclopedia**", 140×11 |
| `mediawiki_compact.svg` | Logo MediaWiki, 25×25, `alt="Powered by MediaWiki"` |
| `wikimedia.svg` | Logo Wikimedia Foundation, 25×25 |

### 6.5 Bảng tổng hợp nhanh (nguồn: `raw/images/_image_descriptions.md`)

| Tệp | Loại | Nội dung chính | Có UI (đồng hồ/bộ đếm/mặt cười)? |
|---|---|---|---|
| `Kmines_Expert_Game_with_Numbers_1-8.png` | Ảnh chụp bàn | Ván Expert 30×16 hoàn tất, đủ số 1–8, cờ đỏ | Không (crop) |
| `Minesweeper_9x9_10_example_{1,2,4,7,9,11,13,15,16}.png` | Sơ đồ minh hoạ | Bàn 9×9/10 mìn, 9 bước từ trống đến giải xong | Không (crop) |
| `Tentaizu_puzzle.png` | Câu đố | Lưới 6×6 nâu đỏ, số trắng, sao vàng | Không |
| `Minesweeper_games2relaxnet.png` | Ảnh chụp web | Bàn vàng hình bí ngô, ô đen khoét mắt/miệng | Không |
| `Cube_Minesweeper_3D.png` | Ảnh chụp | Bàn khối lập phương 3D, mìn cầu gai, vụ nổ | Không |
| `Firefox_Hexagon_Minesweeper_-_fr.png` | Ảnh chụp cửa sổ | Bàn lục giác, giao diện Pháp "DéMineur" | **Có**: mặt cười, "12", "1 7" |
| `Xbomb_triangles.png` | Ảnh chụp cửa sổ | Bàn tam giác, "Xbomb V2.1a", "Time : 38" | **Có**: Time 38, UXB |
| `Firefox_Multiple_mines.png` | Ảnh chụp cửa sổ | Nhiều mìn/ô, số tới 17, tiêu đề "Mines" | **Có**: "378", chú giải 9/6/4/3/1/0 |
| `Emoji_Minesweeper.png` | Ảnh chụp app | Bàn emoji 9×9, bom tím, nút NEW | **Có**: 000 / 037 / 029 |
| `Symbol_support_vote.svg.png` | Icon | Vòng xanh + dấu cộng (bài tốt) | Không |
| 5 tệp `.svg` | Logo | Địa cầu 25 năm, wordmark "WIKIPEDIA 25", tagline, logo MediaWiki/Wikimedia | Không |

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị |
|---|---|
| Số ảnh PNG | 16 |
| Số ảnh nội dung trò chơi | 16 (gồm 1 icon không liên quan) |
| Số ảnh chuỗi 9×9 | 9 |
| Số ảnh biến thể | 7 |
| Kích thước bàn 9×9 | 81 ô |
| Kích thước bàn Expert (lead image) | 30×16 = 480 ô |
| Số mìn bàn 9×9 | 10 |
| Số mìn bàn Expert | 99 |
| Số bước trong chuỗi ảnh | 9 (đánh số 1,2,4,7,9,11,13,15,16) |
| Số màu số trong KMines | 8 (1→8, mỗi số một màu) |
| Số ảnh có UI đọc được | 4 (hexagon, xbomb, multiple mines, emoji) |

> **Lưu ý về đánh số ảnh:** chuỗi có 9 ảnh nhưng số trong tên tệp là **1, 2, 4, 7, 9, 11, 13, 15, 16** — **không liên tục**. Đây là **số thứ tự bước trong một chuỗi gốc dài hơn** (có thể 16 bước), nhưng nguồn chỉ cung cấp 9 ảnh. `[KHÔNG RÕ: nguồn không cung cấp 7 bước còn lại (3, 5, 6, 8, 10, 12, 14)]`

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **9 ảnh chuỗi 9×9 là ảnh crop chỉ có lưới** → **không thể đọc đồng hồ/bộ đếm/mặt cười** từ chúng.
2. **Không có chú giải màu** cho các ô pastel (hồng/xanh lơ/xanh lá) → `[KHÔNG RÕ]`.
3. **Chuỗi ảnh thiếu 7 bước** (số trong tên tệp không liên tục).
4. **`Symbol_support_vote.svg.png` không phải ảnh nội dung** — là biểu tượng "good article" của Wikipedia.
5. **5 tệp SVG chỉ là logo** — không mang tri thức trò chơi.
6. **Không có ảnh nào hiển thị chording** hay thao tác chuột — nguồn chỉ mô tả bằng chữ.
7. **Không có ảnh nào hiển thị minecount âm** hay trạng thái thua.
8. **Ảnh lead (KMines) không có UI** nên không đọc được thời gian hoàn thành.

## Nguồn gốc (Provenance)

- `Minesweeper (video game) - Wikipedia.html` — mục *Objective and strategy* danh sách 9 ảnh (raw dòng 28–37), mục *Variants* danh sách 7 ảnh (raw dòng 58–64), ảnh lead (raw dòng 5).
- Mô tả từng ảnh: [`raw/images/_image_descriptions.md`](../raw/images/_image_descriptions.md) — 43.113 byte.
- Danh mục kỹ thuật 27 tệp: [`raw/assets/_assets_digest.md`](../raw/assets/_assets_digest.md).

## Chủ đề liên quan (Related)

- [01 — Luật chơi](01_gameplay-rules-and-objective.md)
- [03 — Các biến thể](03_variants.md)
- [04 — Thi đấu và kỷ lục](04_competitive-play.md)

