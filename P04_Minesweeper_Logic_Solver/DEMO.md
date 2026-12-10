# Kịch bản thuyết trình + Demo (15 phút)

Tài liệu này là kịch bản để chạy demo trực tiếp (hoặc quay video trước). Toàn bộ
lệnh chạy tại thư mục gốc dự án. Nếu quay video, quay đúng thứ tự dưới đây — mỗi
phần đều có output in ra màn hình.

## 1. Phân bổ thời gian

| Phần | Nội dung | Thời lượng |
|---|---|---|
| 1 | Mở đầu: bài toán, mục tiêu, ba đóng góp | 2 phút |
| 2 | Mô hình hoá: từ luật trò chơi đến CNF, ExactlyK | 3 phút |
| 3 | DPLL và cơ chế entailment (hai tru vấn, chứng cứ) | 3 phút |
| 4 | **Demo trực tiếp 3 test tăng dần độ khó** | 4 phút |
| 5 | Thực nghiệm: bảng + biểu đồ, DPLL vs luật cục bộ | 2 phút |
| 6 | Giới hạn, hướng phát triển, Q&A | 1 phút |

## 2. Demo 3 test tăng dần độ khó

### 2a. Bản có giao diện (khuyên dùng khi demo trước lớp — 2 phút)

Bấm đúp **`Chay_giao_dien.bat`** (hoặc `python main.py gui`), rồi:

1. Chọn bàn `b11_8x8_ngau_nhien` ở ô combobox → bàn hiện ra ở **dạng gốc** (các số
   đã mở và các ô `?`), panel phải ghi “Chưa suy diễn”.
2. Bấm **Suy diễn** (hoặc phím `Space`) → bàn được tô màu: xanh `S` = SAFE, đỏ
   `M` = MINE, xám `?` = UNKNOWN; panel phải hiện `SAT calls 25`, `Rẽ nhánh 13`,
   thời gian ~100 ms.
3. Bấm một ô đỏ → tab **Chứng cứ** hiện truy vấn `KB + ¬M`, kết quả UNSAT và căn
   cứ cục bộ.
4. Bấm **◀ ▶** (hoặc phím ← →) để phát lại 24 bước; ô đang xét khoanh vàng, thanh
   dưới hiện “Bước 3/24: ô (3,0) → MINE”. Bấm **Tự chạy** để chạy tự động.
5. (tuỳ chọn) Tick **Hai truy vấn/ô** → panel `SAT calls` tăng (gấp đôi phần truy
   vấn) nhưng kết luận **không đổi**; tab Chứng cứ ghi “Chế độ: hai truy vấn/ô”.
   Đây là minh hoạ trực tiếp cho mục 4.2 của báo cáo.
6. Tick **Hiện bàn thật** → chấm đỏ/xanh hiện theo đáp án: mọi ô MINE có chấm đỏ,
   mọi ô SAFE có chấm xanh → minh hoạ trực quan “không kết luận sai”.

### 2b. Bản dòng lệnh (nếu không dùng được giao diện)

Chạy một lệnh duy nhất đã gói sẵn cả ba mức (in bàn, KB, chứng cứ, thống kê, trace):

```bash
python main.py demo
```

Nếu muốn trình bày từng mức để giải thích kỹ hơn:

### Mức 1 — luật cục bộ là đủ (vùng toàn số 0)

```bash
python main.py solve --input tests/boards/b03_4x4_vung_0_khong_T.json
```

Kỳ vọng: `2 SAFE, 0 MINE, 0 UNKNOWN`; mỗi kết luận có "căn cứ" là một ô số 0 kề.
Ý cần nói: KB chỉ cần lan truyền đơn vị là đủ; không cần rẽ nhánh
(`branches = 0`).

### Mức 2 — mẫu 1-2-1, chỉ suy luận tổ hợp mới giải được

```bash
python main.py solve --input tests/boards/b02_3x2_mau_1_2_1.json --witness
```

Kỳ vọng: bàn `??? / 121` → `1 SAFE, 2 MINE`; đối chứng luật cục bộ in ra
`0 SAFE, 0 MINE, 3 UNKNOWN`. Ý cần nói: luật cục bộ bế tắc, SAT giải được nhờ hợp
ba ràng buộc `a+b=1`, `a+b+c=2`, `b+c=1`; đây là lý do phải dùng suy diễn tổ hợp.

### Mức 3 — bàn 8×8 thật, có ô phải bỏ trống + rẽ nhánh

```bash
python main.py solve --input tests/boards/b11_8x8_ngau_nhien.json --trace --trace-limit 12
```

Kỳ vọng: `10 SAFE, 8 MINE, 6 UNKNOWN`; `branches > 0` và trace in ra các bước
quyết định / lan truyền / mâu thuẫn / quay lui. Ý cần nói: 6 ô còn lại **không**
kết luận được — chương trình giữ `UNKNOWN` chứ không đoán; đó chính là yêu cầu
"chỉ kết luận khi đã chứng minh".

### Mức 4 (tuỳ chọn, 20 giây) — dữ liệu mâu thuẫn

```bash
python main.py solve --input tests/boards/b04_4x4_vung_0_co_T_mau_thuan.json
```

Kỳ vọng: `status = UNSAT`, `0/0/2` (không suy diễn literal nào), kèm cảnh báo
"tổng mìn 1 … nhưng chỉ có 2 ô chưa mở". Ý cần nói: baseline luật cục bộ trên
**cùng** bàn này vẫn in ra `2 SAFE` — kết luận vô nghĩa vì KB vô nghiệm.

## 3. Ba câu chốt khi kết thúc demo

1. `SAT calls = 1 + số ô chưa mở` — nhờ một model mẫu và một tru vấn ngược lại
   mỗi ô (mục 4.2 của báo cáo).
2. Mọi kết luận đều có **chứng cứ**: truy vấn nào, UNSAT hay hai model đối chứng.
3. Trên 16 bàn: **164 ô kết luận đúng, 0 sai**; luật cục bộ kết luận ít hơn và
   còn đưa ra 5 kết luận trên bàn mâu thuẫn.

## 4. Chuẩn bị trước khi trình bày

```bash
pip install -r requirements.txt
python main.py selftest                              # 4 phép kiểm tra, ~10 s
python -m unittest discover -s tests -t . -q         # 105 kiểm thử, ~32 s
python tools/run_experiments.py                      # sinh lại toàn bộ số liệu
```

Mở sẵn: `Report.pdf`, `outputs/report_tables.md`, `outputs/figures/`,
`outputs/demo_transcript.txt` (bản ghi demo mẫu để đối chiếu).

## 5. Câu hỏi thường gặp khi bảo vệ

| Câu hỏi | Trả lời ngắn |
|---|---|
| Vì sao phải hai tru vấn cho SAFE và MINE? | `KB ⊨ ¬M` ⇔ `KB ∧ M` UNSAT; `KB ⊨ M` ⇔ `KB ∧ ¬M` UNSAT — hai chiều khác nhau, không suy ra nhau. |
| Vì sao không kết luận mìn khi chỉ có một model? | Một model chỉ chứng minh "có thể", không chứng minh "bắt buộc". Kết luận cần mọi model đồng ý, tức phủ định phải UNSAT. |
| ExactlyK khác gì "ít nhất k" hay "nhiều nhất k"? | ExactlyK = cả hai; bộ đếm tuần tự được dùng hai lần, một lần trên biến gốc và một lần trên phủ định. |
| Sao chọn bộ đếm tuần tự cho ràng buộc T? | Tập ô chưa mở thường > 8 nên liệt kê tập con là bùng nổ tổ hợp; bộ đếm cần O(n·min(k, n−k)) biến phụ. |
| Có dùng thư viện solver sẵn không? | Không. DPLL, CNF, entailment, baseline đều tự hiện thực; chỉ dùng `matplotlib`/`psutil` để vẽ và đo. |
| Vì sao đôi khi DPLL chậm hơn vét cạn? | DPLL trả giá cho việc dựng CNF và giải lại từ đầu mỗi ô; nhưng khi số ô chưa mở lớn (65 ô) vét cạn bùng nổ còn DPLL vẫn xong. |
| Khi hết giờ thì sao? | Báo `TIMEOUT`, các ô chưa xét giữ `UNKNOWN`; không bao giờ biến việc hết giờ thành kết luận (Bảng 5 của báo cáo). |
