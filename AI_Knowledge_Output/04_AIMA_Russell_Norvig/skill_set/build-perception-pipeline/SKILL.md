---
name: build-perception-pipeline
description: Xây pipeline thị giác máy tính từ ảnh thô tới nhận diện đối tượng và tái dựng thế giới 3D — tiền xử lý ảnh, trích thông tin độ sâu (stereo, motion, shading, texture), nhận dạng đối tượng. Kích hoạt khi cần thiết kế hệ nhận thức cho robot, khi cần chọn phương pháp lấy độ sâu, hoặc khi cần đánh giá một pipeline thị giác.
---

# Mục tiêu (Objective)

Từ yêu cầu của một hệ nhận thức (robot, kiểm tra chất lượng, AR…), chọn **đúng chuỗi xử lý ảnh** và **đúng nguồn thông tin 3D**, rồi xác định đầu ra (vị trí, nhãn, mô hình 3D) và cách kiểm chứng.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cần robot "nhìn" để hành động.
- Cần biết vật ở đâu, là gì, cách nó đứng trong không gian.
- Cần đánh giá vì sao một pipeline thị giác thất bại.

**KHÔNG dùng khi:**
- Chỉ cần **phân loại ảnh** (có/không có lỗi) → dùng học máy trực tiếp, không cần 3D.
- Không có ràng buộc thời gian thực và dữ liệu đã có nhãn 3D → dùng học sâu trực tiếp `[ngoài phạm vi sách]`.
- Cần điều khiển chuyển động → thêm skill robot motion planning.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Loại cảm biến (camera đơn, stereo, depth) | ✔ | quyết định nguồn độ sâu |
| 2 | Điều kiện ánh sáng / bề mặt | ✔ | quyết định shading/texture có dùng được không |
| 3 | Đầu ra cần (vị trí 2D, 3D, nhãn, mô hình) | ✔ | |
| 4 | Ngân sách thời gian mỗi khung hình | ✔ | |
| 5 | Có mô hình hình học của vật không | ✖ | model-based vs appearance-based |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Xác định đầu ra cần thiết

| Đầu ra | Đủ cho |
|---|---|
| Vị trí 2D (bounding box) | đếm, theo dõi đơn giản |
| **Vị trí 3D** | gắp, tránh vật cản |
| **Mô hình 3D** | lập kế hoạch chuyển động |

## Bước 2 — Chọn nguồn thông tin 3D

| Nguồn | Khi nào dùng | Hạn chế |
|---|---|---|
| **Stereo** (hai camera) | có hai ảnh cùng cảnh, baseline biết trước | cần texture; vùng trơn → không khớp được |
| **Motion** (nhiều khung) | camera hoặc vật chuyển động | cần chuyển động; vật đứng yên → không dùng được |
| **Shape from shading** | bề mặt trơn, ánh sáng biết trước | giả định về phản xạ |
| **Shape from texture** | bề mặt có texture đều | cần texture |
| **Cảm biến depth trực tiếp** (nếu có) | cần độ sâu tin cậy | `[KHÔNG RÕ: sách 2nd ed. tập trung vào phương pháp quang học]` |

> Nguồn (Ch.24) trình bày **stereo, motion, shape from shading/texture** là các cách **extracting 3D information** từ ảnh.

## Bước 3 — Tiền xử lý ảnh

1. Hiệu chỉnh méo ống kính (calibration).
2. Lọc nhiễu, tăng tương phản.
3. Phát hiện biên / vùng.
4. Trích **đặc trưng** (feature) để khớp.

## Bước 4 — Trích độ sâu

1. Chọn phương pháp từ Bước 2.
2. Tính **disparity** (stereo) hoặc **optical flow** (motion).
3. Chuyển sang **toạ độ 3D** dùng thông số camera.
4. Kiểm tra: điểm 3D có nằm trong **vùng làm việc** không.

## Bước 5 — Nhận dạng đối tượng

1. Chọn cách: **model-based** (có mô hình hình học) hay **appearance-based** (học từ ảnh mẫu).
2. Với mỗi ứng viên: trích đặc trưng → so khớp → gán nhãn + tư thế (pose).
3. Xử lý **che khuất** (occlusion) — nếu bị che, không kết luận.

## Bước 6 — Tái dựng thế giới 3D

1. Ghép các điểm 3D thành **bề mặt** / **vật**.
2. Đặt vào **hệ toạ độ chung** của robot.
3. Ghi lại **độ bất định** của mỗi vị trí.

## Bước 7 — Đánh giá

| Độ đo | Cách tính |
|---|---|
| Sai số vị trí | khoảng cách Euclidean tới ground truth |
| Tỷ lệ nhận dạng đúng | precision/recall theo lớp |
| Thời gian mỗi khung | ms |
| Tỷ lệ khung bị mất dấu | % |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | **Phải hiệu chỉnh camera** trước khi tính 3D | Ch.24 |
| 2 | Stereo **cần texture** — vùng trơn cho kết quả rỗng | Ch.24 |
| 3 | Shading **cần giả định phản xạ** — nêu rõ giả định | Ch.24 |
| 4 | Khi bị che khuất, **không** kết luận vị trí | Ch.24 |
| 5 | Mọi kết quả 3D phải kèm **độ bất định** | thực hành |
| 6 | Không dùng kiến trúc học sâu ngoài sách mà không ghi chú | yêu cầu "không bịa" |

# Ví dụ (input → output)

**Input:** Robot gắp hàng trong kho, camera stereo, ánh sáng huỳnh quang đều, hàng hộp các-tông.

**Output:**

| Tầng | Lựa chọn | Lý do |
|---|---|---|
| Đầu ra | vị trí 3D + tư thế hộp | cần để gắp |
| Nguồn 3D | **stereo** | hai camera có sẵn, hộp có texture nhãn |
| Tiền xử lý | hiệu chỉnh, lọc, phát hiện biên | chuẩn |
| Độ sâu | disparity → 3D | — |
| Nhận dạng | **model-based** (mô hình hộp chữ nhật) | biết trước hình dạng |
| Rủi ro | hộp trơn không nhãn → stereo thất bại | dùng thêm motion hoặc chiếu sáng có cấu trúc `[ngoài sách]` |

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Dùng stereo cho bề mặt trơn | Đổi sang motion/shading hoặc thêm texture nhân tạo |
| 2 | Không hiệu chỉnh camera | Hiệu chỉnh trước mọi phép tính 3D |
| 3 | Bỏ qua che khuất | Phát hiện occlusion, không kết luận |
| 4 | Không ghi độ bất định | Luôn xuất kèm |
| 5 | Đánh giá bằng ảnh đẹp | Đo trên tập có ground truth |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Nêu rõ đầu ra (2D/3D/pose) và lý do.
- [ ] Nêu rõ nguồn độ sâu + hạn chế của nó.
- [ ] Có bước hiệu chỉnh camera.
- [ ] Có xử lý che khuất.
- [ ] Mọi vị trí 3D có độ bất định.
- [ ] Có số liệu đánh giá (sai số, thời gian).

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/24_perception.md`](../../knowledge_base/topics/24_perception.md)
- [`../../knowledge_base/topics/25_robotics.md`](../../knowledge_base/topics/25_robotics.md)

# Nguồn gốc (Provenance)

- AIMA 2nd ed., Ch.24 "Perception" (PDF 892–929).
