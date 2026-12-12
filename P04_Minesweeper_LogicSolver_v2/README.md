# P04 - Minesweeper Logic Solver

Đồ án môn Nhập môn Trí tuệ Nhân tạo. Chương trình mã hoá luật chơi Minesweeper
thành công thức mệnh đề dạng CNF, tự hiện thực bộ giải DPLL và dùng nó để suy ra
ô nào chắc chắn an toàn, ô nào chắc chắn có mìn. Phần lõi không dùng thư viện SAT
nào, toàn bộ thuật toán đều viết tay.

## 1. Nội dung chính

- Mã hoá mỗi ô chưa mở thành một biến mệnh đề `M_r_c`, đúng khi ô có mìn.
- Mỗi ô đã mở ghi số `k` sinh ra ràng buộc ExactlyK trên các ô kề chưa biết,
  mã hoá bằng cách liệt kê tập con vì mỗi ô chỉ có tối đa 8 ô kề.
- Ràng buộc tổng số mìn tuỳ chọn, mã hoá bằng bộ đếm tuần tự của Sinz.
- Bộ giải DPLL tự hiện thực gồm lan truyền đơn vị, gán literal thuần, chọn biến
  rẽ nhánh, quay lui và ghi vết chạy.
- Suy diễn an toàn bằng hai lần gọi SAT cho mỗi ô chưa biết, chỉ kết luận khi
  có chứng cứ vô nghiệm.
- Hai phương pháp so sánh là backtracking đầy đủ và luật cục bộ.
- Bộ kiểm chứng độc lập chỉ dùng luật đếm thô của trò chơi.
- Bộ 16 bảng kiểm thử từ 4x4 tới 10x10, có bảng mâu thuẫn, bảng còn ô chưa
  kết luận và bảng có hoặc không có tổng số mìn.
- Giao diện Minesweeper đơn giản, chỉ chạy khi bấm nút và phát lại được từng
  bước suy diễn.

## 2. Cấu trúc thư mục

```
P04_Minesweeper_LogicSolver_v2/
  main.py                 điểm vào, chia lệnh con
  README.md               tệp này
  DEMO.md                 kịch bản demo 3 tới 5 phút
  requirements.txt        thư viện cho kiểm thử, biểu đồ và báo cáo
  Report.docx             báo cáo nguồn
  Report.pdf              báo cáo nộp, Times New Roman 13, chữ đen, nền trong suốt
  Source/
    board.py              mô hình bảng, đọc và kiểm tra JSON
    cnf.py                lớp CNF, ExactlyK liệt kê tập con, bộ đếm tuần tự
    knowledge.py          dựng cơ sở tri thức từ bảng
    dpll.py               bộ giải DPLL, số đo và vết chạy
    entailment.py         suy diễn hai lần SAT, trạng thái SAT/UNSAT/TIMEOUT
    baseline.py           backtracking đầy đủ và luật cục bộ
    validator.py          bộ kiểm chứng độc lập
    metrics.py            đo thời gian và bộ nhớ đỉnh
    runner.py             chạy bộ test, ghi outputs/
    cli.py                giao diện dòng lệnh
    gui.py                giao diện Minesweeper
  tests/
    test_board.py         kiểm thử bộ đọc bảng
    test_cnf.py           kiểm thử CNF và hai bộ mã hoá
    test_dpll.py          kiểm thử DPLL, đối chiếu với duyệt hết
    test_entailment.py    kiểm thử suy diễn và các ví dụ trong đề
    test_baseline.py      kiểm thử hai baseline
    test_integration.py   kiểm thử tích hợp và các ràng buộc của đề
    test_gui.py           kiểm thử giao diện
    boards/               16 bảng đầu vào
    boards/truth/         vị trí mìn thật, chỉ bộ kiểm chứng dùng
  outputs/
    results.json          toàn bộ số đo của lần chạy gần nhất
    results.csv           bảng phẳng để mở bằng Excel
    summary.md            bảng tổng hợp để chép vào báo cáo
    figures/              biểu đồ và ảnh chụp giao diện
  tools/
    make_boards.py        sinh bộ bảng kiểm thử
    run_experiments.py    chạy thực nghiệm và vẽ biểu đồ
    screenshot_gui.py     chụp ảnh giao diện
    make_report.py        tạo Report.docx rồi chuyển thành Report.pdf
```

## 3. Cài đặt

Phần lõi chỉ cần Python 3.10 trở lên. Giao diện dùng `tkinter` có sẵn trong
Python trên Windows.

```
pip install -r requirements.txt
```

Các gói trong `requirements.txt` chỉ phục vụ kiểm thử, vẽ biểu đồ và tạo báo
cáo. Bộ giải, bộ kiểm chứng và giao diện không cần gói ngoài nào.

## 4. Cách chạy

Mở giao diện:

```
python main.py gui
```

Kiểm tra nhanh các ví dụ trong đề:

```
python main.py selftest
```

Giải một bảng và in chứng cứ từng ô:

```
python main.py solve --board tests/boards/b04_4x5_chi_sat_suy_ra.json
python main.py solve --inline "{\"board\": [\"1?\"], \"total_mines\": 1}"
```

Chạy toàn bộ bộ test và ghi kết quả:

```
python main.py run
```

In vết chạy DPLL cho một bảng:

```
python main.py trace --board tests/boards/b03_4x5_con_o_chua_biet.json
python main.py trace --board tests/boards/b03_4x5_con_o_chua_biet.json --cell 2 3
```

Chạy ba bảng mẫu tăng dần độ khó để demo:

```
python main.py demo
```

Trên Windows có thể bấm đúp tệp `Chay_giao_dien.bat`.

## 5. Định dạng đầu vào

```json
{
  "board": ["1?"],
  "total_mines": 1
}
```

- `board`: danh sách chuỗi, mỗi chuỗi là một hàng, các hàng dài bằng nhau.
- `?`: ô chưa mở.
- `0` tới `8`: ô đã mở kèm con số.
- `F`: ô đã cắm cờ, được xem là mìn đã xác thực. Chữ `f` thường cũng được nhận. Đây là giả định của mô hình theo đúng quy ước trong đề. Nếu cờ có thể sai thì phải đưa ô đó vào dưới dạng `?`.
- `total_mines`: tuỳ chọn, số nguyên từ 0 tới số ô của bảng.
- `name` và `note`: tuỳ chọn, chỉ để ghi chú.

Giới hạn kích thước là 30 hàng và 30 cột. Đây chỉ là ràng buộc cấu trúc để chặn đầu vào quá lớn; thực nghiệm chỉ khảo sát tới 10x10, bảng lớn hơn vẫn chạy nhưng có thể trả `TIMEOUT`.

## 6. Định dạng đầu ra

Mỗi lần chạy cho một trạng thái chung và một nhãn cho từng ô chưa mở.

| Trạng thái | Ý nghĩa |
|---|---|
| `SAT` | cơ sở tri thức có mô hình, các nhãn là kết quả suy diễn |
| `UNSAT` | cơ sở tri thức vô nghiệm, không có cách đặt mìn nào khớp |
| `TIMEOUT` | vượt ngân sách thời gian hoặc số nút, dừng để không trả lời sai |
| `INVALID` | đầu vào sai cấu trúc |

Mỗi ô chưa mở nhận một trong ba nhãn `SAFE`, `MINE`, `UNKNOWN`, kèm chứng cứ là
kết quả hai truy vấn `KB ∧ M` và `KB ∧ ¬M`.

Số đo in ra gồm số biến, số mệnh đề theo nguồn, số lượt gọi SAT, số quyết định,
số lần lan truyền, số lần quay lui, thời gian và bộ nhớ đỉnh.

## 7. Cách suy diễn

Với ô chưa biết `x`, gọi `Q1 = KB ∧ M_x` và `Q2 = KB ∧ ¬M_x`.

| Q1 | Q2 | Nhãn |
|---|---|---|
| SAT | UNSAT | `MINE` |
| UNSAT | SAT | `SAFE` |
| SAT | SAT | `UNKNOWN` |
| UNSAT | UNSAT | lỗi, bản thân KB vô nghiệm |

Không bao giờ lấy một mô hình bất kỳ rồi đọc giá trị của ô ra làm kết luận. Mọi
mô hình mà bộ giải trả về đều được đưa qua bộ kiểm chứng độc lập trước khi dùng.

## 8. Bộ kiểm thử

16 bảng trong `tests/boards/`, mỗi bảng có một tệp ghi chú riêng.

| Bảng | Kích thước | Tình huống |
|---|---|---|
| b01 | 4x4 | suy ra toàn bộ, toàn mìn |
| b02 | 4x4 | suy ra toàn bộ, có cả ô an toàn và ô mìn |
| b03 | 4x5 | còn ô chưa kết luận |
| b04 | 4x5 | chỉ SAT suy ra được ba ô, luật cục bộ bỏ sót |
| b05 | 4x4 | mâu thuẫn, cờ nhiều hơn con số |
| b06 | 4x4 | mâu thuẫn, tổng mìn bằng 0 nhưng con số đòi mìn |
| b07, b09, b11 | 5x5, 6x6, 7x7 | không có tổng số mìn |
| b08, b10, b12, b14 | 5x5, 6x6, 7x7, 8x8 | có tổng số mìn |
| b13, b15, b16 | 8x8, 9x9, 10x10 | không có tổng số mìn, bảng lớn |

Các bảng sinh tự động được tạo từ một cách đặt mìn có thật bằng cách mô phỏng
ván chơi, nên luôn nhất quán. Vị trí mìn thật nằm trong `tests/boards/truth/` và
chỉ bộ kiểm chứng dùng, bộ giải không đọc tới.

## 9. Kiểm thử tự động

```
python -m pytest tests -q
```

Bộ kiểm thử gồm 81 bài, phủ các nhóm sau.

- Bộ đọc bảng và mọi trường hợp sai cấu trúc.
- CNF, ExactlyK liệt kê tập con và bộ đếm tuần tự, đối chiếu hai cách mã hoá
  trên mọi phép gán với số biến từ 0 tới 6.
- DPLL đối chiếu với duyệt hết trên 300 công thức ngẫu nhiên có hạt giống cố định.
- Suy diễn, gồm hai ví dụ trong đề, mẫu 1-2-1, bảng mâu thuẫn và bảng còn ô
  chưa kết luận.
- Hai baseline và sự khớp nhãn giữa DPLL với duyệt đủ.
- Tích hợp: đủ 16 bảng, đủ kích thước, đủ tình huống, số đo hợp lệ, ghi tệp được.
- Giao diện: mở lên chưa suy diễn, bấm nút mới chạy, phát lại được từng bước.

## 10. Tái lập thực nghiệm

```
python tools/make_boards.py       # sinh lại 16 bảng, có hạt giống cố định
python tools/run_experiments.py   # chạy toàn bộ, ghi outputs/ và vẽ biểu đồ
python tools/make_report.py       # tạo Report.docx rồi Report.pdf
```

`make_boards.py` cần khoảng hai phút vì phải dò hạt giống cho từng bảng.
`run_experiments.py` chạy khoảng mười giây.

## 11. Giới hạn đã biết

- DPLL thuần, không có học mệnh đề. Bảng lớn hơn 10x10 có thể chạm ngưỡng thời
  gian và chương trình sẽ báo `TIMEOUT` thay vì trả lời sai.
- Ràng buộc tổng số mìn dùng bộ đếm tuần tự nên số biến phụ tỉ lệ với tích của
  số ô chưa biết và ngưỡng. Đây là lý do các bảng có tổng số mìn chậm hơn rõ rệt.
- Chương trình xử lý từng bảng tĩnh, không mô phỏng một ván chơi liên tiếp.
- Bộ nhớ đỉnh đo bằng `tracemalloc` nên chỉ phản ánh phần Python cấp phát.
- Cách cài đặt lưu bản sao hai bảng đếm ở mỗi lần rẽ nhánh, nên bộ nhớ tăng theo số mệnh đề nhân với độ sâu tìm kiếm. Đây là điểm yếu đã biết của bản đơn giản.

## 12. Ghi chú về công cụ hỗ trợ

Mã nguồn và báo cáo được soạn với sự hỗ trợ của công cụ AI. Nhóm đã đọc lại
toàn bộ, chạy kiểm thử, đối chiếu với tài liệu tham khảo và chịu trách nhiệm về
nội dung nộp. Không có đoạn mã nào được dùng nguyên mẫu mà không qua kiểm chứng
bằng bộ kiểm thử trong `tests/`.
