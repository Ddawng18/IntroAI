---
source: DPLL algorithm - Wikipedia.html (toàn văn)
topics: [FAQ, câu hỏi đáp, tra cứu nhanh]
last_processed: 2026-12-09
---

# FAQ — DPLL algorithm

> Mọi câu trả lời **chỉ dựa trên nguồn**. Câu nào nguồn không trả lời được sẽ ghi `[KHÔNG RÕ]` kèm lý do.

## A. Định danh & lịch sử

**A1. DPLL là gì?**
Là thuật toán tìm kiếm có quay lui **đầy đủ** để **quyết định** tính thoả mãn của công thức logic mệnh đề ở dạng **CNF** — tức giải **CNF-SAT**. (raw dòng 25)

**A2. Ai phát minh DPLL, năm nào?**
Martin Davis, George Logemann và Donald W. Loveland — **1961**. (raw dòng 27, 100)

**A3. DPLL khác thuật toán Davis–Putnam thế nào?**
DPLL là **bản tinh chế** của thuật toán Davis–Putnam (1960). Thuật toán Davis–Putnam là thủ tục **dựa trên phân giải** (resolution-based). (raw dòng 27)

**A4. Vì sao tài liệu cũ gọi DPLL là "Davis–Putnam method"?**
Vì cách gọi đó phổ biến trong các ấn phẩm **cũ hơn**; nó gây nhầm lẫn với thuật toán Davis–Putnam 1960. Các tên giữ phân biệt là **DLL** và **DPLL**. (raw dòng 27)

**A5. DPLL dùng ở đâu?**
Kiểm mô hình, lập kế hoạch & lập lịch tự động, chẩn đoán trong AI, chứng minh định lý tự động, SMT. Nó cũng là nền tảng của hầu hết SAT solver hiện đại. (raw dòng 32–36, 133)

## B. Cơ chế

**B1. Ý tưởng cải tiến chính của DPLL so với quay lui ngây thơ là gì?**
Dùng **háo hức** hai quy tắc ở mỗi bước: **unit propagation** và **pure literal elimination**. (raw dòng 43)

**B2. Unit propagation làm gì?**
Nếu có mệnh đề đơn vị `{l}` (chỉ chứa một literal chưa gán), gán `l` = true; **xoá mọi mệnh đề chứa `l`** và **xoá `¬l`** khỏi mọi mệnh đề chứa nó. (raw dòng 46)

**B3. Vì sao unit propagation hiệu quả?**
Vì nó tạo ra **các thác đơn vị tất định**, tránh được phần lớn không gian tìm kiếm ngây thơ. (raw dòng 46)

**B4. Pure literal là gì?**
Biến mệnh đề chỉ xuất hiện với **một cực** (toàn dương hoặc toàn âm) trong công thức. Có thể gán nó sao cho mọi mệnh đề chứa nó đúng, rồi **xoá** các mệnh đề đó. (raw dòng 48–49)

**B5. Khi nào kết luận công thức KHÔNG thoả mãn?**
Khi xuất hiện **mệnh đề rỗng** (mọi biến của nó đã gán làm các literal sai) → nhánh hiện tại thất bại. Kết luận **công thức** không thoả mãn chỉ sau **tìm kiếm vét cạn**. (raw dòng 51)

**B6. Khi nào kết luận công thức thoả mãn?**
Khi **mọi biến đã gán mà không sinh mệnh đề rỗng**, hoặc (hiện thực hiện đại) **khi mọi mệnh đề đều đã thoả mãn**. (raw dòng 51)

**B7. Sau khi tìm được nghiệm, làm sao lấy phép gán?**
Mã giả chỉ trả về true/false. Muốn lấy phép gán, phải **theo dõi các branching literal** và **các phép gán do unit propagation / pure literal** tạo ra. (raw dòng 86)

**B8. Vì sao DPLL "không phải một thuật toán"?**
Vì nó phụ thuộc hàm chọn **branching literal**; mỗi cách chọn cho một thuật toán khác nhau → **một họ thuật toán**. (raw dòng 88)

## C. Hình thức hoá

**C1. Có bao nhiêu quy tắc hình thức cho DPLL?**
**5**: Propagate, Pure, Decide, Backtrack, Fail. (raw dòng 93–95)

**C2. Dấu `∙` trong quy tắc nghĩa là gì?**
Đánh dấu **decision literal** — literal do người giải tự chọn (không bắt buộc), để có thể quay lui. (raw dòng 95, 116)

**C3. Quy tắc Backtrack yêu cầu gì để quay về đúng một mức?**
Điều kiện `∙ ∉ N`, tức giữa vị trí quay về và cuối `A` không có decision marker nào khác. (raw dòng 107)

**C4. Khi nào dùng Fail thay vì Backtrack?**
Khi gặp mâu thuẫn và **không còn decision marker nào** trong `A` — nghĩa là không còn lựa chọn nào để đổi. (raw dòng 116)

## D. Hiệu năng

**D1. Độ phức tạp thời gian xấu nhất?**
$O(2^n)$. (raw dòng 12)

**D2. Độ phức tạp thời gian tốt nhất?**
$O(1)$ (hằng số). (raw dòng 12)

**D3. Độ phức tạp bộ nhớ xấu nhất?**
$O(n)$ — cho thuật toán cơ bản. (raw dòng 13)

**D4. Cùng một bài toán có thể chạy nhanh hay chậm khác nhau không?**
Có. Nguồn khẳng định có những thể hiện mà thời gian chạy là **hằng số hoặc hàm mũ tuỳ theo cách chọn branching literal**. (raw dòng 88)

**D5. Hai hướng cải tiến hiệu năng giai đoạn 2010–2019 là gì?**
(1) chính sách chọn branching literal tốt hơn; (2) cấu trúc dữ liệu mới, đặc biệt cho **unit propagation**. (raw dòng 130)

## E. Quan hệ với thuật toán khác

**E1. CDCL là gì và khác DPLL ở đâu?**
Conflict-Driven Clause Learning: giống DPLL nhưng sau mâu thuẫn **"học" nguyên nhân gốc** và dùng **non-chronological backtracking (backjumping)** để tránh lặp lại mâu thuẫn. Hầu hết SAT solver hiện đại (tính tới 2019) dựa trên CDCL. (raw dòng 130)

**E2. DPLL(T) là gì?**
Mở rộng DPLL cho **chứng minh định lý tự động** trên **các mảnh logic bậc nhất**. (raw dòng 128)

**E3. Chạy DPLL trên thể hiện không thoả mãn tương ứng với gì trong lý thuyết chứng minh?**
Với một **chứng minh bác bỏ bằng phân giải dạng cây** (tree resolution refutation proof). (raw dòng 135)

**E4. DPLL có dùng học mệnh đề không?**
**Không.** Học mệnh đề và non-chronological backtracking được giới thiệu **năm 1996**, sau DPLL (1961). (raw dòng 105)

## F. Hiện thực

**F1. Hiện thực DPLL nào được nêu tên?**
**GRASP** (1996–1999), **zChaff**, **MiniSat**. (raw dòng 34)

**F2. zChaff và MiniSat đạt được gì?**
Đứng đầu các kỳ thi SAT quốc tế **năm 2004 và 2005**. (raw dòng 34)

## G. Câu hỏi nguồn KHÔNG trả lời

| Câu hỏi | Lý do |
|---|---|
| Tên và công thức cụ thể của các branching heuristic (DLIS, DLCS, Jeroslow-Wang, VSIDS…) | `[KHÔNG RÕ: nguồn chỉ nêu khái niệm heuristic phân nhánh, không liệt kê tên/công thức]` |
| Thứ tự ưu tiên áp dụng giữa 5 quy tắc hình thức | `[KHÔNG RÕ: nguồn không nêu]` |
| $n$ trong $O(2^n)$ được định nghĩa là gì | `[KHÔNG RÕ: nguồn không định nghĩa; suy luận thông thường là số biến]` |
| Nội dung của "Proof complexity" và "Herbrandization" | `[KHÔNG RÕ: nguồn chỉ nêu tên trong "See also"]` |
| Có bao nhiêu biến/mệnh đề trong ví dụ minh hoạ 11 bước | `[KHÔNG RÕ: xem mô tả ảnh trong raw/images/_image_descriptions.md]` |
| Ngày tháng lưu trang HTML | `[KHÔNG RÕ: tệp không chứa dấu thời gian tải]` |
| Cài đặt cụ thể (ngôn ngữ, mã nguồn) của DPLL | `[KHÔNG RÕ: nguồn không cung cấp mã nguồn; chỉ có mã giả]` |
