---
name: build-nlp-pipeline
description: Xây một pipeline xử lý ngôn ngữ từ văn bản thô tới hiểu nghĩa — định nghĩa văn phạm, phân tích cú pháp, biểu diễn ngữ nghĩa, xử lý nhập nhằng, và thêm mô hình ngôn ngữ xác suất khi cần. Kích hoạt khi cần phân tích câu, xây chatbot/hệ hỏi đáp, hoặc xử lý văn bản có cấu trúc.
---

# Mục tiêu (Objective)

Từ một tập văn bản, tạo ra pipeline **có thể kiểm chứng** gồm: văn phạm hình thức cho ngôn ngữ con cần xử lý, bộ phân tích cú pháp, ánh xạ sang biểu diễn ngữ nghĩa, và (tuỳ chọn) mô hình xác suất để xử lý nhập nhằng.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cần **hiểu cấu trúc** câu (không chỉ đếm từ).
- Cần ánh xạ câu sang **dạng logic/hành động** (mệnh lệnh, câu hỏi, khẳng định).
- Cần xử lý **nhập nhằng** cú pháp/ngữ nghĩa.

**KHÔNG dùng khi:**
- Chỉ cần phân loại văn bản (spam/không spam) → dùng học máy trực tiếp.
- Chỉ cần tìm kiếm từ khoá → dùng IR (TF-IDF), không cần cú pháp.
- Ngôn ngữ đích không có văn phạm ổn định (chat, teencode) → cần tiền xử lý khác.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Tập câu/văn bản mẫu | ✔ | để suy ra văn phạm |
| 2 | Từ điển (lexicon) | ✔ | từ + loại từ |
| 3 | Tập hành động/ý định cần nhận | ✔ | để định nghĩa ngữ nghĩa |
| 4 | Mức độ nhập nhằng chấp nhận | ✖ | quyết định có cần PCFG |
| 5 | Ngân sách tính toán | ✖ | chọn chart parser hay đơn giản hơn |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Xác định ngôn ngữ con cần xử lý

1. Thu thập ≥ 100 câu mẫu thực tế.
2. Liệt kê **các loại câu** cần xử lý (mệnh lệnh, câu hỏi yes/no, câu hỏi wh-, khẳng định).
3. **Loại bỏ** loại câu không cần — văn phạm càng nhỏ càng tốt.

## Bước 2 — Viết từ điển

1. Với mỗi từ, ghi **loại từ** (noun, verb, adjective, determiner, preposition, …).
2. Ghi **giá trị ngữ nghĩa** nếu có (ví dụ `SinhVien(x)`).
3. Với từ đa nghĩa → ghi nhiều mục.

## Bước 3 — Viết văn phạm BNF

Theo **4 thành phần** của nguồn (AIMA App. B, tr.1013):

1. **Terminal symbols** — các từ/ký hiệu.
2. **Nonterminal symbols** — các cụm (NounPhrase, VerbPhrase, Sentence…).
3. **Start symbol** — `Sentence` (hoặc `Query`).
4. **Rewrite rules** dạng `LHS → RHS`; dùng `|` cho phương án.

**Ví dụ tối thiểu:**
```text
Sentence   → NounPhrase VerbPhrase
NounPhrase → Determiner Noun | Noun
VerbPhrase → Verb NounPhrase | Verb
```

> Nguồn cũng nêu **ký pháp khác nhau giữa các sách**: `⟨Digit⟩`, `'word'`, `::=` — phải kiểm tra khi đọc tài liệu khác.

## Bước 4 — Phân tích cú pháp

1. Chọn bộ phân tích: **top-down** (đơn giản, dễ viết) hay **chart parser** (xử lý nhập nhằng, không lặp lại).
2. Chạy trên tập câu mẫu, ghi lại:
   - số câu **phân tích được**,
   - số câu **không phân tích được** (→ thiếu luật),
   - số câu có **nhiều cây** (nhập nhằng).
3. Bổ sung luật cho các câu thất bại.

## Bước 5 — Gán ngữ nghĩa

1. Với mỗi luật văn phạm, viết **luật ngữ nghĩa** tương ứng (compositional semantics).
2. Kiểm tra: ngữ nghĩa của câu **phải ghép được** từ ngữ nghĩa các thành phần.
3. Với câu mệnh lệnh → ánh xạ sang **hành động**.

## Bước 6 — Xử lý nhập nhằng

| Loại nhập nhằng | Cách xử lý |
|---|---|
| Cú pháp (một câu nhiều cây) | **PCFG** với xác suất cho từng luật; chọn cây có xác suất cao nhất |
| Từ vựng (một từ nhiều loại) | xác suất theo ngữ cảnh (n-gram) |
| Ngữ nghĩa (một câu nhiều nghĩa) | kiểm tra tính nhất quán với KB |

## Bước 7 — Thêm mô hình ngôn ngữ (nếu cần)

1. Xây mô hình **n-gram** trên corpus; làm mịn (**smoothing**) để tránh xác suất 0.
2. Dùng để **xếp hạng** các ứng viên phân tích/ dịch.
3. Đo **perplexity** trên tập kiểm tra.

## Bước 8 — Đánh giá

| Độ đo | Cách tính |
|---|---|
| **Coverage** | % câu phân tích được |
| **Precision của ngữ nghĩa** | % câu gán đúng hành động (đối chiếu thủ công) |
| **Ambiguity rate** | % câu có > 1 cây |
| **Perplexity** (nếu có LM) | trên tập test |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Văn phạm phải có **đủ 4 thành phần** BNF | App. B, tr.1013 |
| 2 | Ngữ nghĩa phải **compositional** | Ch.22 semantic interpretation |
| 3 | Không được bỏ qua nhập nhằng — phải **đo** tỷ lệ | Ch.22 |
| 4 | Nếu dùng PCFG, xác suất các luật phải **cộng lại hợp lý** | Ch.23 |
| 5 | Smoothing bắt buộc khi dùng n-gram | Ch.23 |
| 6 | Không dùng văn phạm quá rộng — mỗi luật thêm vào làm tăng nhập nhằng | thiết kế |

# Ví dụ (input → output)

**Input:** "Đặt vé tàu từ Hà Nội đến Đà Nẵng ngày mai."

**Output (các tầng):**

| Tầng | Kết quả |
|---|---|
| Từ điển | Đặt = Verb; vé = Noun; tàu = Noun; từ = Prep; Hà Nội = ProperNoun; đến = Prep; Đà Nẵng = ProperNoun; ngày mai = TimeExpr |
| Cú pháp | `Sentence → VerbPhrase`; `VerbPhrase → Verb NounPhrase TimeExpr`; `NounPhrase → NP PP PP` |
| Ngữ nghĩa | `DatVe(From=HaNoi, To=DaNang, Date=tomorrow)` |
| Hành động | `BOOK_TRAIN(origin=HaNoi, destination=DaNang, date=+1d)` |

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Văn phạm quá rộng → cây bùng nổ | Thu hẹp ngôn ngữ con |
| 2 | Không có lexicon đầy đủ → nhiều câu fail | Bổ sung từ điển từ câu thất bại |
| 3 | Ngữ nghĩa gán rời rạc, không ghép được | Viết luật ngữ nghĩa theo luật cú pháp |
| 4 | n-gram không smoothing → xác suất 0 | Dùng Laplace/backoff |
| 5 | Đánh giá bằng vài câu mẫu | Đo coverage + precision trên tập test |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Văn phạm có đủ 4 thành phần BNF và ghi rõ start symbol.
- [ ] Coverage ≥ 80% trên tập câu mẫu (hoặc ghi rõ lý do thấp hơn).
- [ ] Có ít nhất một câu ví dụ **đi hết** pipeline từ văn bản đến hành động.
- [ ] Tỷ lệ nhập nhằng được **đo**, không chỉ nêu định tính.
- [ ] Nếu dùng n-gram: có smoothing và perplexity.
- [ ] Mọi phần chưa hỗ trợ được liệt kê rõ.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/22_communication.md`](../../knowledge_base/topics/22_communication.md)
- [`../../knowledge_base/topics/23_probabilistic_language_processing.md`](../../knowledge_base/topics/23_probabilistic_language_processing.md)
- [`../../knowledge_base/topics/29_appendix_b_notation.md`](../../knowledge_base/topics/29_appendix_b_notation.md) — BNF

# Nguồn gốc (Provenance)

- AIMA 2nd ed., Ch.22 (PDF 819–862), Ch.23 (PDF 863–891), App. B.1 (PDF 1013).
