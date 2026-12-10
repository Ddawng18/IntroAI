---
name: analyze-ai-ethics
description: Phân tích một hệ AI theo các câu hỏi nền tảng của sách — weak AI vs strong AI, các lập luận chống khả năng máy suy nghĩ (disability, mathematical, informality), ý thức, và rủi ro/đạo đức khi triển khai. Kích hoạt khi cần đánh giá các tuyên bố về "AI có suy nghĩ không", khi cần phân tích rủi ro một ứng dụng AI, hoặc khi cần viết phần thảo luận đạo đức cho một đồ án.
---

# Mục tiêu (Objective)

Đưa ra một **phân tích có cấu trúc** về (a) tuyên bố năng lực của một hệ AI, (b) các lập luận phản đối, (c) rủi ro và biện pháp quản trị — mỗi kết luận gắn với **lập luận cụ thể trong sách**, không phán đoán cảm tính.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cần đánh giá tuyên bố "hệ thống này thực sự hiểu/suy nghĩ".
- Cần viết phần **thảo luận đạo đức / hạn chế** cho đồ án AI.
- Cần phân tích rủi ro triển khai.

**KHÔNG dùng khi:**
- Cần đánh giá **hiệu năng kỹ thuật** → dùng skill đánh giá thuật toán.
- Cần tư vấn pháp lý — ngoài phạm vi sách.
- Câu hỏi thuần kỹ thuật (ví dụ "A\* có tối ưu không") → skill tương ứng.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Mô tả hệ AI + tuyên bố về nó | ✔ | tuyên bố càng cụ thể càng tốt |
| 2 | Ngữ cảnh triển khai (ai dùng, dữ liệu gì, hậu quả nếu sai) | ✔ | để đánh giá rủi ro |
| 3 | Loại câu hỏi (năng lực / ý thức / đạo đức) | ✔ | chọn nhánh phân tích |
| 4 | Có yêu cầu so sánh với con người không | ✖ | dùng lập luận disability |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Xác định loại tuyên bố

| Loại tuyên bố | Câu hỏi cần trả lời |
|---|---|
| **Weak AI** | "hệ thống có thể **hành động như** thể nó thông minh không?" |
| **Strong AI** | "hệ thống **thực sự suy nghĩ**/có trí tuệ không?" |

> Đây là **phân biệt trung tâm** của Ch.26. Phần lớn công trình AI hiện đại là **weak AI**.

## Bước 2 — Kiểm tra các lập luận phản đối (nếu tuyên bố là strong AI)

| Lập luận | Nội dung | Cách phản biện |
|---|---|---|
| **Argument from disability** | "máy không bao giờ làm được X" (X = một năng lực của người) | Chỉ ra định nghĩa X và bằng chứng; lập luận này **yếu** vì X thay đổi theo thời gian |
| **Mathematical objection** | Dùng định lý giới hạn (ví dụ bất toàn) để nói máy không thể | Chỉ ra định lý nói về **hệ hình thức cụ thể**, không nói về mọi hệ tính toán |
| **Informality argument** | Hành vi người không thể hình thức hoá hết → máy không bắt chước được | Chỉ ra vẫn có thể mô hình hoá xấp xỉ; đây là **giả định**, không phải định lý |

> `[KHÔNG RÕ: chi tiết từng lập luận trong sách cần đối chiếu topic 26; bảng trên tóm tắt theo cấu trúc Ch.26]`

## Bước 3 — Với câu hỏi về ý thức

1. Phân biệt **ý thức** (consciousness) với **mô phỏng ý thức**.
2. Ghi rõ: sách **không** giải quyết được vấn đề mind–body; nêu các lập trường và để mở.
3. Không kết luận "máy có ý thức" hay "máy không thể có ý thức" — nêu **trạng thái tranh luận**.

## Bước 4 — Với câu hỏi về Turing test

1. Nhắc lại: Turing test đo **hành vi hội thoại**, không đo **toàn bộ trí tuệ**.
2. Ghi rõ: "**đánh lừa được ≠ lập luận đáng tin cậy**" (nguồn 01 tr.5 — nếu dùng nguồn 04 thì trích Ch.26).
3. Kết luận: vượt Turing test **không** chứng minh strong AI.

## Bước 5 — Phân tích rủi ro triển khai

1. Liệt kê **loại lỗi** có thể xảy ra (sai lệch, lỗi hệ thống, thiếu giám sát).
2. Liệt kê **tác động** tới từng bên liên quan.
3. Xác định **biện pháp**: giám sát con người, minh bạch, trách nhiệm giải trình.
4. Xếp mức rủi ro (thấp / trung bình / cao) **kèm lý do**.

## Bước 6 — Xuất báo cáo

| Trường | Nội dung |
|---|---|
| Loại tuyên bố | weak / strong |
| Lập luận phản đối áp dụng | … + kết luận |
| Ý thức | trạng thái tranh luận (không kết luận) |
| Rủi ro | bảng loại lỗi – tác động – biện pháp – mức |
| Kết luận | phạm vi tuyên bố **có thể bảo vệ được** |
| Nguồn | chương/trang |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Phân biệt rõ **weak** và **strong** AI | Ch.26 |
| 2 | Không kết luận về ý thức — chỉ nêu trạng thái tranh luận | Ch.26 |
| 3 | Không dùng Turing test làm bằng chứng strong AI | Ch.26 |
| 4 | Mọi lập luận phải được **phản biện**, không chỉ liệt kê | Ch.26 |
| 5 | Rủi ro phải gắn với **bên liên quan cụ thể** | Ch.27 |
| 6 | Không đưa khuyến nghị pháp lý | ngoài phạm vi |

# Ví dụ (input → output)

**Input:** "Chatbot này thực sự hiểu tiếng Việt — nó trả lời đúng 95% câu hỏi."

**Output:**

| Trường | Nội dung |
|---|---|
| Loại tuyên bố | **strong AI** (tuyên bố "hiểu") |
| Lập luận phản đối | **Argument from disability** không áp dụng (không nói máy không làm được gì). **Informality argument** có thể áp dụng (tiếng Việt nhiều cách nói không hình thức hoá hết) |
| Turing test | 95% đúng ≠ vượt Turing test; và vượt Turing test ≠ hiểu |
| Ý thức | không kết luận |
| Kết luận bảo vệ được | "Chatbot **hành động như** hiểu tiếng Việt trên tập câu hỏi đã đo (weak AI), với 95% độ chính xác" |
| Rủi ro | 5% sai → thông tin sai cho người dùng; cần giám sát + nêu rõ giới hạn |

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Đánh đồng "trả lời đúng" với "hiểu" | Nêu rõ weak vs strong |
| 2 | Kết luận máy không thể có ý thức | Không kết luận |
| 3 | Chỉ liệt kê lập luận mà không phản biện | Luôn phản biện |
| 4 | Rủi ro chung chung | Gắn bên liên quan + tác động |
| 5 | Trích Turing test làm bằng chứng trí tuệ | Ghi rõ giới hạn của test |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Có phân loại weak/strong rõ ràng.
- [ ] Mọi lập luận phản đối áp dụng được đều được nêu + phản biện.
- [ ] Không có kết luận khẳng định về ý thức.
- [ ] Bảng rủi ro có ≥ 3 dòng, mỗi dòng có bên liên quan + biện pháp.
- [ ] Kết luận nêu rõ **phạm vi tuyên bố bảo vệ được**.
- [ ] Mọi khẳng định truy được về chương/trang.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/26_philosophical_foundations.md`](../../knowledge_base/topics/26_philosophical_foundations.md)
- [`../../knowledge_base/topics/27_ai_present_and_future.md`](../../knowledge_base/topics/27_ai_present_and_future.md)
- [`../../knowledge_base/topics/01_introduction.md`](../../knowledge_base/topics/01_introduction.md)

# Nguồn gốc (Provenance)

- AIMA 2nd ed., Ch.26 "Philosophical Foundations" (PDF 976–996), Ch.27 "AI: Present and Future" (PDF 997–1005).
