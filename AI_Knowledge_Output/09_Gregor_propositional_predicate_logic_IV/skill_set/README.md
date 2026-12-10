---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, 22 pages
topics: [skill set, README, danh sách kỹ năng, điều kiện tiên quyết]
last_processed: 2026-12-10
---

# Skill Set — Propositional and Predicate Logic IV

Bộ **3 kỹ năng** mà một AI agent có thể thực thi dựa **hoàn toàn** trên 22 slide của nguồn 09. Mỗi skill có đúng **11 heading** cố định và chỉ dùng các quy trình **có thật** trong nguồn.

## Danh sách kỹ năng

| # | Skill | Làm được gì | Trang nguồn | Khi nào dùng |
|---|---|---|---|---|
| 1 | [`decide-sat-by-unit-propagation`](decide-sat-by-unit-propagation/SKILL.md) | Quyết định SAT/UNSAT bằng Horn-SAT 3 bước hoặc DPLL 5 bước; trả về verdict + assignment toàn phần | 2–4 | Cần biết một tập mệnh đề có thoả được không, cần giải thích vì sao, cần đối chiếu solver |
| 2 | [`build-tableau-proof`](build-tableau-proof/SKILL.md) | Dựng tableau proof (`T ⊢ φ`), refutation (`T ⊢ ¬φ`), hoặc finished tableau có nhánh phản ví dụ | 6–18 | Cần **chứng minh** hình thức, cần bác bỏ, cần tìm phản ví dụ có hệ thống |
| 3 | [`use-soundness-and-completeness`](use-soundness-and-completeness/SKILL.md) | Áp hai định lý để đổi giữa `⊢` và `|=`, trích countermodel từ nhánh không mâu thuẫn, kiểm tra một chứng minh/phản ví dụ được báo cáo | 19–22 | Cần kết luận valid/invalid, provable/unprovable, hoặc cần model của T làm φ sai |

## Chọn skill nào?

```text
Cần LÀM GÌ?
├── Biết SAT / UNSAT, hoặc cần một model          → 1. decide-sat-by-unit-propagation
├── Cần chứng minh hình thức `T ⊢ φ`              → 2. build-tableau-proof
├── Cần bác bỏ `T ⊢ ¬φ`                            → 2. build-tableau-proof
├── Cần biết φ có valid trong T không             → 2 (dựng) + 3 (kết luận soundness)
├── Cần phản ví dụ cho φ                           → 2 (finished tableau) + 3 (đọc v)
└── Cần kiểm tra một chứng minh/phản ví dụ đã có  → 3. use-soundness-and-completeness
```

## Quan hệ phụ thuộc

```text
1. decide-sat-by-unit-propagation      (độc lập; chỉ dùng p. 2–4)

2. build-tableau-proof                 (dùng p. 6–18)
        │
        └──▶ 3. use-soundness-and-completeness   (dùng p. 19–22, và cần output của 2)
```

Skill 3 **cần** một finished/contradictory tableau do skill 2 tạo ra; skill 1 độc lập với cả hai (khác hệ: thuật toán quyết định vs hệ chứng minh).

## Điều kiện tiên quyết chung

| Điều kiện | Vì sao | Trang |
|---|---|---|
| Hiểu literal, clause, clause form | cả ba skill đều thao tác trên literal/mệnh đề | 2, 4 |
| Phân biệt **quyết định SAT** với **chứng minh** | skill 1 và skill 2 trả lời hai câu hỏi khác nhau | 4, 5 |
| Hiểu `T` là tập axiom, `T = ∅` là trường hợp riêng | mọi định nghĩa proof/valid đều tương đối với T | 10, 13 |
| Biết ký hiệu `⊢`, `|=`, `⊗` | không có chúng thì không đọc được kết luận | 5, 8, 20, 22 |
| Chấp nhận rằng `|=` **không** được định nghĩa trong bài | tránh bịa định nghĩa | 20, 22 |

## Cảnh báo chung

1. **Không skill nào** trong bộ này bao phủ resolution, compactness, Herbrand, chuyển CNF — các chủ đề đó **không có** trong 22 slide (xem [`_skill_coverage.md`](_skill_coverage.md) §4).
2. **Không skill nào** cung cấp heuristic chọn biến cho DPLL hay branching heuristic: nguồn chỉ nói chiến lược chọn là tự do (p. 4). Mọi tuyên bố "nhanh/chậm" phải gắn với một thứ tự biến cụ thể.
3. **Không skill nào** bảo đảm hiệu năng: nguồn chỉ có "quadratic/linear" cho Horn-SAT (p. 3) và "exponential" cho DPLL (p. 4).
4. **Tableau trong nguồn là tableau mệnh đề.** Không có lượng từ, không có Herbrand. Nếu bài toán có lượng từ, cả ba skill đều ngoài phạm vi (p. 12 chỉ nhắc "predicate tableau method" như nội dung sau).
5. **Hai chỗ mờ phải đọc đúng**: bước (1) Horn-SAT và định nghĩa pure literal đều mất dấu phủ định trong bản trích xuất — xem `_analysis_notes.md` §5.1–5.2 trước khi trích dẫn.
6. **Mọi kết luận phải kèm trang.** Các trang then chốt: p. 2 (định nghĩa Horn), p. 4 (DPLL), p. 9 (12 schema), p. 13 (proof/refutation), p. 16–18 (systematic + hữu hạn), p. 20/22 (hai định lý).

## Ma trận phủ

Xem [`_skill_coverage.md`](_skill_coverage.md) — ánh xạ từng mục của nguồn (định nghĩa, thuật toán, định lý, ví dụ) → skill tương ứng hoặc KB-only, kèm lý do.

## Liên kết knowledge base

| Cần | Đọc |
|---|---|
| Toàn bộ tri thức nguồn | [`../knowledge_base/README.md`](../knowledge_base/README.md) |
| Mục lục + chỉ mục khái niệm | [`../knowledge_base/index.md`](../knowledge_base/index.md) |
| Định nghĩa & định lý nguyên văn | [`../knowledge_base/topics/`](../knowledge_base/topics/) |
| Điểm mờ, lỗi trích xuất | [`../knowledge_base/_analysis_notes.md`](../knowledge_base/_analysis_notes.md) |
| Bản trích xuất gốc | [`../knowledge_base/raw/pdf/gregor_logic_IV.md`](../knowledge_base/raw/pdf/gregor_logic_IV.md) |
