---
source: DPLL algorithm - Wikipedia.html (mục "The algorithm" + tham khảo [5])
topics: [branching literal, branching heuristics, biến phân nhánh, hiệu năng]
last_processed: 2026-12-09
---

# 04 — Biến phân nhánh (branching literal) và heuristic phân nhánh

## Tóm tắt (Summary)

DPLL phụ thuộc vào việc chọn **biến phân nhánh** — literal được xét ở bước quay lui. Vì vậy DPLL **không phải một thuật toán duy nhất mà là một họ thuật toán**, mỗi cách chọn cho một thuật toán. **Hiệu năng bị ảnh hưởng mạnh** bởi cách chọn này: có những bộ dữ liệu mà thời gian chạy là **hằng số** hoặc **hàm mũ** tuỳ theo cách chọn. Các hàm chọn được gọi là **hàm heuristic** / **heuristic phân nhánh**.

## Nội dung chi tiết (Detailed content)

### 4.1 Định nghĩa

| Thuật ngữ | Định nghĩa theo nguồn |
|---|---|
| **branching literal** (biến phân nhánh) | "the literal considered in the backtracking step" — literal được xét ở bước quay lui |
| **heuristic function** / **branching heuristic** | hàm chọn branching literal |

### 4.2 Vị trí trong thuật toán

Trong mã giả (xem [03](03_dpll-pseudocode.md)), chỉ có **một** dòng phụ thuộc heuristic:

```text
l ← choose-literal(Φ);
```

Sau đó:

```text
return DPLL(Φ ∧ {l}) or DPLL(Φ ∧ {¬l});
```

Nghĩa là: chọn `l`, rồi thử nhánh `l = true`; nếu thất bại (và chưa thoả mãn) mới thử nhánh `l = false`.

### 4.3 Hệ quả lý thuyết

- **Không tồn tại một "DPLL chuẩn"** về mặt hiệu năng: mọi phát biểu hiệu năng phải gắn với một heuristic cụ thể.
- **Cùng một bộ dữ liệu** có thể cho thời gian chạy **hằng số** hoặc **hàm mũ** tuỳ heuristic.
- Điều này giải thích vì sao cải tiến chính sách chọn biến phân nhánh là một trong hai hướng cải tiến chính trong giai đoạn **2010–2019** (hướng còn lại là cấu trúc dữ liệu cho **unit propagation**).

### 4.4 Các chính sách được nguồn nhắc tới

Nguồn (bài Wikipedia) **không** liệt kê tên các heuristic cụ thể (như DLIS, DLCS, Jeroslow-Wang, VSIDS…). Nguồn chỉ nêu:

1. Việc chọn branching literal **quyết định** hiệu năng.
2. Trong **thập kỷ 2010–2019**, các nghiên cứu đã tìm ra **chính sách tốt hơn** cho việc chọn biến phân nhánh.
3. Tài liệu tham khảo **[5]** cho điểm này: Marques-Silva, João P. (1999), *"The Impact of Branching Heuristics in Propositional Satisfiability Algorithms"* — xem [09](09_implementations-and-applications.md).

`[KHÔNG RÕ: tên và công thức cụ thể của từng branching heuristic KHÔNG có trong nguồn này — cần tra tài liệu [5] hoặc sách giáo khoa]`

### 4.5 Liên hệ với phần "Related algorithms"

Đoạn "Related algorithms" khẳng định: "In the 2010-2019 decade, work on improving the algorithm has found **better policies for choosing the branching literals** and **new data structures to make the algorithm faster, especially the part on unit propagation**." (xem [07](07_related-algorithms-cdcl.md)).

## Ví dụ / số liệu (Examples & data)

| Dữ kiện | Giá trị |
|---|---|
| Số branching literal được chọn mỗi bước | 1 |
| Số nhánh thử | 2 (giá trị đúng, rồi giá trị sai) |
| Thời gian chạy cùng bộ dữ liệu theo heuristic | từ hằng số tới hàm mũ |
| Giai đoạn cải tiến chính sách | 2010–2019 |
| Tài liệu tham khảo chính | Marques-Silva (1999), LNCS 1695, tr. 62–63, doi:10.1007/3-540-48159-1_5, ISBN 978-3-540-66548-9 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Không có heuristic "tốt nhất" phổ quát** được nêu trong nguồn. Chọn heuristic sai có thể biến bài toán dễ thành bài toán hàm mũ.
2. **Đừng nhầm `choose-literal` với `unit-propagate`.** `choose-literal` chỉ được gọi **sau khi** đã lan truyền đơn vị và loại literal thuần (xem thứ tự trong mã giả).
3. Trong hiện thực CDCL, khái niệm tương ứng là **VSIDS**-style activity — nhưng **nguồn này không nêu tên VSIDS**; không được gán thông tin đó cho nguồn.

## Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html` — mục *The algorithm*, đoạn "The Davis–Logemann–Loveland algorithm depends on the choice of *branching literal*…" (dòng 77 của bản chuyển đổi), kết thúc bằng chú thích `[^5]`.
- Mục *Related algorithms*, đoạn "In the 2010-2019 decade…" (dòng 159).
- Bản trích xuất thô: [`raw/wikipedia/dpll_algorithm_wikipedia.md`](../raw/wikipedia/dpll_algorithm_wikipedia.md).

## Chủ đề liên quan (Related)

- [03 — Mã giả DPLL](03_dpll-pseudocode.md)
- [07 — Thuật toán liên quan và CDCL](07_related-algorithms-cdcl.md)
- [08 — Độ phức tạp và hiệu năng](08_complexity-performance.md)
