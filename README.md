# P04 -- Minesweeper Logic Solver

Chương trình suy luận Minesweeper bằng cơ sở tri thức mệnh đề (Propositional KB), mã hóa CNF (`ExactlyK` & Sequential Counter), tự cài đặt **DPLL SAT Solver** và so sánh với hai thuật toán đối chứng (**Exhaustive Backtracking** và **Local Rules**).

## 1. Cấu trúc thư mục

```text
.
├── main.py                  # Điểm vào CLI chính
├── requirements.txt         # Thư viện phụ trợ (core dùng Python stdlib)
├── README.md                # Tài liệu hướng dẫn và schema JSON
├── Source/
│   ├── __init__.py
│   ├── models.py            # Schema dữ liệu và kiểm tra đầu vào (INVALID)
│   ├── metrics.py           # Đo thời gian (ms) và peak RAM (KB)
│   ├── cnf.py               # Quản lý biến & mã hóa CNF (Subset & Sequential Counter)
│   ├── kb.py                # Xây dựng Knowledge Base từ bảng Minesweeper
│   ├── dpll.py              # DPLL SAT Solver tự cài đặt (UP, Pure Literal, Trace)
│   ├── entailment.py        # Suy luận SAFE/MINE/UNKNOWN bằng 2 truy vấn SAT
│   ├── baselines.py         # Thuật toán đối chứng: Exhaustive Backtracking & Local Rules
│   ├── validator.py         # Bộ kiểm chứng độc lập assignment với toàn bộ clue
│   ├── generate_tests.py    # Sinh bộ 14 benchmark (4x4..10x10) + test INVALID
│   ├── benchmark.py         # Chạy thực nghiệm đồng nhất, xuất JSON/CSV/MD và biểu đồ SVG
│   ├── gui.py               # Local Web GUI tương tác + phát lại từng bước (+10 điểm cộng)
│   ├── gui_static/index.html# Giao diện web thuần HTML/CSS/JS (không cần cài thư viện ngoài)
│   └── cli.py               # Giao diện dòng lệnh
├── tests/                   # Bộ test JSON (tối thiểu 12 bảng 4x4..10x10)
└── outputs/                 # Kết quả chạy thực nghiệm (JSON/biểu đồ)
```

## 2. Yêu cầu môi trường & cài đặt

- Python >= 3.10 (lõi thuật toán không dùng thư viện SAT đóng gói).
- Cài đặt thư viện tùy chọn cho kiểm thử & vẽ biểu đồ:

```bash
pip install -r requirements.txt
```

## 3. Schema JSON

### 3.1. Đầu vào (Input JSON)

Tọa độ đánh từ `0` theo dạng `(row, col)`.

```json
{
  "board": [
    "1?"
  ],
  "total_mines": 1
}
```

- `board` *(bắt buộc)*: danh sách chuỗi có độ dài bằng nhau, mỗi ký tự thuộc:
  - `?`: ô chưa mở
  - `F`: ô đã cắm cờ (xác thực là mìn)
  - `0`..`8`: ô đã mở với số mìn trong 8 ô lân cận hợp lệ
- `total_mines` *(tùy chọn)*: số nguyên trong đoạn `[0, H * W]` hoặc `null` / bỏ qua nếu không biết tổng số mìn.
- Input sai cú pháp JSON, bảng rỗng/không chữ nhật, ký tự lạ, hoặc `total_mines` ngoài miền hợp lệ sẽ trả về `status: "INVALID"`.

### 3.2. Đầu ra (Output JSON)

```json
{
  "algorithm": "dpll",
  "status": "SAT | UNSAT | TIMEOUT | OUT_OF_MEMORY | INVALID",
  "error": null,
  "board_size": [1, 2],
  "total_mines": 1,
  "inferences": {
    "(0,1)": {
      "row": 0,
      "col": 1,
      "conclusion": "SAFE | MINE | UNKNOWN",
      "evidence": {
        "query_mine": "SAT | UNSAT",
        "query_safe": "SAT | UNSAT",
        "reason": "...",
        "trace": []
      }
    }
  },
  "summary": {
    "safe_count": 0,
    "mine_count": 1,
    "unknown_count": 0
  },
  "metrics": {
    "num_variables": 0,
    "num_clauses": 0,
    "sat_calls": 0,
    "propagations": 0,
    "branches": 0,
    "time_ms": 0.0,
    "peak_ram_kb": 0.0
  },
  "validation": {
    "checked": true,
    "valid": true,
    "details": null
  }
}
```

## 4. Mã hóa KB & CNF

- **Biến mệnh đề:** Mỗi ô $(r, c)$ ứng với biến $M_{r,c}$ (`True` = có mìn). Ô đã mở `0..8` thêm mệnh đề đơn vị $\neg M_{r,c}$; ô cờ `F` thêm $M_{r,c}$.
- **Ràng buộc cục bộ `ExactlyK` ($n \le 8$ ô lân cận):** Mã hóa bằng liệt kê tập con:
  - $\text{AtLeastK}(X, k)$: mọi tập con kích thước $n - k + 1$ phải có ít nhất 1 biến `True`.
  - $\text{AtMostK}(X, k)$: mọi tập con kích thước $k + 1$ phải có ít nhất 1 biến `False`.
  - **Ví dụ `ExactlyK([M_0_0, M_0_1, M_0_2], k = 1)`** (4 mệnh đề):
    1. $(M_{0,0} \lor M_{0,1} \lor M_{0,2})$ *(ít nhất 1 mìn)*
    2. $(\neg M_{0,0} \lor \neg M_{0,1})$ *(không cùng là mìn)*
    3. $(\neg M_{0,0} \lor \neg M_{0,2})$
    4. $(\neg M_{0,1} \lor \neg M_{0,2})$
- **Ràng buộc tổng số mìn `T` (tùy chọn):** Khi số ô `?` $> 8$, sử dụng **Sinz (2005) Sequential Counter** để giữ số mệnh đề ở mức $O(n \cdot k)$ thay vì bùng nổ tổ hợp $\binom{n}{k}$, kết hợp đối ngẫu $\text{AtLeastK}(X, k) \equiv \text{AtMostK}(\neg X, n - k)$.
- **Khi không biết `T`:** Không thêm ràng buộc toàn cục; các ô `?` biệt lập (không kề ô số nào) được đánh dấu là `isolated_unknowns` và không bị đoán mò.
- Kiểm chứng tương đương CNF bằng unit test:

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## 5. Cách chạy CLI

```bash
python3 main.py --input tests/sample_mine.json --algo dpll --trace
```

Các tùy chọn chính:
- `--input, -i`: đường dẫn file JSON đầu vào (bắt buộc).
- `--output, -o`: đường dẫn file JSON lưu kết quả đầu ra.
- `--algo`: `dpll` (mặc định), `backtracking`, `local`, hoặc `all`.
- `--timeout`: giới hạn thời gian (giây, mặc định `30.0`).
- `--memory-limit`: giới hạn bộ nhớ (MB, tùy chọn).
- `--save-sat`: đường dẫn lưu kết quả truy vấn SAT và assignment.
- `--trace`: xuất chi tiết vết suy luận / proof-by-contradiction.
- `--no-pure-literal`: tắt tối ưu Pure Literal trong DPLL.
- `--gui`: mở giao diện GUI tương tác + phát lại từng bước suy luận (mặc định tại `http://127.0.0.1:8765`, đổi cổng bằng `--port`).

```bash
python3 main.py --gui
```

## 6. Tái lập toàn bộ thí nghiệm

```bash
# 1. Chạy toàn bộ unit test & cross-check DPLL vs Backtracking
python3 -m unittest discover -s tests -p "test_*.py" -v

# 2. (Tùy chọn) Sinh lại 14 bảng benchmark (4x4..10x10) và test INVALID
python3 Source/generate_tests.py

# 3. Chạy thực nghiệm đồng nhất và xuất bảng + biểu đồ vào outputs/
python3 -m Source.benchmark
```

Kết quả được lưu tại:
- `outputs/experiment_summary.md` & `outputs/experiment_summary.csv` & `outputs/experiment_summary.json`
- `outputs/per_board/<benchmark>_<algo>.json`
- `outputs/charts/runtime_comparison.svg`, `inferred_cells_comparison.svg`, `branches_comparison.svg`
