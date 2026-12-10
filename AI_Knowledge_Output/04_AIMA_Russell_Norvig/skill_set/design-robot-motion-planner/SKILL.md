---
name: design-robot-motion-planner
description: Thiết kế bộ lập kế hoạch chuyển động cho robot — dựng không gian cấu hình, chọn phương pháp phân rã (cell decomposition, skeletonization), xử lý bất định bằng MDP/POMDP, và chọn kiến trúc điều khiển. Kích hoạt khi cần cho robot di chuyển an toàn, khi cần chọn giữa lập kế hoạch hình học và lập kế hoạch dưới bất định, hoặc khi cần đánh giá kiến trúc phần mềm robot.
---

# Mục tiêu (Objective)

Từ mô tả robot + môi trường + nhiệm vụ, tạo ra một **kế hoạch chuyển động có thể thực thi** kèm lựa chọn **biểu diễn không gian cấu hình**, **phương pháp phân rã**, **mức xử lý bất định**, và **kiến trúc điều khiển**.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Robot cần di chuyển từ A tới B tránh vật cản.
- Cần quyết định dùng lập kế hoạch **hình học** hay **dưới bất định**.
- Cần đánh giá kiến trúc phần mềm robot (reactive / deliberative / hybrid).

**KHÔNG dùng khi:**
- Chỉ cần lập kế hoạch tác vụ mức cao (không gian trạng thái rời rạc) → dùng `build-classical-planner`.
- Robot đứng yên, chỉ thao tác → lập kế hoạch tay/mâm.
- Không có mô hình động học và không đo được trạng thái → không lập kế hoạch được.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Mô hình động học (số bậc tự do, kích thước) | ✔ | quyết định số chiều không gian cấu hình |
| 2 | Bản đồ môi trường + vật cản | ✔ | |
| 3 | Vị trí đầu / đích | ✔ | |
| 4 | Mức độ bất định của cảm biến và hành động | ✔ | quyết định MDP/POMDP |
| 5 | Ràng buộc động lực (tốc độ, gia tốc) | ✖ | cần cho điều khiển |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Dựng không gian cấu hình (configuration space)

1. Xác định **bậc tự do** của robot.
2. Mỗi cấu hình là một điểm trong không gian cấu hình.
3. **Ánh xạ vật cản** từ không gian làm việc sang **vùng cấm** trong không gian cấu hình (bao gồm cả vùng do xoay).
4. Kiểm tra: một điểm trong không gian cấu hình phải **kiểm được** là hợp lệ hay không.

## Bước 2 — Chọn phương pháp phân rã

| Phương pháp | Khi nào dùng | Ghi chú |
|---|---|---|
| **Cell decomposition** | môi trường rời rạc hoá được, số chiều nhỏ | chia thành ô, dựng đồ thị kề |
| **Skeletonization** | cần đường đi "xương sống" của hành lang | rút không gian tự do về đồ thị 1D |
| **Potential field** `[KHÔNG RÕ: sách 2nd ed. nêu trong ngữ cảnh planning; cần đối chiếu]` | điều khiển phản xạ | dễ kẹt cực tiểu cục bộ |

> Nguồn (Ch.25) trình bày **cell decomposition** và **skeletonization** trong mục *planning to move*.

## Bước 3 — Quyết định mức xử lý bất định

| Tình huống | Mô hình | Công cụ |
|---|---|---|
| Hành động tất định, cảm biến đủ tốt | lập kế hoạch hình học | tìm kiếm trên đồ thị |
| Hành động **có nhiễu** nhưng quan sát đầy đủ | **MDP** | value iteration / policy iteration |
| Hành động **có nhiễu** và **quan sát một phần** | **POMDP** | belief-state value iteration |

> Chuyển sang skill `solve-markov-decision-process` khi chọn MDP/POMDP.

## Bước 4 — Lập kế hoạch

1. Dựng đồ thị/không gian tìm kiếm từ Bước 2.
2. Chạy tìm kiếm (A\*/UCS) cho trường hợp tất định.
3. Với MDP/POMDP: giải để lấy **policy** thay vì đường đi.
4. Kiểm tra: kế hoạch có **khả thi động học** không.

## Bước 5 — Thiết kế điều khiển

1. Chọn bộ điều khiển bám theo đường đi/quỹ đạo.
2. Kiểm tra **giới hạn động lực** (tốc độ, gia tốc, mô-men).
3. Thêm vòng **giám sát thực thi** — phát hiện lệch kế hoạch.

## Bước 6 — Chọn kiến trúc phần mềm

| Kiến trúc | Đặc điểm | Khi nào |
|---|---|---|
| **Reactive** | phản ứng trực tiếp cảm biến → hành động | môi trường động, yêu cầu thời gian thực |
| **Deliberative** | lập kế hoạch rồi thực thi | môi trường tĩnh, nhiệm vụ phức tạp |
| **Hybrid** | lớp phản xạ bọc ngoài lớp lập kế hoạch | phổ biến nhất |

## Bước 7 — Đánh giá

| Độ đo | Cách tính |
|---|---|
| Tỷ lệ thành công | % lần tới đích an toàn |
| Độ dài đường đi | so với đường tối ưu |
| Thời gian lập kế hoạch | ms |
| Số lần phải lập lại | do lệch/không chắc |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Phải dựng **không gian cấu hình**, không lập kế hoạch trong không gian làm việc | Ch.25 |
| 2 | Vật cản phải ánh xạ sang **vùng cấm** trong không gian cấu hình | Ch.25 |
| 3 | Nếu hành động có nhiễu → **không** dùng lập kế hoạch hình học thuần | Ch.25 |
| 4 | POMDP cần **belief state**, không chỉ trạng thái | Ch.25 |
| 5 | Kiến trúc phải tương thích **ràng buộc thời gian thực** | Ch.25 |
| 6 | Kế hoạch phải **khả thi động học** — không chỉ hình học | Ch.25 |

# Ví dụ (input → output)

**Input:** Robot di động 2 bánh vi sai trong hành lang có người đi lại; cảm biến có nhiễu; cần giao hàng.

**Output:**

| Trường | Nội dung |
|---|---|
| Không gian cấu hình | $(x, y, \theta)$ — 3 chiều |
| Phân rã | **cell decomposition** trên lưới $(x,y)$, giữ $\theta$ rời rạc hoá |
| Bất định | người đi lại → hành động có nhiễu, quan sát một phần → **POMDP** |
| Công cụ | belief-state value iteration (hoặc MDP nếu giả định quan sát đầy đủ) |
| Kiến trúc | **hybrid**: lớp reactive tránh người + lớp deliberative lập đường |
| Đánh giá | tỷ lệ giao thành công, số lần phải lập lại |

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Lập kế hoạch trong không gian làm việc, bỏ qua xoay | Dựng không gian cấu hình đầy đủ |
| 2 | Dùng A\* cho môi trường có nhiễu | Chuyển MDP/POMDP |
| 3 | Bỏ qua giới hạn động lực | Kiểm tra tốc độ/gia tốc |
| 4 | Chọn reactive cho nhiệm vụ cần nhìn xa | Dùng hybrid |
| 5 | Không có giám sát thực thi | Thêm execution monitoring |
| 6 | Không ghi độ bất định vị trí | Luôn kèm |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Không gian cấu hình được định nghĩa tường minh (số chiều, biến).
- [ ] Phương pháp phân rã được chọn kèm lý do.
- [ ] Mức xử lý bất định (deterministic/MDP/POMDP) được biện luận.
- [ ] Kế hoạch kiểm được tính khả thi động học.
- [ ] Kiến trúc phần mềm được chọn kèm lý do.
- [ ] Có bộ độ đo đánh giá.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/25_robotics.md`](../../knowledge_base/topics/25_robotics.md)
- [`../../knowledge_base/topics/12_planning_real_world.md`](../../knowledge_base/topics/12_planning_real_world.md)
- [`../../knowledge_base/topics/17_making_complex_decisions.md`](../../knowledge_base/topics/17_making_complex_decisions.md)
- [`../../knowledge_base/topics/24_perception.md`](../../knowledge_base/topics/24_perception.md)

# Nguồn gốc (Provenance)

- AIMA 2nd ed., Ch.25 "Robotics" (PDF 930–975).
