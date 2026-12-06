# ROADMAP -- P04: MINESWEEPER LOGIC SOLVER

> Mục tiêu: hoàn thành chương trình giải Minesweeper bằng suy luận logic, tự cài đặt DPLL, kiểm thử đối chứng và chuẩn bị đầy đủ báo cáo, thuyết trình và demo.

## 1. Khởi tạo dự án

- [x] Tạo cấu trúc thư mục:
  - `Source/`
  - `tests/`
  - `outputs/`
- [x] Tạo `main.py`, `README.md`, `requirements.txt`.
- [x] Chốt schema JSON đầu vào (`board`, `total_mines` tùy chọn) và định dạng JSON đầu ra (`status`, kết quả từng ô, chứng cứ, thống kê).
- [x] Thiết lập giao diện CLI: chọn thuật toán chạy độc lập, cấu hình ngưỡng `TIMEOUT`/`OUT_OF_MEMORY`, tùy chọn lưu kết quả SAT (`--save-sat`), và xuất trace có cấu trúc (dễ in CLI và tái sử dụng cho GUI replay nếu làm điểm cộng).

## 2. Mô hình hóa và xây dựng Knowledge Base

- [x] Biểu diễn mỗi ô bằng biến `M_r_c` (`True` = có mìn).
- [x] Xử lý ô đã mở `0..8` ($\neg M_{r,c}$), ô gắn cờ `F` ($M_{r,c}$) và ô chưa mở `?`.
- [x] Tạo ràng buộc `ExactlyK` từ các con số trên bảng.
- [x] Hỗ trợ ràng buộc tổng số mìn `T` khi được cung cấp, và quy định rõ cách xử lý khi không biết `T` (bao gồm các ô `?` biệt lập không kề ô số nào).
- [x] Kiểm tra dữ liệu đầu vào (phát hiện `INVALID`) và phát hiện ràng buộc mâu thuẫn (`UNSAT`).

## 3. Mã hóa CNF

- [x] Cài đặt chuyển `ExactlyK` cục bộ (tối đa 8 ô lân cận) sang CNF (liệt kê tập con hoặc mã hóa cardinality tuần tự).
- [x] Cài đặt mã hóa tổng số mìn `T` bằng **Sequential Counter (cardinality tuần tự)** để tránh bùng nổ tổ hợp trên bảng $10\times 10$.
- [x] Viết ví dụ chi tiết chuyển `ExactlyK` sang CNF với ít nhất `k = 1`, gồm 3 biến.
- [x] Chứng minh và kiểm tra tính tương đương của CNF với ràng buộc ban đầu trong phạm vi sử dụng.
- [x] Ghi rõ phương pháp mã hóa và giới hạn áp dụng trong `README.md` và báo cáo.

## 4. Cài đặt DPLL SAT Solver

- [x] Cài đặt kiểm tra mệnh đề SAT/UNSAT (không dùng SAT solver đóng gói làm thuật toán chính).
- [x] Cài đặt Unit Propagation.
- [x] Cài đặt Pure Literal (nếu sử dụng; đảm bảo gán đầy đủ giá trị hợp lệ cho biến khi xuất assignment cho validator).
- [x] Cài đặt Branching và Backtracking.
- [x] Xuất trạng thái, assignment (khi `SAT`) và **proof-by-contradiction cấp độ truy vết** (khi `UNSAT`: chuỗi propagation/branch dẫn tới mâu thuẫn).
- [x] Hỗ trợ dừng an toàn khi chạm ngưỡng thời gian/bộ nhớ (`TIMEOUT` / `OUT_OF_MEMORY`), không trả về kết luận sai.
- [x] Thu thập thống kê: số mệnh đề, số lần gọi SAT, propagations, branches, thời gian và peak RAM.

## 5. Cài đặt suy luận SAFE / MINE / UNKNOWN

- [x] Kiểm tra tính thỏa mãn của KB ban đầu; nếu `UNSAT`, báo `UNSAT` và không suy diễn từ KB vô nghiệm.
- [x] Với từng ô chưa mở, kiểm tra `KB ∧ M_x` và `KB ∧ ¬M_x`.
- [x] Kết luận `SAFE`, `MINE` hoặc `UNKNOWN` theo kết quả SAT/UNSAT (tuyệt đối không đoán mò từ một mô hình tùy ý).
- [x] Lưu chứng cứ truy vấn SAT/UNSAT (kèm trace/proof-by-contradiction) cho từng ô.
- [x] Cài đặt tùy chọn lưu kết quả SAT (lưu assignment/kết quả truy vấn ra file hoặc tái sử dụng hợp lệ theo cờ CLI).

## 6. Xây dựng thuật toán đối chứng và bộ kiểm tra

- [x] Cài Exhaustive Backtracking cho bảng nhỏ.
- [x] Cài Local Rules:
  - Số mìn còn cần bằng 0 → các ô chưa biết lân cận là `SAFE`.
  - Số mìn còn cần bằng số ô chưa biết → các ô đó là `MINE`.
- [x] Cài Validator kiểm tra mọi assignment với toàn bộ clue và cờ `F` (và `T` nếu có).
- [x] Cho phép chạy riêng từng thuật toán để so sánh độc lập.
- [x] Chạy **kiểm chứng chéo tự động (cross-check)** kết quả `SAFE`/`MINE`/`UNKNOWN` giữa DPLL và Exhaustive Backtracking trên các bảng nhỏ trước khi làm thực nghiệm.

## 7. Kiểm thử và thực nghiệm

- [x] Chuẩn bị ít nhất 12 bảng, kích thước từ $4\times 4$ đến $10\times 10$.
- [x] Đảm bảo đủ trường hợp: chắc chắn (`SAFE`/`MINE`), chưa xác định (`UNKNOWN`), mâu thuẫn (`UNSAT`), và có/không có tổng số mìn `T`.
- [x] Mô tả rõ nguồn gốc và tính hợp lệ của từng bộ test.
- [x] Kiểm tra input sai định dạng (`INVALID`) và trường hợp chạm ngưỡng `TIMEOUT`/`OUT_OF_MEMORY`.
- [x] Đồng nhất input, thiết bị chạy và giới hạn tài nguyên (timeout/RAM) khi so sánh DPLL, Exhaustive Backtracking và Local Rules.
- [x] Lưu toàn bộ kết quả chạy vào `outputs/`.
- [x] Tổng hợp metrics: SAT calls, branching nodes, propagations, số ô `SAFE`/`MINE`/`UNKNOWN`, thời gian và peak RAM.
- [x] Tạo bảng/biểu đồ so sánh và nhận xét dựa trên số liệu; nêu ví dụ cụ thể **chỉ SAT mới suy ra được** mà Local Rules không giải được.

## 8. Hoàn thiện sản phẩm

- [x] Hoàn thiện `README.md`: schema JSON, cài đặt, cách chạy, cách tái lập toàn bộ thí nghiệm, bộ test và kết quả.
- [x] Hoàn thiện `requirements.txt`.
- [x] Kiểm tra mã nguồn trong `Source/` được chia module rõ ràng, dễ đọc.
- [x] Đảm bảo đầy đủ trạng thái đầu ra: `SAT`, `UNSAT`, `TIMEOUT`, `OUT_OF_MEMORY`, `INVALID`, và tùy chọn lưu kết quả SAT hoạt động đúng.
- [ ] Đối chiếu khớp số liệu giữa mã nguồn, thư mục `outputs/` và báo cáo.

## 9. Báo cáo và thuyết trình

- [ ] Viết `Report.pdf` (10--15 trang, không tính phụ lục):
  - Mô hình hóa bài toán, mã hóa CNF (kèm ví dụ `k = 1`, 3 biến và chứng minh tương đương), xử lý `total_mines` `T`.
  - Pseudocode DPLL, cơ chế entailment an toàn, chứng minh tính đúng đắn.
  - Mô tả nguồn/tính hợp lệ bộ test, cấu hình thực nghiệm, bảng/biểu đồ so sánh DPLL vs Backtracking vs Local Rules, ví dụ chỉ SAT giải được.
  - Giới hạn hệ thống, hướng dẫn chạy, liên kết video demo (nếu quay trước), phân công đóng góp thành viên.
  - Tài liệu tham khảo và tóm tắt cách sử dụng AI/tài nguyên bên ngoài (nếu có).
- [ ] Soạn slide thuyết trình và phân bổ thời lượng tổng **15 phút** (gợi ý: 2' bài toán, 4' CNF & DPLL, 4' thực nghiệm, 3--5' demo, 1' giới hạn & kết luận).
- [ ] Chuẩn bị kịch bản demo **3--5 phút** (live hoặc video có thuyết minh/phụ đề), chạy ít nhất 3 test tăng dần độ khó:
  1. Bảng nhỏ/dễ để minh họa trực quan trace Unit Propagation & suy luận.
  2. Bảng trung bình/khó mà Local Rules không giải được nhưng SAT suy ra được (có/không có `T`).
  3. Bảng mâu thuẫn (`UNSAT`) hoặc bảng lớn $10\times 10$ có cả `SAFE`/`MINE`/`UNKNOWN`.
- [ ] Chuẩn bị câu hỏi **vấn đáp cá nhân** cho từng thành viên (nắm rõ phần code phụ trách, cơ chế DPLL/CNF/entailment và phần tham khảo AI).

## 10. Đóng gói và nộp

- [ ] Kiểm tra checklist tự kiểm: input hợp lệ/lỗi, test đầy đủ, log & metrics, validator xác nhận, `README.md` chạy lại được từ đầu.
- [ ] Đảm bảo đủ tệp: `Source/`, `tests/`, `outputs/`, `main.py`, `README.md`, `requirements.txt`, `Report.pdf`.
- [ ] Đóng gói ZIP đúng quy cách `StudentID1_StudentID2_...zip`.
- [ ] Giải nén thử ở thư mục sạch để kiểm tra chạy lại được trước khi nộp.

---

## Điều kiện hoàn thành

- [ ] DPLL, CNF (`ExactlyK` + `T`) và entailment hoạt động đúng, có trace/proof-by-contradiction; không kết luận bằng cách đoán.
- [ ] Có Exhaustive Backtracking, Local Rules, Validator và cross-check khớp kết quả.
- [ ] Có tối thiểu 12 test, đủ các trạng thái (`SAT`, `UNSAT`, `TIMEOUT`, `OUT_OF_MEMORY`, `INVALID`) và bảng/biểu đồ thực nghiệm đồng nhất môi trường.
- [ ] `README.md` tái lập được kết quả từ đầu.
- [ ] Báo cáo, slide/demo và mã nguồn thống nhất số liệu.
- [ ] File ZIP đầy đủ, đúng tên và chạy sạch.

**Lưu ý:** GUI là phần cộng điểm tùy chọn (+10) — đã hoàn thiện tại `Source/gui.py` + `Source/gui_static/index.html` (`python3 main.py --gui`), hỗ trợ tương tác chỉnh bảng, so sánh 3 thuật toán và phát lại từng bước suy luận/tìm kiếm.
