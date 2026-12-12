# Kịch bản demo P04 - Minesweeper Logic Solver

Tổng thời gian trình bày 15 phút, trong đó demo 3 tới 5 phút. Kịch bản dưới đây
đi từ dễ tới khó, mỗi bảng cho thấy một khía cạnh khác nhau của chương trình.

## Chuẩn bị trước khi demo

```
pip install -r requirements.txt
python main.py selftest
python -m pytest tests -q
```

Nếu cả hai lệnh đều xanh thì môi trường đã sẵn sàng. Mở sẵn một cửa sổ dòng lệnh
tại thư mục dự án.

## Bước 1. Mở giao diện, chưa bấm gì

```
python main.py gui
```

Nói với người nghe: cửa sổ mở ra chỉ hiện đúng những ô đã quan sát. Khung kết quả
ghi "Chưa chạy", các nút phát lại bị mờ. Chương trình không suy diễn trước.

Chọn bảng `b11_7x7_ngau_nhien` trong danh sách, bấm Nạp bảng.

## Bước 2. Bảng mức dễ, suy ra chắc chắn

```
python main.py demo
```

Lệnh này chạy ba bảng mẫu. Bảng đầu là `1?` với tổng mìn bằng 1. Chỉ ra rằng ô
bên phải là ô kề duy nhất của ô số 1 nên chắc chắn có mìn, và chương trình in
chứng cứ `KB ∧ M` đạt còn `KB ∧ ¬M` vô nghiệm.

## Bước 3. Bảng mẫu 1-2-1, phải ghép hai con số

Trong cùng lệnh demo, bảng thứ hai là `???` trên `121`. Giải thích rằng không con
số nào tự nó đủ để kết luận, nhưng ghép lại thì ô giữa an toàn và hai ô hai bên
có mìn. Đây là ví dụ cho thấy suy diễn mạnh hơn luật cục bộ.

## Bước 4. Bảng có ô chưa kết luận

```
python main.py solve --board tests/boards/b03_4x5_con_o_chua_biet.json
```

Bảng này còn sáu ô chưa kết luận. Nhấn mạnh rằng chương trình giữ nhãn `UNKNOWN`
chứ không đoán. Phần chứng cứ in ra cho thấy cả hai truy vấn đều đạt ở những ô đó.

## Bước 5. Bảng chỉ SAT mới suy ra được

```
python main.py solve --board tests/boards/b04_4x5_chi_sat_suy_ra.json
```

Luật cục bộ chỉ ra bốn ô, còn DPLL ra bảy ô. Chỉ vào ba ô cuối và giải thích phép
trừ hai ràng buộc đã trình bày trong báo cáo.

## Bước 6. Bảng mâu thuẫn

```
python main.py solve --board tests/boards/b05_4x4_mau_thuan_co.json
python main.py solve --board tests/boards/b06_4x4_mau_thuan_T.json
```

Bảng thứ nhất có cờ nhiều hơn con số cho phép nên bị phát hiện ngay khi dựng cơ
sở tri thức, không cần gọi SAT. Bảng thứ hai có tổng mìn bằng 0 nhưng các con số
đòi mìn, cần một lượt gọi SAT để thấy mâu thuẫn. Cả hai đều trả về `UNSAT` và
không gán nhãn nào.

## Bước 7. Vết chạy của bộ giải

```
python main.py trace --board tests/boards/b03_4x5_con_o_chua_biet.json
```

Màn hình in từng bước lan truyền, từng lần rẽ nhánh, từng lần quay lui và số đo
kèm theo. Đây là phần chứng minh thuật toán chạy thật, không phải gọi thư viện.

## Bước 8. Phát lại trên giao diện

Quay lại cửa sổ giao diện, bấm Suy diễn. Bảng đổi màu theo ba nhãn. Bấm Về đầu
rồi bấm Bước sau vài lần để thấy từng ô được xác định dần. Bấm Phát lại để chạy
tự động. Bấm vào một ô để xem chứng cứ của riêng ô đó.

## Bước 9. Bảng lớn nhất

```
python main.py solve --board tests/boards/b16_10x10_ngau_nhien.json
```

Bảng 10x10 với 29 ô chưa biết, 236 mệnh đề, 55 lượt gọi SAT, thời gian khoảng
100 mili giây.

## Bước 10. Chạy lại toàn bộ thực nghiệm

```
python main.py run
```

Lệnh này chạy lại 16 bảng, in bảng tổng hợp và ghi đè `outputs/`. Dùng để chứng
minh kết quả trong báo cáo tái lập được.

## Câu hỏi thường gặp khi bảo vệ

**Vì sao phải gọi SAT hai lần cho mỗi ô?**
Vì cần biết cả hai khả năng có mô hình hay không. Chỉ một lần thì không phân biệt
được "chắc chắn có mìn" với "có thể có mìn".

**Vì sao không kết luận theo một mô hình tìm được?**
Một mô hình chỉ là một cách đặt mìn hợp lệ. Muốn kết luận phải chứng minh mọi mô
hình đều như vậy, tức là phải có một truy vấn vô nghiệm.

**Vì sao bảng có tổng số mìn chậm hơn nhiều?**
Vì ràng buộc tổng số mìn cần bộ đếm tuần tự, sinh thêm hàng trăm biến phụ và hàng
trăm mệnh đề. Mỗi lượt gọi SAT phải lan truyền trên toàn bộ số đó.

**Nếu bảng lớn hơn thì sao?**
Chương trình báo `TIMEOUT` khi chạm ngưỡng, không báo vô nghiệm. Muốn nhanh hơn
phải thêm học mệnh đề, nằm ngoài phạm vi mức cơ bản của đồ án.
