---
source: DPLL algorithm - Wikipedia.html (toàn văn) + 26 tệp nguồn
topics: [analysis, phân tích, mâu thuẫn, trùng lặp, điểm mờ, năng lực rút ra]
last_processed: 2026-12-09
---

# Analysis Notes — DPLL algorithm

## 1. Chủ đề & cấu trúc tri thức

Nguồn là một bài bách khoa ngắn (≈16,5 nghìn ký tự sau chuyển đổi) nhưng **mật độ tri thức cao**. Cấu trúc logic của bài:

```text
Định nghĩa (lead)
  → Bối cảnh ứng dụng (Implementations and applications)
    → Thuật toán (The algorithm)
        → Mô tả thủ tục (prose)
        → Mã giả (pseudocode)
        → Hình thức hoá (5 quy tắc sequent-style)
        → Minh hoạ (11 bước)
    → So sánh lịch sử (Related algorithms)
    → Liên hệ lý thuyết (Relation to other notions)
```

**Thực thể chính:** DPLL (thuật toán), CNF-SAT (bài toán), Davis/Logemann/Loveland (tác giả), Davis–Putnam (tiền thân), CDCL/DPLL(T)/BDD/Stålmarck (họ hàng), GRASP/zChaff/MiniSat (hiện thực), SAT competition (bối cảnh đánh giá).

**Phụ thuộc giữa các phần:** mục "The algorithm" là trung tâm; mục "Formalization" hình thức hoá mục "The algorithm"; mục "Visualization" minh hoạ mục "The algorithm"; mục "Related algorithms" đặt DPLL vào dòng thời gian; mục "Implementations" đặt DPLL vào thực tiễn. Không có phần nào mâu thuẫn về mặt kỹ thuật.

## 2. Quy trình / quy tắc được nêu

| Loại | Nội dung | Topic |
|---|---|---|
| Quy trình (thủ tục) | DPLL: lan truyền đơn vị → loại literal thuần → kiểm tra dừng → chọn literal → đệ quy 2 nhánh | 02, 03 |
| Quy tắc (bất biến) | 5 quy tắc hình thức: Propagate, Pure, Decide, Backtrack, Fail | 05 |
| Điều kiện dừng | Φ rỗng → true; Φ chứa mệnh đề rỗng → false | 02, 03 |
| Ngoại lệ | không thoả mãn toàn cục chỉ kết luận sau vét cạn | 02 |
| Best practice | short-circuit `or`; theo dõi branching literal để lấy nghiệm | 03 |
| Lỗi thường gặp | quên xoá complement khi unit propagation | 02 |

## 3. Mâu thuẫn phát hiện trong nguồn

### M1. Năm công bố DPLL: 1961 hay 1962?

| Vị trí | Nội dung |
|---|---|
| Lead (raw dòng 27) | "It was introduced in **1961** by Martin Davis, George Logemann and Donald W. Loveland" |
| Visualization (raw dòng 100) | "Davis, Logemann, Loveland (**1961**) had developed this algorithm." |
| References → General #2 (raw dòng 149) | "Davis, Martin; Logemann, George; Loveland, Donald (**1962**). 'A Machine Program for Theorem Proving'. *Communications of the ACM*. **5** (7): 394–397." |

**Đánh giá:** không phải lỗi. Bài báo *A Machine Program for Theorem Proving* xuất bản trên CACM số 7/1962, còn thuật toán được trình bày/báo cáo năm 1961. Nguồn ghi cả hai nhưng không giải thích.

**Xử lý:** KB ghi **1961** cho "giới thiệu thuật toán" và **1962** cho "bài báo CACM", kèm ghi chú. Không hợp nhất hai mốc.

### M2. "Davis–Putnam method" — tên gọi mơ hồ

Nguồn tự cảnh báo rằng trong ấn phẩm cũ, "Davis–Putnam method" / "DP algorithm" **chỉ DPLL**, không chỉ thuật toán 1960. Đây là mâu thuẫn **thuật ngữ**, không phải mâu thuẫn nội dung.

**Xử lý:** bảng tên gọi trong topic 01 nêu rõ cả 5 tên và cảnh báo.

### M3. DPLL "đầy đủ" nhưng "worst-case O(2^n)"

Không mâu thuẫn: "complete" là tính chất **kết luận đúng** (luôn trả lời được), không phải tính chất **thời gian**. Cần phân biệt rõ khi trích dẫn để tránh hiểu sai.

### M4. `or` trong mã giả

Nếu đọc `return DPLL(Φ ∧ {l}) or DPLL(Φ ∧ {¬l})` như toán tử logic thông thường (không ngắt mạch), thuật toán vẫn **đúng** nhưng chạy **không tối ưu** và có thể không dừng sớm. Nguồn nói rõ `or` là **short-circuiting**. Đây là điểm **dễ hiểu sai**, không phải mâu thuẫn.

## 4. Thông tin trùng lặp (đã condense, không mất nội dung)

| Nội dung lặp | Vị trí | Xử lý |
|---|---|---|
| Caption infobox "After 5 fruitless attempts *(red)*…" và ảnh `Dpll11.png` | infobox + gallery bước 11 | giữ cả hai; gallery dùng `Dpll11(1).png`, infobox dùng `Dpll11.png` — **hai tệp khác nhau**, không phải trùng |
| Định nghĩa unit propagation | mục prose (dòng 46) và quy tắc Propagate (dòng 95) | giữ cả hai vì **mức hình thức khác nhau**; đã đối chiếu trong bảng 5.7 |
| Định nghĩa pure literal | mục prose (dòng 49) và quy tắc Pure (dòng 95) | như trên |
| Câu "DPLL is not exactly an algorithm but a family of algorithms" | dòng 88 (mục The algorithm) | chỉ xuất hiện một lần; được nhắc lại có chủ đích ở topic 04 để giải thích hiệu năng |
| Ảnh hưởng của heuristic lên hiệu năng | dòng 88 và dòng 130 | hai góc nhìn (lý thuyết vs lịch sử); giữ cả hai |
| Thư mục tham khảo | mục "References" và danh sách chú thích chân trang | bản chuyển đổi chỉ giữ **một** danh sách (mục References); bản danh sách chú thích trùng đã được loại khi chuyển đổi |

## 5. Điểm `[KHÔNG RÕ]` (cần người dùng xử lý thủ công)

| # | Điểm mờ | Vị trí | Lý do |
|---|---|---|---|
| 1 | Tên & công thức cụ thể của các branching heuristic (DLIS, DLCS, Jeroslow-Wang, VSIDS…) | mục The algorithm | Nguồn chỉ nêu khái niệm, không liệt kê; cần tài liệu [5] hoặc sách giáo khoa |
| 2 | Thứ tự ưu tiên áp dụng 5 quy tắc hình thức | mục Formalization | Nguồn không nêu |
| 3 | Định nghĩa $n$ trong $O(2^n)$ | infobox | Nguồn không định nghĩa |
| 4 | Nội dung "Proof complexity" | See also | Chỉ nêu tên |
| 5 | Nội dung "Herbrandization" | See also | Chỉ nêu tên |
| 6 | Ngày lưu trang HTML | `DPLL algorithm - Wikipedia.html` | Không có trong HTML |
| 7 | Số biến/mệnh đề trong ví dụ 11 bước | mục Visualization | Chỉ có hình, không có văn bản; đã cố đọc từ ảnh (xem `raw/images/_image_descriptions.md`) |
| 8 | Thể loại (Categories) của bài | `div#catlinks` | Không hiện diện trong HTML đã lưu |
| 9 | Tiền điều kiện tường minh của `unit-propagate` (literal phải chưa gán) | mục The algorithm | Nguồn không nêu |

## 6. Năng lực mà AI agent có thể rút ra từ nguồn

| # | Năng lực | Căn cứ trong nguồn | Skill |
|---|---|---|---|
| 1 | Hiện thực DPLL từ mã giả | mục The algorithm, khối pseudocode | `implement-dpll-solver` |
| 2 | Thiết kế & đánh giá branching heuristic | câu "depends on the choice of branching literal… constant or exponential" | `design-branching-heuristic` |
| 3 | Dựng và giải thích vết chạy DPLL (trace) để chứng minh UNSAT | 5 quy tắc + 11 bước minh hoạ | `trace-dpll-execution` |
| 4 | Chọn công cụ giải SAT phù hợp (DPLL vs CDCL vs SMT) | mục Related algorithms + Implementations | `select-sat-solving-approach` |
| 5 | Hình thức hoá một thủ tục viết lại bằng sequent-style rules | mục Formalization | `formalize-rewriting-procedure` |

## 7. Quan sát về chất lượng nguồn

| Tiêu chí | Đánh giá |
|---|---|
| Tính đầy đủ kỹ thuật | Trung bình: đủ để hiểu và cài đặt DPLL cơ bản; **không** đủ để cài đặt solver hiệu năng cao |
| Tính chính xác | Cao; các khẳng định lịch sử đều có chú thích |
| Trích dẫn | Tốt: 10 chú thích chân trang, 16 tài liệu có DOI/ISBN (trừ 3 website) |
| Tính cập nhật | Tới 2019 (CDCL là chuẩn) |
| Định dạng | HTML có MathML; công thức lấy được LaTeX từ `data-mw.body.extsrc` nên **không mất công thức** |

## 8. Ghi chú kỹ thuật của quá trình trích xuất

| Vấn đề gặp phải | Cách xử lý |
|---|---|
| Mỗi công thức xuất hiện **2 lần** trong HTML (một bản `<math>` MathML, một bản `<g>` SVG do MathJax render) | Loại bỏ mọi phần tử SVG (`g`, `svg`, `use`, `path`) khi chuyển đổi → không còn công thức trùng |
| MathML không có thuộc tính `alttext` | Trích LaTeX từ `data-mw` JSON, khoá `body.extsrc`; dự phòng: duyệt `mi/mo/mn/mtext` |
| `<style>` inline của MediaWiki lẫn vào text | Loại bỏ toàn bộ `style`, `script`, `noscript` trước khi duyệt |
| Infobox là bảng có ảnh + caption trong cùng ô | Giữ nguyên thành ô bảng; caption đọc được nguyên văn |
| Bảng tham khảo "General/Specific" bị lặp | Bản chuyển đổi chỉ giữ mục `References` của bài, bỏ danh sách chú thích trùng |
| Ký tự symbol-font | Không gặp trong nguồn này (khác với nguồn 03) |
