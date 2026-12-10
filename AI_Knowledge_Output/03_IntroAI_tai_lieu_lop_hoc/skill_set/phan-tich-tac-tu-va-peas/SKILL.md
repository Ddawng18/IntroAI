---
name: phan-tich-tac-tu-va-peas
description: Phân tích một hệ thống AI theo PEAS và phân loại môi trường hoạt động của nó để chọn kiến trúc tác tử phù hợp. Kích hoạt khi cần đặc tả yêu cầu cho một hệ AI mới, khi cần đánh giá một hệ AI hiện có, hoặc khi cần giải thích vì sao một thiết kế tác tử phù hợp/không phù hợp với môi trường.
---

# Mục tiêu (Objective)

Từ một mô tả bài toán bằng lời, tạo ra một **bản đặc tả PEAS đầy đủ** và một **bảng phân loại môi trường theo 4 chiều** của nguồn, rồi suy ra **yêu cầu đối với tác tử**.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Bắt đầu thiết kế một hệ AI (trợ lý, robot, hệ gợi ý…).
- Cần kiểm tra một hệ AI đã có xem có **đúng môi trường** mà nó tuyên bố phục vụ.
- Cần so sánh hai phương án thiết kế tác tử.

**KHÔNG dùng khi:**
- Đã có mô hình hình thức và cần chọn thuật toán tìm kiếm → dùng `chon-chien-luoc-tim-kiem`.
- Cần đánh giá một thuật toán cụ thể → dùng skill tương ứng của thuật toán.
- Bài toán chỉ là một hàm tính toán thuần (không có cảm nhận/hành động) → không phải bài toán tác tử.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Mô tả hệ thống cần xây dựng | ✔ | càng cụ thể càng tốt |
| 2 | Ai là người hưởng lợi / ai đánh giá "thành công" | ✔ | để xác định $P$ |
| 3 | Hành động hệ thống có thể thực hiện | ✔ | để xác định $A$ |
| 4 | Thông tin hệ thống quan sát được | ✔ | để xác định $S$ |
| 5 | Môi trường vận hành | ✔ | để xác định $E$ |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Xác định P (Performance measure)

1. Viết **tiêu chí đánh giá kết quả** (không phải cách hệ thống hoạt động).
2. Viết **tiêu chí chi phí** (thời gian, tiền, năng lượng).
3. Kiểm tra: nếu P mô tả **hành vi mong muốn** thay vì **kết quả**, viết lại.
4. Nếu có nhiều mục tiêu xung đột → ghi rõ **trọng số hoặc thứ tự ưu tiên**.

> Ví dụ của nguồn (trợ lý đặt xe): "**Tổng tiền, thời gian chờ, an toàn, tỷ lệ đặt thành công**" — 4 tiêu chí, không có trọng số trong nguồn `[KHÔNG RÕ: nguồn không nêu trọng số]`.

## Bước 2 — Xác định E (Environment)

1. Liệt kê **mọi thứ nằm ngoài hệ thống** mà hệ thống phải tương tác.
2. Phân biệt **thành phần tĩnh** (bản đồ) và **thành phần động** (người, thời tiết).

> Ví dụ của nguồn: "**Bản đồ, đường phố, tài xế, khách, thời tiết**".

## Bước 3 — Xác định A (Actuators)

1. Liệt kê **hành động hệ thống có thể thực hiện** (không phải hành động nó *muốn* thực hiện).
2. Kiểm tra: mỗi hành động phải **thực thi được** với công nghệ hiện có.

> Ví dụ của nguồn: "**Chọn tài xế, đề xuất lộ trình, thông báo**".

## Bước 4 — Xác định S (Sensors)

1. Liệt kê **mọi thông tin hệ thống quan sát được**, kèm **độ trễ** và **độ chính xác** nếu biết.
2. **Không** liệt kê thông tin hệ thống *cần* nhưng *không quan sát được* — đó là **thông tin ẩn**.

> Ví dụ của nguồn: "**GPS, giao thông, vị trí tài xế, yêu cầu khách**".

## Bước 5 — Phân loại môi trường (4 chiều của nguồn)

Với mỗi chiều, đặt câu hỏi kiểm tra **nguyên văn của nguồn**:

| Chiều | Câu hỏi kiểm tra | Trả lời |
|---|---|---|
| **Quan sát đầy đủ / một phần** | "Robot có thể **nhìn toàn bộ bản đồ** hay **chỉ ô lân cận**?" | … |
| **Xác định / ngẫu nhiên** | "Hành động có dẫn đến **kết quả chắc chắn** hay **chứa nhiễu**?" | … |
| **Tĩnh / động** | "Môi trường có **đổi trong khi tác tử tính toán**?" | … |
| **Đơn tác tử / đa tác tử** | "Chỉ **một robot** hay **nhiều xe tự hành** cùng tham gia?" | … |

**Quy tắc trả lời:** trả lời theo **thực tế vận hành**, không theo mong muốn thiết kế.

## Bước 6 — kiểm tra chéo bằng ví dụ của nguồn

Áp dụng cùng quy trình lên ví dụ **robot giao hàng trong trường học** để hiệu chỉnh cách trả lời:

| # | Quan sát | Kết luận |
|---|---|---|
| 1 | "Không nhìn thấy sau góc tường" | **quan sát một phần** |
| 2 | "Người đi bộ thay đổi vị trí" | **động** |
| 3 | "Tốc độ và chướng ngại vật khó đoán" | **ngẫu nhiên** |
| 4 | "Nếu nhiều robot giao hàng cùng chạy" | **đa tác tử** |

**Kết luận của nguồn:** "Việc **lựa chọn thuật toán** phải **phù hợp tính chất môi trường**."

## Bước 7 — Suy ra yêu cầu tác tử

| Nếu môi trường… | Yêu cầu tối thiểu |
|---|---|
| Quan sát đầy đủ | có thể dùng chính sách phản xạ đơn giản (điều kiện → hành động) |
| Quan sát **một phần** | cần **lưu trạng thái nội bộ** để bù thông tin thiếu |
| Xác định | hành động có kết quả biết trước → có thể lập kế hoạch cứng |
| **Ngẫu nhiên** | cần **hàm mục tiêu kỳ vọng**, không tối ưu worst-case |
| Tĩnh | có thể tính toán lâu trước khi hành động |
| **Động** | phải tính nhanh hoặc tính lại liên tục |
| Đơn tác tử | tối ưu một mục tiêu |
| **Đa tác tử** | cần mô hình hành vi tác tử khác (đối kháng/hợp tác) |

> Bảng này là **suy luận của người biên soạn** từ 4 chiều của nguồn; nguồn chỉ nêu 4 chiều và kết luận chung, **không** lập bảng ánh xạ này. Phải ghi rõ khi dùng.

## Bước 8 — Xuất bản đặc tả

Xuất bảng PEAS + bảng phân loại môi trường + danh sách **giả định** và **rủi ro**.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | P phải là **tiêu chí kết quả/chi phí**, không phải hành vi | 01, tr.18 |
| 2 | Mọi thành phần P/E/A/S phải **liệt kê được**, không dùng từ chung chung ("mọi thứ") | yêu cầu kiểm tra được |
| 3 | Phân loại môi trường phải dựa trên **câu hỏi kiểm tra** của nguồn | 01, tr.20 |
| 4 | Chỉ dùng **4 chiều** của nguồn; nếu cần thêm chiều (episodic, discrete) phải ghi rõ là **bổ sung ngoài nguồn** | 01, tr.20 |
| 5 | Không gán trọng số P nếu nguồn/người dùng không cho | tránh bịa |
| 6 | Ghi rõ phần nào là **suy luận của người biên soạn** | yêu cầu "không bịa" |

# Ví dụ (input → output)

**Input:** "Xây trợ lý ảo tư vấn tuyển sinh cho một trường đại học."

**Output:**

| Thành phần | Mô tả |
|---|---|
| **P** | Tỷ lệ câu hỏi được trả lời đúng; thời gian phản hồi; tỷ lệ người dùng hài lòng; chi phí vận hành |
| **E** | Cơ sở dữ liệu ngành/điểm chuẩn; lịch tuyển sinh; câu hỏi của thí sinh; chính sách của trường |
| **A** | Trả lời văn bản; gửi tài liệu; chuyển tiếp tới tư vấn viên |
| **S** | Câu hỏi người dùng; hồ sơ thí sinh (nếu có); lịch sử hội thoại |

| Chiều | Trả lời | Lý do |
|---|---|---|
| Quan sát | **một phần** | không biết toàn bộ hồ sơ/nguyện vọng thí sinh |
| Xác định / ngẫu nhiên | **ngẫu nhiên** | câu hỏi đa dạng, có thể hiểu sai |
| Tĩnh / động | **động** | chính sách và điểm chuẩn thay đổi theo mùa |
| Đơn / đa tác tử | **đa tác tử** | có tư vấn viên con người cùng tham gia |

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Viết P là "hoạt động tốt" | Viết tiêu chí đo được |
| 2 | Đưa thông tin **không quan sát được** vào S | Chuyển sang "thông tin ẩn" hoặc thêm cảm biến |
| 3 | Phân loại "tĩnh" cho môi trường có người | Kiểm tra câu hỏi "môi trường có đổi **trong khi tác tử tính toán**?" |
| 4 | Bỏ qua chiều đa tác tử | Hỏi "chỉ một hay nhiều tác tử cùng tham gia?" |
| 5 | Thêm chiều thứ 5 mà không ghi chú | Ghi rõ "bổ sung ngoài nguồn" |
| 6 | Gán trọng số P tuỳ ý | Để trống và hỏi người dùng |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Bảng PEAS có đủ 4 thành phần, mỗi thành phần ≥ 3 mục cụ thể.
- [ ] P chỉ chứa tiêu chí kết quả/chi phí, không chứa hành vi.
- [ ] S chỉ chứa thông tin **quan sát được**.
- [ ] Phân loại môi trường trả lời đủ **4 chiều** kèm lý do.
- [ ] Có danh sách giả định và rủi ro.
- [ ] Phần suy luận ngoài nguồn được đánh dấu.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/01_tong-quan-ai.md`](../../knowledge_base/topics/01_tong-quan-ai.md) — §1.11–1.19
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — PEAS, tác tử duy lý, 4 chiều môi trường

# Nguồn gốc (Provenance)

- `01_Tong_quan_AI.pdf` — tr.13 (tác tử & môi trường), tr.15 (robot hút bụi), tr.18–19 (PEAS + ví dụ), tr.20 (4 chiều môi trường), tr.21 (robot giao hàng).
