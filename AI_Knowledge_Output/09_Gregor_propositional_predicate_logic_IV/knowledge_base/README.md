---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, 22 pages
topics: [README, scope, conventions, structure, source statistics, known limits]
last_processed: 2026-12-10
---

# Knowledge Base — Propositional and Predicate Logic IV (Petr Gregor, KTIML MFF UK, WS 2026/2027)

## Mục tiêu (Goal)

Chuyển toàn bộ nội dung 22 slide của bài giảng **"Propositional and Predicate Logic — IV"** (bài 4 trong chuỗi của Petr Gregor, KTIML MFF UK, WS 2026/2027) thành một knowledge base tự đủ: người đọc hoặc AI agent **không cần mở lại PDF** vẫn trả lời được mọi câu hỏi về nội dung nguồn — từ định nghĩa Horn clause, thuật toán Horn-SAT, DPLL, cho tới định nghĩa tableau, chứng minh tableau, dựng bảng có hệ thống, và hai định lý soundness / completeness.

## Phạm vi (Scope)

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Toàn bộ 22/22 trang có lớp văn bản: 4 định nghĩa Horn, thuật toán Horn-SAT, DPLL, khái niệm chứng minh hình thức, 12 atomic tableau, định nghĩa tableau, chứng minh tableau, systematic tableau, soundness, completeness | Kiến thức không có trong 22 slide: chuyển CNF, luật resolution, compactness, Herbrand, Skolem, tableau cho logic vị từ |
| Nguyên văn mọi định nghĩa, định lý, bổ đề, hệ quả, thuật toán (kèm số trang) | Định nghĩa hình thức của `theory`, của `T |= φ`, của `⊢` cho các hệ khác — thuộc các bài trước trong chuỗi |
| Bảng đối chiếu trang PDF ↔ nội dung cho từng topic | Sửa lỗi in của bản gốc (chỉ ghi nhận, không "chuẩn hoá" âm thầm) |

## Cách dùng (How to use)

| Bạn cần | Đọc file |
|---|---|
| Hiểu Horn-SAT, unit propagation | [`topics/01_satisfiability-horn-sat.md`](topics/01_satisfiability-horn-sat.md) |
| Hiểu DPLL, pure literal, branching | [`topics/02_satisfiability-dpll-algorithm.md`](topics/02_satisfiability-dpll-algorithm.md) |
| Hiểu "chứng minh hình thức" là gì, sound/complete nghĩa là gì | [`topics/03_formal-proof-systems.md`](topics/03_formal-proof-systems.md) |
| Dựng tableau: entry, 12 atomic tableau, định nghĩa tableau | [`topics/04_tableau-method-tableaux-and-atomic-tableaux.md`](topics/04_tableau-method-tableaux-and-atomic-tableaux.md) |
| Viết chứng minh tableau, dựng bảng có hệ thống, hiểu vì sao chứng minh hữu hạn | [`topics/05_tableau-proofs-and-systematic-tableaux.md`](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| Chứng minh `T ⊢ φ ⇒ T |= φ` và `T |= φ ⇒ T ⊢ φ`; lấy phản ví dụ từ nhánh không mâu thuẫn | [`topics/06_soundness-and-completeness.md`](topics/06_soundness-and-completeness.md) |
| Tra một thuật ngữ | [`glossary.md`](glossary.md) |
| Tra một con số, một trang, một chuỗi ký hiệu | [`facts_and_data.md`](facts_and_data.md) |
| Câu hỏi nhanh (có/không, "có phải…?") | [`faq.md`](faq.md) |
| Biết chỗ nào nguồn mờ / lỗi trích xuất | [`_analysis_notes.md`](_analysis_notes.md) |
| Mục lục toàn bộ + chỉ mục khái niệm | [`index.md`](index.md) |
| Biết tệp nguồn đã xử lý | [`_inventory.md`](_inventory.md) |
| Làm theo quy trình | [`../skill_set/README.md`](../skill_set/README.md) |

## Cấu trúc (Structure)

```text
knowledge_base/
├── README.md                    ← file này
├── index.md                     ← mục lục + chỉ mục khái niệm
├── glossary.md                  ← 39 thuật ngữ + 6 ký hiệu
├── facts_and_data.md            ← số liệu, bảng trang, chuỗi nguyên văn
├── faq.md                       ← 22 câu hỏi đáp suy ra từ nguồn
├── _analysis_notes.md           ← phân tích nguồn, điểm mờ, quyết định biên soạn
├── _inventory.md                ← kiểm kê nguồn (có sẵn)
├── references.md                ← xác nhận nguồn không có danh mục tham khảo riêng
├── topics/
│   ├── 01_satisfiability-horn-sat.md
│   ├── 02_satisfiability-dpll-algorithm.md
│   ├── 03_formal-proof-systems.md
│   ├── 04_tableau-method-tableaux-and-atomic-tableaux.md
│   ├── 05_tableau-proofs-and-systematic-tableaux.md
│   └── 06_soundness-and-completeness.md
└── raw/
    └── pdf/gregor_logic_IV.md   ← toàn văn 22 trang, marker `## [trang N]`
```

## Quy ước (Conventions)

1. **Ngôn ngữ:** nội dung chuyên môn giữ **tiếng Anh** (ngôn ngữ nguồn); tiêu đề khung song ngữ; ghi chú biên soạn và phần Provenance bằng tiếng Việt.
2. **Truy vết:** mọi khẳng định có `(p. N)` / `(trang N)` trỏ tới trang PDF (1-based) của `raw/pdf/gregor_logic_IV.md`. Số dòng của bản trích xuất được ghi trong mục Provenance của từng topic.
3. **Ký hiệu:** giữ nguyên ký hiệu của slide — `¬`, `∧`, `∨`, `→`, `↔`, `⊢`, `|=`, `⊗`, `τ`, `φ`, `ψ` — không diễn giải thay.
4. **Không bịa:** thông tin ngoài nguồn luôn được đánh dấu rõ; điểm mờ dùng `[KHÔNG RÕ: lý do]`.
5. **Front-matter:** mọi tệp có `source`, `topics`, `last_processed: 2026-12-10`.
6. **Định nghĩa & định lý:** chép nguyên văn (hoặc sát nguyên văn) và **không lược bỏ điều kiện**, kể cả khi bản gốc in sai.

## Thống kê nguồn

| Đại lượng | Giá trị |
|---|---|
| Số tệp nguồn | 1 PDF (`VPL04.pdf`, 363.777 byte) |
| Số trang | **22** (22/22 có lớp văn bản) |
| Ký tự trích xuất | 15.768 |
| Số mục lớn của bài | 4 (Satisfiability; Proof systems; Tableau method; Soundness and completeness) + trang tiêu đề |
| Số khối định nghĩa hình thức chép nguyên văn trong KB | 12 |
| Số định lý / mệnh đề / bổ đề / hệ quả | 9 (2 Proposition, 2 Lemma, 2 Theorem, 2 Corollary, 1 Observation) |
| Số thuật toán | 2 (Horn-SAT 3 bước; DPLL 5 bước) |
| Số atomic tableau | 12 schema |
| Số tệp KB | 12 (6 tệp gốc + 6 topic) + `_inventory.md` |
| Điểm `[KHÔNG RÕ]` trong topics | 12 (8 chủ đề mờ, liệt kê ở `_analysis_notes.md` §5) |

## Giới hạn đã biết (Known limits)

1. Nguồn là **slide bài giảng**, không phải giáo trình: nhiều khái niệm được dùng mà không định nghĩa trong bài (`theory`, `T |= φ`, `⊢`), vì chúng thuộc các bài trước của chuỗi. KB ghi nhận chứ không tự bổ sung.
2. Một số **công thức bị lỗi trích xuất** (mất dấu phủ định, mất chỉ số dưới, mất bố cục hai cột) — xem `_analysis_notes.md` §3. Những chỗ này được đánh dấu `[KHÔNG RÕ]`, **không** được "sửa" im lặng.
3. **Không có** trong nguồn: chuyển CNF, resolution, compactness, Herbrand, mô hình Herbrand, tableau cho logic vị từ. Bất kỳ nội dung nào như vậy gắn với nguồn này là bịa.
4. Hai hình tableau ở trang 7/11 chỉ đọc được một phần; mô tả trong KB dựa trên văn xuôi p. 8 và được đánh dấu tương ứng (`_analysis_notes.md` §5.4).
