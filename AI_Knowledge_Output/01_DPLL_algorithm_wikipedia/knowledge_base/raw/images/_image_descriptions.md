---
source: thư mục ảnh của trang DPLL algorithm (Wikipedia offline)
topics: [DPLL, minh hoạ trực quan, implication graph, backtracking]
last_processed: 2026-12-09
---

# Mô tả nội dung các tệp hình ảnh — DPLL algorithm

> Mô tả do agent đọc trực tiếp từng tệp ảnh. Ghi chú `[KHÔNG RÕ: ...]` ở chỗ chi tiết không đọc được trên ảnh.

**Ghi chú phương pháp:** mỗi ảnh được phóng to 3×–16× (LANCZOS/nearest) để đọc chữ; màu nền từng dòng clause được lấy mẫu pixel trực tiếp để xác định chính xác dòng nào xanh/vàng/cam. Toạ độ ghi trong bài là toạ độ pixel trên **bản cục bộ** (gốc toạ độ ở góc trên-trái), dùng để mô tả vị trí tương đối.

**Quy ước màu quan sát được (áp dụng cho cả 11 ảnh DPLL, không ảnh nào có bảng legend riêng):**

| Màu | Mã màu đo được | Ý nghĩa suy ra từ ngữ cảnh |
|---|---|---|
| Vàng nhạt | `#FFFF99` (255,255,153) | Clause chưa được thoả mãn / các biến còn chưa gán (trạng thái "undefined") |
| Xanh lá | `#00FF00` (0,255,0) | Clause đã **thoả mãn** (có literal đúng) — hoặc ô vuông "SAT" ở bước cuối |
| Cam | `#FF9900` (255,153,0) | Hai clause đang **mâu thuẫn** (bị ép giá trị đối lập cho cùng một biến) |
| Xanh cyan nhạt | `#CCFFFF` (204,255,255) | Nền của **node** (hình tròn ở cây quyết định, hình ellipse ở implication graph) |
| Đỏ | `#FF0000` (255,0,0) | Ô vuông **conflict** (nhánh dẫn tới mâu thuẫn) và vạch đỏ đánh dấu mâu thuẫn trong implication graph |
| Xanh dương | (nét đậm, xanh thuần) | Cạnh **quyết định mới** (Decision) hoặc **quyết định bị ép** (Forced Decision) |

**Chú ý chung về ký hiệu:** trong mọi ảnh, phép OR được viết bằng dấu `+`, phủ định được viết bằng dấu nháy đơn `’` (U+2019, không phải `'`), clause đặt trong ngoặc tròn; chữ trong khối clause là **chữ đậm (bold) màu đen**. Toàn bộ 8 clause giống hệt nhau ở mọi ảnh (chỉ khác màu nền từng dòng). Bộ 8 clause đó là:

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

---

## Dpll1.png

**Ngữ cảnh trong bài:** Ảnh mở đầu chuỗi minh hoạ — chỉ trình bày CNF formula gồm 8 clause, chưa gán biến nào, chưa có cây.
**Kích thước hiển thị:** 120×190 px (bản gốc trên Wikipedia: 149×236 px)
**Mô tả chi tiết:**
- Nền trắng. Một khối chữ nhật màu **vàng nhạt `#FFFF99`** chiếm gần trọn ảnh (khoảng x 14–104, y 10–175), không có viền.
- Trong khối có đúng **8 dòng**, mỗi dòng một clause, chữ đen đậm, cỡ chữ đều nhau, giãn dòng đều; lề trái của các dòng thẳng hàng.
- **Không** có cây, node, mũi tên, số, hay nhãn chú thích nào khác. Không có legend.
- Vì tất cả đều vàng nhạt nên trạng thái là "chưa có biến nào được gán, chưa clause nào thoả mãn".

**Văn bản/công thức đọc được trên ảnh:**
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
**Liên kết:** dùng ở bước 1 của gallery "Visualization" (chú thích: "All clauses making a CNF formula").

---

## Dpll2.png

**Ngữ cảnh trong bài:** Bước 2 — chọn một biến để bắt đầu; biến `a` được đưa lên thành node gốc của cây quyết định.
**Kích thước hiển thị:** 250×157 px (bản gốc: 404×253 px)
**Mô tả chi tiết:**
- **Bên trái:** khối clause 8 dòng, nền **vàng nhạt `#FFFF99`** toàn bộ (giống Dpll1), chữ đen đậm, cùng thứ tự clause như Dpll1.
- **Bên phải:** đúng **một node** duy nhất — hình tròn nhỏ (đường kính ≈20 px) ở góc trên bên phải, tâm khoảng (228, 19); **nền cyan nhạt `#CCFFFF`**, viền xám đậm mảnh, bên trong là chữ **`a`** in đậm màu đen.
- Chưa có cạnh nào, chưa có nhãn `0`/`1`, chưa có ô vuông đỏ — đây là node gốc vừa được tạo, chưa gán giá trị.
- Không có legend, không có chú thích chữ.

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)
(a + c + d)
(a + c + d’)
(a + c’ + d)
(a + c’ + d’)
(b’ + c’ + d)
(a’ + b + c’)
(a’ + b’ + c)

a
```
**Liên kết:** dùng ở bước 2 của gallery (chú thích: "Pick a variable").

---

## Dpll3.png

**Ngữ cảnh trong bài:** Bước 3 — ra quyết định `a = False (0)`; các clause chứa `a’` lập tức thành đúng nên chuyển xanh.
**Kích thước hiển thị:** 250×133 px (bản gốc: 475×252 px)
**Mô tả chi tiết:**
- **Khối clause bên trái** (khoảng x 9–67, y 17–125): 8 dòng như cũ, nhưng **đổi màu theo giá trị a = 0**:
  - Dòng 1 `(a’ + b + c)` — **xanh lá `#00FF00`**
  - Dòng 2 `(a + c + d)` — vàng nhạt
  - Dòng 3 `(a + c + d’)` — vàng nhạt
  - Dòng 4 `(a + c’ + d)` — vàng nhạt
  - Dòng 5 `(a + c’ + d’)` — vàng nhạt
  - Dòng 6 `(b’ + c’ + d)` — vàng nhạt
  - Dòng 7 `(a’ + b + c’)` — **xanh lá**
  - Dòng 8 `(a’ + b’ + c)` — **xanh lá**
  - (Tức đúng ba clause chứa literal `a’` chuyển xanh; năm clause còn lại vẫn vàng.)
- **Bên phải:** một node tròn `a` ở góc trên phải, tâm khoảng (193, 16), nền cyan, viền xám, chữ `a` đậm.
- Từ mép dưới-trái của node `a` phát ra **một đường thẳng màu xanh dương đậm**, đi xuống–sang trái, kết thúc bằng **mũi tên nhọn màu xanh** tại khoảng (158, 43). Đầu mút này **không có node con** — nhánh quyết định vừa mở, chưa dẫn tới đâu.
- Nhãn **`0`** màu xám đặt phía trên đường xanh, khoảng (167, 28).
- Bên phải đường xanh, khoảng (195–250, 33–42): dòng chữ **`⇐ Decision`** (một glyph mũi tên kép chỉ sang trái, màu xám đậm, rồi chữ "Decision" màu đen).
- Không có ô vuông đỏ (chưa conflict).

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)      [nền xanh lá]
(a + c + d)       [nền vàng nhạt]
(a + c + d’)      [nền vàng nhạt]
(a + c’ + d)      [nền vàng nhạt]
(a + c’ + d’)     [nền vàng nhạt]
(b’ + c’ + d)     [nền vàng nhạt]
(a’ + b + c’)     [nền xanh lá]
(a’ + b’ + c)     [nền xanh lá]

a
0
⇐ Decision
```
**Liên kết:** dùng ở bước 3 của gallery (chú thích: "Make a decision, variable a = False (0), thus green clauses becomes True").

---

## Dpll4.png

**Ngữ cảnh trong bài:** Bước 4 — sau vài quyết định, implication graph cho thấy một mâu thuẫn.
**Kích thước hiển thị:** 250×166 px (bản gốc: 617×409 px)
**Mô tả chi tiết:**
- **Khối clause (góc trên-trái, x ≈4–48):** 8 dòng; lần này có **hai dòng màu cam `#FF9900`**:
  - Dòng 1 `(a’ + b + c)` — xanh lá
  - Dòng 2 `(a + c + d)` — **cam**
  - Dòng 3 `(a + c + d’)` — **cam**
  - Dòng 4 `(a + c’ + d)` — xanh lá
  - Dòng 5 `(a + c’ + d’)` — xanh lá
  - Dòng 6 `(b’ + c’ + d)` — xanh lá
  - Dòng 7 `(a’ + b + c’)` — xanh lá
  - Dòng 8 `(a’ + b’ + c)` — xanh lá
  - (Hai clause cam chính là hai clause bị ép giá trị trái ngược cho `d`.)
- **Cây quyết định (phần trên, hơi chéo):** ba node tròn nhỏ (đường kính ≈12 px), nền cyan, viền xám, chữ đậm:
  - `a` ở trên cùng bên phải, tâm ≈(145, 11)
  - `b` ở dưới–bên trái, tâm ≈(117, 39)
  - `c` ở dưới–bên trái nữa, tâm ≈(104, 69)
  - Từ `c` một cạnh nữa đi xuống–trái tới **ô vuông đặc màu đỏ `#FF0000`** (x 85–98, y 94–104, ≈14×11 px) — dấu hiệu **conflict**.
  - Mỗi cạnh là nét mảnh màu xám đậm/nâu, có **đầu mũi tên nhỏ màu đen** ở phía node con; mỗi cạnh mang nhãn **`0`** màu xám đặt lệch lên trên–bên trái cạnh đó (ba nhãn `0` cho ba cạnh `a→b`, `b→c`, `c→ô đỏ`).
  - Ở bước này **chưa có chữ "Decision"/"Backtrack"** cạnh cây.
- **Nhãn `Implication Graph`** — chữ màu xám, không đậm, nằm ở **góc dưới bên trái** (khoảng x 25–94, y 133–142), ngay dưới khối clause.
- **Implication graph nhỏ (góc dưới bên phải):** bốn **ellipse** nền cyan nhạt, viền xám (≈25×13 px), bố trí 2×2:
  - trên-trái `a=0` (x 119–144, y 119–132)
  - trên-phải `d=1` (x 180–205, y 119–132)
  - dưới-trái `c=0` (x 119–144, y 142–155)
  - dưới-phải `d=0` (x 180–205, y 142–155)
  - Bốn cạnh nối hình chữ X: `a=0 → d=1` (ngang trên, có nhãn **`(a + c + d)`** đặt phía trên cạnh), `c=0 → d=0` (ngang dưới, có nhãn **`(a + c + d’)`** đặt phía dưới cạnh), và hai cạnh chéo `a=0 → d=0`, `c=0 → d=1` **không có nhãn**. Các cạnh có đầu mũi tên nhỏ ở phía node đích.
  - Giữa `d=1` và `d=0` có **một vạch/thanh màu đỏ rất nhỏ** (x ≈193–194, y 135–140) đánh dấu hai giá trị `d` mâu thuẫn nhau; hình dạng chính xác (mũi tên hay dấu chấm than) không phân biệt được ở cỡ 2×6 px.
  - Bên phải cụm này: chữ **`Conflict!`** màu đen, khoảng (210–245, 136–143).
- Không có legend; không có số thứ tự bước trên ảnh.

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)      [nền xanh lá]
(a + c + d)       [nền cam]
(a + c + d’)      [nền cam]
(a + c’ + d)      [nền xanh lá]
(a + c’ + d’)     [nền xanh lá]
(b’ + c’ + d)     [nền xanh lá]
(a’ + b + c’)     [nền xanh lá]
(a’ + b’ + c)     [nền xanh lá]

a
b
c
0
0
0

Implication Graph
a=0        d=1
(a + c + d)
(a + c + d’)
c=0        d=0
Conflict!
```
**Liên kết:** dùng ở bước 4 của gallery (chú thích: "After making several decisions, we find an implication graph that leads to a conflict.").

---

## Dpll5.png

**Ngữ cảnh trong bài:** Bước 5 — quay lui về mức ngay trên và **ép** giá trị ngược lại cho biến vừa quyết định (biến `c`).
**Kích thước hiển thị:** 250×157 px (bản gốc: 443×278 px)
**Mô tả chi tiết:**
- **Khối clause (trái, x ≈5–67, y 14–128):**
  - Dòng 1 `(a’ + b + c)` — **xanh lá**
  - Dòng 2 `(a + c + d)` — vàng nhạt
  - Dòng 3 `(a + c + d’)` — vàng nhạt
  - Dòng 4 `(a + c’ + d)` — vàng nhạt
  - Dòng 5 `(a + c’ + d’)` — vàng nhạt
  - Dòng 6 `(b’ + c’ + d)` — **xanh lá**
  - Dòng 7 `(a’ + b + c’)` — **xanh lá**
  - Dòng 8 `(a’ + b’ + c)` — **xanh lá**
  - (So với Dpll4: hai dòng 2–3 từ cam trở lại vàng, hai dòng 4–5 từ xanh trở lại vàng → giá trị của `c` đã bị **bỏ gán** khi quay lui; `a=0`, `b=0` vẫn còn nên các clause chứa `a’`/`b’` vẫn xanh.)
- **Cây quyết định:** ba node tròn nền cyan (đường kính ≈18 px): `a` tâm ≈(202, 13), `b` tâm ≈(163, 51), `c` tâm ≈(145, 94); mỗi cạnh `a→b`, `b→c` là nét mảnh xám có đầu mũi tên đen ở node con, nhãn **`0`** màu xám nằm lệch trên–trái mỗi cạnh.
- Từ `c`, một cạnh nữa (nhãn **`0`**) đi xuống–trái tới **ô vuông đỏ** (x 118–137, y 127–143) — conflict vẫn được vẽ lại.
- Bên phải node `c`, khoảng (160–215, 90–99): chữ **`⇐ Backtrack`** (glyph mũi tên kép chỉ sang trái, màu xám đậm + chữ "Backtrack" màu đen), **trỏ vào node `c`** — đánh dấu mức đang được quay lui.
- Không có implication graph 4-node ở ảnh này, không có legend.

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)      [nền xanh lá]
(a + c + d)       [nền vàng nhạt]
(a + c + d’)      [nền vàng nhạt]
(a + c’ + d)      [nền vàng nhạt]
(a + c’ + d’)     [nền vàng nhạt]
(b’ + c’ + d)     [nền xanh lá]
(a’ + b + c’)     [nền xanh lá]
(a’ + b’ + c)     [nền xanh lá]

a
b
c
0
0
0
⇐ Backtrack
```
**Liên kết:** dùng ở bước 5 của gallery (chú thích: "Now backtrack to immediate level and by force assign opposite value to that variable").

---

## Dpll6.png

**Ngữ cảnh trong bài:** Bước 6 — quyết định bị ép vẫn dẫn tới một mâu thuẫn khác.
**Kích thước hiển thị:** 250×162 px (bản gốc: 612×397 px)
**Mô tả chi tiết:**
- **Khối clause (góc trên-trái, x ≈4–48):**
  - Dòng 1 `(a’ + b + c)` — xanh lá
  - Dòng 2 `(a + c + d)` — xanh lá
  - Dòng 3 `(a + c + d’)` — xanh lá
  - Dòng 4 `(a + c’ + d)` — **cam**
  - Dòng 5 `(a + c’ + d’)` — **cam**
  - Dòng 6 `(b’ + c’ + d)` — xanh lá
  - Dòng 7 `(a’ + b + c’)` — xanh lá
  - Dòng 8 `(a’ + b’ + c)` — xanh lá
  - (Bộ đôi cam đã **dịch từ dòng 2–3 sang dòng 4–5**, tức mâu thuẫn giờ nằm ở nhóm clause chứa `c’`, ứng với `c = 1`.)
- **Cây quyết định:** ba node tròn cyan nhỏ (≈12–13 px): `a` tâm ≈(146, 9), `b` tâm ≈(117, 37), `c` tâm ≈(105, 68); cạnh `a→b` nhãn `0`, cạnh `b→c` nhãn `0`, đều là nét xám có mũi tên đen ở node con.
- Từ `c` **tách thành hai nhánh**, mỗi nhánh kết thúc bằng **một ô vuông đỏ**:
  - nhánh trái: nhãn **`0`** → ô đỏ (x 85–99, y 92–103)
  - nhánh phải: nhãn **`1`** → ô đỏ (x 111–125, y 92–103)
- Ngay bên phải nhãn `1`, khoảng (130–250, 78–88): chữ **`⇐ Forced Decision`** (mũi tên kép chỉ sang trái + "Forced Decision"), trỏ vào nhánh `1` vừa được ép.
- **Implication graph nhỏ (góc dưới bên phải):** bốn ellipse cyan ≈25×13 px:
  - trên-trái `a=0` (x 119–145, y 118–131)
  - trên-phải `d=1` (x 181–206, y 118–131)
  - dưới-trái `c=1` (x 119–145, y 141–154)
  - dưới-phải `d=0` (x 181–206, y 141–154)
  - cạnh ngang trên `a=0 → d=1` có nhãn **`(a + c’ + d)`** phía trên; cạnh ngang dưới `c=1 → d=0` có nhãn **`(a + c’ + d)`** phía dưới (hai nhãn trông giống nhau; xem mục "Văn bản" bên dưới); hai cạnh chéo `a=0 → d=0` và `c=1 → d=1` không nhãn.
  - giữa `d=1` và `d=0`: một **vạch đỏ rất nhỏ** (x ≈194–195, y 134–139).
  - bên phải: chữ **`Conflict!`** (khoảng x 210–250, y 133–140).

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)      [nền xanh lá]
(a + c + d)       [nền xanh lá]
(a + c + d’)      [nền xanh lá]
(a + c’ + d)      [nền cam]
(a + c’ + d’)     [nền cam]
(b’ + c’ + d)     [nền xanh lá]
(a’ + b + c’)     [nền xanh lá]
(a’ + b’ + c)     [nền xanh lá]

a
b
c
0
1
⇐ Forced Decision

a=0        d=1
(a + c’ + d)
c=1        d=0
(a + c’ + d)
Conflict!
```
- `[KHÔNG RÕ: nhãn dưới của implication graph có thể là "(a + c’ + d’)" — ký tự sau chữ d quá nhỏ (cao ~3 px); nhãn trên đọc chắc chắn là "(a + c’ + d)".]`

**Liên kết:** dùng ở bước 6 của gallery (chú thích: "But a forced decision still leads to another conflict").

---

## Dpll7.png

**Ngữ cảnh trong bài:** Bước 7 — quay lui về mức trước đó và ra một quyết định bị ép (ép `b`).
**Kích thước hiển thị:** 250×141 px (bản gốc: 519×292 px)
**Mô tả chi tiết:**
- **Khối clause (trái, x ≈7–60, y 16–114):**
  - Dòng 1 `(a’ + b + c)` — **xanh lá**
  - Dòng 2 `(a + c + d)` — vàng nhạt
  - Dòng 3 `(a + c + d’)` — vàng nhạt
  - Dòng 4 `(a + c’ + d)` — vàng nhạt
  - Dòng 5 `(a + c’ + d’)` — vàng nhạt
  - Dòng 6 `(b’ + c’ + d)` — vàng nhạt
  - Dòng 7 `(a’ + b + c’)` — **xanh lá**
  - Dòng 8 `(a’ + b’ + c)` — **xanh lá**
  - (Dòng 6 chuyển từ xanh về vàng → giá trị của `b` đã bị bỏ; chỉ còn `a = 0` là giữ nguyên, nên chỉ ba clause chứa `a’` còn xanh.)
- **Cây quyết định:** ba node tròn cyan ≈16 px: `a` tâm ≈(176, 15), `b` tâm ≈(143, 48), `c` tâm ≈(121, 85). Cạnh `a→b` nhãn **`0`**; cạnh `b→c` nhãn **`0`** (nét xám, mũi tên đen ở node con).
- Từ `b` còn phát ra **một nhánh mới màu xanh dương đậm**, đi xuống–sang phải, kết thúc bằng **mũi tên xanh** tại khoảng (166, 75) — **không có node đích**; nhãn **`1`** màu xám đặt cạnh nhánh này (khoảng x 160, y 64).
- Bên phải nhãn `1`, khoảng (170–250, 64–76): chữ **`⇐ Forced Decision`**.
- Từ `c` tách hai nhánh, mỗi nhánh vào **một ô vuông đỏ**: nhãn **`0`** → ô đỏ (x 101–118, y 113–126); nhãn **`1`** → ô đỏ (x 126–142, y 113–126).
- Không có implication graph 4-node, không có legend.

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)      [nền xanh lá]
(a + c + d)       [nền vàng nhạt]
(a + c + d’)      [nền vàng nhạt]
(a + c’ + d)      [nền vàng nhạt]
(a + c’ + d’)     [nền vàng nhạt]
(b’ + c’ + d)     [nền vàng nhạt]
(a’ + b + c’)     [nền xanh lá]
(a’ + b’ + c)     [nền xanh lá]

a
b
c
0
0
1

⇐ Forced Decision
```
**Liên kết:** dùng ở bước 7 của gallery (chú thích: "Backtrack to previous level and make a forced decision").

---

## Dpll8.png

**Ngữ cảnh trong bài:** Bước 8 — ra một quyết định mới nhưng lại dẫn tới mâu thuẫn.
**Kích thước hiển thị:** 250×164 px (bản gốc: 610×399 px)
**Mô tả chi tiết:**
- **Khối clause (góc trên-trái, x ≈5–50):**
  - Dòng 1 `(a’ + b + c)` — xanh lá
  - Dòng 2 `(a + c + d)` — **cam**
  - Dòng 3 `(a + c + d’)` — **cam**
  - Dòng 4 `(a + c’ + d)` — xanh lá
  - Dòng 5 `(a + c’ + d’)` — xanh lá
  - Dòng 6 `(b’ + c’ + d)` — xanh lá
  - Dòng 7 `(a’ + b + c’)` — xanh lá
  - Dòng 8 `(a’ + b’ + c)` — xanh lá
  - (Bộ đôi cam quay lại dòng 2–3, ứng với `c = 0`; dòng 6 xanh vì `b = 1` → `b’` sai nhưng `c’` đúng.)
- **Cây quyết định (giờ có 2 tầng nhánh):** các node tròn cyan ≈13 px:
  - `a` tâm ≈(148, 9)
  - `b` tâm ≈(120, 37)
  - `c` **bên trái** tâm ≈(102, 68) (nhánh `0` từ `b`); `c` **bên phải** tâm ≈(141, 68) (nhánh `1` từ `b`)
  - cạnh `a→b` nhãn **`0`**; `b→c` trái nhãn **`0`**; `b→c` phải nhãn **`1`**
  - `c` trái có hai nhánh: nhãn **`0`** → ô đỏ (x 85–99, y 93–103); nhãn **`1`** → ô đỏ (x 106–119, y 93–103)
  - `c` phải có một nhánh: nhãn **`0`** → ô đỏ (x 127–140, y 93–103). Nhánh `1` của `c` phải **không được vẽ**.
  - Tổng cộng **3 ô vuông đỏ** cùng hàng ngang.
- Bên phải `c` phải, khoảng (150–215, 84–93): chữ **`⇐ Decision`**, trỏ vào node `c` phải (đánh dấu đây là quyết định mới).
- **Implication graph nhỏ (góc dưới bên phải):** bốn ellipse cyan ≈25×13 px:
  - trên-trái `a=0` (x 122–147, y 119–132)
  - trên-phải `d=1` (x 184–209, y 119–132)
  - dưới-trái `c=0` (x 122–147, y 142–155)
  - dưới-phải `d=0` (x 184–209, y 142–155)
  - cạnh ngang trên có nhãn **`(a + c’ + d)`**; cạnh ngang dưới có nhãn **`(a + c’ + d)`** (xem ghi chú); hai cạnh chéo không nhãn.
  - vạch đỏ rất nhỏ giữa `d=1` và `d=0` (x ≈197–198, y 134–139).
  - bên phải: **`Conflict!`**.

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)      [nền xanh lá]
(a + c + d)       [nền cam]
(a + c + d’)      [nền cam]
(a + c’ + d)      [nền xanh lá]
(a + c’ + d’)     [nền xanh lá]
(b’ + c’ + d)     [nền xanh lá]
(a’ + b + c’)     [nền xanh lá]
(a’ + b’ + c)     [nền xanh lá]

a
b
c
c
0
1
0
1
0
⇐ Decision

a=0        d=1
(a + c’ + d)
c=0        d=0
(a + c’ + d)
Conflict!
```
- `[KHÔNG RÕ: nhãn dưới của implication graph có thể có thêm dấu ’ sau chữ d, tức "(a + c’ + d’)"; độ phân giải ảnh không đủ để khẳng định.]`

**Liên kết:** dùng ở bước 8 của gallery (chú thích: "Make a new decision, but it leads to a conflict").

---

## Dpll9.png

**Ngữ cảnh trong bài:** Bước 9 — ra một quyết định bị ép, nhưng lại dẫn tới mâu thuẫn.
**Kích thước hiển thị:** 250×159 px (bản gốc: 627×400 px)
**Mô tả chi tiết:**
- **Khối clause (góc trên-trái, x ≈8–50):**
  - Dòng 1 `(a’ + b + c)` — xanh lá
  - Dòng 2 `(a + c + d)` — xanh lá
  - Dòng 3 `(a + c + d’)` — xanh lá
  - Dòng 4 `(a + c’ + d)` — **cam**
  - Dòng 5 `(a + c’ + d’)` — **cam**
  - Dòng 6 `(b’ + c’ + d)` — xanh lá
  - Dòng 7 `(a’ + b + c’)` — xanh lá
  - Dòng 8 `(a’ + b’ + c)` — xanh lá
  - (Giống hệt Dpll6 — bộ đôi cam ở dòng 4–5, ứng với `c = 1`.)
- **Cây quyết định:** các node tròn cyan ≈13 px: `a` tâm ≈(146, 10), `b` tâm ≈(118, 37), `c` trái tâm ≈(100, 67), `c` phải tâm ≈(138, 67).
  - cạnh `a→b` nhãn **`0`**; `b→c` trái nhãn **`0`**; `b→c` phải nhãn **`1`**
  - `c` trái: nhãn **`0`** → ô đỏ (x 84–97, y 91–101); nhãn **`1`** → ô đỏ (x 104–117, y 90–101)
  - `c` phải: nhãn **`0`** → ô đỏ (x 124–137, y 91–101); nhánh **`1`** được vẽ **màu xanh dương**, đi xuống–phải và kết thúc bằng **mũi tên xanh** tại ô đỏ thứ tư (x 144–157, y 91–102) → **4 ô vuông đỏ** cùng hàng.
  - Nhãn `1` của nhánh xanh nằm khoảng (150, 78).
- Bên phải, khoảng (163–250, 74–83): chữ **`⇐ Forced Decision`**.
- **Implication graph nhỏ (góc dưới bên phải):** bốn ellipse cyan ≈25×13 px:
  - trên-trái `a=0` (x 120–144, y 116–128)
  - trên-phải `d=1` (x 180–204, y 116–128)
  - dưới-trái `c=1` (x 120–144, y 138–150)
  - dưới-phải `d=0` (x 180–204, y 138–150)
  - cạnh ngang trên nhãn **`(a + c’ + d)`**; cạnh ngang dưới nhãn **`(a + c’ + d)`** (hai nhãn trông giống hệt nhau); hai cạnh chéo không nhãn.
  - vạch đỏ rất nhỏ giữa `d=1` và `d=0` (x ≈193–194, y 131–136).
  - bên phải: **`Conflict!`**.

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)      [nền xanh lá]
(a + c + d)       [nền xanh lá]
(a + c + d’)      [nền xanh lá]
(a + c’ + d)      [nền cam]
(a + c’ + d’)     [nền cam]
(b’ + c’ + d)     [nền xanh lá]
(a’ + b + c’)     [nền xanh lá]
(a’ + b’ + c)     [nền xanh lá]

a
b
c
c
0
1
0
1
⇐ Forced Decision

a=0        d=1
(a + c’ + d)
c=1        d=0
(a + c’ + d)
Conflict!
```
**Liên kết:** dùng ở bước 9 của gallery (chú thích: "Make a forced decision, but again it leads to a conflict").

---

## Dpll10.png

**Ngữ cảnh trong bài:** Bước 10 — quay lui về mức trước đó (lần này quay lui tới tận gốc `a`, mọi giá trị bị bỏ).
**Kích thước hiển thị:** 250×159 px (bản gốc: 526×335 px)
**Mô tả chi tiết:**
- **Khối clause (trái, x ≈20–90, y 20–118):** cả **8 dòng đều vàng nhạt `#FFFF99`** — **không còn dòng xanh hay cam nào**, tức toàn bộ biến đã bị bỏ gán:
  - Dòng 1 `(a’ + b + c)` — vàng nhạt
  - Dòng 2 `(a + c + d)` — vàng nhạt
  - Dòng 3 `(a + c + d’)` — vàng nhạt
  - Dòng 4 `(a + c’ + d)` — vàng nhạt
  - Dòng 5 `(a + c’ + d’)` — vàng nhạt
  - Dòng 6 `(b’ + c’ + d)` — vàng nhạt
  - Dòng 7 `(a’ + b + c’)` — vàng nhạt
  - Dòng 8 `(a’ + b’ + c)` — vàng nhạt
- **Cây quyết định (vẫn giữ nguyên toàn bộ cấu trúc đã khám phá):** node tròn cyan ≈16 px: `a` tâm ≈(176, 20) ở trên cùng; `b` tâm ≈(143, 52); hai node `c` tâm ≈(122, 88) và ≈(167, 88).
  - cạnh `a→b` nhãn **`0`**; `b→c` trái nhãn **`0`**; `b→c` phải nhãn **`1`**
  - mỗi `c` tách hai nhánh **`0`** và **`1`**, cả bốn nhánh đều dẫn vào **ô vuông đỏ**: các ô đỏ ở x 102–118, 126–142, 150–166, 174–189 (y 117–130).
  - Tất cả cạnh là nét xám mảnh, đầu mũi tên đen ở node/ô đích.
- Ngay bên phải node `a`, khoảng (190–250, 14–24): chữ **`⇐ Backtrack`**, trỏ vào node gốc `a` — đánh dấu mức quay lui hiện tại là gốc.
- **Không có** implication graph 4-node ở ảnh này; không có legend.

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)      [nền vàng nhạt]
(a + c + d)       [nền vàng nhạt]
(a + c + d’)      [nền vàng nhạt]
(a + c’ + d)      [nền vàng nhạt]
(a + c’ + d’)     [nền vàng nhạt]
(b’ + c’ + d)     [nền vàng nhạt]
(a’ + b + c’)     [nền vàng nhạt]
(a’ + b’ + c)     [nền vàng nhạt]

a
b
c
c
0
1
0
1
0
1
⇐ Backtrack
```
**Liên kết:** dùng ở bước 10 của gallery (chú thích: "Backtrack to previous level").

---

## Dpll11.png

**Ngữ cảnh trong bài:** Ảnh **infobox** của bài (cùng nội dung với bước 11 nhưng kích thước lớn hơn, 330×223 px): "Continue in this way and the final implication graph" — cây đã khám phá xong, nhánh `a=1, b=1` cho kết quả SAT và implication graph cuối cùng được vẽ ở dưới.
**Kích thước hiển thị:** 330×223 px (bản gốc: 584×394 px; trong bài infobox hiển thị ở 300×202 px)
**Mô tả chi tiết:**
- **Khối clause (trái, x 9–72, y 17–133):** cả **8 dòng đều xanh lá `#00FF00`** (mọi clause được thoả mãn bởi nghiệm `a=1, b=1, c=1, d=1`):
  - Dòng 1 `(a’ + b + c)` — xanh lá
  - Dòng 2 `(a + c + d)` — xanh lá
  - Dòng 3 `(a + c + d’)` — xanh lá
  - Dòng 4 `(a + c’ + d)` — xanh lá
  - Dòng 5 `(a + c’ + d’)` — xanh lá
  - Dòng 6 `(b’ + c’ + d)` — xanh lá
  - Dòng 7 `(a’ + b + c’)` — xanh lá
  - Dòng 8 `(a’ + b’ + c)` — xanh lá
- **Cây quyết định (đầy đủ, đối xứng):** các node tròn cyan ≈19 px:
  - `a` tâm ≈(207, 17) — gốc
  - hai node `b`: trái tâm ≈(168, 55), phải tâm ≈(253, 56); cạnh `a→b` trái nhãn **`0`**, `a→b` phải nhãn **`1`**
  - dưới `b` trái: hai node `c` tâm ≈(143, 98) và ≈(196, 98) (nhãn cạnh **`0`** và **`1`**); mỗi `c` lại tách hai nhánh **`0`/`1`** → **4 ô vuông đỏ** ở hàng dưới (x 119–139, 148–167, 177–195, 204–223; y 132–148)
  - dưới `b` phải: nhánh **`0`** → **ô vuông đỏ** (x 222–242, y 89–104); nhánh **`1`** → **ô vuông xanh lá `#00FF00`** (x 265–284, y 89–104) — ô vuông xanh này tượng trưng cho **nhánh thành công**; ngay bên phải nó là chữ **`⇐ SAT`** (mũi tên kép chỉ sang trái + "SAT" màu đen), khoảng (288–330, 91–100).
  - Vậy tổng cộng **5 ô vuông đỏ** (4 ở hàng dưới + 1 ở nhánh `b` phải, giá trị 0) và **1 ô vuông xanh SAT**.
- **Implication graph cuối (dải dưới, y 167–218):** bốn **ellipse** cyan nhạt ≈36×19 px:
  - `a=1` — góc trên bên trái (x 84–120, y 167–186)
  - `b=1` — góc dưới bên trái (x 84–120, y 199–218)
  - `c=1` — ở giữa (x 170–206, y 167–186)
  - `d=1` — bên phải (x 255–291, y 167–186)
  - Cạnh `a=1 → c=1` (ngang) có nhãn **`(a’ + b’ + c)`** đặt phía trên cạnh.
  - Cạnh `c=1 → d=1` (ngang) có nhãn **`(b’ + c’ + d)`** đặt phía trên cạnh.
  - Hai cạnh **không nhãn**: `b=1 → c=1` (chéo lên phải) và `b=1 → d=1` (chéo dài, vượt qua `c=1`, đi tới `d=1`).
  - Tất cả cạnh có đầu mũi tên nhỏ ở node đích. Không có chữ "Conflict!" ở ảnh này (vì đã SAT).
- Không có legend, không có số bước.

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)      [nền xanh lá]
(a + c + d)       [nền xanh lá]
(a + c + d’)      [nền xanh lá]
(a + c’ + d)      [nền xanh lá]
(a + c’ + d’)     [nền xanh lá]
(b’ + c’ + d)     [nền xanh lá]
(a’ + b + c’)     [nền xanh lá]
(a’ + b’ + c)     [nền xanh lá]

a
b
b
c
c
0
1
0
1
0
1
⇐ SAT

a=1
b=1
c=1
d=1
(a’ + b’ + c)
(b’ + c’ + d)
```
**Liên kết:** dùng làm ảnh **infobox** của bài (chú thích trên Wikipedia Commons: "DPLL algorithm – Continue in this way and the final implication graph"; trong bài, ảnh infobox không có alt text).

---

## Dpll11(1).png

**Ngữ cảnh trong bài:** Bước 11 (ảnh cuối) của gallery "Visualization" — "Continue in this way and the final implication graph". Nội dung **trùng với Dpll11.png** nhưng bố cục nhỏ hơn (250×169 px) và được dùng làm ảnh bước 11.
**Kích thước hiển thị:** 250×169 px (bản gốc: 584×394 px)
**Mô tả chi tiết:**
- **Khối clause (trái, x 7–54, y 13–101):** cả **8 dòng đều xanh lá**:
  - Dòng 1 `(a’ + b + c)` — xanh lá
  - Dòng 2 `(a + c + d)` — xanh lá
  - Dòng 3 `(a + c + d’)` — xanh lá
  - Dòng 4 `(a + c’ + d)` — xanh lá
  - Dòng 5 `(a + c’ + d’)` — xanh lá
  - Dòng 6 `(b’ + c’ + d)` — xanh lá
  - Dòng 7 `(a’ + b + c’)` — xanh lá
  - Dòng 8 `(a’ + b’ + c)` — xanh lá
- **Cây quyết định:** node tròn cyan ≈14 px:
  - `a` tâm ≈(156, 12)
  - hai `b`: trái tâm ≈(127, 42), phải tâm ≈(191, 42); cạnh `a→b` trái nhãn **`0`**, phải nhãn **`1`**
  - `b` trái → hai `c` tâm ≈(108, 74) và ≈(148, 74) (nhãn **`0`**, **`1`**); mỗi `c` tách **`0`/`1`** → **4 ô vuông đỏ** (x 90–104, 112–126, 134–147, 154–168; y 100–112)
  - `b` phải: nhãn **`0`** → **ô vuông đỏ** (x 168–182, y 67–79); nhãn **`1`** → **ô vuông xanh lá** (x 200–214, y 67–79) và chữ **`⇐ SAT`** ngay bên phải (khoảng x 217–250, y 68–77).
- **Implication graph cuối (dải dưới, y 127–165):** bốn ellipse cyan ≈27×14 px:
  - `a=1` (x 64–91, y 127–140)
  - `b=1` (x 64–91, y 151–165)
  - `c=1` (x 128–155, y 127–140)
  - `d=1` (x 193–220, y 127–140)
  - cạnh `a=1 → c=1` nhãn **`(a’ + b’ + c)`** (phía trên cạnh); cạnh `c=1 → d=1` nhãn **`(b’ + c’ + d)`** (phía trên cạnh); hai cạnh chéo không nhãn: `b=1 → c=1`, `b=1 → d=1`.
  - Các cạnh có đầu mũi tên nhỏ ở node đích.
- Không có legend, không có chữ "Conflict!".

**Văn bản/công thức đọc được trên ảnh:**
```text
(a’ + b + c)      [nền xanh lá]
(a + c + d)       [nền xanh lá]
(a + c + d’)      [nền xanh lá]
(a + c’ + d)      [nền xanh lá]
(a + c’ + d’)     [nền xanh lá]
(b’ + c’ + d)     [nền xanh lá]
(a’ + b + c’)     [nền xanh lá]
(a’ + b’ + c)     [nền xanh lá]

a
b
b
c
c
0
1
0
1
0
1
⇐ SAT

a=1
b=1
c=1
d=1
(a’ + b’ + c)
(b’ + c’ + d)
```
**Liên kết:** dùng ở bước 11 của gallery (chú thích: "Continue in this way and the final implication graph").

---

## enwiki-25.svg

**Ngữ cảnh trong bài:** Biểu tượng (icon) logo Wikipedia ở góc trên-trái trang, cao 50 px, nằm cạnh wordmark và tagline.
**Kích thước hiển thị:** SVG, `viewBox="0 0 100 100"`, hiển thị 50×50 px
**Mô tả chi tiết:** Đây là biểu tượng logo Wikipedia (quả địa cầu ghép hình — "puzzle globe"), bộ nhận diện "enwiki-25" dùng cho giao diện Vector 2025. Dữ liệu đọc trực tiếp từ mã SVG: **82 path**, **38 gradient**, màu chủ đạo là các sắc xám/đen (`#232323` ×14, `#231f20` ×2, `#9fa2a3` ×2) và trắng (`#fff` ×6), phần còn lại là các `url(#...)` trỏ tới gradient. **Không có phần tử `<text>`** nên không có chữ dạng text; mọi hình — kể cả các ký tự nằm trên các mảnh ghép — đều là đường vẽ vector. Trên trang, thẻ `<img>` đặt `alt=""` và `aria-hidden="true"` (ảnh trang trí).
- `[KHÔNG RÕ: phần mô tả hình dạng chi tiết (vị trí từng mảnh ghép, ký tự trên mảnh) chưa được kiểm chứng bằng ảnh render — môi trường không có bộ rasterize SVG, xem "Ghi chú cuối".]`
**Văn bản/công thức đọc được trên ảnh:**
```text
(không có chữ dạng text trong SVG; đây là icon thuần đồ hoạ vector)
```
**Liên kết:** logo đầu trang (`.mw-logo-icon`).

---

## mediawiki_compact.svg

**Ngữ cảnh trong bài:** Icon "Powered by MediaWiki" ở chân trang (footer), 25×25 px.
**Kích thước hiển thị:** SVG, `width="25" height="25"`, `viewBox="0 0 25 25"`
**Mô tả chi tiết:** Logo MediaWiki bản rút gọn (icon 25×25, không kèm chữ "MediaWiki"): **16 path** và **1 gradient** (toàn bộ path tô bằng `url(#gradient)`), **không có phần tử `<text>`**. Hình dạng theo thiết kế chuẩn của logo MediaWiki là một bông hoa hướng dương với nhiều cánh xếp lớp, nhưng chi tiết này **chưa được kiểm chứng bằng ảnh render** trong môi trường hiện tại. Alt text trên trang: `Powered by MediaWiki` — bản thân hình **không chứa chữ**.
**Văn bản/công thức đọc được trên ảnh:**
```text
(không có chữ trong hình; alt text của thẻ img là "Powered by MediaWiki")
```
**Liên kết:** icon footer "Powered by MediaWiki".

---

## wikimedia.svg

**Ngữ cảnh trong bài:** Icon "Wikimedia Foundation" ở chân trang, 25×25 px.
**Kích thước hiển thị:** SVG, `width="50" height="50"`, hiển thị 25×25 px
**Mô tả chi tiết:** Logo Wikimedia Foundation: **3 path**, mỗi path một màu — đỏ `#900`, xanh lá `#396`, xanh dương `#069`; không gradient, **không có phần tử `<text>`**. Theo thiết kế chuẩn, ba nét này ghép thành một chữ **W** cách điệu (chi tiết này chưa được kiểm chứng bằng ảnh render trong môi trường hiện tại). Alt text trên trang: `Wikimedia Foundation` — hình **không chứa chữ**.
**Văn bản/công thức đọc được trên ảnh:**
```text
(không có chữ trong hình; alt text của thẻ img là "Wikimedia Foundation")
```
**Liên kết:** icon footer "Wikimedia Foundation".

---

## wikipedia-tagline-en-25.svg

**Ngữ cảnh trong bài:** Dòng tagline dưới wordmark ở đầu trang, 140×11 px.
**Kích thước hiển thị:** SVG, `viewBox="0 0 140 11"`, hiển thị 140×11 px
**Mô tả chi tiết:** Dòng chữ tagline của Wikipedia được **vẽ bằng path** (1 path màu `#1e1e1e` trên nền trong suốt — không có phần tử `<text>`), nội dung theo alt text của thẻ img là **"The Free Encyclopedia"**; bố cục là một dòng chữ nhỏ chạy hết bề ngang 140 đơn vị.
**Văn bản/công thức đọc được trên ảnh:**
```text
The Free Encyclopedia
(alt text của thẻ img; chữ trong SVG là path nên không trích xuất được thành text)
```
**Liên kết:** tagline dưới wordmark (`.mw-logo-tagline`).

---

## wikipedia-wordmark-en-25.svg

**Ngữ cảnh trong bài:** Wordmark "Wikipedia" ở đầu trang, 140×22 px, đặt ngay phải icon quả địa cầu.
**Kích thước hiển thị:** SVG, `viewBox="0 0 140 22"`, hiển thị 140×22 px (CSS: 8.75em × 1.375em)
**Mô tả chi tiết:** Wordmark của Wikipedia vẽ bằng path (không có `<text>`): **3 path** — một path màu đen `#000` (phần lớn chữ), một path màu xanh dương `#0e65c0`, và phần nền trong suốt (`fill="none"`). Chữ đọc được theo alt text của thẻ img là **"Wikipedia"**; nét xanh dương nằm ở đâu trong khối chữ thì **chưa kiểm chứng được bằng ảnh render**.
**Văn bản/công thức đọc được trên ảnh:**
```text
Wikipedia
(alt text của thẻ img; chữ trong SVG là path nên không trích xuất được thành text)
```
**Liên kết:** wordmark đầu trang (`.mw-logo-wordmark`).

---

## Ghi chú cuối

- **5 tệp SVG** (`enwiki-25.svg`, `mediawiki_compact.svg`, `wikimedia.svg`, `wikipedia-tagline-en-25.svg`, `wikipedia-wordmark-en-25.svg`) là ảnh vector thuần path, **không chứa phần tử `<text>`**, nên không thể trích xuất chữ trực tiếp từ mã nguồn. Trong môi trường chạy của agent **không có bộ rasterize SVG** (không có `cairosvg`/`resvg`/ImageMagick/Inkscape; Chrome/Edge headless bị sandbox chặn qua named pipe), vì vậy phần "chữ nhìn thấy" của 5 tệp này được lấy từ **thuộc tính `alt` của thẻ `<img>` trong chính trang HTML đã lưu** và từ siêu dữ liệu `viewBox`/màu sắc đọc trực tiếp trong mã SVG — không phải từ việc nhìn ảnh đã render.
- **12 tệp PNG** đều đọc được trực tiếp; không tệp nào bị lỗi/hỏng. Các chỗ duy nhất không đọc chắc chắn là **dấu nháy đơn `’` cuối cùng trong nhãn clause của các implication graph 4-node** (chữ cao ~3 px) và **hình dạng chính xác của vạch đỏ đánh dấu mâu thuẫn** (rộng ~2 px), đã ghi chú rõ ngay tại mục tương ứng.
- **Không ảnh DPLL nào có bảng legend/chú giải màu**; ý nghĩa màu nêu ở đầu tệp là suy ra từ ngữ cảnh từng bước (đối chiếu với giá trị biến ghi trên cây và alt text của ảnh).
