---
name: bieu-dien-va-chung-minh-logic
description: Chuyển tri thức từ ngôn ngữ tự nhiên sang dạng logic (mệnh đề hoặc vị từ), rồi chọn đúng phương pháp chứng minh — bảng chân trị, suy diễn tự nhiên, phản chứng, forward/backward chaining, resolution — và xác định kết luận có thực sự là hệ quả logic hay không. Kích hoạt khi cần kiểm chứng một lập luận, xây cơ sở tri thức, hoặc giải thích vì sao một suy luận sai.
---

# Mục tiêu (Objective)

Tạo ra (a) một **biểu diễn logic đúng** của tri thức, (b) một **chứng minh hoặc phản ví dụ** cho kết luận, và (c) một **đánh giá về soundness** của lập luận.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cần kiểm tra một lập luận có hợp lệ / đúng đắn không.
- Cần xây cơ sở tri thức (KB) từ luật IF–THEN.
- Cần chứng minh một kết luận theo sau KB.
- Cần phát hiện nguỵ biện (khẳng định hậu thức, phủ định tiền đề).

**KHÔNG dùng khi:**
- Tri thức có **yếu tố bất định** → dùng xác suất/Bayes, không phải logic cổ điển.
- Cần **suy luận theo thời gian** → logic thời gian, ngoài phạm vi nguồn.
- Chỉ cần **tìm nghiệm** SAT → dùng SAT solver (DPLL/CDCL), không cần chứng minh suy diễn.
- Số biến quá lớn (bảng chân trị bất khả thi) → phải dùng resolution/chaining.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Tập phát biểu đã biết (KB) | ✔ | tách thành **facts** và **rules** |
| 2 | Kết luận cần kiểm tra $\alpha$ | ✔ | |
| 3 | Cần logic mệnh đề hay vị từ | ✔ | có đối tượng/quan hệ → FOL |
| 4 | KB có dạng Horn không | ✖ | quyết định chaining vs resolution |
| 5 | Ngân sách (số biến) | ✖ | quyết định bảng chân trị có khả thi |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Phân loại KB

1. Tách **Facts** (sự kiện) và **Rules** (luật).
2. Xác định có cần **đối tượng/quan hệ/lượng từ** không:
   - **Không** → logic mệnh đề.
   - **Có** → FOL.
3. Kiểm tra rules có dạng **Horn** ($P_1 \wedge \dots \wedge P_n \to Q$) không. Nếu có → forward/backward chaining khả thi.

## Bước 2 — Biểu diễn hình thức

1. Gán ký hiệu cho mọi biến mệnh đề / vị từ.
2. Viết mỗi phát biểu thành công thức.
3. **Kiểm tra miền lượng hoá** (với $\forall$): "Phải chỉ rõ **miền lượng hoá (domain)**".
4. Dùng đúng quy ước của nguồn:
   - $\forall$ "**thường kết hợp với $\to$** để giới hạn đối tượng" — ví dụ $\forall x (Human(x) \to Mortal(x))$.
   - $\exists$ "**thường kết hợp với $\wedge$** để gom điều kiện" — ví dụ $\exists x (Student(x) \wedge LikesAI(x))$.
5. **Không hoán đổi tuỳ ý $\forall$ và $\exists$**.

## Bước 3 — Chọn phương pháp chứng minh

| Điều kiện | Phương pháp | Ghi chú |
|---|---|---|
| Ít biến (≤ ~4), cần chắc chắn | **Bảng chân lý** | liệt kê mọi dòng, lọc dòng KB đúng, kiểm kết luận |
| Có chuỗi suy luận tự nhiên | **Suy diễn tự nhiên** | Modus Ponens, Modus Tollens, tam đoạn luận, De Morgan |
| Muốn tìm phản ví dụ nhanh | **Phản chứng** | giả sử tiền đề đúng + kết luận sai |
| KB toàn Horn, cần khám phá mọi hệ quả | **Forward chaining** | bottom-up, data-driven |
| KB toàn Horn, có giả thuyết cụ thể | **Backward chaining** | top-down, goal-driven |
| KB tổng quát, cần chứng minh $\alpha$ | **Resolution + phản chứng** | chuyển CNF, phủ định $\alpha$, dẫn tới $\square$ |

## Bước 4a — Bảng chân lý

1. Liệt kê $2^n$ dòng (nguồn: "Nếu có $n$ biến mệnh đề thì có $2^n$ phép gán").
2. **Lọc các dòng mà toàn bộ KB đúng**.
3. Kiểm tra cột kết luận trên **các dòng đó**: tất cả đúng → $KB \models \alpha$; có dòng sai → **phản ví dụ**.

## Bước 4b — Forward chaining

1. Nạp **tất cả facts** vào KB.
2. Lặp: quét mọi luật $A_1 \wedge \dots \wedge A_n \to B$; nếu **mọi vế trái có trong KB** → thêm $B$.
3. Dừng khi **goal xuất hiện** (thành công) hoặc **không luật nào kích hoạt được** (thất bại).

## Bước 4c — Backward chaining

1. Nếu goal **đã có trong facts** → đúng.
2. Nếu chưa → tìm **mọi luật có vế phải trùng goal**.
3. Lấy các tiền đề làm **mục tiêu con**, **đệ quy**.
4. Nếu **một luật** chứng minh được **mọi** mục tiêu con → goal đúng.
5. Nếu **mọi nhánh thất bại** → goal sai.
6. **Bắt buộc:** đánh dấu mục tiêu đã viếng để **tránh lặp vô hạn** (nguồn cảnh báo DFS có thể kẹt nếu tập luật có vòng).

## Bước 4d — Resolution

1. **Chuyển KB sang CNF** (4 bước: khử $\to$ và $\leftrightarrow$; đẩy $\neg$ vào trong; phân phối; rút gọn).
2. **Phủ định kết luận** (thêm $\neg\alpha$).
3. **Resolution** cho tới khi sinh **empty clause** $\square$ → $KB \models \alpha$.

**Quy tắc:** từ $(P \vee A)$ và $(\neg P \vee B)$ suy ra $(A \vee B)$ — gọi là **resolvent**.

## Bước 5 — Kiểm tra soundness của lập luận

Sau khi đã chứng minh hợp lệ (valid), kiểm tra thêm:

1. **Mọi tiền đề có đúng thực tế không?**
2. Nếu **valid + mọi tiền đề đúng** → **sound**.
3. Nếu **valid + có tiền đề sai** → **valid nhưng unsound**.
4. Nếu **invalid** → **unsound** dù tiền đề và kết luận đều đúng.

> Ba ví dụ mẫu của nguồn: (1) cá voi — sound; (2) hành tinh phô mai — valid/unsound; (3) "đường ướt → trời mưa" — invalid/unsound (khẳng định hậu thức).

## Bước 6 — Với FOL: chuẩn hoá trước khi resolution

1. Loại $\leftrightarrow$; loại $\to$.
2. Đẩy $\neg$ vào trong.
3. **Chuẩn hoá tên biến** (standardize apart).
4. **Skolemization** để loại $\exists$: thay biến tồn tại bằng **Skolem constant/function** mới.
5. Bỏ lượng từ $\forall$.
6. Chuyển sang CNF.
7. **Unification** để hợp nhất literal (tìm substitution làm hai biểu thức giống nhau).

## Bước 7 — Xuất kết quả

| Trường | Nội dung |
|---|---|
| KB (dạng hình thức) | … |
| Kết luận $\alpha$ | … |
| Phương pháp | … |
| Kết quả | $KB \models \alpha$ / có phản ví dụ |
| Chứng minh / phản ví dụ | chuỗi bước |
| Soundness | sound / valid-unsound / invalid |
| Giả định | … |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | **Entailment ($\models$) ≠ Inference ($\vdash$)** | SL, tr.5–6 |
| 2 | Soundness cần **cả** valid **và** mọi tiền đề đúng | SL, tr.12 |
| 3 | Không suy ngược từ $Q$ ra $P$ | SL, tr.15, 20 |
| 4 | Không từ $\neg P$ suy ra $\neg Q$ | SL, tr.20 |
| 5 | $\forall$ dùng với $\to$; $\exists$ dùng với $\wedge$ | SL, tr.46 |
| 6 | Không hoán đổi $\forall$ và $\exists$ | SL, tr.46 |
| 7 | Backward chaining phải **đánh dấu mục tiêu đã viếng** | SL, tr.31 |
| 8 | Resolution phải **phủ định kết luận** | SL, tr.36 |
| 9 | Empty clause $\square$ nghĩa là **mâu thuẫn** (đã chứng minh) | SL, tr.18 |
| 10 | Skolemization phải dùng **hằng/hàm mới** | SL, tr.45 |

# Ví dụ (input → output)

**Input:** $KB = \{P \to Q,\ Q \to R,\ P\}$; cần chứng minh $R$.

**Output (Resolution):**

| # | Clause | Nguồn |
|---|---|---|
| 1 | $\neg P \vee Q$ | $P \to Q$ |
| 2 | $\neg Q \vee R$ | $Q \to R$ |
| 3 | $P$ | tiền đề |
| 4 | $\neg R$ | **phủ định kết luận** |

| Bước | Resolution | Kết quả |
|---|---|---|
| 1 | (1) + (3) | $Q$ |
| 2 | (2) + (5) | $R$ |
| 3 | (4) + (6) | $\square$ |

**Kết luận:** $KB \models R$.

**Ví dụ 2 (phát hiện nguỵ biện):** "Nếu trời mưa thì đường ướt. Đường đang ướt. Vậy trời đang mưa."
- Hình thức: $P \to Q$, $Q$ ⊢ $P$.
- **Không hợp lệ** (khẳng định hậu thức). Phản ví dụ: $P = F$, $Q = T$ → cả hai tiền đề đúng, kết luận sai.
- Kết luận: **invalid → unsound**, dù thực tế cả tiền đề và kết luận đều đúng.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Nhầm $\models$ với $\vdash$ | Viết rõ là "hệ quả ngữ nghĩa" hay "quy trình chứng minh" |
| 2 | Kết luận "sound" chỉ vì valid | Kiểm tra thêm tiền đề đúng thực tế |
| 3 | Kết luận "đúng" vì kết quả khớp thực tế | Sai — cần kiểm **cấu trúc** |
| 4 | Chứng minh resolution mà quên phủ định kết luận | Thêm $\neg\alpha$ |
| 5 | KB không phải Horn mà dùng forward chaining | Chuyển resolution |
| 6 | Backward chaining không đánh dấu visited | Thêm visited set |
| 7 | Dùng $\exists$ với $\to$ | Đổi sang $\wedge$ |
| 8 | Hoán đổi $\forall\exists$ | Giữ nguyên thứ tự |
| 9 | Quên chuẩn hoá tên biến trước skolemization | Thêm bước 3 của FOL |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] KB viết đúng cú pháp, tách facts/rules.
- [ ] Phương pháp chứng minh phù hợp với dạng KB.
- [ ] Có chứng minh **hoặc** phản ví dụ cụ thể (không chỉ kết luận).
- [ ] Kết luận về soundness có **cả hai** điều kiện.
- [ ] Không vi phạm 2 nguỵ biện (affirming consequent, denying antecedent).
- [ ] Với FOL: đã skolemize và unify đúng.
- [ ] Backward chaining có visited set.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/08_suy-luan-chac-chan.md`](../../knowledge_base/topics/08_suy-luan-chac-chan.md)
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — entailment, inference, soundness, resolution, Horn, CNF, FOL
- [`../knowledge_base/faq.md`](../../knowledge_base/faq.md) — mục G

# Nguồn gốc (Provenance)

- `05_Suy_luan_chac_chan.pdf` tr.2–47.
