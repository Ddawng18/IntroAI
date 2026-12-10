---
source: C:\Users\LENOVO\Desktop\Extract Phụ (7 PDF)
topics: [master report, bổ sung, 7 nguồn mới, kiểm kê output]
last_processed: 2026-12-10
---

# BÁO CÁO TỔNG (đợt 2) — 7 nguồn bổ sung từ `Extract Phụ`

> **Phạm vi:** chỉ **THÊM** thư mục `05_` … `11_` vào `AI_Knowledge_Output/`.
> **4 nguồn cũ (01–04) KHÔNG bị sửa, KHÔNG bị ghi đè, KHÔNG gộp nội dung** — số liệu xác nhận ở §5.

## 1. Bảy nguồn mới

| # | Thư mục output | Tài liệu | Trang | Ký tự | Ngôn ngữ |
|---|---|---|---|---|---|
| 05 | `05_MIT_6_005_lec13` | MIT 6.005 *Elements of Software Construction* (Fall 2008) — **Lecture 13: Designing a SAT solver, part 3**, Daniel Jackson | 40 | 17.943 | English |
| 06 | `06_Sinz_CNF_cardinality` | Carsten Sinz — *Towards an Optimal CNF Encoding of Boolean Cardinality Constraints* (CP 2005) | 5 | 12.063 | English |
| 07 | `07_Minesweeper_phase_transition` | Ross Dempsey & Charles Guinn — *A Phase Transition in Minesweeper* (LIPIcs FUN 2021) | 10 | 28.349 | English |
| 08 | `08_Jeroslow_Wang_SAT` | Robert G. Jeroslow & Jinchang Wang — *Solving Propositional Satisfiability Problems* (AMAI 1, 1990, 167–187) | 21 | 44.442 | English |
| 09 | `09_Gregor_propositional_predicate_logic_IV` | Petr Gregor (KTIML MFF UK) — *Propositional and Predicate Logic — IV*, WS 2026/2027 | 22 | 15.768 | English |
| 10 | `10_Handbook_of_Satisfiability` | *Handbook of Satisfiability* (eds. van Maaren, Biere, Walsh) — **bản trích**: Ch.1 *A History of Satisfiability* (Franco & Martin) + Ch.2 *Glossary* + Bibliography | 80 | 214.855 | English |
| 11 | `11_Kaye_Minesweeper_NP_complete` | Richard Kaye — *Minesweeper is NP-complete* (The Mathematical Intelligencer 22(2), 2000, tr.9–15) | 7 | 30.926 | English |
| | **Tổng** | | **185** | **364.346** | |

## 2. Số lượng sản phẩm

| # | Nguồn | File KB (không tính `raw/`) | Topic | Skill | KB size |
|---|---|---|---|---|---|
| 05 | MIT 6.005 | **16** | 7 | **4** | 129 KB |
| 06 | Sinz | **15** | 6 | **3** | 98 KB |
| 07 | Dempsey–Guinn | **15** | 6 | **3** | 94 KB |
| 08 | Jeroslow–Wang | **15** | 6 | **3** | 105 KB |
| 09 | Gregor | **15** | 6 | **3** | 87 KB |
| 10 | Handbook | **16** | 7 | **3** | 193 KB |
| 11 | Kaye | **15** | 6 | **3** | 85 KB |
| | **Tổng** | **107** | **44** | **22** | **791 KB** |

Mỗi nguồn đều có **đủ bộ khung**: `README.md`, `index.md`, `glossary.md`, `facts_and_data.md`, `faq.md`, `_inventory.md`, `_analysis_notes.md`, `_verification_report.md`, `references.md`, `topics/`, `raw/`, `skill_set/README.md`, `skill_set/_skill_coverage.md`.

## 3. Danh sách skill mới (22)

| # | Nguồn | Skill |
|---|---|---|
| 05 | MIT | `design-immutable-adt` · `avoid-rep-exposure` · `apply-factory-method` · `handle-special-result-values` |
| 06 | Sinz | `encode-cardinality-constraint-into-cnf` · `verify-cnf-encoding-equivalence` · `choose-cardinality-encoding` |
| 07 | Dempsey–Guinn | `analyze-average-case-complexity-by-simulation` · `design-phase-transition-experiment` · `reduce-inference-to-unsat-and-measure-core-hardness` |
| 08 | Jeroslow–Wang | `implement-jw-branching-heuristic` · `run-sat-benchmark-experiment` · `simplify-cnf-during-search` |
| 09 | Gregor | `decide-sat-by-unit-propagation` · `build-tableau-proof` · `use-soundness-and-completeness` |
| 10 | Handbook | `use-sat-terminology-correctly` · `trace-sat-algorithm-lineage` · `cite-sat-history-with-page-numbers` |
| 11 | Kaye | `reduce-boolean-circuit-to-minesweeper` · `prove-np-hardness-by-construction` · `verify-minesweeper-consistency` |

## 4. Mức độ xác minh (đã qua Giai đoạn 6, 5 vòng/nguồn)

| # | Nguồn | Phủ token số | Phủ token tên | Link hỏng | Trang không có text |
|---|---|---|---|---|---|
| 05 | MIT | **100%** (38/38) | **100%** (49/49) | 0 | 7 |
| 06 | Sinz | **93,8%** (30/32) | **94,1%** (80/85) | 0 | 0 |
| 07 | Dempsey–Guinn | **100%** (45/45) | **76,0%** (130/171) | 0 | 0 |
| 08 | Jeroslow–Wang | **99,7%** (292/293) | **69,8%** (125/179) | 0 | 0 |
| 09 | Gregor | **100%** (15/15) | **83,8%** (31/37) | 0 | 0 |
| 10 | Handbook | **99,5%** (651/654) | **86,9%** (915/1053) | 0 | 5 |
| 11 | Kaye | **77,5%** (31/40) | **76,1%** (51/67) | 0 | 0 |

**Giải thích phần "thiếu" (đã phân loại từng token):**
- Phần lớn token tên thiếu là **từ nối, chữ đầu câu, rác OCR**, và **tên tác giả trong danh mục tham khảo** — nhưng references **đã được chép nguyên văn** vào `references.md` nên vẫn truy vết được.
- **Kaye (77,5% số)**: 9 token thiếu là **chuỗi 0/1 của hình gadget bị OCR xáo** (`1112`, `010`, `111111111111111`…) — dữ liệu hình, không đọc được.
- **Sinz (93,8%)**: 2 token thiếu nằm trong **references** (năm/số trang tạp chí), đã có trong `references.md`.

## 5. Xác nhận 4 nguồn cũ KHÔNG bị thay đổi

| Nguồn | Trước đợt 2 | Sau đợt 2 |
|---|---|---|
| 01 DPLL | 18 file KB · 10 topic · 5 skill | **18 · 10 · 5** (không đổi) |
| 02 Minesweeper | 15 · 7 · 4 | **15 · 7 · 4** |
| 03 IntroAI | 16 · 8 · 7 | **16 · 8 · 7** |
| 04 AIMA | 60 · 30 · 21 | **60 · 30 · 21** |

`_MASTER_REPORT.md` của đợt 1 **giữ nguyên**, chỉ thêm 1 dòng trỏ sang báo cáo này.

## 6. Phần KHÔNG xử lý được — cần người dùng xử lý thủ công

### 6.1 Lỗi trích xuất **nghiêm trọng** (đọc nguyên văn sẽ sai)

| # | Nguồn | Vấn đề |
|---|---|---|
| 1 | **09 Gregor** | **Mất dấu phủ định `¬`** ở tr.2 ("a pair of unit clauses **l and l**" ⇒ phải là *l* và *¬l*) và tr.4 ("**l** occurs … and **l** does not occur" ⇒ *¬l*). Đọc nguyên văn thì **Horn-SAT và pure-literal vô nghĩa** |
| 2 | **11 Kaye** | **Footnote 2 và 5 mất** trong lớp văn bản; **caption Figure 14** bị OCR thành `R V -~V` (không khớp `R ∨ ¬Q`) |
| 3 | **08 Jeroslow–Wang** | **Bảng 3** hàng 1 và 7 mất số letter; **Bảng 5** hai block cuối mất nhãn size; **Bảng 8** header bị đảo |
| 4 | **10 Handbook** | Công thức hỏng `O((2 − 2 k + 1)n)` (tr.30); ký hiệu `⌋oNP` (tr.55–56) |

### 6.2 Hình không trích xuất được (chỉ còn caption)

| Nguồn | Hình |
|---|---|
| 05 MIT | **7 trang slide đồ hoạ** (4, 13, 19, 25, 28, 31, 39) |
| 10 Handbook | **5 trang** (2, 4, 5, 6, 62); **Hình 1.1** (tr.39) và **Hình 1.2** (tr.57–58) mất cấu trúc |
| 11 Kaye | **Toàn bộ hình gadget** Figure 3–14 — bài dựa **hoàn toàn vào hình** |
| 09 Gregor | **Hình tableau** tr.7, 11, 14, 15 bị làm phẳng — mất nhánh, mất nhãn B1/B2/B3 |

### 6.3 Mâu thuẫn/lỗi nội tại **của nguồn** (giữ nguyên, không tự sửa)

| # | Nguồn | Mâu thuẫn |
|---|---|---|
| 1 | **07** | **Điều kiện biên mâu thuẫn**: Definition 1 tính neighbour wrap-around (tr.2) nhưng caption Figure 2 nói **không** dùng periodic boundary (tr.4) |
| 2 | **10** | 8 mâu thuẫn thân bài ↔ bibliography: "Perez"/"Peres"; "Limited Resolution 1991" vs [107] 1986; [110] "1988/89"; [107]/[108] trùng trang 103–106… |
| 3 | **11** | Bài **không có mục References** (chỉ footnote chân trang); vị trí "the 3 above and below a3" không xác định |
| 4 | **05** | `NegLiteral` (tr.18) vs `Neg` (tr.30); `null` mang **hai nghĩa**; `Formula` xuất hiện **không định nghĩa** |
| 5 | **08** | "fathomed" **không định nghĩa**; tên **"Jeroslow–Wang heuristic"** **không xuất hiện** trong bài |

### 6.4 Điểm `[KHÔNG RÕ]` tổng hợp

| Nguồn | Số điểm |
|---|---|
| 05 MIT | 20 (7 trang trống + 13 nội dung) |
| 06 Sinz | 14 loại (62 marker) |
| 07 Dempsey–Guinn | 18 |
| 08 Jeroslow–Wang | 15 |
| 09 Gregor | 8 chủ đề (22 marker) |
| 10 Handbook | 14 (45 marker) |
| 11 Kaye | 12 (41 marker) |

## 7. Ghi chú về quy trình

1. **Không hỏi lại** — tự quyết theo quy tắc (Desktop, cấu trúc, tên nguồn).
2. **Xử lý độc lập** — 7 subagent riêng, 7 thư mục riêng, không tham chiếu chéo nội dung.
3. **Ngôn ngữ** — giữ nguyên tiếng Anh (ngôn ngữ gốc của cả 7 nguồn); khung/ghi chú biên soạn tiếng Việt.
4. **Truy vết** — mọi khẳng định có `(trang N)`; mỗi topic có bảng Section map.
5. **Không bịa** — chỗ mờ đánh dấu `[KHÔNG RÕ: lý do]`, không đoán.
6. **`references.md`** — tệp bổ sung do lead tạo cho cả 7 nguồn: trích **nguyên văn** phần tham khảo/bibliography để bảo đảm không mất metadata (tên, năm, tạp chí, trang, DOI).
