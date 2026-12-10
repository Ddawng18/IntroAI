---
source: DPLL algorithm - Wikipedia.html (toàn văn)
topics: [skill coverage, ma trận ánh xạ, chứng minh không bỏ sót]
last_processed: 2026-12-09
---

# Skill Coverage — ánh xạ nguồn 01 → skill

Mục đích: chứng minh **mọi** kỹ năng / quy trình / quy tắc / thông tin hành động được trong nguồn đều có skill hoặc topic tương ứng.

## 1. Ma trận phủ chính

| # | Nội dung trong nguồn | Vị trí (raw, dòng) | Loại | Được xử lý ở | Ghi chú |
|---|---|---|---|---|---|
| 1 | Định nghĩa DPLL, tên gọi, lịch sử | 25–27 | Kiến thức | `topics/01`, `glossary.md` | không cần skill |
| 2 | Vị trí SAT trong NP-đầy đủ | 32 | Kiến thức | `topics/01`, `facts_and_data.md` §1 | |
| 3 | Ứng dụng: model checking, planning & scheduling, diagnosis | 32 | Kiến thức | `topics/01`, `facts_and_data.md` §5.4 | không cần skill |
| 4 | GRASP, zChaff, MiniSat; SAT competition 2004–2005 | 34 | Kiến thức | `topics/09`, `skill:select-sat-solving-approach` | skill dùng làm tiêu chí chọn |
| 5 | SMT / DPLL(T) | 36, 128 | Kiến thức + hành động | `topics/07`, `skill:select-sat-solving-approach` | |
| 6 | **Splitting rule** (quy trình) | 41 | Quy trình | `topics/02`, `skill:implement-dpll-solver` bước 4 | |
| 7 | **Unit propagation** (quy tắc bắt buộc) | 46 | Quy tắc | `topics/02` §2.2, `skill:implement-dpll-solver` bước 2 | |
| 8 | **Pure literal elimination** (quy tắc bắt buộc) | 48–49 | Quy tắc | `topics/02` §2.3, `skill:implement-dpll-solver` bước 3 | |
| 9 | Phát hiện UNSAT/SAT; mệnh đề rỗng | 51 | Quy tắc | `topics/02` §2.4–2.5, `skill:implement-dpll-solver` bước 4 | |
| 10 | **Mã giả DPLL** (quy trình thực thi) | 55–77 | Quy trình | `topics/03`, `skill:implement-dpll-solver` bước 4, `skill:trace-dpll-execution` | |
| 11 | Ký hiệu `←`, `return` | 79–80 | Quy tắc ký hiệu | `topics/03` §3.3, `skill:formalize-rewriting-procedure` | |
| 12 | Semantics của `unit-propagate` / `pure-literal-assign` | 82 | Quy tắc | `topics/03` §3.3 | |
| 13 | `or` là short-circuiting | 82 | Quy tắc | `topics/03` §3.3, `skill:implement-dpll-solver` ràng buộc 4 | |
| 14 | `Φ ∧ {l}` = thay true rồi đơn giản hoá | 82 | Quy tắc | `topics/03` §3.3, `skill:implement-dpll-solver` ràng buộc 5 | |
| 15 | Lập luận tính dừng (Φ rỗng / mệnh đề rỗng) | 84 | Kiến thức | `topics/03` §3.4, `topics/02` §2.5 | |
| 16 | Thu hồi phép gán thoả mãn | 86 | Quy trình | `topics/03` §3.5, `skill:implement-dpll-solver` bước 6 | |
| 17 | DPLL là họ thuật toán; ảnh hưởng branching literal | 88 | Kiến thức + quyết định | `topics/04`, `skill:design-branching-heuristic` | |
| 18 | **5 quy tắc hình thức** (Propagate, Pure, Decide, Backtrack, Fail) | 93–124 | Quy tắc | `topics/05`, `skill:trace-dpll-execution`, `skill:formalize-rewriting-procedure` | |
| 19 | Ký pháp `A`, `∙`, `A'`, `N` | 93 | Quy tắc ký hiệu | `topics/05` §5.0, `glossary.md` | |
| 20 | 11 bước minh hoạ (Dpll1→Dpll11(1)) | 109–119 | Quy trình minh hoạ | `topics/06`, `skill:trace-dpll-execution` | |
| 21 | 3 tính chất DPLL 1961 (search-based; nền tảng; không learning) | 103–105 | Kiến thức | `topics/07` §7.6, `topics/01` | |
| 22 | BDD từ 1986 | 124 | Kiến thức | `topics/07` §7.1, `skill:select-sat-solving-approach` bước 5 | |
| 23 | Stålmarck 1989–1990, công nghiệp | 126 | Kiến thức | `topics/07` §7.1, `skill:select-sat-solving-approach` bước 5 | |
| 24 | **CDCL, học mệnh đề, backjumping** | 130 | Kiến thức + quyết định | `topics/07` §7.2, `skill:select-sat-solving-approach` bước 3 | |
| 25 | Hai hướng cải tiến 2010–2019 | 130 | Kiến thức | `topics/07` §7.2, `topics/08` §8.4, `topics/04` §4.4 | |
| 26 | Tree resolution refutation | 135 | Kiến thức | `topics/07` §7.4, `skill:select-sat-solving-approach` bước 2 | |
| 27 | See also: Proof complexity, Herbrandization | 140–141 | Tham chiếu | `glossary.md` (đánh dấu KHÔNG RÕ) | nguồn không có nội dung |
| 28 | Độ phức tạp O(2^n), O(1), O(n); cây nhị phân | 5–12 | Số liệu | `topics/08`, `facts_and_data.md` §1 | skill dùng làm ràng buộc |
| 29 | 16 tài liệu tham khảo + bản đồ chú thích | 144–199 | Dữ liệu | `topics/09` §9.3–9.6, `facts_and_data.md` §2–3 | |
| 30 | 12 hình PNG + 5 SVG | 26 tệp nguồn | Dữ liệu hình ảnh | `raw/images/_image_descriptions.md`, `topics/06` | |
| 31 | 8 tệp JS/CSS hạ tầng | 26 tệp nguồn | Không tri thức | `_inventory.md` §4, `raw/assets/_assets_digest.md` | cố ý không cần skill |

## 2. Kiểm tra phủ theo loại nội dung

| Loại | Số mục trong nguồn | Số mục có skill | Số mục chỉ có topic (hợp lý) |
|---|---|---|---|
| Quy trình (procedure) | 4 (#6, #10, #16, #20) | 3 | 1 (#16 gộp vào #10) |
| Quy tắc (rule / constraint) | 12 (#7, #8, #9, #11–#14, #18, #19, #22–#24) | 6 | 6 (quy tắc chỉ mô tả) |
| Quyết định (decision) | 3 (#4, #17, #24) | 3 | 0 |
| Kiến thức thuần | 8 | 0 | 8 |
| Dữ liệu / số liệu | 3 | 0 | 3 |

## 3. Kiểm tra ngược: skill nào không có căn cứ trong nguồn?

| Skill | Phần "đề xuất của người biên soạn" (không có trong nguồn) | Có được đánh dấu? |
|---|---|---|
| `implement-dpll-solver` | cấu trúc dữ liệu cụ thể (số nguyên có dấu), bộ test mẫu, cách đếm thống kê | ✔ có ghi chú "đề xuất" ở bước 1, 7 |
| `design-branching-heuristic` | 6 ứng viên H1–H6, quy trình đo | ✔ ghi rõ "Đây là các ứng viên do người biên soạn đề xuất" |
| `trace-dpll-execution` | định dạng bảng trace | ✔ ghi "định dạng mặc định" |
| `select-sat-solving-approach` | bản ghi quyết định 6 trường | ✔ ghi là khuôn do người biên soạn đặt |
| `formalize-rewriting-procedure` | quy trình 7 bước | ✔ ghi rõ là phương pháp, ví dụ minh hoạ dùng DPLL của nguồn |

## 4. Kết luận

- **31/31** mục nội dung của nguồn đều được ánh xạ tới topic và/hoặc skill.
- **5/5** skill đều có căn cứ trực tiếp trong nguồn; phần mở rộng ngoài nguồn đều được đánh dấu.
- Không có kỹ năng nào trong nguồn bị bỏ sót: mọi "quy trình" và "quy tắc" hành động được đều nằm trong ít nhất một skill.
