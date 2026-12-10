---
source: DPLL algorithm - Wikipedia.html (infobox hiệu năng + mục "The algorithm" ghi chú heuristic)
topics: [complexity, độ phức tạp, O(2^n), không gian bộ nhớ, hiệu năng]
last_processed: 2026-12-09
---

# 08 — Độ phức tạp và hiệu năng

## Tóm tắt (Summary)

Nguồn cung cấp đúng **ba** con số độ phức tạp trong infobox: **worst-case time $O(2^n)$**, **best-case time $O(1)$**, **worst-case space $O(n)$** cho thuật toán cơ bản; cấu trúc dữ liệu được nêu là **cây nhị phân**. Ngoài ra nguồn khẳng định hiệu năng **phụ thuộc mạnh vào heuristic chọn biến phân nhánh**, tới mức cùng một thể hiện có thể chạy **hằng số** hoặc **hàm mũ**.

## Nội dung chi tiết (Detailed content)

### 8.1 Bảng độ phức tạp (nguyên văn từ infobox)

| Thuộc tính | Giá trị |
|---|---|
| Lớp bài toán | Boolean satisfiability problem (bài toán SAT) |
| Cấu trúc dữ liệu | Binary tree (cây nhị phân) |
| Worst-case performance | $O(2^n)$ |
| Best-case performance | $O(1)$ (constant) |
| Worst-case space complexity | $O(n)$ (basic algorithm) |

### 8.2 Diễn giải

| Trường hợp | Giá trị | Ý nghĩa thực hành |
|---|---|---|
| **Xấu nhất về thời gian** | $O(2^n)$ | phải vét cạn cây nhị phân độ sâu $n$ trong trường hợp tệ nhất |
| **Tốt nhất về thời gian** | $O(1)$ | có thể kết luận ngay (ví dụ Φ rỗng → `true`, hoặc Φ chứa mệnh đề rỗng → `false`) `[KHÔNG RÕ: nguồn không nêu ví dụ cụ thể cho trường hợp O(1), đây là suy luận từ mã giả]` |
| **Xấu nhất về bộ nhớ** | $O(n)$ | độ sâu đệ quy tối đa $n$ (mỗi mức gán 1 biến) |

> Ghi chú của người biên soạn (ngoài nguồn): $n$ trong infobox không được nguồn định nghĩa; với DPLL thông thường $n$ là **số biến mệnh đề**. Nguồn chỉ ghi "basic algorithm" cho độ phức tạp bộ nhớ, ngụ ý các hiện thực tối ưu (ví dụ có học mệnh đề) có thể tốn nhiều bộ nhớ hơn.

### 8.3 Vì sao hiệu năng biến thiên cực lớn

Nguyên nhân gốc: DPLL **không phải một thuật toán** mà là **một họ thuật toán** tham số hoá bởi hàm chọn branching literal.

- **Có những thể hiện mà thời gian chạy là hằng số hoặc hàm mũ tuỳ theo cách chọn branching literal** (nguyên văn mục *The algorithm*).
- Do đó, đánh giá "DPLL nhanh/chậm" mà không nêu heuristic là vô nghĩa.

### 8.4 Hai hướng cải tiến hiệu năng (2010–2019)

1. **Chính sách chọn branching literal tốt hơn.**
2. **Cấu trúc dữ liệu mới**, đặc biệt cho phần **unit propagation**.

Cộng thêm bước nhảy về chất: **CDCL** (học mệnh đề + backjumping) — xem [07](07_related-algorithms-cdcl.md).

### 8.5 Chi phí thực tế của hai quy tắc

| Quy tắc | Chi phí khái niệm | Tác động |
|---|---|---|
| **Unit propagation** | mỗi vòng: quét mệnh đề đơn vị, xoá mệnh đề chứa literal, xoá complement khỏi các mệnh đề còn lại | "often leads to deterministic cascades of units, thus avoiding a large part of the naive search space" — thường tạo **thác đơn vị** và **cắt bớt phần lớn** không gian tìm kiếm ngây thơ |
| **Pure literal elimination** | quét cực tính của từng biến | xoá được các mệnh đề không còn ràng buộc |

> Nguồn **không** đưa chi phí tiệm cận cho hai quy tắc này `[KHÔNG RÕ: nguồn không nêu độ phức tạp riêng của unit propagation / pure literal elimination]`.

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị |
|---|---|
| Worst-case time | $O(2^n)$ |
| Best-case time | $O(1)$ |
| Worst-case space (basic algorithm) | $O(n)$ |
| Cấu trúc dữ liệu | cây nhị phân |
| Số nhánh đệ quy mỗi mức | 2 |
| Giai đoạn cải tiến gần nhất được nêu | 2010–2019 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **$O(2^n)$ là worst-case, không phải worst-case chặt cho mọi heuristic.** Với heuristic tồi, có thể còn tệ hơn về hằng số; với heuristic tốt trên nhiều thể hiện thực tế, thời gian gần đa thức.
2. **$O(n)$ bộ nhớ chỉ đúng cho "basic algorithm"** (đệ quy thuần, không học mệnh đề, không lưu trail lớn). Hiện thực CDCL tốn bộ nhớ nhiều hơn.
3. **Không được dùng $O(1)$ best-case để đánh giá thuật toán** — đó là trường hợp tầm thường.
4. SAT là **NP-đầy đủ**, nên không có thuật toán đa thức cho mọi thể hiện (trừ khi P = NP) — nguồn nêu NP-đầy đủ ở mục *Implementations and applications*.

## Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html` — infobox (dòng 5–12 của bản chuyển đổi): các dòng "Worst-case performance", "Best-case performance", "Worst-case space complexity", "Data structure", "Class".
- Mục *The algorithm*: đoạn về ảnh hưởng của branching literal (dòng 77) và đoạn về "deterministic cascades of units" (dòng 35).
- Mục *Related algorithms*: đoạn 2010–2019 (dòng 159).
- Bản trích xuất thô: [`raw/wikipedia/dpll_algorithm_wikipedia.md`](../raw/wikipedia/dpll_algorithm_wikipedia.md).

## Chủ đề liên quan (Related)

- [01 — Tổng quan](01_overview-history-naming.md)
- [04 — Biến phân nhánh và heuristic](04_branching-heuristics.md)
- [07 — Thuật toán liên quan và CDCL](07_related-algorithms-cdcl.md)
