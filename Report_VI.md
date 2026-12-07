# P04 — Minesweeper Logic Solver

**Môn học:** CSC14003 — Nhập môn Trí tuệ Nhân tạo  
**Đồ án:** P04 — Cơ sở tri thức mệnh đề, CNF, DPLL và suy diễn an toàn  
**Nhóm:** Ddawng18, congbao2006, Phunguyen11-02  
**Khai báo đóng góp:** cả ba thành viên đóng góp như nhau, 100% mỗi người.  
**MSSV / Họ tên:** `[STUDENT_ID_1]` `[FULL_NAME_1]`, `[STUDENT_ID_2]` `[FULL_NAME_2]`, `[STUDENT_ID_3]` `[FULL_NAME_3]` (nhóm bổ sung).  
**Giảng viên / Lớp:** `[INSTRUCTOR_NAME]`, `[CLASS_CODE]`  
**Video demo:** `[DEMO_VIDEO_URL]`  
**Môi trường:** Python 3.12.5, Windows 11 (10.0.26200), Intel64; thực nghiệm 30 s và 256 MB.  
**Ngôn ngữ báo cáo cuối:** tiếng Việt (`Report.pdf`); `Report_EN.md` là bản nháp tiếng Anh.

> Việc xác minh đóng góp cá nhân do giảng viên quyết định theo P04 §7. Báo cáo không gán quyền sở hữu mã nguồn cho từng thành viên.

---

## Tóm tắt

Minesweeper là bài toán suy luận ràng buộc: mỗi ô số đã mở quy định số mìn trong các ô kề, còn mỗi ô chưa mở hoặc an toàn hoặc có mìn. Đồ án mô hình hóa quan sát thành cơ sở tri thức mệnh đề (propositional knowledge base — KB), mã hóa mỗi ô số thành ràng buộc đếm `ExactlyK` dạng CNF, và dùng DPLL tự cài đặt để quyết định điều gì là hệ quả logic. Một ô chỉ là `SAFE` khi `KB ∧ M_x` vô nghiệm (UNSAT), và `MINE` khi `KB ∧ ¬M_x` vô nghiệm; nếu cả hai thỏa được (SAT), ô giữ `UNKNOWN`. Một mô hình thỏa mãn duy nhất không bao giờ được coi là chứng minh.

Đồ án cũng cài đặt quay lui vét cạn và luật cục bộ. Luật cục bộ được thiết kế không đầy đủ; một cổng kiểm tra toàn bộ KB bằng DPLL ngăn nó đưa ra kết luận giả trên đầu vào vô nghiệm. Bộ kiểm chứng độc lập kiểm tra mọi mô hình SAT với ô số, cờ và tổng số mìn.

Trên bộ 16 bảng cuối (4×4 đến 10×10, 30 s mỗi thuật toán), DPLL giải 10 SAT, 4 UNSAT và hết thời gian trên 2 bảng; quay lui giải 11 SAT, 4 UNSAT và hết thời gian trên 1 bảng; luật cục bộ có cổng đạt 12 SAT và 4 UNSAT nhưng không đầy đủ, để nhiều ô `UNKNOWN`. Hai bảng (`bench_02`, `bench_06`) minh họa những ô luật cục bộ không suy ra được nhưng SAT suy ra được.

---

## 1. Giới thiệu

Minesweeper kết hợp ngôn ngữ quan sát đơn giản với bài toán suy diễn thật. Ô số không nói trực tiếp vị trí mìn; nó ràng buộc phép gán ẩn. Tác tử đúng phải phân biệt “có một mô hình đặt mìn tại đây” với “mọi mô hình đều đặt mìn tại đây”. Điều thứ nhất không phải chứng minh; điều thứ hai là hệ quả logic.

Đồ án tuân theo nguyên tắc:

- `SAFE`: `KB ⊨ ¬M_x`, kiểm tra bằng `KB ∧ M_x` vô nghiệm.
- `MINE`: `KB ⊨ M_x`, kiểm tra bằng `KB ∧ ¬M_x` vô nghiệm.
- `UNKNOWN`: cả hai truy vấn SAT.
- `UNSAT`: KB gốc không có mô hình; báo UNSAT và không phân loại ô nào.
- `TIMEOUT`/`OUT_OF_MEMORY`: chạm giới hạn tài nguyên; không bao giờ đổi thành UNSAT.

Các phần chính: xây dựng CNF đầy đủ, DPLL tự cài đặt có vết, suy diễn hai truy vấn cho mọi ô, hai baseline, validator độc lập, 16 bảng tất định và GUI web cục bộ.

---

## 2. Mô hình bài toán và KB

### 2.1 Biến và quan sát

Với mỗi ô `(r,c)` của bảng `H×W`, `M_r_c` đúng khi và chỉ khi ô có mìn. Đầu vào:

| Ký tự | Ý nghĩa | Đóng góp KB |
|---|---|---|
| `?` | chưa mở | chỉ có biến |
| `F` | cờ đã xác thực | mệnh đề đơn vị `(M_r_c)` |
| `0..8` | ô số đã mở | `(¬M_r_c)` và `ExactlyK(N(r,c),k)` |

`N(r,c)` có 3 ô ở góc, 5 ở cạnh, 8 ở miền trong. KB là hội của mệnh đề đơn vị, ràng buộc ô số và ràng buộc tổng mìn nếu có.

### 2.2 ExactlyK bằng liệt kê tập con

Với `X` kích thước `n`:

- `AtMostK(X,k)`: mọi tập con `k+1` có ít nhất một literal sai.
- `AtLeastK(X,k)`: mọi tập con `n−k+1` có ít nhất một literal đúng.
- `ExactlyK = AtLeastK ∧ AtMostK`.

Với biên cục bộ `n ≤ 8`, mã hóa lớn nhất là `C(8,5)+C(8,5)=112` mệnh đề.

**Ví dụ.** `ExactlyK([M00,M01,M02],1)`:

1. `(M00 ∨ M01 ∨ M02)`
2. `(¬M00 ∨ ¬M01)`
3. `(¬M00 ∨ ¬M02)`
4. `(¬M01 ∨ ¬M02)`

Chứng minh: đúng một literal đúng thỏa cả bốn; không có literal đúng làm mệnh đề 1 sai; từ hai literal đúng trở lên làm ít nhất một mệnh đề 2–4 sai. CNF có đúng các mô hình một mìn.

### 2.3 Tổng mìn và bộ đếm tuần tự

Khi có `T`, thêm `ExactlyK(U_all, T−|F|)` trên toàn bộ ô `?`. Nếu hơn 8 ô chưa biết, dùng bộ đếm tuần tự Sinz (2005) với `s[i][j]` nghĩa là “ít nhất `j` trong `i` literal đầu đúng”; `AtLeastK(X,k)` là `AtMostK(¬X,n−k)`. Bộ đếm dùng `O(n·k)` mệnh đề thay vì `C(n,k)`, tương đương về tính thỏa mãn; biến phụ được lượng hóa tồn tại. Bộ test kiểm tra bằng bảng chân trị.

Nếu không có `T`, không thêm ràng buộc toàn cục; ô `?` biệt lập giữ `UNKNOWN`. Nếu `T` mâu thuẫn với cờ/ô số, KB vô nghiệm và không phân loại ô nào.

### 2.4 Ví dụ chạy

Đầu vào `tests/sample_mine.json`:

```json
{"board": ["1?"], "total_mines": 1}
```

KB gồm `(¬M_0_0)`, `(M_0_1)` và `ExactlyK([M_0_1],1)`, nên `(0,1)` là MINE. DPLL trả `status="SAT"`, `conclusion="MINE"`, `query_mine="SAT"`, `query_safe="UNSAT"`. Với `{"board":["0?"]}`, kết quả là SAFE; với `{"board":["1?"],"total_mines":0}`, DPLL và luật cục bộ có cổng đều trả UNSAT, không suy luận.

Kết quả rút gọn:

```json
{
  "algorithm": "dpll", "status": "SAT",
  "board_size": [1, 2], "total_mines": 1,
  "inferences": {
    "(0,1)": {
      "conclusion": "MINE",
      "evidence": {
        "query_mine": "SAT", "query_safe": "UNSAT",
        "kind": "SAT_QUERY"
      }
    }
  },
  "summary": {"safe_count": 0, "mine_count": 1, "unknown_count": 0, "classified": true},
  "validation": {"checked": true, "valid": true},
  "scope": "full_kb", "complete": true
}
```

---

## 3. DPLL

`Source/dpll.py` cài đặt:

1. Lan truyền đơn vị theo lô, phát hiện mâu thuẫn, rút gọn đến điểm bất động.
2. Loại biến thuần (tùy chọn, mặc định bật).
3. Phân nhánh kiểu MOMs trên mệnh đề ngắn nhất, tie-break tất định.
4. Quay lui theo thứ tự.
5. Deadline và giới hạn bộ nhớ `tracemalloc`; vượt giới hạn trả TIMEOUT/OUT_OF_MEMORY, không bao giờ UNSAT.

```text
DPLL(clauses, assignment, depth):
    check_limits()
    (clauses, assignment) = UNIT_PROPAGATE(clauses, assignment)
    if conflict: return UNSAT
    if clauses empty: return SAT(assignment)
    if use_pure_literal:
        (clauses, assignment) = ELIMINATE_PURE_LITERALS(clauses, assignment)
        if clauses empty: return SAT(assignment)
    lit = CHOOSE_MOST_FREQUENT_IN_SHORTEST_CLAUSES(clauses)
    for candidate in (lit, -lit):
        next = SIMPLIFY(clauses, candidate)
        if next != conflict:
            result = DPLL(next, assignment ∪ {candidate}, depth+1)
            if result is SAT: return result
    return UNSAT
```

Kết quả SAT là phép gán bộ phận; biến không còn trong mệnh đề là không bị ràng buộc và có thể gán false khi trích xuất ô. Mọi mô hình được validator kiểm tra với bảng gốc.

---

## 4. Suy diễn

Với mỗi ô `?` là `x`:

| `KB ∧ M_x` | `KB ∧ ¬M_x` | Kết quả |
|---|---|---|
| UNSAT | SAT | SAFE |
| SAT | UNSAT | MINE |
| SAT | SAT | UNKNOWN |
| UNSAT | UNSAT | UNSAT phòng vệ |

KB gốc được kiểm tra trước. UNSAT → không suy luận; TIMEOUT/OOM → giữ trạng thái, không suy luận. Điều này tránh ex falso và ngăn timeout bị báo thành UNSAT. Một mô hình SAT không bao giờ được dùng để kết luận SAFE/MINE. Chứng cứ mỗi ô gồm hai trạng thái truy vấn và, khi bật `--trace`, vết truy vấn UNSAT.

---

## 5. Baseline và validator

### 5.1 Quay lui vét cạn

Liệt kê phép gán trên các ô chưa biết bị ràng buộc, cắt tỉa theo cận của từng ô số và `T`; chỉ kết luận khi mọi mô hình hợp lệ đồng ý. Đầy đủ nhưng tăng theo hàm mũ; chạm giới hạn trả TIMEOUT/OOM, không kết luận.

### 5.2 Luật cục bộ có cổng, không đầy đủ

Áp đúng hai luật P04:

1. Ô số cần 0 mìn → các ô kề chưa biết là SAFE.
2. Ô số cần số mìn bằng số ô kề chưa biết → tất cả là MINE.
3. Số mìn cần ngoài `[0, |ô kề chưa biết|]` → mâu thuẫn cục bộ.

Luật cục bộ một mình không quyết định SAT/UNSAT. Trước khi suy luận, chạy một lần kiểm tra toàn KB bằng DPLL:

- UNSAT → trả UNSAT, không suy luận;
- TIMEOUT/OOM → giữ trạng thái, không suy luận;
- SAT → chạy hai luật; ô còn lại UNKNOWN.

Luật cục bộ không dùng `T` để suy ra ô. Nó không đầy đủ: `scope="clue_only"`, `complete=false` khi SAT, `evidence.kind="LOCAL_RULE"`, `query_mine/query_safe="N/A"`. Một lần gọi DPLL của cổng được tính vào thời gian và `sat_calls`. Cách này giữ baseline an toàn mà không biến nó thành solver đầy đủ thứ hai.

### 5.3 Validator

`validate_assignment` kiểm tra ô mở false, cờ true, số mìn quanh mỗi ô số và `T`. `validate_run` chỉ trả true cho lần chạy SAT có mô hình chứng kiến đã kiểm tra; UNSAT, TIMEOUT, OUT_OF_MEMORY và luật cục bộ là `valid=null` (N/A). Điều này ngăn “Valid ✓” cho lần chạy không tạo ra mô hình.

---

## 6. Kiến trúc

```text
main.py
└── Source/cli.py
    ├── models.py       schema, Status, tuần tự hóa đầu ra
    ├── cnf.py          VariableManager, ExactlyK tập con/tuần tự
    ├── kb.py           build_kb, phạm vi, ô biệt lập, T
    ├── dpll.py         DPLL, UP, biến thuần, phân nhánh, vết, giới hạn
    ├── entailment.py   kiểm tra KB gốc + hai truy vấn mỗi ô
    ├── baselines.py    quay lui + luật cục bộ có cổng
    ├── validator.py    kiểm chứng phép gán / chính sách N/A
    └── metrics.py      thời gian và đỉnh tracemalloc

benchmark.py           16 bảng (JSON/CSV/MD/SVG)
gui.py + gui_static/   GUI web cục bộ, dùng cùng hàm solver
generate_tests.py      sinh bảng tất định
generate_report.py     Markdown → HTML → PDF
tests/                 unit, oracle, CLI, benchmark, GUI
outputs/               kết quả và biểu đồ hiện tại
```

CLI, benchmark và GUI dùng cùng hàm solver; GUI không chứa logic suy diễn. Ba lớp dùng cùng chính sách `validate_run`.

---

## 7. Thực nghiệm

### 7.1 Thiết kế

16 bảng bao phủ 4×4 đến 10×10, luật cục bộ suy ra một phần, chỉ SAT, mơ hồ, cờ, biên lớn, ô biệt lập, có/không `T`, UNSAT gián tiếp, cờ mâu thuẫn và `T=0`. Mọi thuật toán nhận cùng tệp; DPLL/quay lui dùng 30 s/256 MB, luật cục bộ dùng cùng giới hạn cổng nhưng được báo là không đầy đủ.

### 7.2 Tổng hợp trạng thái

| Thuật toán | SAT | UNSAT | TIMEOUT | Ghi chú |
|---|---:|---:|---:|---|
| DPLL | 10 | 4 | 2 | đầy đủ; bảng nhiều T hết thời gian |
| Quay lui | 11 | 4 | 1 | đầy đủ; bảng 10×10 có T hết thời gian |
| Luật cục bộ (có cổng) | 12 | 4 | 0 | không đầy đủ; validation N/A |

Kết quả từng bảng (`S/M/U` = SAFE/MINE/UNKNOWN):

| Bảng | T | DPLL | Quay lui | Luật cục bộ |
|---|---:|---|---|---|
| 01 4×4 cục bộ một phần | — | SAT 3/0/3 | SAT 3/0/3 | SAT 2/0/4 |
| 02 4×4 chỉ SAT 1-2-1 | — | SAT 3/2/0 | SAT 3/2/0 | SAT 1/0/4 |
| 03 4×4 UNSAT gián tiếp | — | UNSAT | UNSAT | UNSAT |
| 04 5×5 mơ hồ | — | SAT 5/1/8 | SAT 5/1/8 | SAT 4/1/9 |
| 05 5×5 nhờ tổng mìn | 2 | SAT 17/0/4 | SAT 17/0/4 | SAT 0/0/21 |
| 06 5×5 chỉ SAT 1-2-2-1 | — | SAT 4/2/10 | SAT 4/2/10 | SAT 1/0/15 |
| 07 6×6 có cờ | — | SAT 6/0/12 | SAT 6/0/12 | SAT 5/0/13 |
| 08 6×6 có T | 5 | SAT 5/4/11 | SAT 5/4/11 | SAT 0/0/20 |
| 09 7×7 biên SAT | — | SAT 5/2/23 | SAT 5/2/23 | SAT 4/2/24 |
| 10 7×7 UNSAT do T | 2 | UNSAT | UNSAT | UNSAT |
| 11 8×8 không T | — | SAT 6/2/33 | SAT 6/2/33 | SAT 5/2/34 |
| 12 8×8 có T | 9 | TIMEOUT | SAT 8/3/22 | SAT 8/3/22 |
| 13 10×10 không T | — | SAT 9/5/52 | SAT 9/5/52 | SAT 7/3/56 |
| 14 10×10 có T + cờ | 12 | TIMEOUT | TIMEOUT | SAT 9/2/43 |
| 15 4×4 cờ mâu thuẫn | — | UNSAT | UNSAT | UNSAT |
| 16 4×4 T=0 | 0 | UNSAT | UNSAT | UNSAT |

### 7.3 Phân tích

**DPLL và quay lui.** Quay lui nhanh hơn trên phần lớn bảng SAT vì lan truyền trực tiếp cận của từng ô số và dừng sau khi liệt kê biên nhỏ; DPLL trả giá cho nhiều lần gọi SAT, sao chép mệnh đề và biến phụ. `bench_05`: DPLL khoảng 4,29 s so với 0,010 s; `bench_08`: khoảng 6,09 s so với 0,008 s. Quay lui tăng theo hàm mũ: `bench_14` duyệt 1.021.610 nút và hết thời gian 30 s. DPLL cũng hết thời gian trên `bench_12`/`bench_14`; bộ đếm tạo 1.120/2.210 và 2.962/5.854 biến/mệnh đề. Không thuật toán đầy đủ nào luôn tốt hơn.

**Ảnh hưởng của T.** `T` là yếu tố hiệu năng lớn nhất. `bench_04` (không T, 8 ô) khoảng 11 ms; `bench_05` (T=2) khoảng 4,29 s; `bench_08` (T=5) khoảng 6,09 s. Bộ đếm tránh mệnh đề tổ hợp nhưng thêm hàng nghìn biến phụ. Nó cũng cho phép suy luận toàn cục: DPLL chứng minh 17 SAFE trên `bench_05`; luật cục bộ 0.

**Ảnh hưởng số ô chưa biết.** Càng nhiều ô càng nhiều truy vấn (`1+2|U|`) và không gian tìm kiếm. `bench_13` có 52 ô, khoảng 0,41 s; `bench_11` có 33 ô, khoảng 0,19 s; `bench_12` có 55 ô và hết thời gian. Quan hệ không đơn điệu vì `T` và cấu trúc biên quan trọng hơn.

**Vì sao UNKNOWN.** Ba lý do: (1) mơ hồ thật (`bench_04`); (2) luật cục bộ không đầy đủ (`bench_02`: 1 SAFE so với 5 ô của DPLL; `bench_06`: 1 so với 6); (3) solver đầy đủ chạm giới hạn (`bench_12`, `bench_14`), báo TIMEOUT, không phải UNSAT.

**Ví dụ chỉ SAT.** `bench_02`: luật cục bộ chỉ `(2,3)=SAFE`; DPLL chứng minh 5 ô. `bench_06`: chỉ `(1,4)=SAFE`; DPLL chứng minh 4 SAFE + 2 MINE. Đây là các trường hợp SAT mạnh hơn hẳn.

**UNSAT và TIMEOUT.** `bench_03`, `bench_10`, `bench_15`, `bench_16` là UNSAT, không suy luận. `bench_10` vô nghiệm toàn cục chỉ vì `T`; cổng luật cục bộ trả UNSAT. `bench_15` là cờ kề ô 0; `bench_16` là `T=0` với ô số 1. `bench_12`/`bench_14` là TIMEOUT với DPLL; `bench_14` TIMEOUT với quay lui. Không timeout nào bị báo UNSAT.

### 7.4 Biểu đồ

![So sánh thời gian chạy](outputs/charts/runtime_comparison.svg)

*Hình 1. Thời gian chạy theo bảng và thuật toán (timeout 30 s).*

![Số ô suy luận](outputs/charts/inferred_cells_comparison.svg)

*Hình 2. Số ô SAFE + MINE do DPLL và luật cục bộ suy ra. Luật cục bộ không đầy đủ.*

![So sánh số nhánh](outputs/charts/branches_comparison.svg)

*Hình 3. Số nhánh: quyết định của DPLL so với nút đệ quy của quay lui.*

### 7.5 Độ phức tạp

Với `N=H·W`, `U` ô chưa biết, `U_c` ô bị ràng buộc:

- KB: `O(N·112)` mệnh đề cục bộ; `O(|U|·T)` cho bộ đếm.
- DPLL: xấu nhất `O(2^V·C)` mỗi lần; một lần gốc + tối đa `2|U|` truy vấn.
- Quay lui: `O(2^{|U_c|})`.
- Luật cục bộ: `O(I·N)` với `I` vòng.

### 7.6 Bộ kiểm thử

46 test: bảng chân trị CNF, oracle DPLL, suy diễn, baseline, validator, CLI, benchmark, GUI và an toàn Phase 1. Lệnh `python -m unittest discover -s tests -p "test_*.py" -v` phải in `OK`.

| Nhóm | Số test | Nội dung |
|---|---:|---|
| CNF tập con | 2 | ví dụ mẫu, bảng chân trị `n ≤ 7`, biên `k` |
| Bộ đếm tuần tự | 1 | tương đương biến phụ tồn tại, `n ≤ 6` |
| Xây dựng KB | 4 | đơn vị, phạm vi, mâu thuẫn trực tiếp, `T` tuần tự |
| DPLL | 2 | SAT/UNSAT cơ bản, mô hình, CNF ngẫu nhiên với brute force |
| Suy diễn | 7 | ví dụ PDF, 1-2-1, mơ hồ, UNSAT gián tiếp, `T`, timeout, save-sat |
| Đối chứng | 3 | luật cục bộ, validator, cross-check |
| CLI | 8 | mẫu, invalid, all, save-sat, timeout, bộ nhớ, UTF-8 lỗi |
| Benchmark | 1 | bộ 3 bảng tạm, N/A, tệp/biểu đồ |
| GUI backend | 5 | preset, trace, compare, invalid, local T=0 |
| An toàn Phase 1 | 13 | cổng luật cục bộ, N/A, giới hạn 0, lỗi đầu vào |

### 7.7 Thảo luận thêm

**Độ ổn định của số liệu.** Các trạng thái ở 30 s ổn định trên máy hiện tại, nhưng thời gian tuyệt đối thay đổi theo tải CPU. `bench_05` và `bench_08` nằm trong khoảng 4–6 s, thấp hơn nhiều so với timeout 30 s; `bench_12` và `bench_14` vẫn TIMEOUT vì chi phí bộ đếm tuần tự. Báo cáo dùng trạng thái làm kết luận và ghi thời gian chỉ để so sánh tương đối, không dùng một con số mili-giây làm bằng chứng duy nhất.

**Chi phí của cổng luật cục bộ.** Trước khi sửa, luật cục bộ chạy rất nhanh nhưng có thể báo MINE giả trên `T=0`. Sau khi thêm cổng toàn KB, thời gian của luật cục bộ bao gồm một lần gọi DPLL gốc. Trên bảng nhỏ, cổng chỉ tốn vài ms; trên `bench_14`, cổng mất khoảng 10,23 s và luật cục bộ trả 9 SAFE + 2 MINE nhưng vẫn không đầy đủ. Đây là đánh đổi có chủ đích: an toàn quan trọng hơn việc giữ con số “local rất nhanh” bằng cách bỏ qua kiểm tra toàn cục.

**So sánh công bằng.** Không nên đọc bảng như một cuộc thi một chiều. DPLL đầy đủ nhưng gọi SAT nhiều lần; quay lui đầy đủ nhưng hàm mũ; luật cục bộ nhanh nhưng yếu và có cổng. Mỗi cột trả lời một câu hỏi khác nhau: DPLL trả lời “có suy ra được không?”, quay lui trả lời “có bao nhiêu mô hình nhỏ?”, luật cục bộ trả lời “các luật đơn giản đi được đến đâu?”.

**Giá trị của bảng 16 test.** Các bảng không chỉ để lấy số đẹp. `bench_02`/`bench_06` chứng minh SAT mạnh hơn luật cục bộ; `bench_05`/`bench_08` cho thấy `T` tạo suy luận toàn cục nhưng cũng làm DPLL chậm; `bench_10`/`bench_15`/`bench_16` kiểm tra UNSAT và cổng; `bench_12`/`bench_14` kiểm tra TIMEOUT. Bộ này bao phủ đúng các tình huống P04 yêu cầu, không phải chỉ các bảng dễ.

### 7.8 Quy trình tái lập

Mọi kết quả trong báo cáo được tạo bởi ba lệnh từ thư mục gốc:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
python Source/generate_tests.py
python -m Source.benchmark
```

`generate_tests.py` tạo 17 tệp JSON (16 bảng hợp lệ + `invalid_board.json`). `benchmark.py` chạy DPLL, quay lui và luật cục bộ trên cùng tệp, ghi:

| Tệp | Nội dung |
|---|---|
| `outputs/experiment_summary.json` | 16 bảng, 3 thuật toán, metrics và validation |
| `outputs/experiment_summary.csv` | bảng phẳng cho phân tích |
| `outputs/experiment_summary.md` | bảng Markdown |
| `outputs/per_board/*.json` | 48 kết quả từng bảng/thuật toán |
| `outputs/charts/*.svg` | 3 biểu đồ nhãn tiếng Việt |

Môi trường được ghi trong `environment`: Python, OS, timeout, memory, số bảng. Trạng thái ở 30 s là kết luận tái lập; thời gian mili-giây thay đổi theo máy. Nếu chạy lại trên máy khác, phải dùng JSON mới và dựng lại PDF; không được ghép bảng cũ với biểu đồ mới.

`Report.pdf` được dựng từ `Report_VI.md` bằng `Source/generate_report.py`; script thay placeholder bảng kết quả bằng bảng sinh từ JSON và dùng Chrome/Edge in HTML. `Report_EN.md` là bản nháp tiếng Anh, không phải bản nộp.

---

## 8. Tính đúng đắn

**Bổ đề 1 (mã hóa tập con).** AtMost cấm mọi tập `k+1` literal đúng; AtLeast cấm mọi tập `n−k+1` literal sai. Hội của chúng được thỏa đúng bởi các phép gán có `k` literal đúng. Kiểm tra vét cạn `n ≤ 8`.

**Bổ đề 2 (bộ đếm tuần tự).** Quy nạp cho thấy `s[i][j]` bị buộc đúng đúng khi tiền tố có ít nhất `j` literal đúng; mệnh đề tràn ngăn `k+1`; mệnh đề cuối ngăn literal cuối vượt `k`. Lượng hóa tồn tại biến phụ cho đúng `k` literal đúng.

**Định lý 1 (DPLL).** Lan truyền đơn vị và biến thuần bảo toàn tính thỏa mãn; phân nhánh liệt kê hai cực và quay lui khi xung đột. DPLL trả SAT khi và chỉ khi có mô hình, mọi mô hình thỏa CNF gốc. Vượt giới hạn là TIMEOUT/OOM, không phải UNSAT.

**Định lý 2 (suy diễn).** `KB ⊨ M_x` khi và chỉ khi `KB ∧ ¬M_x` UNSAT; `KB ⊨ ¬M_x` khi và chỉ khi `KB ∧ M_x` UNSAT. Bảng hai truy vấn suy ra. Một mô hình SAT không phải chứng minh; KB gốc UNSAT thì không phân loại.

**Luật cục bộ.** Hai luật là hệ quả đúng của ô số. Cổng toàn KB bảo đảm tập ô số nằm trong KB thỏa được trước khi kết luận. Luật cục bộ vẫn không đầy đủ và báo validation N/A.

**Validator.** `validate_assignment` kiểm tra mô hình với bảng gốc, không dựa vào nội bộ solver. `validate_run` chỉ trả true cho SAT có mô hình đã kiểm tra.

---

## 9. GUI và demo

GUI cục bộ (`python main.py --gui`) có chỉnh bảng, preset, DPLL/quay lui/luật cục bộ/Compare All 3, phát lại sự kiện, xem chứng cứ từng ô, trạng thái validator và lỗi INVALID/TIMEOUT/UNSAT. GUI gọi cùng hàm solver. Chứng cứ luật cục bộ được ghi `LOCAL_RULE (không đầy đủ; không phải truy vấn SAT)`; validation N/A khi không có mô hình.

![Giao diện GUI](outputs/charts/gui_screenshot.png)

*Hình 4. GUI cục bộ: bảng 4×4, chọn thuật toán, metrics/validation, replay và proof inspector.*

### 9.1 Liên hệ với lý thuyết

Minesweeper có thể nhìn như một CSP (biến ô, miền {mìn, an toàn}, ràng buộc đếm) hoặc như một bài toán SAT mệnh đề. Đồ án chọn SAT vì P04 yêu cầu KB mệnh đề, CNF và DPLL; cách này cũng cho phép kiểm tra entailment trực tiếp bằng phản chứng. Các luật cục bộ tương ứng với lan truyền ràng buộc/forward checking trong CSP: chúng đúng nhưng không đầy đủ, đúng như bài giảng CSP lưu ý rằng lan truyền cục bộ có thể bỏ sót mâu thuẫn. Vì vậy đồ án dùng DPLL làm thủ tục quyết định và dùng luật cục bộ làm baseline.

So với một solver SAT đóng gói, đồ án tự cài đặt DPLL, tự mã hóa `ExactlyK`, và tự kiểm chứng mô hình. So với các hướng như minimax hay A*, các thuật toán đó không phù hợp với bài toán suy luận tĩnh này và không được đưa vào vì P04 không yêu cầu.

### 9.2 Kịch bản demo (3–5 phút)

| Lượt | Bảng | Trình bày | Kết quả |
|---|---|---|---|
| 1 | `sample_mine` | xây KB, lan truyền, hai truy vấn | SAT, `(0,1)=MINE` |
| 2 | `bench_02` | Compare All 3; luật cục bộ bỏ sót 1-2-1 | DPLL 3 SAFE + 2 MINE; luật cục bộ 1 SAFE |
| 3 | `bench_10` | UNSAT toàn cục do T; không có ô | UNSAT cả ba; không suy luận |

Trình bày thêm một TIMEOUT (`bench_12` hoặc `bench_14`) và nói rõ không phải UNSAT.

---

## 10. Đe dọa tính hợp lệ và giới hạn

**Nội tại.** Mọi thuật toán nhận cùng bảng/giới hạn; trạng thái đọc từ JSON; mô hình SAT được kiểm chứng. Thời gian phụ thuộc máy; trạng thái ở 30 s ổn định nhưng mili-giây thay đổi.

**Cấu trúc.** Các số đo khác nghĩa: DPLL đếm lần gọi SAT/lan truyền; quay lui đếm nút đệ quy; luật cục bộ đếm cổng + số lần áp luật. `peak_ram_kb` là tracemalloc, không phải RSS.

**Bên ngoài.** 16 bảng tổng hợp, kích thước nhỏ; bao phủ P04, không ước lượng độ khó chơi thật.

Giới hạn: DPLL Python thuần (không watched literal/CDCL); quay lui hàm mũ; luật cục bộ không đầy đủ; không đo RSS; GUI là demo cục bộ; `--save-sat` chỉ DPLL; thời gian benchmark thay đổi.

---

## 11. Nhóm, AI, tài liệu tham khảo

**Nhóm:** Ddawng18, congbao2006, Phunguyen11-02. Cả ba đóng góp như nhau, 100% mỗi người. MSSV/họ tên là placeholder. Việc xác minh do giảng viên quyết định theo P04 §7. Không gán phần việc riêng.

AI được dùng để hỗ trợ học tập, tra cứu lý thuyết (bộ đếm Sinz), thiết kế test, rà soát mã và biên tập. Nhật ký ở `AI_USAGE_NOTES.md`. Nhóm cần tự suy lại CNF, giải thích nhánh DPLL và bảo vệ cổng luật cục bộ.

1. Russell & Norvig (2020), *AIMA* 4th ed., Chapter 7.
2. Sinz (2005), CP 2005, LNCS 3709, 827–831.
3. Wikipedia, *DPLL algorithm*.
4. Wikipedia, *Minesweeper (video game)*.

---

## 12. Kết luận

Đồ án đáp ứng các yêu cầu cốt lõi của P04: KB mệnh đề, CNF `ExactlyK` chính xác, DPLL tự cài đặt, suy diễn hai truy vấn, hai baseline, validator độc lập và bộ 16 bảng tái lập được. Cài đặt thận trọng với chân lý: SAFE/MINE cần truy vấn ngược UNSAT; một mô hình không phải chứng minh; UNSAT dừng suy diễn; TIMEOUT/OOM được giữ; luật cục bộ có cổng và ghi không đầy đủ; validation N/A khi không có mô hình.

Thực nghiệm chỉ ra giới hạn trung thực: DPLL đầy đủ nhưng có thể hết thời gian trên bảng nhiều T; quay lui nhanh trên biên nhỏ nhưng hàm mũ; luật cục bộ nhanh và yếu. Công thức SAT cho quy trình quyết định đúng, giải thích được; baseline chỉ ra nơi suy luận không đầy đủ dừng.

---

## Phụ lục A — Bảng kết quả đầy đủ

Sinh từ `outputs/experiment_summary.json` (30 s, 256 MB, Python 3.12.5 / Windows 11):

{{FULL_RESULTS_TABLE}}

## Phụ lục B — Tái lập

```bash
python -m unittest discover -s tests -p "test_*.py" -v
python Source/generate_tests.py
python -m Source.benchmark
python main.py --input tests/bench_02_4x4_sat_only_121.json --algo all --trace
python main.py --gui
```

## Phụ lục C — Video demo

`[DEMO_VIDEO_URL]`
