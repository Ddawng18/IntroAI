---
source: 01_Tong_quan_AI.pdf (27 trang nội dung / 29 trang PDF), bài giảng CSC14003 · Cơ sở Trí tuệ nhân tạo, Lecture 01 · Introduction to AI
topics: [định nghĩa AI, trí tuệ, Turing test, bốn cách tiếp cận AI, tác tử, PEAS, môi trường, lịch sử AI, lợi ích và thách thức]
last_processed: 2026-12-09
---

# 01 — Tổng quan về Trí tuệ nhân tạo

## Bản đồ tiết mục (Section map)

| Trang PDF | Tiết mục | Tóm tắt 1 dòng |
|---|---|---|
| 1 | Trang bìa | CSC14003 · Cơ sở Trí tuệ nhân tạo — Lecture 01 · Introduction to AI |
| 2 | Khởi động: AI hay không phải AI? | 4 hệ thống, hỏi cái nào là AI (A máy tính bỏ túi, B lọc thư rác, C đồng hồ báo thức, D chương trình tự học cờ vua) |
| 3 | Trí tuệ và Trí tuệ nhân tạo | Định nghĩa Trí tuệ (Intelligence) và AI |
| 4 | Mục tiêu của AI | 4 phương diện: tư duy, tri giác, giao tiếp, thao tác |
| 5 | Phép thử Turing (1950) | Cơ chế, điều kiện vượt qua, giới hạn |
| 6 | Bốn cách tiếp cận AI | Tư duy như người / Hành động như người / Tư duy hợp lý / Hành động hợp lý |
| 7 | Ví dụ: trợ lý đặt vé tàu | Ánh xạ một hệ thống vào cả 4 cách tiếp cận |
| 8 | Tư duy như con người: khoa học nhận thức | Cognitive science, General Problem Solver (Newell & Simon) |
| 9 | Tư duy hợp lý | "Tư duy đúng đắn" và hai trở ngại |
| 10 | Logic hình thức: tam đoạn luận | Ví dụ ∀x[HocAI(x) ⇒ HocLapTrinh(x)], HocAI(An) ⊢ HocLapTrinh(An) |
| 11 | Hành vi hợp lý (duy lý) | Tác tử duy lý, "làm điều đúng đắn" |
| 12 | Hành vi hợp lý (tiếp) | Phản xạ vs hành vi trí tuệ; vì sao tổng quát hơn "luật tư duy" |
| 13 | Tác tử và môi trường | sensors, actuators/actions, f: P → A, performance measure |
| 14 | Vòng lặp cảm nhận – quyết định – hành động | Môi trường → tác tử → hành động → phản hồi |
| 15 | Ví dụ: robot hút bụi | Cảm nhận, hành động, mục tiêu, chính sách |
| 16 | Tính hợp lý của tác tử | Hợp lý ≠ toàn tri; phản xạ đôi khi hợp lý |
| 17 | Ví dụ: chọn đường khi chưa biết kẹt xe | Tính kỳ vọng 25 phút vs 22 phút |
| 18 | PEAS | P–E–A–S |
| 19 | Ví dụ PEAS: trợ lý đặt xe | Bảng P/E/A/S cụ thể |
| 20 | Các loại môi trường thường gặp | 4 chiều phân loại |
| 21 | Ví dụ: robot giao hàng | Áp 4 chiều phân loại vào một hệ cụ thể |
| 22 | PHẦN 1 — Nền tảng và lịch sử AI | Trang phân cách phần |
| 23 | Nền tảng liên ngành của AI | 6 lĩnh vực nền tảng |
| 24 | Lược sử AI: những cột mốc | Bảng 5 thời kỳ |
| 25 | Lược sử AI (timeline 1) | 1950 → 1979 |
| 26 | Lược sử AI (timeline 2) | 1980 → 2022 |
| 27 | Lợi ích và thách thức của AI | Bảng 5 lợi ích – 5 thách thức |
| 28 | Chúng ta học gì? | 3 mảng: Search, Logic, Machine Learning; điểm chung: AI agent |
| 29 | Tổng kết chương 1 | 4 điểm tổng kết |

> Trang 3, 5, 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 23, 24, 27, 28, 29 có in kèm **số trang bài giảng** ở góc (ví dụ "04", "07", "10", "11", "16", "27") — nguồn giữ nguyên nhưng không nhất quán giữa các trang `[KHÔNG RÕ: số trang in trên slide không tương ứng 1-1 với số trang PDF]`.

## Tóm tắt (Summary)

Bài giảng mở đầu định nghĩa **trí tuệ** (khả năng nhận biết, suy luận, học, giải quyết vấn đề, sáng tạo, thích nghi) và **AI** (lĩnh vực nghiên cứu và xây dựng hệ thống thực hiện các nhiệm vụ đòi hỏi năng lực thông minh). Bài trình bày **phép thử Turing (1950)** cùng **bốn cách tiếp cận AI** — tư duy như con người, hành động như con người, tư duy hợp lý, hành động hợp lý — và kết luận: **môn học ưu tiên cách tiếp cận "tác tử hành động hợp lý"**. Từ đó bài giảng xây dựng khái niệm **tác tử** (cảm nhận → hành động, hàm f: P → A), **tính hợp lý** (tối đa hoá kết quả kỳ vọng, không phải toàn tri), mô hình **PEAS**, và **4 chiều phân loại môi trường**. Phần cuối là **nền tảng liên ngành**, **lược sử AI** từ 1943 tới 2022, **lợi ích và thách thức**, và **3 mảng nội dung của môn học** (Search, Logic & suy luận, Machine Learning).

## Nội dung chi tiết (Detailed content)

### 1.1 Khởi động: AI hay không phải AI? (trang 2)

Câu hỏi: "Trong bốn hệ thống sau, hệ thống nào được xem là AI?"

| Phương án | Hệ thống |
|---|---|
| A | Máy tính bỏ túi thực hiện phép cộng |
| B | Bộ lọc thư rác học từ email đã gắn nhãn |
| C | Đồng hồ báo thức kêu vào đúng 7 giờ |
| D | Chương trình tự học chiến thuật cờ vua |

`[KHÔNG RÕ: slide không nêu đáp án của câu hỏi khởi động — nội dung này để thảo luận trên lớp]`

> Ghi chú của người biên soạn (ngoài nguồn): dựa trên định nghĩa ở trang 3 (AI = "lĩnh vực nghiên cứu và xây dựng hệ thống thực hiện các nhiệm vụ **đòi hỏi năng lực thông minh**") thì B và D có yếu tố **học**; A và C là quy tắc cố định. Tuy vậy suy luận này **không có trong slide** — phải kiểm tra với giảng viên.

### 1.2 Trí tuệ và Trí tuệ nhân tạo (trang 3)

| Khái niệm | Định nghĩa nguyên văn |
|---|---|
| **Trí tuệ (Intelligence)** | "Khả năng **nhận biết, suy luận, học, giải quyết vấn đề, sáng tạo và thích nghi**." |
| **AI (Artificial Intelligence)** | "Lĩnh vực **nghiên cứu và xây dựng hệ thống** thực hiện các nhiệm vụ **đòi hỏi năng lực thông minh**." |

Nhấn mạnh của slide: "Trí tuệ nhân tạo **không chỉ nỗ lực tìm hiểu** mà còn **cố gắng xây dựng** các thực thể thông minh."

→ Hai vế của AI: **khoa học** (tìm hiểu) **+ kỹ thuật** (xây dựng).

### 1.3 Mục tiêu của AI (trang 4)

Mục tiêu tổng quát: "Xây dựng các **thực thể thông minh mô phỏng con người** trên nhiều phương diện khác nhau."

| # | Phương diện | Nội dung |
|---|---|---|
| 1 | **Tư duy** | học hỏi, lập kế hoạch và trau dồi kiến thức |
| 2 | **Tri giác** | nhìn, nghe, cảm nhận, v.v. |
| 3 | **Giao tiếp** | bằng ngôn ngữ tự nhiên |
| 4 | **Thao tác và di chuyển** | vật thể |

Kết luận của slide: "AI nghiên cứu **khía cạnh trí tuệ liên quan đến con người** và **mô phỏng các hành động đó bằng máy tính**."

### 1.4 Phép thử Turing (1950) (trang 5)

**Cơ chế:** "Người đánh giá **trò chuyện bằng văn bản** với **một con người và một máy**. Nếu **không thể phân biệt**, máy được xem là **vượt qua phép thử** trong điều kiện đánh giá."

**Định nghĩa đầy đủ trên slide:** "Một máy tính vượt qua bài kiểm tra nếu người thẩm vấn đặt ra một số câu hỏi bằng văn bản nhưng **không thể phân biệt được** các câu trả lời là của một con người hay một chiếc máy tính."

**Ba giới hạn được nêu:**

1. Phép thử **tập trung vào hành vi hội thoại**, **không đo toàn bộ năng lực trí tuệ**.
2. **Khả năng đánh lừa không đồng nghĩa** với **lập luận đáng tin cậy** hoặc **có kiến thức chính xác**.
3. `[KHÔNG RÕ: slide không nêu giới hạn thứ ba riêng biệt; hai giới hạn trên là toàn bộ những gì slide ghi]`

### 1.5 Bốn cách tiếp cận AI (trang 6)

| Cách tiếp cận | Mô tả nguyên văn |
|---|---|
| **Tư duy như con người** | "Mô phỏng **quá trình tư duy** và **các bước giải quyết vấn đề** của con người." |
| **Hành động như con người** | "Hệ thống thể hiện **hành vi khó phân biệt** với hành vi con người." |
| **Tư duy hợp lý** | "**Lập luận theo quy tắc logic** để rút ra kết luận đúng từ tiền đề." |
| **Hành động hợp lý** | "Chọn hành động **dự kiến tối ưu** theo mục tiêu và thông tin sẵn có." |

> Lưu ý chính tả của nguồn: slide ghi "**Tuy duy** như con người" (thiếu dấu ư) — đã sửa thành "Tư duy" trong KB, ghi lại để truy vết.

### 1.6 Ví dụ: trợ lý đặt vé tàu (trang 7)

Bài toán: "Trợ lý hỗ trợ người dùng đặt vé tàu."

| # | Hành vi của hệ thống | Cách tiếp cận tương ứng |
|---|---|---|
| 1 | Bắt chước cách người tư vấn suy nghĩ | **suy nghĩ như con người** |
| 2 | Trao đổi tự nhiên khiến người dùng tưởng đang chat với nhân viên | **hành động như con người** |
| 3 | Suy diễn điều kiện đổi vé từ các **luật hình thức** | **suy nghĩ hợp lý** |
| 4 | Chọn chuyến tàu đáp ứng **thời gian và chi phí tốt nhất** | **hành động hợp lý** |

**Kết luận của slide (nguyên văn):** "**Cùng một hệ thống** có thể thể hiện **nhiều cách tiếp cận** → môn học **ưu tiên tác tử hành động hợp lý**."

> Đây là **luận điểm định hướng của toàn môn học**: bốn cách tiếp cận không loại trừ nhau.

### 1.7 Tư duy như con người — khoa học nhận thức (trang 8)

- **Khoa học nhận thức:** "Một nghiên cứu **liên ngành** về **tâm trí** và **các hệ thống thông minh**, tìm hiểu **cách thức thông tin được tiếp nhận, xử lý và sử dụng**."
- **General Problem Solver** — Newell & Simon: "nghiên cứu **mô tả quá trình giải bài toán** thành các bước **gần với suy nghĩ**."
  - "Áp dụng **quy trình có hệ thống và mang tính lặp lại** để **chia nhỏ vấn đề** thành các **mục tiêu nhỏ hơn**, đồng thời sử dụng các **phương pháp phỏng đoán (heuristics)** để tiến gần hơn đến lời giải."
  - "**So sánh** trình tự các bước suy luận **của hệ thống** với trình tự suy luận **của con người**."

> Điểm mấu chốt: tiêu chí đánh giá của hướng này là **sự giống nhau với con người**, không phải tính đúng.

### 1.8 Tư duy hợp lý — "System that think rationally" (trang 9)

- "**'Tư duy đúng đắn'** = các **quy trình lập luận không thể chối cãi**" (irrefutable reasoning processes).
- **Hai trở ngại:**
  1. "**Không phải mọi dạng trí tuệ** đều được thể hiện thông qua **hành vi dựa trên logic**."
  2. "Việc giải quyết một vấn đề **'về mặt nguyên tắc'** khác biệt so với việc **thực hiện nó trong thực tế**."

### 1.9 Logic hình thức: tam đoạn luận (trang 10)

**Bài toán:** Cho hai mệnh đề: "Tất cả sinh viên lớp AI học lập trình." và "An là sinh viên lớp AI."

| Bước | Nội dung |
|---|---|
| 1 | Biểu diễn: $\forall x\,[HocAI(x) \Rightarrow HocLapTrinh(x)]$ |
| 2 | Thêm sự kiện: $HocAI(An)$ |
| 3 | Áp dụng suy diễn: $HocLapTrinh(An)$ |
| 4 | Kiểm tra: **kết luận phụ thuộc vào tính đúng của hai tiền đề** |

**Kết luận:** "Tư duy hợp lý: **quy tắc suy luận bảo toàn tính đúng của tiền đề**."

> Đây là **modus ponens** ở dạng vị từ — nhưng slide **không** gọi tên quy tắc `[KHÔNG RÕ: slide không nêu tên quy tắc suy diễn]`.

### 1.10 Hành vi hợp lý (duy lý) — "System that act rationally" (trang 11–12)

**Cách tiếp cận dựa trên tác tử duy lý:**

| Khái niệm | Định nghĩa nguyên văn |
|---|---|
| **Hành vi hợp lý** | "= 'làm điều đúng đắn'" |
| **"Điều đúng đắn"** | "là hành động được **kỳ vọng sẽ tối đa hóa khả năng đạt được mục tiêu** dựa trên những **thông tin hiện có**" |
| **Tác tử (agent)** | "đơn thuần là một **thực thể có khả năng nhận thức** và sau đó **thực hiện hành động**" |
| **Tác tử duy lý (rational agent)** | "hành động nhằm **đạt được kết quả tốt nhất** hoặc **trong điều kiện bất định thì đạt kết quả kỳ vọng tốt nhất**" |

**Phạm vi của cách tiếp cận (trang 11):**
- "**Bao gồm tư duy và suy luận** như một phần của việc trở thành tác nhân duy lý."
- "**Bao gồm cả các khía cạnh khác**: hành động **không qua tư duy**, ví dụ như **phản xạ**."

**Vì sao tổng quát hơn "luật tư duy" (trang 12):**

- "**Hành vi** (behavior) có thể là **phản xạ** hoặc **hành động mang tính trí tuệ**."
- "**Hành động phản xạ** (reflex action) **có thể hợp lý hoặc không**, trong khi **hành vi có trí tuệ thường hợp lý**."
- "**Hành vi mang tính trí tuệ** thường được hình thành thông qua **quá trình học hỏi**."
- Tổng quát hơn cách tiếp cận "luật tư duy" vì:
  1. "**Suy luận đúng không phải là tất cả của tính hợp lý**."
  2. "Trong một số trường hợp, **không có điều gì được chứng minh là đúng**, nhưng **vẫn phải làm điều gì đó**."
  3. "**Dễ phát triển khoa học hơn** so với những lý thuyết dựa trên **hành vi hoặc tư duy của con người**."

### 1.11 Tác tử và môi trường (trang 13)

- Tác tử **nhận tín hiệu từ môi trường** qua **cảm biến (sensors)**.
- Tác tử **tác động lên môi trường** qua **cơ cấu chấp hành hoặc hành động (actuators/actions)**.
- Tác nhân **ánh xạ lịch sử cảm nhận thành hành động**: $f: P \to A$.
- Hiệu quả hành động được **đánh giá bằng performance measure**.

### 1.12 Vòng lặp cảm nhận – quyết định – hành động (trang 14)

Sơ đồ trên slide gồm các thành phần: **MÔI TRƯỜNG**, **TÁC TỬ AI**, **HÀNH ĐỘNG**, **Quan sát**, **Phản hồi môi trường**.

```text
   MÔI TRƯỜNG ──(Quan sát)──▶ TÁC TỬ AI
        ▲                         │
        │                    (Hành động)
        └──(Phản hồi môi trường)◀─┘
```

> Slide trình bày sơ đồ bằng hộp và mũi tên; phần chữ trích xuất được chỉ gồm 5 nhãn trên. Chiều chính xác của từng mũi tên `[KHÔNG RÕ: bản trích xuất không giữ được đồ hoạ]` — nhưng theo logic của mục 1.11 thì Quan sát đi từ môi trường → tác tử, Hành động đi từ tác tử → môi trường.

### 1.13 Ví dụ: tác tử robot hút bụi (trang 15)

| Thành phần | Nội dung |
|---|---|
| **Cảm nhận** | Vị trí hiện tại, ô đang **bẩn/sạch**, **mức pin** và **vật cản** |
| **Hành động** | **Di chuyển**, **hút bụi**, **quay về trạm sạc** |
| **Mục tiêu** | **Làm sạch nhiều diện tích**, **giảm thời gian** và **điện năng** |
| **Chính sách** | "Nếu ô hiện tại **bẩn → hút**; nếu không → **chọn vị trí phù hợp để đi tiếp**" |

### 1.14 Tính hợp lý của tác tử (trang 16)

Bốn điểm:

1. "Một hành động hợp lý **tối đa hóa kết quả được kỳ vọng** theo **thông tin mà tác tử có**."
2. "Tính hợp lý **không có nghĩa là toàn tri**: tác tử **có thể thiếu thông tin**."
3. "Một hành động **tối ưu về mặt kết quả cuối cùng** có thể **không suy ra được khi quyết định**."
4. "**Hành động phản xạ đôi khi hợp lý**: rút tay khỏi vật nóng **mà không cần suy luận dài**."

### 1.15 Ví dụ: chọn đường khi chưa biết kẹt xe (trang 17)

**Dữ kiện:**

| Đường | Thời gian bình thường | Xác suất kẹt xe | Thời gian khi kẹt |
|---|---|---|---|
| Đường 1 | 15 phút | 50% | 35 phút |
| Đường 2 | 22 phút (ổn định) | — | — |

**Các bước:**

1. Kỳ vọng đường 1: $0{,}5 \times 15 + 0{,}5 \times 35 = 25$ phút.
2. Kỳ vọng đường 2: $22$ phút.
3. Theo mục tiêu "giảm thời gian kỳ vọng" → **chọn đường 2**.
4. Nếu **vừa biết đường 1 không kẹt xe**, quyết định **có thể đổi**.

**Kết quả:** "Hành động hợp lý **phụ thuộc thông tin hiện có** và **hàm mục tiêu**."

### 1.16 PEAS — mô tả bài toán tác tử (trang 18)

| Chữ | Thành phần | Nội dung |
|---|---|---|
| **P** | Performance | Tiêu chí **đánh giá kết quả và chi phí** |
| **E** | Environment | **Môi trường** tác tử hoạt động |
| **A** | Actuators | Những **hành động** tác tử có thể thực hiện |
| **S** | Sensors | Những gì tác tử có thể **quan sát** |

### 1.17 Ví dụ PEAS: trợ lý đặt xe (trang 19)

| Thành phần | Mô tả cụ thể |
|---|---|
| **P** | Tổng tiền, thời gian chờ, an toàn, tỷ lệ đặt thành công |
| **E** | Bản đồ, đường phố, tài xế, khách, thời tiết |
| **A** | Chọn tài xế, đề xuất lộ trình, thông báo |
| **S** | GPS, giao thông, vị trí tài xế, yêu cầu khách |

### 1.18 Các loại môi trường thường gặp (trang 20)

| Chiều phân loại | Câu hỏi kiểm tra (nguyên văn) |
|---|---|
| **Quan sát đầy đủ / một phần** | "Robot có thể **nhìn toàn bộ bản đồ** hay **chỉ ô lân cận**?" |
| **Xác định / ngẫu nhiên** | "Hành động có dẫn đến **kết quả chắc chắn** hay **chứa nhiễu**?" |
| **Tĩnh / động** | "Môi trường có **đổi trong khi tác tử tính toán**?" |
| **Đơn tác tử / đa tác tử** | "Chỉ **một robot** hay **nhiều xe tự hành** cùng tham gia?" |

> Slide chỉ nêu **4 chiều**. Nguồn khác (sách AIMA) có thêm episodic/sequential, discrete/continuous — **không** thuộc nguồn này.

### 1.19 Ví dụ: robot giao hàng (trang 21)

Bối cảnh: "Robot giao hàng trong trường học có **camera, GPS và bản đồ**."

| # | Quan sát | Kết luận về môi trường |
|---|---|---|
| 1 | "Không nhìn thấy sau góc tường" | **quan sát một phần** |
| 2 | "Người đi bộ thay đổi vị trí" | **môi trường động** |
| 3 | "Tốc độ và chướng ngại vật khó đoán" | **có yếu tố ngẫu nhiên** |
| 4 | "Nếu nhiều robot giao hàng cùng chạy" | **đa tác tử** |

**Kết luận:** "Việc **lựa chọn thuật toán** phải **phù hợp tính chất môi trường**."

### 1.20 Nền tảng liên ngành của AI (trang 23)

| # | Lĩnh vực | Câu hỏi / nội dung đóng góp |
|---|---|---|
| 1 | **Triết học và logic** | "Thế nào là **tri thức**, **lập luận**, **hành động hợp lý**?" |
| 2 | **Toán học và thống kê** | "**Logic hình thức**, **tối ưu hóa**, **xác suất**, **học từ dữ liệu**." |
| 3 | **Khoa học máy tính** | "**Thuật toán**, **độ phức tạp**, **biểu diễn dữ liệu**, **phần mềm**." |
| 4 | **Thần kinh học và tâm lý** | "**Mô hình xử lý thông tin**, **nhận thức**, **hành vi học tập**." |
| 5 | **Kinh tế học** | "**Ra quyết định dưới ràng buộc**, **hàm lợi ích**, **trò chơi**." |
| 6 | **Điều khiển học và ngôn ngữ** | "**Phản hồi**, **robot**, **xử lý ngôn ngữ tự nhiên**." |

### 1.21 Lược sử AI — 5 thời kỳ (trang 24)

| Thời kỳ | Dấu mốc | Ý nghĩa |
|---|---|---|
| **1943–1956** | Mô hình neuron; hội thảo **Dartmouth (1956)** | **AI hình thành như lĩnh vực nghiên cứu** |
| **1956–1970s** | **Search**, **logic**, **General Problem Solver** | **AI ký hiệu và suy luận** |
| **1970s–1990s** | **Hệ chuyên gia** và những giai đoạn **AI winter** | **Lợi ích và giới hạn của luật thủ công** |
| **1990s–2010s** | **Thống kê**, **học máy**, **dữ liệu lớn** | **Học từ dữ liệu tăng vai trò** |
| **2010s–nay** | **Deep learning**, **Transformer**, **Generative AI** | **Khả năng nhận biết và tạo nội dung** |

### 1.22 Lược sử AI — timeline chi tiết (trang 25–26)

**Giai đoạn 1950–1979 (trang 25):**

| Năm | Sự kiện / nhân vật | Ghi chú |
|---|---|---|
| **1950** | **Alan Turing** — **Turing Test** | |
| **1952** | **Arthur Samuel** — chương trình chơi **cờ caro** | (slide ghi "cờ caro"; tài liệu quốc tế thường gọi checkers) |
| **1955** | **John McCarthy** — **thuật ngữ AI** | slide in tên McCarthy **hai lần** |
| **1956** | **Ngành AI khai sinh tại Dartmouth** — **Allen Newell**, **Herbert Simon** | |
| **1958** | **LIPS** | `[KHÔNG RÕ: gần như chắc chắn là LISP (ngôn ngữ do McCarthy tạo), nhưng slide in "LIPS"]` |
| **1959** | **Arthur Samuel** — **Machine Learning** | |
| **1961** | **Robot Unimate** | |
| **1965** | **Edward Feigenbaum** — **Expert system** | |
| **1966** | **Joseph Weizenbaum** — **ELIZA** | |
| **1968** | **Alexey Ivakhnenko** — **Deep Learning** | |
| **1973** | **James Lighthill** — **AI winter I** | |
| **1979** | **Hiệp hội Trí tuệ Nhân tạo Hoa Kỳ** (AAAI) | |

**Giai đoạn 1980–2022 (trang 26):**

| Năm | Sự kiện / tổ chức | Ghi chú |
|---|---|---|
| **1980** | **XCON** | hệ chuyên gia thương mại |
| **1980–1981** | **Dự án máy tính thế hệ 5** | của Nhật Bản (slide không nêu quốc gia) |
| **1985** | **AARON** | |
| **1986** | **Ernst Dickmanns** — **self-driving car** | |
| **1987** | **Alacrity** / **Alacrious Inc** | `[KHÔNG RÕ: ô này trong slide bị xô lệch; "Alacrious Inc" có thể là "Alacrity Inc."]` |
| **1987** | **LISP phá sản** → **Mùa đông AI II** (AI winter II) | |
| **1997** | **Deep Blue** — **IBM Inc** | |
| **2010** | **Xbox 360 Kinect** — **Microsoft** | |
| **2011** | **Watson** (IBM) · **Siri** (Apple) | |
| **2016** | **Robot Sophia** — **Hanson Robotics** | |
| **2020** | **GPT-3 (•)** — **OpenAI** | ký hiệu "(•)" có trong slide |
| **2022** | **ChatGPT** — **OpenAI** | |

> Trang 26 còn một dòng rời "**Hội nghị lần đầu**" và "**1980**" `[KHÔNG RÕ: dòng này bị tách khỏi ngữ cảnh khi trích xuất; không rõ hội nghị nào]`.

### 1.23 Lợi ích và thách thức của AI (trang 27)

| # | Lợi ích | Thách thức và kiểm soát |
|---|---|---|
| 1 | **Tự động hóa tác vụ lặp lại** | **Sai lệch, lỗi hệ thống, giám sát con người** |
| 2 | **Cá nhân hóa hỗ trợ người dùng** | **Riêng tư và bảo mật dữ liệu** |
| 3 | **Phân tích dữ liệu quy mô lớn** | **Chất lượng dữ liệu, thiên lệch (bias)** |
| 4 | **Hỗ trợ sáng tạo nội dung** | **Thông tin sai, kiểm chứng, nguồn gốc** |
| 5 | **Hỗ trợ quyết định** | **Minh bạch và trách nhiệm giải trình** |

> Bảng có **5 cặp** lợi ích ↔ thách thức, ghép theo hàng.

### 1.24 Chúng ta học gì? (trang 28)

| # | Mảng | Nội dung |
|---|---|---|
| **01** | **Search** | "Biểu diễn bài toán và **tìm chuỗi hành động** để đạt mục tiêu." |
| **02** | **Logic và suy luận** | "Mô tả tri thức, **suy ra hệ quả**, **giải thích kết luận**." |
| **03** | **Machine Learning** | "**Học quy luật từ dữ liệu**, ra quyết định khi **không thể viết hết luật**." |
| — | **Điểm chung: AI agent** | "**Quan sát → biểu diễn kiến thức/trạng thái → quyết định → hành động**." |

### 1.25 Tổng kết chương 1 (trang 29)

1. "AI xây dựng những **hệ thống thông minh** để **cảm nhận, suy luận, học và hành động**."
2. "**Bốn góc nhìn AI** → môn học **nhấn mạnh hành động hợp lý**."
3. "**Tác tử** được mô tả qua **cảm nhận, hành động, mục tiêu và môi trường**."
4. "AI là **lĩnh vực liên ngành** với **nhiều ứng dụng và rủi ro cần được quản trị**."

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Năm phép thử Turing | **1950** | 5 |
| Số cách tiếp cận AI | **4** | 6 |
| Số phương diện mục tiêu của AI | **4** | 4 |
| Thành phần PEAS | **4** (P, E, A, S) | 18 |
| Số chiều phân loại môi trường | **4** | 20 |
| Số lĩnh vực nền tảng | **6** | 23 |
| Số thời kỳ lịch sử | **5** | 24 |
| Cặp lợi ích–thách thức | **5** | 27 |
| Số mảng nội dung môn học | **3** | 28 |
| Kỳ vọng đường 1 | $0{,}5\times15 + 0{,}5\times35 = \mathbf{25}$ phút | 17 |
| Kỳ vọng đường 2 | $\mathbf{22}$ phút | 17 |
| Xác suất kẹt xe đường 1 | **50%** | 17 |
| Năm Dartmouth | **1956** | 24, 25 |
| Năm AI winter I | **1973** | 25 |
| Năm Deep Blue | **1997** | 26 |
| Năm ChatGPT | **2022** | 26 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Hợp lý ≠ toàn tri.** Tác tử có thể thiếu thông tin mà vẫn hành động hợp lý. Đừng đánh giá tác tử bằng kết quả cuối cùng nếu tại thời điểm quyết định nó không thể biết.
2. **"Điều đúng đắn" là tương đối theo thông tin và hàm mục tiêu** — đổi thông tin (biết đường 1 không kẹt) thì quyết định đúng có thể đổi.
3. **Phép thử Turing không đo toàn bộ trí tuệ**, và **đánh lừa được ≠ lập luận đáng tin cậy**.
4. **Hành động phản xạ có thể hợp lý** — không được định nghĩa "hợp lý" là "phải suy luận".
5. **Bốn chiều môi trường ở slide này KHÔNG đầy đủ** so với giáo trình chuẩn (thiếu episodic/sequential, discrete/continuous). Khi dùng cho bài toán thực tế phải bổ sung nguồn khác.
6. **Câu hỏi khởi động không có đáp án** trong slide.
7. **Lỗi chính tả/lỗi OCR trong nguồn:** "Tuy duy" → "Tư duy"; "LIPS" → gần như chắc chắn "LISP"; "Alacrious Inc" → có thể "Alacrity Inc."; "cờ caro" (1952) — tài liệu quốc tế gọi là checkers. Các điểm này đã được đánh dấu, **không tự sửa ngầm**.
8. **Số trang in trên slide không khớp số trang PDF** — khi trích dẫn phải nói rõ đang dùng số nào (KB này dùng **số trang PDF**).

## Nguồn gốc (Provenance)

- `01_Tong_quan_AI.pdf` — 29 trang PDF; nội dung từ trang 2 đến trang 29 (trang 1 là bìa). Trích xuất tại [`raw/pdf/01_tong_quan_ai.md`](../raw/pdf/01_tong_quan_ai.md), mỗi khối `## [trang N]` tương ứng một trang.
- Nguồn không có tác giả/ngày cụ thể ngoài dòng `CSC14003 · Cơ sở Trí tuệ nhân tạo | Lecture 01 · Introduction to AI` `[KHÔNG RÕ: không có tên giảng viên, không có ngày]`.

## Chủ đề liên quan (Related)

- [02 — Biểu diễn bài toán tìm kiếm](02_bieu-dien-bai-toan-tim-kiem.md)
- [03 — Chiến lược tìm kiếm toàn cục](03_chien-luoc-tim-kiem-toan-cuc.md)
- [08 — Suy luận chắc chắn](08_suy-luan-chac-chan.md)
