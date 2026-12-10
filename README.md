# P04 Minesweeper Logic Solver

Tài liệu này dành cho người cài đặt và chạy code. Chương trình dựng cơ sở tri
thức (KB) từ bảng, giải KB bằng DPLL và kiểm tra từng ô chưa mở bằng hai truy
vấn SAT (bài toán thoả mãn). Phần lõi không dùng thư viện SAT đóng gói. Repo
công khai chỉ chứa code, test và kết quả thực nghiệm. Báo cáo, PDF và ZIP nộp
bài được giữ ngoài repo.

## Chạy nhanh

Yêu cầu Python 3.10+ và `tkinter` có sẵn trên Windows.

```bash
pip install -r requirements.txt
python main.py selftest
python main.py gui
```

Các lệnh còn lại:

```bash
python main.py solve --board tests/boards/b04_4x5_chi_sat_suy_ra.json
python main.py trace --board tests/boards/b03_4x5_con_o_chua_biet.json
python main.py demo
python main.py run
python -m pytest tests -q
```

`run` chạy 16 bảng và ghi `outputs/results.json`, `results.csv`, `summary.md`
cùng các hình thực nghiệm. Kịch bản demo ngắn nằm trong `DEMO.md`.

## Input

Một tệp JSON có các trường sau.

| Trường | Kiểu | Bắt buộc | Ghi chú |
|---|---|---|---|
| `board` | danh sách chuỗi | có | các hàng dài bằng nhau, tối đa 30×30 |
| `total_mines` | số nguyên | không | từ 0 đến số ô; `true` và `false` bị từ chối |
| `name`, `note` | chuỗi | không | chỉ để ghi chú, không ảnh hưởng lời giải |

Ký tự trong bảng:

- `?` là ô chưa mở.
- `0` đến `8` là ô đã mở, số mìn kề.
- `F` hoặc `f` là cờ đã xác thực là mìn.

Ví dụ tối thiểu:

```json
{"board": ["1?"], "total_mines": 1}
```

Kết quả phải là `MINE` tại `(0,1)`. Với `{"board": ["0?"]}` kết quả là `SAFE`.

## Output

Mỗi lần chạy có một trạng thái chung.

| Trạng thái | Ý nghĩa |
|---|---|
| `SAT` | KB có mô hình; các ô chưa mở có thể được kết luận |
| `UNSAT` | KB vô nghiệm; không kết luận SAFE hoặc MINE |
| `TIMEOUT` | hết thời gian hoặc vượt số nút |
| `INVALID` | đầu vào sai cấu trúc |

Với `SAT`, mỗi ô chưa mở nhận `SAFE`, `MINE` hoặc `UNKNOWN`, kèm kết quả hai
truy vấn `KB ∧ M` và `KB ∧ ¬M`. Với `UNSAT` hoặc `TIMEOUT`, mọi ô giữ `UNKNOWN`
và không có bảng chứng cứ từng ô.

`run_case` ghi `INVALID`. Riêng `python main.py solve` in lỗi và trả mã thoát 2.
Nếu phần duyệt đủ bị bỏ qua hoặc vượt 20.000 mô hình, `enum_status` có thể là
`TOO_MANY_MODELS` hoặc `TIMEOUT`. Khi đó `enum_agree` là `None`.

## Thuật toán

### 1. CNF và ExactlyK

Mỗi ô có biến `M_r_c`. Ô mở thêm `¬M`, ô cờ thêm `M`. Một ô mở ghi `k` tạo
ràng buộc đúng `k` biến trong các ô chưa biết kề nó. Mọi ràng buộc được viết
thành công thức dạng chuẩn hội (CNF).

Ví dụ `ExactlyK([x1,x2,x3], 1)`:

```text
(x1 ∨ x2 ∨ x3)
(¬x1 ∨ ¬x2)
(¬x1 ∨ ¬x3)
(¬x2 ∨ ¬x3)
```

Mỗi ô có tối đa 8 ô kề, nên phần lõi dùng cách liệt kê tập con. Ràng buộc tổng
số mìn `T` dùng bộ đếm tuần tự Sinz để tránh tăng số mệnh đề quá nhanh.

Nếu có `f` cờ kề một ô ghi `k`, ràng buộc thực tế là `ExactlyK(k-f)` trên các
ô chưa biết còn lại.

### 2. DPLL

`Source/dpll.py` cài đặt bốn bước:

1. Lan truyền đơn vị.
2. Gán literal thuần, tức biến chỉ xuất hiện với một dấu.
3. Chọn biến rẽ nhánh.
4. Quay lui khi nhánh đóng.

Bộ giải có giới hạn thời gian và số nút. Khi chạm ngưỡng, nó ném ngoại lệ
`DPLLTimeout` thay vì trả `UNSAT`.

### 3. Suy diễn hai truy vấn

Với mỗi ô chưa biết `x`, chương trình kiểm tra hai trường hợp.

```text
KB ∧ M_x  UNSAT  =>  x là SAFE
KB ∧ ¬M_x UNSAT  =>  x là MINE
cả hai SAT        =>  x là UNKNOWN
```

KB gốc được kiểm tra trước. Nếu KB đã UNSAT, chương trình dừng và không kết luận
ô nào.

### 4. Baseline và kiểm chứng

- Backtracking đầy đủ duyệt hết cách đặt mìn trên bảng nhỏ.
- Luật cục bộ xử lý hai trường hợp. Nếu còn 0 mìn thì các ô kề là SAFE. Nếu số ô
  chưa biết bằng số mìn còn lại thì tất cả là MINE. Trước khi áp luật, baseline
  kiểm tra toàn bộ KB để không kết luận từ KB vô nghiệm.
- Validator đếm lại mìn quanh từng ô mở, kiểm tra cờ và `total_mines`.

## Cấu trúc

```text
main.py
Source/
  board.py       đọc và kiểm tra bảng, block_reason
  cnf.py         CNF, ExactlyK, bộ đếm Sinz
  knowledge.py   dựng KB từ bảng
  dpll.py        DPLL, trace, giới hạn tài nguyên
  entailment.py  hai truy vấn SAT, trạng thái kết quả
  baseline.py    backtracking và luật cục bộ
  validator.py   kiểm chứng mô hình
  metrics.py     đo thời gian và bộ nhớ
  runner.py      chạy bộ bảng, ghi outputs
  cli.py         giao diện dòng lệnh
  gui.py         giao diện Tkinter
tests/           82 test, 16 bảng và truth (vị trí mìn thật)
outputs/         kết quả và biểu đồ
tools/           sinh bảng, chạy thực nghiệm, chụp GUI
```

## Test và thực nghiệm

```bash
python -m pytest tests -q
```

Bộ test hiện có 82 bài.

- Test đọc bảng, ExactlyK từ `n = 0` đến `n = 6`, và DPLL trên 300 CNF ngẫu
  nhiên, gồm cả trường hợp có quay lui.
- Test hai ví dụ đề bài, mẫu 1-2-1, bảng UNSAT, baseline, validator và đối chiếu
  chéo.
- Test tích hợp 16 bảng, kích thước, TIMEOUT, INVALID và duyệt đủ vượt mô hình.
- Test GUI cho trạng thái UNSAT và phát lại từng bước.

Thực nghiệm dùng 16 bảng từ 4×4 đến 10×10. Mỗi bảng có tối đa 20 giây. Khi chạy
từng bảng qua dòng lệnh, mặc định là 15 giây. DPLL giới hạn 400.000 nút cho mỗi
truy vấn. Duyệt đủ chỉ chạy khi bảng có tối đa 20 ô chưa biết, tối đa 20.000 mô
hình và 20 giây.

Vì vậy chương trình không chạy duyệt đủ cho b11 đến b16. Các bảng này có
21 đến 32 ô chưa biết, nên duyệt đủ bị bỏ qua.

## Kết quả hiện tại

- 16 bảng, trong đó 14 bảng có truth (vị trí mìn thật) và 6 bảng có `total_mines`.
- Tổng cộng 4.427 mệnh đề, 517 lượt gọi SAT và 630 lần rẽ nhánh.
- DPLL kết luận 167 ô. Luật cục bộ kết luận 160 ô.
- b12 có 4 SAFE, 8 MINE và 9 UNKNOWN. b16 có 29 ô chưa biết và 59 lượt SAT.
- b05 là UNSAT và không gọi SAT. b06 là UNSAT và gọi SAT một lần.

Số liệu đầy đủ nằm trong `outputs/results.json` và `outputs/summary.md`.

## Giới hạn

- DPLL là bản thuần, không học mệnh đề và không nhảy lui không tuần tự.
- Bảng lớn hơn 10×10 có thể chạm ngưỡng thời gian và trả `TIMEOUT`.
- Chương trình xử lý từng bảng tĩnh, không mô phỏng một ván chơi liên tiếp.
- Cờ `F` được xem là mìn đã xác thực theo quy ước của đề.
- Bộ nhớ đỉnh đo bằng `tracemalloc`, nên chỉ phản ánh phần Python cấp phát.

## Ghi chú

Repo công khai không chứa báo cáo, DOCX, PDF, ZIP nộp bài, báo cáo kiểm tra nội
bộ hoặc ghi chú AI. Các tệp đó được giữ ngoài repo để tránh lẫn tài liệu nội bộ
với mã nguồn.
