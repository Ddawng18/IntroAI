# NHẬT KÝ THỰC HIỆN — P04 Minesweeper Logic Solver

> Tài liệu này ghi lại **toàn bộ** những gì đã làm cho bài tập P04: yêu cầu được
> đọc và diễn giải thế nào, đã xây dựng gì, đo được số liệu gì, đã gặp và sửa
> những lỗi nào, và trạng thái cuối cùng của bộ nộp.
>
> Cập nhật lần cuối: 2026-12-10 · Phiên bản: 1.0
> Vị trí: `C:\Users\LENOVO\Desktop\P04_Minesweeper_Logic_Solver\NHAT_KY_THUC_HIEN.md`

---

## 1. Kết quả cuối cùng (tóm tắt 1 bảng)

| Hạng mục | Trạng thái |
|---|---|
| Mã nguồn | `Source/` 11 module Python, chỉ dùng thư viện chuẩn cho phần lõi |
| Bộ test | **105 kiểm thử** (91 logic + 14 giao diện), chạy ~32 s, tất cả PASS |
| Dữ liệu | **16 bàn** 2×2 → 10×10 (13 bàn trong khoảng 4×4–10×10 đúng yêu cầu) |
| Suy diễn | **164/269 ô** kết luận đúng, **0 kết luận sai** |
| Báo cáo | `Report.pdf` — **15 trang nội dung + 5 trang phụ lục**, Times New Roman 13, chữ đen, không nền |
| Giao diện | GUI Tkinter (điểm cộng): tô màu SAFE/MINE/UNKNOWN, chứng cứ, phát lại từng bước |
| Tự kiểm bộ nộp | `tools/check_submission.py` → **51 PASS / 0 FAIL** |
| Đóng gói | `StudentID1_StudentID2_P04_Minesweeper_Logic_Solver.zip` (69 tệp) |
| Còn thiếu | MSSV/họ tên trong Bảng 7 + link video demo (do người dùng điền) |

---

## 2. Nguồn yêu cầu và nguồn kiến thức

| Nguồn | Dùng để làm gì |
|---|---|
| `P04.pdf` (5 trang) | Đặc tả bài tập: mô hình hoá, yêu cầu lập trình, thực nghiệm, sản phẩm, rubric 100 điểm + 10 điểm cộng GUI |
| `AI_Knowledge_Output/01_DPLL_algorithm_wikipedia` | Mã giả DPLL, 5 quy tắc hình thức (Propagate/Pure/Decide/Backtrack/Fail), độ phức tạp O(2^n)/O(n), mốc 1960–1962, danh sách lỗi thường gặp khi hiện thực |
| `AI_Knowledge_Output/02_Minesweeper_wikipedia` | Luật chơi (8 ô kề, `minecount = tổng mìn − số cờ`, có thể âm), ngưỡng chuyển pha 25%, Kaye 2000 NP-đầy đủ, Scott 2011 co-NP, Dempsey 2020 phase transition |
| `AI_Knowledge_Output/03_IntroAI_tai_lieu_lop_hoc` | Entailment vs inference, phản chứng, bảng chân trị, soundness |
| `AI_Knowledge_Output/04_AIMA_Russell_Norvig` | Chương 7 Logical Agents — nền lý thuyết cho KB mệnh đề |

Các **skill** đã đọc và bám theo: `implement-dpll-solver`, `trace-dpll-execution`,
`formalize-rewriting-procedure`, `design-branching-heuristic`,
`deduce-safe-cells-in-minesweeper`, `assess-minesweeper-complexity`,
`bieu-dien-va-chung-minh-logic`.

---

## 3. Diễn giải yêu cầu P04 → nơi đáp ứng

| # | Yêu cầu trong đề | Đáp ứng ở đâu |
|---|---|---|
| 2.1 | Bảng H×W, biến `M_r_c`, ô mở có số 0..8 | `Source/board.py` (ánh xạ `var(r,c)=r·W+c+1`), Báo cáo §2.2 |
| 2.2 | Input JSON: `?`, `0..8`, `F`, tổng mìn T | `board.py`, README §2 (công bố schema + 3 khoá mở rộng) |
| 2.3 | Chỉ kết luận khi KB kéo theo; còn lại UNKNOWN | `entailment.py` (chỉ ghi SAFE/MINE khi có UNSAT) |
| 2.4 | Phát hiện mâu thuẫn, không xuất lời giải giả | KB sinh mệnh đề rỗng → `UNSAT`, không suy diễn literal nào |
| 3 | `¬M` cho ô mở, `M` cho F, `ExactlyK` cho con số | `knowledge.py` |
| 3 | ExactlyK: liệt kê tập con (≤ 8) **hoặc** cardinality tuần tự + chứng minh tương đương | `cnf.py` (2 hàm), Báo cáo §2.4 |
| 3 | `SAFE ⇔ KB∧M UNSAT`, `MINE ⇔ KB∧¬M UNSAT`, cả hai SAT ⇒ UNKNOWN | `entailment.py`, Báo cáo §4.1 |
| 3 | T tuỳ chọn, nếu bật phải mã hoá chính xác + giải thích khi T không biết | `knowledge.py`, Báo cáo §2.5 |
| 4.1 | Input JSON đúng ví dụ, toạ độ 0-based | `tests/boards/*.json` |
| 4.1 | Ví dụ `["1?"]` → (0,1) MINE; `["0?"]` → SAFE | `tests/test_entailment.py` (2 test đầu) |
| 4.2 | status ∈ {SAT, UNSAT, TIMEOUT, INVALID} | `entailment.py`, `cli.py` (INVALID có JSON riêng) |
| 4.2 | Mỗi ô ghi SAFE/MINE/UNKNOWN + chứng cứ (SAT/UNSAT query) | `evidence` trong mỗi verdict |
| 4.2 | In thống kê mệnh đề/SAT calls/propagation/branches/thời gian/RAM | `cli.print_stats`, panel GUI |
| 4.2 | Không kết luận mìn khi chỉ có một mô hình tuỳ ý | Cần phản chứng, không chỉ model |
| 4.2 | Khi KB mâu thuẫn: báo UNSAT, không suy diễn literal | `classify()` nhánh UNSAT |
| 4.3.1 | Xây KB + ví dụ chuyển ExactlyK sang CNF (k=1, 3 biến) | Báo cáo Bảng 1, `selftest` in ra ví dụ |
| 4.3.2 | DPLL từ đầu: unit, pure, branch, backtrack, SAT/UNSAT, trace | `dpll.py`, Báo cáo §3 |
| 4.3.3 | Entailment bằng SAT hai lần cho mỗi ô | Chế độ `--two-pass` (đúng nguyên văn) + chế độ tối ưu 1 truy vấn |
| 4.3.4 | Baseline: vét cạn trên bàn nhỏ + luật cục bộ | `baseline.py` |
| 4.3.5 | Lưu kết quả SAT, đo branching/propagate, validate mọi assignment | `--output` JSON, `models_checked/models_invalid` |
| 5 | ≥ 12 bàn 4×4–10×10, có chắc chắn/không xác định/mâu thuẫn/có-không T | 16 bàn (13 bàn 4×4–10×10) |
| 5 | Đo SAT calls, branches, SAFE/MINE/UNKNOWN, time, peak RAM | `outputs/results.csv` |
| 5 | DPLL vs backtracking nhỏ, vs local rules, ví dụ chỉ SAT suy ra | Báo cáo §7.3, §7.4 (mẫu 1-2-1) |
| 6 | Source/, tests/, outputs/, main.py, README.md, requirements.txt | Có đủ |
| 6 | Report.pdf 10–15 trang (không tính phụ lục) | 15 trang nội dung + 5 phụ lục |
| 6 | Demo 3–5 phút, ≥ 3 test tăng dần, trình bày trace | `DEMO.md`, `python main.py demo`, GUI |
| 6 | ZIP `StudentID1_StudentID2_...zip`, có hướng dẫn chạy + link video | ZIP 69 tệp; Phụ lục B có cả hai (link video để trống) |
| 7 | Chỉ dùng thư viện cho GUI/I-O/đồ thị/đo thời gian/test; thuật toán AI tự viết | Không dùng solver đóng gói nào |
| 7 | Ghi TIMEOUT thay vì "không có nghiệm" | Bảng 5 của báo cáo + `status=TIMEOUT` |
| 7 | Ghi rõ cách dùng AI | README §10 + Báo cáo §9 |
| 8 | Rubric: CNF 15, DPLL 15, entailment 15, baseline 10, test 10, report 20, demo 15 | Đáp ứng đủ; thêm GUI cho +10 |

---

## 4. Kiến trúc mã nguồn

```text
Source/
├── cnf.py          CNF, literal, ExactlyK bằng liệt kê tập con + cardinality tuần tự
├── dpll.py         DPLL: lan truyền đơn vị, literal thuần, rẽ nhánh, quay lui, trace
├── board.py        đọc/kiểm tra quan sát, ánh xạ ô ↔ biến, cảnh báo mâu thuẫn
├── knowledge.py    dựng KB từ bàn (unit + ExactlyK + ràng buộc T)
├── entailment.py   phân loại SAFE/MINE/UNKNOWN + chứng cứ + witness
├── baseline.py     luật cục bộ + vét cạn đầy đủ (oracle)
├── metrics.py      thời gian (perf_counter) + RSS đỉnh (psutil)
├── runner.py       chạy hàng loạt, xuất CSV/JSON/bảng markdown
├── gui.py          giao diện Tkinter
├── console.py      bật UTF-8 cho console Windows
└── cli.py          solve / batch / compare / demo / gui / selftest
```

Điểm vào: `main.py` (CLI) và `gui.py` / `Chay_giao_dien.bat` (GUI).

---

## 5. Mô hình hoá (những gì thực sự được cài)

1. Biến `M_r_c`, đánh số 1-based: `var(r,c) = r·W + c + 1`; biến phụ cấp sau H·W.
2. Ô đã mở → mệnh đề đơn vị `¬M`; ô `F` → `M`.
3. Ô mở có số `n`, `f` cờ kề, `N` ô chưa mở kề → `ExactlyK(N, n − f)`.
4. Nếu có T → `ExactlyK(U, T − |F|)` trên toàn bộ ô chưa mở.
5. **ExactlyK — hai cách mã hoá, chọn tự động:**
   - Liệt kê tập con khi |N| ≤ 8: "ít nhất k" = mọi tập con kích thước n−k+1 (mỗi
     tập một mệnh đề); "nhiều nhất k" = mọi tập con kích thước k+1 (mỗi tập một
     mệnh đề phủ định). Không có biến phụ.
   - Cardinality tuần tự (Sinz) khi |N| > 8: biến `s(i,j)` = "trong i literal đầu
     có ít nhất j literal đúng"; ExactlyK = at_most_k(x) ∧ at_most_{n−k}(¬x).
   - **Chi phí đo được:** biến phụ = `(n−1)·k + (n−1)·(n−k) = (n−1)·n`, tức
     **O(n²), không phụ thuộc k**. Kiểm trên 16 bàn: khớp 100% (b16: 4 160 =
     64·65; b12: 1 640 = 40·41; các bàn ≤ 8 ô chưa mở: 0).

---

## 6. DPLL — thuật toán và các tối ưu đã làm

Mã giả (bám sát nguồn):

```text
function DPLL(Φ):
    while Φ có mệnh đề đơn vị {l}:  Φ ← unit-propagate(l, Φ)
    while Φ có literal l thuần:      Φ ← pure-literal-assign(l, Φ)
    if Φ rỗng: return true
    if Φ chứa mệnh đề rỗng: return false
    l ← choose-literal(Φ)
    return DPLL(Φ[l = true]) or DPLL(Φ[l = false])
```

Hiện thực dùng mảng giá trị + trail (tương đương ngữ nghĩa) và **bộ đếm** thay
cho quét lại công thức:

| Cấu trúc | Ý nghĩa |
|---|---|
| `n_true[ci]`, `n_unassigned[ci]` | số literal đúng / chưa gán trong mệnh đề ci |
| `occ[lit]` | các mệnh đề chứa literal → lan truyền O(số lần xuất hiện) |
| `occ_unsat[lit]` | số mệnh đề **chưa thoả** chứa lit → phát hiện literal thuần O(1) |
| `unsat` (set) | mệnh đề chưa thoả → chọn literal rẻ |

Tối ưu quan trọng:
- Gán **tất cả** literal thuần trong một lượt quét (nếu quét lại từng biến, với
  hàng nghìn biến phụ chi phí lấn át toàn bộ thời gian chạy — đã từng bị).
- Thứ tự biến tĩnh (Jeroslow–Wang tính một lần), **biến ô bàn trước, biến phụ sau**.
- Ngắt mạch khi nhánh trái thành công.
- Validator độc lập (`is_model`) kiểm lại mọi model trước khi công bố SAT.

---

## 7. Suy diễn entailment — hai chế độ

| Chế độ | Cách làm | Số tru vấn |
|---|---|---|
| `--two-pass` (đúng nguyên văn đề) | mỗi ô hỏi `KB ∧ M(x)` rồi `KB ∧ ¬M(x)` | 1 + 2·\|U\| (xấu nhất) |
| Mặc định (tối ưu) | giải KB một lần lấy model A; mỗi ô chỉ hỏi khả năng **còn lại** | 1 + \|U\| |

Chứng minh không bỏ sót: nếu `KB ⊨ M(x)` thì **mọi** model — kể cả A — đều có
`M(x)=true`, nên truy vấn `KB ∧ ¬M(x)` chính là phản chứng cần tìm. Hai chế độ
được đối chứng bằng máy (`selftest` kiểm 5, `tests/test_entailment.py`).

Đo trên bàn 8×8: 1 truy vấn = **25** lần gọi SAT, 2 truy vấn = **39** lần; nhãn
SAFE/MINE/UNKNOWN **giống hệt** (10/8/6).

---

## 8. Bộ dữ liệu 16 bàn

| Nhóm | Bàn | Đặc điểm |
|---|---|---|
| Chắc chắn | b01 (4×4) | mở hết ô an toàn, chỉ để lại ô mìn → 3 MINE |
| Mẫu 1-2-1 | b02 (2×3) | luật cục bộ bế tắc, chỉ suy luận tổ hợp giải được |
| Mâu thuẫn | b04, b05, b06 | do T; do cờ F; do hai con số đối nghịch |
| Không có T | b03 | vùng số 0 → 2 SAFE; cùng bàn với T=1 thành UNSAT (b04) |
| Ngẫu nhiên | b07…b13 | 4×4 → 10×10, mô phỏng ván đang chơi (mở lan + mở thêm ở biên) |
| Có cờ F | b14 (10×10) | 2 ô F đúng |
| T hữu ích | b15 (9×9) | bật T suy ra thêm ô so với tắt T |
| Nhiều ô chưa mở | b16 (10×10, 65 ô) | đo hiệu năng, minh hoạ TIMEOUT |

Sinh tất định bằng `tools/make_boards.py` với seed cố định. **Đã kiểm chứng:**
chạy lại ở thư mục tạm cho ra **16/16 tệp giống hệt** cả 16 tệp.

---

## 9. Số liệu thực nghiệm cuối cùng

| Đại lượng | Giá trị |
|---|---|
| Bàn / tổng ô chưa mở | 16 / 269 |
| SAT / UNSAT / TIMEOUT | 13 / 3 / 0 |
| DPLL kết luận | **164 ô, 0 sai** |
| Luật cục bộ kết luận | 152 ô, nhưng **5 kết luận trên bàn mâu thuẫn** (vô nghĩa logic) |
| Tổng truy vấn SAT | 280 = 277 (13 bàn SAT, đúng Σ(1+\|U\|)) + 3 (1 lần kiểm mỗi bàn mâu thuẫn) |
| Model được validator kiểm | **113, sai 0** |
| Thời gian | trung vị **6,0 ms**; cực đại **9,8 s** (b16) |
| RAM đỉnh | 31,5 MB |
| Vét cạn (oracle) | khớp DPLL ở mọi bàn hoàn tất; b16 vượt 3 triệu nút **không xong** (26 s) |
| Ablation (13 bàn) | mặc định 101 ô/23 nhánh/342 ms; tắt pure: 18 nhánh/431 ms; **bỏ T: 97 ô / 54,7 ms (nhanh 6,3×)**; heuristic jw: 26 nhánh/355 ms |
| TIMEOUT minh hoạ | b16 với ngân sách 5 s → `TIMEOUT`, 0 SAFE / 0 MINE, 65 UNKNOWN |

---

## 10. Báo cáo

`Report.pdf` — 20 trang (15 trang nội dung + 5 phụ lục), A4:

| Mục | Nội dung |
|---|---|
| 1 | Giới thiệu, 3 đóng góp, bố cục |
| 2 | Mô hình hoá: quan sát, biến, CNF, ExactlyK + ví dụ k=1/3 biến + chứng minh tương đương, ràng buộc T (kể cả chi phí O(n²)) |
| 3 | DPLL: mã giả, lan truyền, literal thuần, chọn literal, trace, độ phức tạp |
| 4 | Entailment: định nghĩa, hai chế độ truy vấn, chứng cứ, trạng thái (kể cả vì sao không cài OUT_OF_MEMORY) |
| 5 | Baseline: luật cục bộ, vét cạn, validator |
| 6 | Tính đúng đắn: Bổ đề 1–2, Định lý 3–4 + hệ quả |
| 7 | Thực nghiệm: thiết lập, kết quả 16 bàn, DPLL vs vét cạn, vs luật cục bộ, ablation, thời gian/RAM/TIMEOUT, GUI |
| 8 | Giới hạn & hướng phát triển (5 điểm) |
| 9 | Phân công đóng góp (bảng, chờ điền tên/MSSV) |
| 10 | Tài liệu tham khảo (9 mục) |
| Phụ lục A–D | Danh mục 16 bàn + kích thước CNF; định dạng input & cách chạy + link video; cấu trúc mã nguồn; ảnh GUI trước/sau |

Định dạng: **Times New Roman, cỡ 13, chữ đen, không nền** — kiểm tự động bằng
`tools/check_fonts.py` (mọi ký tự ∈ bảng mã TNR) và kiểm font nhúng trong PDF
(chỉ `TimesNewRomanPSMT/Bold/Italic`).

---

## 11. Giao diện đồ hoạ (điểm cộng +10)

Tkinter, không cần cài gì, chạy offline: `python main.py gui` hoặc bấm đúp
`Chay_giao_dien.bat`.

| Chức năng | Chi tiết |
|---|---|
| Chọn bàn | combobox **16 bàn** (nhãn “Bàn (16):”), hoặc **Mở tệp…** với JSON bất kỳ |
| Suy diễn | nút / phím `Space`; tô xanh `S` = SAFE, đỏ `M` = MINE, xám `?` = UNKNOWN |
| Không tự chạy | mở bàn chỉ hiện bàn gốc, phải bấm mới phân loại (đúng ý demo) |
| Chứng cứ | bấm một ô → truy vấn, UNSAT/hai model, căn cứ cục bộ, **chế độ truy vấn** |
| Phát lại | ◀ ▶ / phím ← → / `|◀ ▶|` / **Tự chạy**; ô đang xét khoanh vàng; nhật ký từng bước |
| Tuỳ chọn | **Dùng tổng mìn T**, **Hai truy vấn/ô** (giống `--no-total`, `--two-pass`), **Hiện bàn thật** |
| Thống kê | trạng thái, SAFE/MINE/UNKNOWN, SAT calls, lan truyền, rẽ nhánh, mâu thuẫn, **Model kiểm/Model sai**, thời gian, RAM |

Ảnh: `outputs/figures/gui_ban_goc.png`, `gui_ket_qua.png`, `gui_ban_that.png`
(sinh lại bằng `python tools/screenshot_gui.py [--raw|--truth]`).

---

## 12. Nhật ký lỗi đã gặp và cách sửa

Ghi lại đầy đủ để thấy quá trình kiểm chứng — mỗi lỗi đều có triệu chứng, nguyên
nhân và cách phát hiện.

| # | Lỗi | Triệu chứng / cách phát hiện | Cách sửa |
|---|---|---|---|
| 1 | DPLL cờ `_conflict` không được xoá sau mỗi nhánh | Đối chứng bảng chân trị báo sai ở 1 công thức: nhánh thứ hai bị bỏ qua → UNSAT giả | Xoá cờ trước khi quay lui |
| 2 | Quét lại toàn bộ mệnh đề sau mỗi phép gán | Bàn 10×10 mất > 30 s | Bộ đếm `n_true`/`n_unassigned` + `occ[lit]` |
| 3 | Pure literal quét lại toàn bộ biến sau **mỗi** lần gán 1 biến | 6,5 s cho một lần giải với 8 000 biến phụ | Gán tất cả literal thuần trong một lượt |
| 4 | Rẽ nhánh cả trên biến phụ | Cây tìm kiếm phình | Thứ tự tĩnh: biến ô bàn trước, biến phụ sau |
| 5 | Ghi **sai cực** của literal đã chứng minh vào danh sách giả định | 74/136 bàn cho kết quả sai hàng loạt | Ghi `-counter_lit`; sau đó thêm test so với oracle |
| 6 | `solution_consistency` unpack 3-tuple như 2 | `ValueError` khi kiểm đáp án | Sửa thành `for r, c, _ in obs.opened()` |
| 7 | Kỳ vọng test sai (ExactlyK 3 biến; bàn 1 hàng; `["0?"]` kèm T) | 3 test fail | Sửa kỳ vọng theo định nghĩa đúng |
| 8 | Đọc biến Tk từ luồng nền | `RuntimeError: main thread is not in main loop`, **mất kết quả im lặng** | Đọc biến ở luồng GUI rồi truyền vào `solve_now()`; kết quả đưa về qua `queue` |
| 9 | GUI tự suy diễn khi mở bàn | Nút “Suy diễn” thành vô nghĩa | `auto_solve=False` mặc định; chỉ chạy khi bấm |
| 10 | Dropdown chỉ hiện 10/16 bàn | Tk mặc định `height=10` | `combo.configure(height=len(values))` |
| 11 | Panel phải và các nút bị cắt | Ảnh chụp cho thấy nội dung tràn | Đổi thứ tự pack (panel cố định trước), đặt `wraplength`, bảng `tblLayout=fixed` |
| 12 | Ảnh chụp GUI lệch, thiếu viền | Màn hình 125% nhưng tiến trình DPI-unaware | Nhân bbox với `GetScaleFactorForDevice` |
| 13 | `cli.py` SyntaxError (mất dấu xuống dòng sau khi sửa) | `python main.py gui` không mở; test không phát hiện vì không import cli | Sửa cú pháp + thêm `tests/test_cli.py` gọi thẳng lệnh |
| 14 | Ký tự `∧ ∨ ⊨ ∈ ⇔ ◀ ▶` không có trong Times New Roman | `check_fonts.py` báo 37 ký tự ngoài bảng mã | Thay bằng `+`, `·`, `\|=`, chữ “khi và chỉ khi”, “nút lùi/tới” |
| 15 | Báo cáo vượt 15 trang (16, có lúc 17) | Đếm trang tự động | Cắt chữ, thu ảnh, chuyển Bảng 6 sang Phụ lục A (Bảng A2), siết giãn dòng |
| 16 | **Công thức sai:** ghi mã hoá T cần `O(n·min(k,n−k))` | Đối chiếu code: dùng **hai** bộ đếm → `(n−1)·n`; kiểm 16 bàn khớp tuyệt đối | Sửa thành **O(n²)**, thêm Bảng A2 làm bằng chứng |
| 17 | Chứng minh tương đương thiếu nửa (at-least) | Đọc lại lập luận | Bổ sung đoạn “chứng minh đối xứng trên các phủ định” |
| 18 | Thiếu lập luận đầy đủ cho chế độ 1 truy vấn | Đọc lại §4.2 | Thêm mục “Không bỏ sót kết luận” |
| 19 | `T < số cờ` / `T > số ô` bị coi là `INVALID` | Đề nói mâu thuẫn phải do solver phát hiện | Chuyển sang kiểm mềm → **UNSAT**; INVALID chỉ cho lỗi định dạng/kiểu/âm |
| 20 | Số kiểm thử trong tài liệu bị lệch nhiều lần (75→84→86→90→95→97→100) | Người đọc so báo cáo với `tests/` | Báo cáo **tự đếm** test khi sinh; audit kiểm lại; README/DEMO cập nhật |
| 21 | CSV thiếu cột `models_checked`/`models_invalid` | Báo cáo cần số model đã kiểm | Thêm vào `BoardRun` + CSV |
| 22 | Audit tự báo FAIL sai (2 chỗ) | Đẳng thức SAT calls tính thiếu 3 bàn UNSAT; đọc docx không quét bảng | Sửa công thức kiểm + quét cả `doc.tables` |
| 23 | Console Windows (cp437) crash khi in tiếng Việt | `UnicodeEncodeError` | `Source/console.py` bật UTF-8 + `chcp 65001` |
| 24 | `requirements.txt` thiếu gói cho tool | `screenshot_gui.py`/`check_fonts.py` không chạy được máy khác | Thêm `pillow`, `fonttools` |
| 25 | TEST độc lập hoá bằng vét cạn quá chậm | Vét cạn cả biến phụ (2^21) treo | Kiểm bằng SAT theo từng phép gán biến gốc thay vì vét cạn toàn bộ |

---

## 13. Kiểm thử và tự kiểm bộ nộp

| Tầng | File / công cụ | Nội dung |
|---|---|---|
| Đơn vị | `tests/test_cnf.py` (11) | ExactlyK hai cách tương đương; CNF helper |
| Đơn vị | `tests/test_dpll.py` (13) | 5 ca chuẩn, đối chứng vét cạn, giả định, TIMEOUT, trace |
| Đơn vị | `tests/test_board.py` (17) | parse, kiểm tra, ánh xạ, cảnh báo mềm |
| Đơn vị | `tests/test_knowledge.py` (7) | unit, ExactlyK, ràng buộc T, mệnh đề rỗng |
| Đơn vị | `tests/test_entailment.py` (17) | ví dụ trong đề, 1-2-1, UNSAT, chứng cứ, hai chế độ, validator |
| Đơn vị | `tests/test_baseline.py` (11) | luật cục bộ, vét cạn, đối chứng với DPLL |
| Đơn vị | `tests/test_cli.py` (5) | input sai → INVALID + JSON, UNSAT, `--two-pass` |
| Tích hợp | `tests/test_integration.py` (5) | 16 bàn: soundness, UNSAT, validator, đủ 12 bàn |
| GUI | `tests/test_gui.py` (14) | dựng cửa sổ, vẽ, phát lại, chứng cứ, two-pass, validator |
| Tổng | **100 test** | `python -m unittest discover -s tests -t . -q` |
| Tự kiểm | `main.py selftest` | 5 phép: ExactlyK, DPLL vs chân trị, entailment vs oracle, soundness, hai chế độ khớp |
| Audit bộ nộp | `tools/check_submission.py` | **51 mục** PASS/FAIL: cấu trúc, bộ bàn, outputs, báo cáo, README, ZIP |

---

## 14. Đóng gói

```text
P04_Minesweeper_Logic_Solver/            (Desktop)
├── main.py, gui.py, Chay_giao_dien.bat
├── Source/  (11 module)
├── tests/   (9 tệp test + 16 bàn JSON)
├── outputs/ (results.csv/json, summary.md, report_tables.md, ablation.md,
│             experiment_log.json, demo/selftest transcript, figures/ 8 ảnh)
├── tools/   (make_boards, run_experiments, make_report, screenshot_gui,
│             check_fonts, check_submission)
├── Report.pdf, Report.docx
├── README.md, DEMO.md, NHAT_KY_THUC_HIEN.md, requirements.txt
└── StudentID1_StudentID2_P04_Minesweeper_Logic_Solver.zip   (69 tệp)
```

Quy trình đóng gói đã dùng: dọn `__pycache__` → copy sang Desktop → nén bằng
`Compress-Archive` với thư mục gốc đúng tên → **giải nén thử ở thư mục tạm** và
chạy lại toàn bộ test + GUI + audit trước khi kết luận.

---

## 15. Cách chạy (tóm tắt — chi tiết ở README)

```powershell
cd C:\Users\LENOVO\Desktop\P04_Minesweeper_Logic_Solver

python main.py gui                                  # giao diện
python main.py solve --input tests/boards/b02_3x2_mau_1_2_1.json
python main.py demo                                 # 3 mức khó + trace
python main.py selftest                             # 5 phép tự kiểm
python -m unittest discover -s tests -t . -q        # 100 test
python tools\run_experiments.py                     # sinh lại số liệu + biểu đồ
python tools\check_submission.py                    # tự kiểm bộ nộp (48 mục)
```

Tuỳ chọn hay dùng: `--no-total`, `--two-pass`, `--witness`, `--trace`,
`--heuristic static|first|jw|dlis`, `--no-pure`, `--timeout`, `--budget`,
`--output`.

---

## 16. Việc còn lại (do người dùng quyết định)

| # | Việc | Ở đâu |
|---|---|---|
| 1 | Điền **họ tên + MSSV** và tỉ lệ đóng góp | `Report.docx` Bảng 7 (hoặc sửa trong `tools/make_report.py` rồi sinh lại) |
| 2 | Đổi tên ZIP theo MSSV | `StudentID1_StudentID2_...zip` → `<MSSV1>_<MSSV2>_P04.zip` |
| 3 | Dán **link video demo** | Phụ lục B của báo cáo + `README.md` mục 9 |
| 4 | Quay video / chuẩn bị demo | theo `DEMO.md` (15 phút, 4 phút demo 3 test tăng dần + trace) |

---

## 17. Ghi chú về việc dùng công cụ AI

- AI được dùng để: đọc và hệ thống hoá yêu cầu, soạn mã theo thiết kế của nhóm,
  rà lỗi, sinh báo cáo từ số liệu thật, và tự động hoá kiểm tra.
- **Không** dùng solver đóng gói nào: DPLL, CNF, entailment, baseline đều tự viết.
- Mọi con số trong báo cáo được **sinh trực tiếp** từ mã nguồn
  (`tools/run_experiments.py` → `outputs/results.csv` → `tools/make_report.py`),
  không chép tay; `tools/check_submission.py` kiểm lại tính khớp giữa mã, số liệu,
  báo cáo và README.
- Toàn bộ kết luận của chương trình được kiểm chứng độc lập bằng: bảng chân trị,
  oracle vét cạn, đáp án `true_mines`, và validator model — chi tiết ở mục 12.


---

## 18. Đợt 3 — rà soát lại theo kho kiến thức **mở rộng 11 nguồn**

**Bối cảnh.** Kho `AI_Knowledge_Output/` được mở rộng từ 4 lên **11 nguồn**
(thêm MIT 6.005 L13, Sinz 2005, Dempsey–Guinn 2021, Jeroslow–Wang 1990,
Gregor *Logic IV*, *Handbook of Satisfiability*, Kaye 2000 bản gốc). Đã đối
chiếu lại toàn bộ công thức – lập luận – định nghĩa với các nguồn mới và **sửa
4 điểm**:

| # | Phát hiện | Căn cứ (nguồn) | Đã sửa |
|---|---|---|---|
| 1 | Bộ đếm tuần tự **thiếu nhóm mệnh đề đơn vị** `(¬s(1,j))` với `1 < j ≤ k` → không khớp clause set in trong bài, thiếu `k−1` mệnh đề | Sinz 2005, tr.2 — `LT^SEQ_{n,k}` có **2nk + n − 3k − 1** mệnh đề, **(n−1)·k** biến phụ | Thêm đúng nhóm đó vào `_at_most_k_sequential`; thêm test khẳng định **số mệnh đề = 2nk+n−3k−1** và **aux = (n−1)k** với n ≤ 7; kiểm lại tương đương ExactlyK (n ≤ 7) vẫn đúng |
| 2 | `jw` chọn **biến** theo tổng điểm hai cực rồi mới chọn cực; bài báo chọn **literal** cực đại trên mọi cặp (biến, cực), hoà → chỉ số nhỏ | Jeroslow & Wang 1990, tr.172 | Viết lại `_choose_literal` (điểm theo literal, `argmax`, hoà → biến nhỏ hơn, hoà cực → dương); thêm `score_literals()` + `choose_literal_now()`; **test tái lập đúng ví dụ của bài báo** (W(S) = 7/8, bảng điểm từng literal, chọn `P2 = true`) |
| 3 | Báo cáo gán “ngưỡng 25% mìn” cho phân tích chuyển pha, trong khi bài gốc đo **0,2 < ρ < 0,3** | Dempsey & Guinn 2021, §3 | §8 viết lại: **0,2 < ρ < 0,3** (nguồn gốc) và ghi rõ Wikipedia diễn đạt thành “hơn 25%”; tài liệu tham khảo đổi sang **LIPIcs FUN 2021** (kèm arXiv) |
| 4 | Chưa dẫn nguồn cho heuristic JW | 08_Jeroslow_Wang | Thêm tài liệu tham khảo **[9] Jeroslow & Wang (1990)**, AMAI 1:167–187; báo cáo ghi rõ **`static` chỉ là biến thể kỹ thuật**, không phải quy tắc của bài báo |

**Những điểm đã kiểm và thấy khớp (không sửa):**

- Định nghĩa pure literal & unit propagation (mục 3.2) khớp Gregor *Logic IV*
  tr.4 — lưu ý bản OCR của nguồn 09 **mất dấu `¬`** trong định nghĩa, nên
  không trích nguyên văn.
- `Φ ∧ {l}` là **thay `l = true` rồi đơn giản hoá** (không phải thêm mệnh đề
  đơn vị) — khớp cả Wikipedia DPLL và Gregor; mã giả trong báo cáo đã đổi sang
  ký hiệu `Φ[l = true]` để không gây hiểu sai.
- Kaye 2000 (NP-đầy đủ) và Scott–Stege–van Rooij 2011 (co-NP khi bàn đã nhất
  quán) — trích dẫn hiện có đúng; bài làm **không** dùng các kết quả này làm
  giả thiết thuật toán, chỉ nêu bối cảnh.
- Các nguồn **05 (MIT 6.005)**, **09 (Gregor)**, **10 (Handbook)** không được
  dẫn vì bài làm không dùng khẳng định riêng nào từ chúng; dẫn thêm sẽ là
  “trích cho có”, trái yêu cầu ghi nguồn trung thực.

**Số liệu sau khi sửa (sinh lại toàn bộ):**

| Đại lượng | Giá trị |
|---|---|
| Kiểm thử | **105** (91 logic + 14 giao diện), ~32 s, tất cả PASS |
| Kết luận | **164/269 ô, 0 sai**; 280 truy vấn; **113 model kiểm, 0 sai** |
| Thời gian / RAM | trung vị **6,0 ms**, cực đại **9,8 s** (b16), RAM đỉnh **31,5 MB** |
| Ablation | dòng `jw` đổi 26 → **28 nhánh** (do luật chọn literal đổi); các dòng khác giữ nguyên xu hướng |
| Báo cáo | **15 trang nội dung + 5 phụ lục**, chỉ Times New Roman, chữ đen |
| Audit bộ nộp | **51 PASS / 0 FAIL** |

**Ghi chú về vị trí tệp.** Nhật ký này được chuyển về **trong thư mục dự án**
(`P04_Minesweeper_Logic_Solver/NHAT_KY_THUC_HIEN.md`) để đi cùng ZIP; bản sao ở
thư mục cha `P04_Minesweeper/` là bản cũ và sẽ lỗi thời — chỉ dùng bản trong dự án.


---

## 19. Đợt 4 — xử lý góp ý phản biện (đọc Report.pdf bằng công cụ khác)

Người dùng đưa báo cáo cho một mô hình khác kiểm chứng và nhận về 8 điểm. Kết quả
xử lý từng điểm:

| # | Góp ý | Đánh giá | Xử lý |
|---|---|---|---|
| 1 | **Bảng A2 ghi b16 = 8 522 mệnh đề, còn mục 7.6 ghi 8 459** — không nhất quán | **ĐÚNG, lỗi thật** | Nguyên nhân: 8 459 là số **trước** khi bổ sung 63 mệnh đề đơn vị của Sinz (đợt 3) nhưng lại **viết cứng** trong câu văn, không lấy từ CSV. Đã bỏ hằng số: mọi con số của b16 (ô chưa mở, biến, mệnh đề, biến phụ) nay đọc trực tiếp từ `outputs/results.csv` → in ra **4 260 biến / 8 522 mệnh đề / 4 160 biến phụ**, khớp Bảng A2 và tổng 19 647 |
| 2 | Sequential counter: cần làm rõ ngữ nghĩa biến phụ | Hợp lý | §2.3 nay nói rõ: s(i,j) là *cách hiểu*; CNF **chỉ có một chiều kéo theo**, và trong một nghiệm bất kỳ luôn có thể gán lại s(i,j) đúng theo nghĩa đếm mà không làm sai mệnh đề nào ⇒ nghiệm trên biến gốc không đổi |
| 3 | DPLL: cần làm rõ độ phức tạp **bộ nhớ** | Đúng | §3.5 tách hai phần: bộ nhớ làm việc O(n) (trail + đệ quy) **cộng** O(\|Φ\|) cho CNF/danh sách xuất hiện/bộ đếm — và ghi rõ ở bài này \|Φ\| lớn hơn n nhiều lần vì biến phụ |
| 4 | Jeroslow–Wang: cần ghi rõ **biến thể** | Đúng | §3.3 ghi rõ: `jw` = đúng quy tắc bài báo (điểm theo literal, argmax, hoà → chỉ số nhỏ, hoà cực → cực dương **theo quy ước của bài làm**); `static` chỉ là biến thể kỹ thuật (chấm điểm một lần) |
| 5 | Độ phức tạp Minesweeper: “cần cập nhật nguồn 2024” | **Không có căn cứ trong kho kiến thức** | Không thêm trích dẫn không kiểm chứng được. Thay vào đó §10 nêu rõ **phạm vi**: các kết quả độ phức tạp dẫn theo [5]–[7] (Kaye 2000, Scott và cộng sự 2011, Dempsey–Guinn 2021), bài làm **không khẳng định gì về công bố sau 2021** |
| 6 | Số liệu thực nghiệm "chưa xác minh" (16 bàn, 105 test, 500 công thức, 164 kết luận, thời gian, RAM, 113 model) | Hợp lý — bản PDF **không kèm mã** | Thêm khối **“Tái lập số liệu”** ở Phụ lục B: liệt kê lệnh và **các con số phải khớp** (16 bàn, 269 ô chưa mở, 164 ô kết luận, 280 truy vấn, 113 model/0 sai, tổng 19 647 mệnh đề), kèm ghi chú thời gian/RAM dao động theo máy. Ngoài ra mọi mục của bộ nộp được kiểm bằng `tools/check_submission.py` (51 mục) |
| 7 | “Phụ lục C mô tả tệp nhưng không đính kèm cùng PDF” | Đúng | Phụ lục C nay mở đầu bằng câu: toàn bộ mã/dữ liệu/kết quả nằm trong **ZIP nộp kèm** (nêu tên tệp), không in trong PDF; mọi đường dẫn tính từ thư mục gốc sau khi giải nén |
| 8 | Kết luận tổng: “nền tảng lý thuyết có cơ sở khoa học, nhưng số liệu chưa được xác minh độc lập” | Đúng một phần | Đã xử lý bằng mục 6 + 7 ở trên: báo cáo chỉ rõ nơi tái lập và ZIP chứa đủ mã + `outputs/` để người phản biện tự chạy lại |

**Kiểm tra lại sau khi sửa:** 105 test PASS, `selftest` 5/5 ĐẠT, audit **51 PASS / 0 FAIL**,
báo cáo **15 trang nội dung + 5 phụ lục** (20 trang), chỉ Times New Roman 13, chữ đen;
kích thước hình giảm nhẹ (10,4 cm; GUI 13,6 cm) để giữ đúng 15 trang sau khi thêm chữ.


---

## 20. Đợt 5 — hai góp ý về **diễn đạt chính xác** (đã sửa)

| # | Góp ý | Xử lý |
|---|---|---|
| 1 | Câu “O(2^n) thời gian, O(n) bộ nhớ” là **đơn giản hoá**: chi phí mỗi nút còn phụ thuộc kích thước CNF, và O(n) chỉ đúng cho **bộ nhớ phụ trợ của tìm kiếm** (trail + đệ quy), không phải toàn bộ chương trình | §3.5 viết lại: “**Bộ nhớ phụ trợ cho quá trình tìm kiếm** là O(n) — trail và độ sâu đệ quy…; con số này **không tính** bộ nhớ cần để lưu công thức CNF, các cấu trúc chỉ mục (danh sách xuất hiện, bộ đếm) và dữ liệu thống kê, phần đó là O(\|Φ\|) và ở bài này lớn hơn n nhiều lần vì biến phụ” |
| 2 | Ký hiệu `s(i,j) = 1 ⟺ …` dễ bị đọc thành **định nghĩa hai chiều**, trong khi mã hoá Sinz chỉ dùng **kéo theo một chiều**; cần nói rõ s(i,j) *biểu diễn* trạng thái bộ đếm theo nghĩa dự kiến và CNF chỉ cần bảo đảm **tồn tại** phép gán biến phụ tương thích | §2.3: “Biến phụ s(i, j) **biểu diễn** trạng thái bộ đếm… Đó là nghĩa dự kiến; CNF dưới đây chỉ ràng buộc **một chiều** nên chỉ bảo đảm *tồn tại* phép gán biến phụ tương thích, không bắt buộc mọi phép gán biến phụ phải thoả định nghĩa hai chiều”, kèm phát biểu **điều kiện cần và đủ**: mọi phép gán biến gốc thoả ExactlyK đều **mở rộng được** (phép mở rộng chính tắc) và mọi nghiệm chiếu xuống biến gốc đều thoả ExactlyK. §6 (chứng minh Bổ đề 1) cũng đổi thành “dùng **phép mở rộng chính tắc**” cho khớp |

Kiểm lại: 105 test PASS, audit **51 PASS / 0 FAIL**, báo cáo **15 trang nội dung + 5 phụ lục**,
chỉ Times New Roman 13, chữ đen.


---

## 21. Đợt 6 — kiểm đối chiếu chéo tự động (code ↔ CSV ↔ Report ↔ README ↔ log)

Thay vì soát bằng mắt, đã viết thêm `tools/check_consistency.py`: nó đọc
`outputs/results.csv`, `outputs/ablation.md`, `Report.docx`, `README.md`,
`NHAT_KY_THUC_HIEN.md` và chính mã nguồn, rồi so **giá trị** với nhau
(6 nhóm, **76 mục**):

| Nhóm | Nội dung kiểm |
|---|---|
| A | Mọi con số tổng trong báo cáo khớp CSV: 164 ô kết luận, 269 ô chưa mở, 280 truy vấn, 113 model, 19 647 mệnh đề, 8 952 biến phụ, 0 model sai, trung vị 6,0 ms |
| B | Đẳng thức `SAT calls = Σ(1+\|U\|) + số bàn UNSAT` tính lại từ code **và** có mặt trong báo cáo |
| C | **Bảng A2** khớp CSV **từng dòng** (16 bàn × 4 cột) |
| D | **Bảng A1** khớp danh mục `tests/boards/*.json` (16 ID + tên tệp) |
| E | **Bảng ablation** khớp `outputs/ablation.md` từng ô |
| F | Hằng số thuật toán trong code khớp báo cáo: ngưỡng liệt kê tập con = 8; ví dụ ExactlyK = 4/0 và 13/6; Sinz `2nk+n−3k−1` và `(n−1)k` (n ≤ 8); exactly-k aux `= n(n−1)` (n = 9, 12, 20) |
| G | Mọi nhãn GUI nêu trong báo cáo có thật trong `Source/gui.py` (6 nhãn, kiểm cả hai chiều) |
| H | Mọi lệnh (6) và tuỳ chọn CLI (12) nêu trong tài liệu đều tồn tại trong `Source/cli.py` |
| I | README / nhật ký nêu đúng số liệu; thời gian–RAM khớp giữa **3 tài liệu**; đủ 6 tệp hình; `summary.md` khớp CSV |
| J | **Định dạng số**: báo cáo dùng dấu phẩy thập phân (không lẫn `6.0 ms`), dùng dấu cách phân tách nghìn (không lẫn `19647`) |

**Lỗi bắt được và đã sửa ngay trong đợt này:**

| # | Lỗi | Sửa |
|---|---|---|
| 1 | Báo cáo trộn dấu thập phân: `6.0 ms`, `9.77 s`, `31.5 MB` (kiểu Anh) bên cạnh `0,2 < ρ < 0,3` (kiểu Việt) | Thêm helper `fnum()` trong `tools/make_report.py`, đổi **toàn bộ** placeholder `{x:.1f}`/`{x:.2f}` sang `{fnum(x, 1)}` → nay là `6,0 ms`, `9,77 s`, `31,5 MB` |
| 2 | Báo cáo mô tả panel GUI là “số model đã được validator kiểm lại / số model sai” nhưng **không nêu đúng nhãn** `Model kiểm` / `Model sai` đang hiện trên giao diện | §7.7 nêu đúng hai nhãn |
| 3 | `README.md` **không** nêu số model đã kiểm (113) dù đây là số liệu soundness quan trọng | Thêm dòng “Model được validator kiểm lại: 113 model, 0 sai” vào bảng §6 |
| 4 | `README.md` ghi `selftest` là “4 phép” (thực tế 5) và audit “48 mục” (thực tế 51) | Sửa thành 5 phép / 51 mục |
| 5 | Kiểm tra đầu tiên của công cụ đọc **nhầm bảng** (chọn bảng kết quả 16 bàn thay vì bảng A2) nên báo FAIL giả | Chọn bảng theo **đúng 5 tiêu đề cột** của A2 |

Kết quả: `python tools/check_consistency.py` → **76 PASS / 0 FAIL**; công cụ được thêm
vào danh sách lệnh ở README và Phụ lục B của báo cáo để người phản biện tự chạy.
