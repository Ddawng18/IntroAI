---
source: Dpll1.png … Dpll11(1).png (12 ảnh minh hoạ) + mục "Visualization" của DPLL algorithm - Wikipedia.html
topics: [visualization, minh hoạ trực quan, implication graph, decision tree, backtracking, CNF 8 mệnh đề]
last_processed: 2026-12-09
---

# 06 — Minh hoạ trực quan: 11 bước chạy DPLL với quay lui theo thời gian

## Tóm tắt (Summary)

Gallery *Visualization* của nguồn gồm **11 bước** (12 tệp ảnh, vì `Dpll11.png` dùng ở infobox và `Dpll11(1).png` dùng ở bước 11 — **cùng nội dung, khác kích thước**). Ba tính chất của thuật toán gốc 1961: **dựa trên tìm kiếm**, **là nền tảng cho hầu hết SAT solver hiện đại**, **không dùng learning và không dùng non-chronological backtracking** (hai kỹ thuật này ra đời **1996**).

Điểm quan trọng: **công thức CNF được minh hoạ chỉ xuất hiện trong ảnh, không có trong phần chữ của bài viết**. Đọc trực tiếp từ ảnh, công thức gồm **8 mệnh đề** trên 4 biến $a, b, c, d$:

```text
(a’ + b + c)
(a + c + d)
(a + c + d’)
(a + c’ + d)
(a + c’ + d’)
(b’ + c’ + d)
(a’ + b + c’)
(a’ + b’ + c)
```

Nghiệm tìm được: **$a = 1, b = 1, c = 1, d = 1$** (bước 11: cả 8 mệnh đề chuyển xanh).

## Nội dung chi tiết (Detailed content)

### 6.1 Ba tính chất của DPLL nguyên bản 1961 (raw dòng 103–105)

1. "It is based on **search**."
2. "It is the **basis for almost all modern SAT solvers**."
3. "It **does not use learning or non-chronological backtracking** (introduced in **1996**)."

### 6.2 Quy ước ký hiệu trong ảnh

| Ký hiệu trên ảnh | Nghĩa |
|---|---|
| `+` | phép **OR** (tuyển) |
| `’` (U+2019) | phép **phủ định** (NOT) |
| `( … )` | một **mệnh đề (clause)** |
| chữ đậm đen | literal |
| nhãn `0` / `1` trên cạnh | giá trị gán cho biến (0 = False, 1 = True) |
| `⇐ Decision` | nhánh vừa **quyết định** |
| `⇐ Forced Decision` | nhánh bị **ép** (do lan truyền) |
| `⇐ Backtrack` | mức đang **quay lui** |
| `Conflict!` | implication graph cho thấy **mâu thuẫn** |
| `Implication Graph` | nhãn của đồ thị lan truyền |

### 6.3 Quy ước màu (đo trực tiếp từ pixel, không ảnh nào có legend riêng)

| Màu | Mã đo được | Ý nghĩa |
|---|---|---|
| **Vàng nhạt** | `#FFFF99` | mệnh đề **chưa được thoả mãn** / biến chưa gán |
| **Xanh lá** | `#00FF00` | mệnh đề **đã thoả mãn** (có literal đúng); cũng là ô vuông "SAT" |
| **Cam** | `#FF9900` | **hai mệnh đề đang mâu thuẫn** (bị ép giá trị đối lập cho cùng một biến) |
| **Cyan nhạt** | `#CCFFFF` | nền của **node** (tròn ở cây quyết định, ellipse ở implication graph) |
| **Đỏ** | `#FF0000` | ô vuông **conflict**; vạch đỏ đánh dấu mâu thuẫn |
| **Xanh dương đậm** | nét đậm | cạnh **quyết định mới** hoặc **quyết định bị ép** |

> Hệ quả đọc hiểu: **màu cam** là dấu hiệu mâu thuẫn **sắp xảy ra** (hai mệnh đề bị ép trái ngược), còn **ô đỏ** là mâu thuẫn **đã xảy ra** ở nhánh đó. Đây là hai mức khác nhau của cùng một hiện tượng.

### 6.4 Mười một bước

#### Bước 1 — `Dpll1.png`: toàn bộ mệnh đề tạo thành công thức CNF

- **Kích thước:** 120×190 px (bản gốc 149×236).
- **Nội dung:** khối chữ nhật vàng nhạt chứa **8 dòng**, mỗi dòng một mệnh đề; **không** có cây, node, mũi tên, nhãn.
- **Trạng thái:** chưa gán biến nào, chưa mệnh đề nào thoả mãn.

#### Bước 2 — `Dpll2.png`: chọn một biến

- **Kích thước:** 250×157 px.
- Bên trái: khối 8 mệnh đề **vẫn toàn vàng**.
- Bên phải: **một node tròn duy nhất** (≈20 px), nền cyan, chữ **`a`** — **node gốc** vừa được tạo, **chưa gán giá trị**, **chưa có cạnh**.

#### Bước 3 — `Dpll3.png`: ra quyết định $a = \text{False } (0)$

- **Kích thước:** 250×133 px.
- **Ba mệnh đề chuyển xanh**: `(a’ + b + c)`, `(a’ + b + c’)`, `(a’ + b’ + c)` — đúng ba mệnh đề **chứa literal `a’`**; năm mệnh đề còn lại vẫn vàng.
- Cây: node `a` + **một cạnh xanh dương có mũi tên**, nhãn **`0`**, **chưa có node đích** (nhánh vừa mở).
- Nhãn **`⇐ Decision`** bên phải cạnh.

> **Bài học:** gán $a=0$ làm **đúng ngay** mọi mệnh đề chứa `a’`. Đây chính là cơ chế "loại mệnh đề đã đúng" của DPLL.

#### Bước 4 — `Dpll4.png`: implication graph cho thấy mâu thuẫn

- **Kích thước:** 250×166 px.
- **Hai mệnh đề màu cam**: `(a + c + d)` và `(a + c + d’)` — hai mệnh đề bị **ép giá trị trái ngược cho `d`**.
- **Cây quyết định:** `a` → `b` → `c`, mỗi cạnh nhãn **`0`**; từ `c` một cạnh nữa dẫn tới **ô vuông đỏ** (conflict).
- **Implication graph 4 node** (góc dưới phải), bố trí 2×2:

| Vị trí | Node | Nhãn cạnh |
|---|---|---|
| trên-trái | `a=0` | — |
| trên-phải | `d=1` | cạnh ngang trên có nhãn `(a + c + d)` |
| dưới-trái | `c=0` | — |
| dưới-phải | `d=0` | cạnh ngang dưới có nhãn `(a + c + d’)` |

- Bốn cạnh nối hình chữ **X**; hai cạnh chéo (`a=0→d=0`, `c=0→d=1`) **không có nhãn**.
- Giữa `d=1` và `d=0` có **vạch đỏ nhỏ** đánh dấu mâu thuẫn; bên phải ghi **`Conflict!`**.

> **Đọc implication graph:** `a=0` và `c=0` cùng **ép** `d`; hai mệnh đề ép `d=1` và `d=0` → **không thể đồng thời đúng** → mâu thuẫn.

#### Bước 5 — `Dpll5.png`: quay lui về mức ngay trên và ép giá trị ngược lại cho `c`

- **Kích thước:** 250×157 px.
- **Hai mệnh đề cam trở lại vàng** (dòng 2–3) và **hai mệnh đề xanh trở lại vàng** (dòng 4–5) → giá trị của `c` đã **bị bỏ gán** khi quay lui.
- `a=0`, `b=0` vẫn còn → các mệnh đề chứa `a’` và `b’` vẫn xanh.
- Cây: `a` → `b` → `c` (nhãn `0`); từ `c` vẫn có cạnh nhãn `0` tới **ô đỏ**.
- Nhãn **`⇐ Backtrack`** trỏ vào node `c`.

#### Bước 6 — `Dpll6.png`: quyết định bị ép vẫn dẫn tới mâu thuẫn khác

- **Kích thước:** 250×162 px.
- **Bộ đôi cam dịch từ dòng 2–3 sang dòng 4–5**: `(a + c’ + d)` và `(a + c’ + d’)` → mâu thuẫn giờ nằm ở nhóm mệnh đề chứa `c’`, ứng với **`c = 1`**.
- Cây: từ `c` **tách hai nhánh**, cả hai dẫn tới **ô đỏ** (nhãn 0 và nhãn 1).
- Nhãn **`⇐ Forced Decision`** trỏ vào nhánh `1`.
- Implication graph (đọc lại từ ảnh gốc 612×397): `a=0` → `d=1` nhãn **`(a + c’ + d)`**; `c=1` → `d=0` nhãn **`(a + c’ + d’)`**. Hai nhãn **khác nhau**; giữa `d=1` và `d=0` là **thanh dọc đỏ**; bên phải ghi `Conflict!`.

#### Bước 7 — `Dpll7.png`: quay lui về mức trước và ra quyết định bị ép cho `b`

- **Kích thước:** 250×141 px.
- Mệnh đề dòng 6 `(b’ + c’ + d)` **chuyển từ xanh về vàng** → giá trị của `b` đã bị bỏ; chỉ còn `a = 0` giữ nguyên nên **ba mệnh đề chứa `a’`** còn xanh.
- Cây: `a`→`b` (nhãn `0`), `b`→`c` (nhãn `0`); từ `b` có **nhánh mới màu xanh dương** nhãn **`1`** chưa có node đích; nhãn **`⇐ Forced Decision`**.
- Từ `c` tách hai nhánh `0` và `1`, **cả hai vào ô đỏ**.

#### Bước 8 — `Dpll8.png`: ra quyết định mới nhưng lại mâu thuẫn

- **Kích thước:** 250×164 px.
- **Bộ đôi cam quay lại dòng 2–3**, ứng với **`c = 0`**.
- Cây **giờ có 2 tầng nhánh**: `a`→`b`; từ `b` tách `c` **trái** (nhãn 0) và `c` **phải** (nhãn 1); `c` trái tách tiếp hai nhánh → **ô đỏ**.
- (Dòng 6 `(b’ + c’ + d)` xanh vì `b=1` → `b’` sai nhưng `c’` đúng.)

#### Bước 9 — `Dpll9.png`: quyết định bị ép lại dẫn tới mâu thuẫn

- **Kích thước:** 250×159 px.
- Khối mệnh đề **giống hệt Dpll6** (cam ở dòng 4–5, ứng `c = 1`).
- Cây: `a`→`b`→ hai node `c`; mỗi `c` tách hai nhánh → **bốn ô đỏ cùng hàng**; nhánh `1` của `c` phải được vẽ **màu xanh dương** (ép).
- Nhãn **`⇐ Forced Decision`**.

> **Đọc lại từ ảnh gốc 627×400:** khối mệnh đề **giống hệt Dpll6** (cam ở dòng 4–5, ứng `c = 1`); implication graph có nhãn trên **`(a + c’ + d)`**, nhãn dưới **`(a + c’ + d’)`**; thanh dọc đỏ giữa `d=1` và `d=0`; chữ `Conflict!` bên phải.

#### Bước 10 — `Dpll10.png`: quay lui tới tận gốc `a`

- **Kích thước:** 250×159 px.
- **Cả 8 mệnh đề đều vàng nhạt** — **không còn dòng xanh hay cam nào** → **toàn bộ biến đã bị bỏ gán**.
- Cây **vẫn giữ nguyên toàn bộ cấu trúc đã khám phá**: `a`, `b`, hai `c`; mỗi `c` tách hai nhánh `0`/`1` → **bốn ô đỏ**.
- Nhãn **`⇐ Backtrack`** trỏ vào **node gốc `a`**.

> **Đây là minh hoạ rõ nhất của "quay lui theo thời gian"**: quay về gốc, xoá mọi gán, nhưng **giữ lại cây đã khám phá**.

#### Bước 11 — `Dpll11(1).png` (gallery) và `Dpll11.png` (infobox): tiếp tục và implication graph cuối cùng

- `Dpll11(1).png`: 250×169 px; `Dpll11.png`: 330×223 px (infobox hiển thị 300×202).
- Cả **8 mệnh đề đều xanh lá** → nghiệm **$a=1, b=1, c=1, d=1$** thoả mãn toàn bộ công thức.
- Có **5 ô đỏ** (các nhánh thất bại) + **1 ô xanh** nhãn **`⇐ SAT`**.
- Implication graph cuối được vẽ ở dưới.
- Đây chính là chú thích infobox: "After 5 fruitless attempts *(red)*, choosing the variable assignment *a*=1, *b*=1 leads, after unit propagation *(bottom)*, to success *(green)*: the top left CNF formula is satisfiable."

### 6.5 Bảng tổng hợp 11 bước

| Bước | Ảnh | Hành động | Trạng thái mệnh đề | Cây / Graph |
|---|---|---|---|---|
| 1 | Dpll1 | — | 8 vàng | chưa có |
| 2 | Dpll2 | chọn biến `a` | 8 vàng | node `a` |
| 3 | Dpll3 | **quyết định** `a=0` | 3 xanh, 5 vàng | cạnh `0` |
| 4 | Dpll4 | (sau vài quyết định) | 6 xanh, **2 cam** | 3 node + ô đỏ; **IG 4 node + Conflict!** |
| 5 | Dpll5 | **backtrack** về mức trên, ép `c` | 5 xanh, 3 vàng | `⇐ Backtrack` |
| 6 | Dpll6 | **forced decision** | 6 xanh, **2 cam** (dòng 4–5) | 2 nhánh → 2 ô đỏ; IG + Conflict! |
| 7 | Dpll7 | backtrack, ép `b` | 3 xanh, 5 vàng | `⇐ Forced Decision` |
| 8 | Dpll8 | quyết định mới | 6 xanh, **2 cam** (dòng 2–3) | 2 node `c` |
| 9 | Dpll9 | forced decision | 6 xanh, **2 cam** (dòng 4–5) | **4 ô đỏ**; IG + Conflict! |
| 10 | Dpll10 | **backtrack về gốc** | **8 vàng** | `⇐ Backtrack` ở gốc |
| 11 | Dpll11 / Dpll11(1) | tiếp tục → **SAT** | **8 xanh** | 5 ô đỏ + 1 ô xanh `⇐ SAT` |

### 6.6 Đọc được gì từ chuỗi ảnh mà phần chữ không nói

1. **Công thức cụ thể** (8 mệnh đề, 4 biến) — chỉ có trong ảnh.
2. **Nghiệm cụ thể** $a=b=c=d=1$ — suy ra từ bước 11 (tất cả xanh).
3. **Số nhánh thất bại: 5** — từ 5 ô đỏ ở bước 11 và từ chú thích infobox ("5 fruitless attempts").
4. **Thứ tự biến được chọn: `a`, `b`, `c`** — không có biến `d` được chọn làm quyết định; `d` chỉ xuất hiện như **hệ quả lan truyền** trong implication graph.
5. **Cơ chế "cam" vs "đỏ"**: cam = hai mệnh đề bị ép trái ngược (mâu thuẫn tiềm ẩn); đỏ = nhánh đã thất bại.
6. **Quay lui theo thời gian** thể hiện ở bước 10: quay về **gốc**, xoá **mọi** gán.

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị |
|---|---|
| Số bước minh hoạ | 11 |
| Số tệp ảnh | 12 (Dpll1–Dpll10, Dpll11, Dpll11(1)) |
| Số mệnh đề trong công thức | 8 |
| Số biến | 4 ($a, b, c, d$) |
| Nghiệm | $a=1, b=1, c=1, d=1$ |
| Số nhánh thất bại | 5 (5 ô đỏ) |
| Số node trong implication graph | 4 |
| Số màu dùng để mã hoá trạng thái | 6 |
| Năm non-chronological backtracking ra đời | 1996 |
| Kích thước ảnh nhỏ nhất | 120×190 px (Dpll1) |
| Kích thước ảnh lớn nhất | 330×223 px (Dpll11) |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Công thức chỉ có trong ảnh**, không có trong phần chữ. Nếu chỉ đọc văn bản, bạn **không biết** ví dụ minh hoạ giải công thức nào.
2. **Không ảnh nào có legend** — bảng màu ở §6.3 là **đo pixel + suy luận từ ngữ cảnh**, không phải nguồn cung cấp.
3. **`Dpll11.png` và `Dpll11(1).png` là hai tệp khác nhau** (330×223 vs 250×169) nhưng **cùng nội dung**; không phải trùng lặp dữ liệu.
4. **Implication graph không hiện ở mọi bước** — chỉ ở các bước 4, 6, 9, 11 (+11(1)). Các bước 5, 7, 10 không có.
5. **Nhãn trong implication graph có thể đọc nhầm** giữa `(a + c’ + d)` và `(a + c’ + d’)` — chữ quá nhỏ (~3 px). `[KHÔNG RÕ]`.
6. **Đây là minh hoạ quay lui THEO THỜI GIAN** (chronological), không phải CDCL: không có clause learning, không có backjumping. Không được dùng chuỗi ảnh này để giải thích CDCL.
7. **Số nhánh thất bại = 5** khớp giữa chú thích infobox và 5 ô đỏ ở bước 11 — nhưng slide/ảnh không đánh số nhánh, nên phải đếm thủ công.
8. **Bước 4 mô tả "sau vài quyết định"** — nghĩa là bước 4 **gộp** nhiều lần gán (a, b, c) chứ không phải một bước đơn. Chuỗi ảnh **không phải** một bước = một phép gán.

## Nguồn gốc (Provenance)

- Mục *Visualization* của `DPLL algorithm - Wikipedia.html` (raw dòng 127–148): 3 tính chất + danh sách 11 ảnh kèm chú thích.
- Mô tả từng ảnh: [`raw/images/_image_descriptions.md`](../raw/images/_image_descriptions.md) — 38.294 byte, 717 dòng, 17 mục ảnh.
- Ảnh gốc: 12 tệp PNG trong thư mục nguồn (xem [`_inventory.md`](../_inventory.md) mục 2–13).
- Chú thích infobox (raw dòng 7): "After 5 fruitless attempts *(red)*, choosing the variable assignment *a*=1, *b*=1 leads, after unit propagation *(bottom)*, to success *(green)*: the top left CNF formula is satisfiable."

## Chủ đề liên quan (Related)

- [02 — Unit propagation và pure literal](02_cnf-sat-splitting-unit-propagation.md)
- [03 — Mã giả DPLL](03_dpll-pseudocode.md)
- [05 — 5 quy tắc hình thức (Propagate/Pure/Decide/Backtrack/Fail)](05_formalization-sequent-rules.md)
- [07 — CDCL: khác gì so với minh hoạ này](07_related-algorithms-cdcl.md)
- Skill [`../skill_set/trace-dpll-execution/SKILL.md`](../../skill_set/trace-dpll-execution/SKILL.md)
