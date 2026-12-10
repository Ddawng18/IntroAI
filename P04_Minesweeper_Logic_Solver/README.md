# P04 — Minesweeper Logic Solver

Cơ sở tri thức mệnh đề (CNF) + bộ giải DPLL tự hiện thực + suy diễn an toàn
(entailment) cho bài toán Minesweeper.

Chương trình đọc một **quan sát bàn** (các ô đã mở kèm con số, các ô cờ, các ô
chưa mở, và tuỳ chọn tổng số mìn T), dựng cơ sở tri thức dạng CNF, rồi với
**từng ô chưa mở** trả lời một trong ba khả năng:

* `SAFE` — chắc chắn an toàn: `KB ⊨ ¬M(x)`, tức `KB ∧ M(x)` là UNSAT;
* `MINE` — chắc chắn có mìn: `KB ⊨ M(x)`, tức `KB ∧ ¬M(x)` là UNSAT;
* `UNKNOWN` — chưa kết luận được: cả hai công thức đều SAT (kèm hai model đối chứng).

**Nguyên tắc:** chỉ kết luận khi đã chứng minh. Không đoán mò. Nếu dữ liệu mâu
thuẫn → `UNSAT`; nếu hết ngân sách → `TIMEOUT`; nếu input sai → `INVALID`.

---

## 1. Cài đặt và chạy

Yêu cầu: Python ≥ 3.10. **Phần lõi không cần thư viện ngoài** (chỉ stdlib).

> Ghi chú Windows: chương trình tự chuyển console sang UTF-8 khi khởi động
> (`Source/console.py`), nên không cần đặt biến môi trường. Nếu terminal cũ vẫn
> hiện ký tự lạ, chạy `chcp 65001` trước rồi chạy lại lệnh.

```bash
# (tuỳ chọn) thư viện cho biểu đồ / đo RAM / sinh báo cáo
pip install -r requirements.txt
```

Các lệnh chính (chạy tại thư mục gốc dự án):

```bash
python main.py gui                  # GIAO DIỆN ĐỒ HOẠ (bấm đúp Chay_giao_dien.bat)
python main.py solve   --input tests/boards/b02_3x2_mau_1_2_1.json
python main.py batch   --dir tests/boards --out outputs
python main.py compare --dir tests/boards
python main.py demo                 # demo 3 mức độ khó tăng dần + trace
python main.py selftest             # 5 phép tự kiểm tra tính đúng đắn
python -m unittest discover -s tests -t . -v     # 105 kiểm thử (91 logic + 14 giao diện)
python tools/run_experiments.py     # sinh toàn bộ số liệu + biểu đồ
python tools/make_report.py --help  # sinh Report.docx (và Report.pdf)
python tools/check_submission.py    # tự kiểm bộ nộp (51 mục PASS/FAIL)
python tools/check_consistency.py   # đối chiếu chéo code ↔ CSV ↔ Report ↔ README
```

## 1b. Giao diện đồ hoạ (điểm cộng)

```bash
python main.py gui                                   # mở cửa sổ
python main.py gui --board tests/boards/b11_8x8_ngau_nhien.json
```

hoặc bấm đúp **`Chay_giao_dien.bat`**. Chỉ dùng Tkinter (thư viện chuẩn) nên chạy
offline, không cần cài gì.

| Thao tác | Kết quả |
|---|---|
| Chọn bàn ở ô combobox, hoặc **Mở tệp…** | nạp bàn và hiện **bàn gốc** (số + ô `?`), chưa phân loại |
| **Suy diễn** (phím `Space`) | phân loại: tô xanh `S` = SAFE, đỏ `M` = MINE, xám `?` = UNKNOWN |
| Bấm vào một ô | panel **Chứng cứ**: truy vấn, UNSAT/hai model, căn cứ cục bộ |
| `◀` `▶` (phím ← →), `|◀` `▶|`, **Tự chạy** | phát lại từng bước suy luận, ô đang xét khoanh vàng |
| Tab **Nhật ký suy diễn** | danh sách toàn bộ bước; bấm một dòng để nhảy tới |
| **Hiện bàn thật** | phủ chấm đỏ/xanh theo `true_mines` để đối chiếu kết luận |
| **Dùng tổng mìn T** | bật/tắt ràng buộc T (giống `--no-total`); đổi là tự suy diễn lại |
| **Hai truy vấn/ô** | chuyển sang chế độ hai tru vấn đúng nguyên văn đặc tả (giống `--two-pass`) |

Panel **Kết quả** hiện cả `Model kiểm` (số model solver trả về đã được validator
kiểm lại với KB) và `Model sai` (luôn 0) — cùng các chỉ số như dòng lệnh. Tab
**Chứng cứ** ghi rõ ô đó được kết luận ở **chế độ truy vấn** nào.

Mở bàn **không** tự suy diễn: bàn hiện ra ở dạng gốc, panel ghi “Chưa suy diễn”,
thanh dưới nhắc “bấm Suy diễn (Space)”. Bấm nút (hoặc Space) mới chạy — tiện để
demo từng bước. Nếu đã có kết quả mà đổi tuỳ chọn **Dùng tổng mìn T** thì chương
trình tự chạy lại.

Ảnh chụp giao diện: `outputs/figures/gui_ket_qua.png` và `gui_ban_that.png`
(sinh lại bằng `python tools/screenshot_gui.py [--truth]`).

### Các tuỳ chọn của `solve`| Tuỳ chọn | Ý nghĩa |
|---|---|
| `--input <tệp.json>` | tệp quan sát (bắt buộc) |
| `--no-total` | bỏ ràng buộc tổng số mìn T (dùng KB yếu hơn) |
| `--encoding auto\|subsets\|sequential` | ép cách mã hoá ExactlyK |
| `--heuristic static\|first\|jw\|dlis` | heuristic chọn literal rẽ nhánh |
| `--no-pure` | tắt pure literal elimination |
| `--timeout <giây>` | ngân sách thời gian **mỗi tru vấn** SAT |
| `--budget <giây>` | ngân sách thời gian **cả lần phân loại** |
| `--trace` / `--trace-limit` | in trace quyết định / lan truyền / quay lui |
| `--witness` | in hai model đối chứng cho ô `UNKNOWN` |
| `--two-pass` | dùng đúng **hai** tru vấn mỗi ô (`KB ∧ M` và `KB ∧ ¬M`) như nguyên văn đặc tả |
| `--output <tệp.json>` | ghi kết quả đầy đủ (kèm chứng cứ) ra JSON |

Mặc định chương trình dùng **một** tru vấn cho mỗi ô: giải KB một lần lấy model
mẫu, rồi chỉ thử đúng khả năng còn lại của ô đó (`1 + |U|` lần gọi SAT thay vì
`1 + 2|U|`). Cả hai chế độ đều cho **cùng** nhãn SAFE/MINE/UNKNOWN — được đối
chứng bằng `python main.py selftest` (kiểm tra 5) và `tests/test_entailment.py`.
Mọi model solver trả về đều được kiểm lại bằng validator độc lập; thống kê in ra
dòng `model đã kiểm lại … (sai: 0)`.

## 2. Định dạng input

Input là JSON. Trường bắt buộc: `board`. Trường tuỳ chọn: `total_mines`.

```json
{"board": ["1?"], "total_mines": 1}
```

Ký tự trong mỗi hàng (mọi hàng phải dài bằng nhau):

| Ký tự | Ý nghĩa |
|---|---|
| `?` | ô chưa mở |
| `0`..`8` | ô đã mở, con số = số mìn trong 8 ô kề |
| `F` | ô đã xác thực là mìn (cờ) |

**Schema mở rộng** (đã công bố theo yêu cầu của đề; solver **không** đọc các
khoá này):

| Khoá | Kiểu | Ý nghĩa |
|---|---|---|
| `name` | string | tên bàn (mặc định lấy theo tên tệp) |
| `notes` | string | mô tả ngắn dùng cho báo cáo |
| `true_mines` | `[[r, c], ...]` hoặc `null` | đáp án, chỉ dùng để **kiểm chứng** tính đúng đắn |

Ví dụ đầy đủ:

```json
{
  "name": "b02_3x2_mau_1_2_1",
  "notes": "Mẫu 1-2-1: luật cục bộ bế tắc, chỉ suy luận tổ hợp giải được.",
  "board": ["???", "121"],
  "total_mines": 2,
  "true_mines": [[0, 0], [0, 2]]
}
```

Bàn **cố ý mâu thuẫn** (để kiểm tra nhánh UNSAT) không có `true_mines` vì
không tồn tại cách đặt mìn hợp lệ — ví dụ `{"board": ["12", "??"], "total_mines": 1}`.

### Input không hợp lệ → `INVALID`

Bị từ chối kèm thông báo cụ thể: JSON hỏng, thiếu `board`, bàn rỗng, hàng không
bằng nhau, ký tự lạ, `total_mines` không phải số nguyên hoặc là số âm, `true_mines`
nằm ngoài bàn.

Ngược lại, **giá trị mâu thuẫn về logic không phải lỗi định dạng**: ô ghi 1 mà có
2 cờ kề, `total_mines` nhỏ hơn số cờ, hay `total_mines` lớn hơn số ô — tất cả đều
được dựng thành KB (có mệnh đề rỗng) và solver báo `UNSAT` kèm cảnh báo, đúng yêu
cầu “solver phải phát hiện mà không xuất lời giải giả”.

## 3. Output

`python main.py solve` in ra: bàn đã suy diễn (`s` = SAFE, `m` = MINE,
`?` = UNKNOWN), bảng kết luận kèm **chứng cứ** (truy vấn nào, kết quả UNSAT,
căn cứ cục bộ nếu có), và thống kê: số tru vấn SAT, số lần lan truyền đơn vị, số
lần gán literal thuần, số lần rẽ nhánh, số mâu thuẫn, thời gian, RAM đỉnh.

`--output` ghi JSON:

```json
{
  "status": "SAT",
  "cells": [{"r": 0, "c": 0, "verdict": "MINE",
             "evidence": {"method": "refutation",
                          "query": "KB ∧ ¬M_0_0",
                          "result": "UNSAT",
                          "conflicts": 1, "decisions": 0, "nodes": 1,
                          "explanation": "Giả sử (0,0) không có mìn ...",
                          "local_rules": ["ô (1,0) = 1 ..."]}}],
  "counts": {"SAFE": 1, "MINE": 2, "UNKNOWN": 0},
  "stats": {"sat_calls": 4, "propagations": 8, "pure_assignments": 1,
            "branches": 2, "conflicts": 4, "nodes": 3, "elapsed_ms": 0.7},
  "kb": {"num_vars": 6, "num_clauses": 15, "aux_vars": 0, "...": "..."},
  "warnings": []
}
```

`batch` ghi vào `outputs/`:

| Tệp | Nội dung |
|---|---|
| `results.csv`, `results.json` | một dòng cho mỗi (bàn × phương pháp): status, SAFE/MINE/UNKNOWN, SAT calls, branches, propagations, kích thước KB, thời gian, RAM đỉnh, số kết luận sai |
| `summary.md` | các bảng tổng hợp (kết quả từng bàn, kích thước KB, soundness, DPLL vs vét cạn) |
| `ablation.md`, `report_tables.md` | bảng ablation và bảng dùng trực tiếp cho báo cáo |
| `experiment_log.json` | môi trường đo, tổng hợp số liệu, ca TIMEOUT, ca vét cạn không hoàn tất |
| `figures/*.png` | biểu đồ (thời gian, DPLL vs luật cục bộ, ablation) |

### Trạng thái

| Trạng thái | Ý nghĩa |
|---|---|
| `SAT` | KB có nghiệm; mọi ô chưa mở đã được phân loại |
| `UNSAT` | quan sát mâu thuẫn; **không** suy diễn literal nào (mọi ô để `UNKNOWN`) |
| `TIMEOUT` | hết ngân sách thời gian/nút; các ô chưa xét giữ `UNKNOWN` |
| `INVALID` | input sai định dạng |

## 4. Cấu trúc dự án

```text
P04_Minesweeper_Logic_Solver/
├── main.py                  # điểm vào CLI + subcommand gui
├── gui.py                   # mở giao diện trực tiếp (bấm đúp được)
├── Chay_giao_dien.bat       # bấm đúp để mở giao diện trên Windows
├── Source/
│   ├── cnf.py               # CNF, literal, 2 bộ mã hoá ExactlyK
│   ├── dpll.py              # DPLL: unit propagation, pure literal, branch, trace
│   ├── board.py             # đọc/kiểm tra quan sát, ánh xạ ô ↔ biến
│   ├── knowledge.py         # dựng KB từ bàn
│   ├── entailment.py        # phân loại SAFE/MINE/UNKNOWN + chứng cứ
│   ├── baseline.py          # luật cục bộ, backtracking đầy đủ (oracle)
│   ├── metrics.py           # thời gian, RSS đỉnh
│   ├── runner.py            # chạy hàng loạt, xuất bảng số liệu
│   ├── gui.py               # giao diện Tkinter: bàn, chứng cứ, phát lại từng bước
│   ├── console.py           # bật UTF-8 cho console Windows
│   └── cli.py               # solve / batch / compare / demo / gui / selftest
├── tests/
│   ├── test_cnf.py          # ExactlyK tương đương (2 cách) + helper CNF
│   ├── test_dpll.py         # 5 ca chuẩn, đối chứng vét cạn, giả định, timeout
│   ├── test_board.py        # parse / kiểm tra / ánh xạ
│   ├── test_knowledge.py    # KB: unit, ExactlyK, ràng buộc T
│   ├── test_entailment.py   # ví dụ trong đề, 1-2-1, UNSAT, chứng cứ
│   ├── test_baseline.py     # luật cục bộ, vét cạn, đối chứng với DPLL
│   ├── test_gui.py          # giao diện: vẽ bàn, phát lại, chứng cứ
│   ├── test_integration.py  # 16 bàn: soundness, UNSAT, validator model
│   └── boards/*.json        # 16 bàn kiểm thử
├── outputs/                 # kết quả thực nghiệm (sinh tự động)
├── tools/                   # sinh bàn, chạy thí nghiệm, vẽ biểu đồ, chụp GUI, sinh báo cáo
├── Report.pdf, Report.docx  # báo cáo
├── DEMO.md                  # kịch bản thuyết trình + demo 15 phút
├── requirements.txt
└── README.md
```

## 5. Mô hình hoá (tóm tắt)

* Biến `M_r_c` cho mỗi ô; `var(r, c) = r·W + c + 1`.
* `¬M_r_c` với mọi ô **đã mở**; `M_r_c` với mọi ô **cờ** `F`.
* Mỗi ô đã mở có số `n`, gọi `f` = số cờ kề, `N` = tập ô chưa mở kề →
  `ExactlyK(N, n − f)`.
* Nếu có `total_mines = T` → `ExactlyK(U, T − |F|)` trên toàn bộ ô chưa mở.

`ExactlyK` có hai cách mã hoá, chọn tự động: **liệt kê tập con** khi tập ≤ 8 biến
(mọi ràng buộc cục bộ), **bộ đếm tuần tự (Sinz)** khi lớn hơn (chủ yếu là ràng
buộc tổng số mìn). Ví dụ `ExactlyK(a, b, c; k = 1)`:

```text
liệt kê tập con : (a∨b∨c) ∧ (¬a∨¬b) ∧ (¬a∨¬c) ∧ (¬b∨¬c)      # 4 mệnh đề, 0 biến phụ
bộ đếm tuần tự  : 12 mệnh đề trên 3 biến gốc + 6 biến phụ s(i, j)
```

## 6. Kết quả chính (16 bàn, 2×2 → 10×10)

| Đại lượng | Giá trị |
|---|---|
| Số bàn / tổng số ô chưa mở | 16 / 269 |
| Bàn SAT / UNSAT / TIMEOUT | 13 / 3 / 0 |
| DPLL kết luận đúng | **164 ô, 0 kết luận sai** |
| Luật cục bộ kết luận | 152 ô, nhưng **5 kết luận trên bàn mâu thuẫn** (vô nghĩa logic) |
| Tổng tru vấn SAT | 280 (277 cho 13 bàn SAT = Σ(1 + số ô chưa mở) + 1 lần kiểm mỗi bàn mâu thuẫn) |
| Model được validator kiểm lại | **113 model, 0 sai** (hàm đánh giá viết riêng, độc lập với bộ đếm của DPLL) |
| Thời gian | trung vị ≈ 6 ms; cực đại 9,8 s (bàn 10×10 còn 65 ô chưa mở) |
| RAM đỉnh | 31,5 MB |

Chi tiết, bảng số liệu và biểu đồ: `outputs/summary.md`, `outputs/report_tables.md`,
`outputs/figures/`. Số liệu tái lập được bằng `python tools/run_experiments.py`.

## 7. Giới hạn

* DPLL thuần (không học mệnh đề, không quay lui không theo thời gian) nên bàn còn
  quá nhiều ô chưa mở (≥ 60) mất vài giây; có ngân sách thời gian và báo `TIMEOUT`.
* Mỗi ô là một tru vấn giải lại từ đầu (không tăng dần) → trên bàn nhỏ, vét cạn
  có cắt tỉa nhanh hơn DPLL.
* Ràng buộc tổng số mìn T dùng bộ đếm tuần tự nên CNF lớn: ExactlyK cần
  `(n−1)·n` biến phụ (O(n²), không phụ thuộc k).
* Không có tầng xác suất: gặp ô `UNKNOWN` thì dừng, không đoán — đúng yêu cầu của đề.
* Chỉ hỗ trợ lưới vuông 8 lân cận.

## 8. Tài liệu tham khảo

1. Russell & Norvig, *Artificial Intelligence: A Modern Approach* (2nd ed.), ch. 7.
2. Wikipedia, [DPLL algorithm](https://en.wikipedia.org/wiki/DPLL_algorithm).
3. Wikipedia, [Minesweeper (video game)](https://en.wikipedia.org/wiki/Minesweeper_(video_game)).
4. Davis, Logemann, Loveland (1962), *A machine program for theorem proving*, CACM 5(7).
5. Kaye (2000), *Minesweeper is NP-complete*, Mathematical Intelligencer 22(2).
6. Sinz (2005), *Towards an optimal CNF encoding of Boolean cardinality constraints*, CP 2005.

## 9. Video demo

Liên kết video thuyết trình/demo: `……` (điền trước khi nộp).

Kịch bản 15 phút (gồm 4 phút demo 3 test tăng dần độ khó, câu hỏi thường gặp khi
bảo vệ): xem [`DEMO.md`](DEMO.md). Bản ghi demo mẫu: `outputs/demo_transcript.txt`.

## 10. Ghi chú về việc dùng công cụ AI

Nhóm dùng AI để soát lỗi, gợi ý cấu trúc và rà soát văn phong. Toàn bộ mã nguồn
được kiểm chứng lại bằng 105 kiểm thử và bằng đối chứng vét cạn
(`tests/test_baseline.py`, `tests/test_integration.py`); số liệu trong báo cáo
được sinh trực tiếp từ mã nguồn bằng `tools/run_experiments.py`, không chép tay.
