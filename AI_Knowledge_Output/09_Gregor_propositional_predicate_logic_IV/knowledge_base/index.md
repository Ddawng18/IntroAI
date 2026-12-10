---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, 22 pages
topics: [index, mục lục, bảng trang, chỉ mục khái niệm]
last_processed: 2026-12-10
---

# Index — Propositional and Predicate Logic IV

## Mục lục tệp (Files)

| # | Tệp | Nội dung | Trang nguồn |
|---|---|---|---|
| 1 | [`README.md`](README.md) | Mục tiêu, phạm vi, quy ước, thống kê, giới hạn | — |
| 2 | [`index.md`](index.md) | Tệp này: mục lục, bảng trang, chỉ mục khái niệm | — |
| 3 | [`glossary.md`](glossary.md) | 39 thuật ngữ + 6 ký hiệu, kèm trang | 2–22 |
| 4 | [`facts_and_data.md`](facts_and_data.md) | Số liệu, bảng trang, chuỗi nguyên văn quan trọng | 2–22 |
| 5 | [`faq.md`](faq.md) | 22 câu hỏi đáp suy ra từ nguồn | 2–22 |
| 6 | [`_analysis_notes.md`](_analysis_notes.md) | Phân tích nguồn, 8 chủ đề mờ, quyết định biên soạn | — |
| 7 | [`topics/01_satisfiability-horn-sat.md`](topics/01_satisfiability-horn-sat.md) | Horn-SAT, unit propagation, độ phức tạp | 2–3 |
| 8 | [`topics/02_satisfiability-dpll-algorithm.md`](topics/02_satisfiability-dpll-algorithm.md) | DPLL 5 bước, pure literal | 4 |
| 9 | [`topics/03_formal-proof-systems.md`](topics/03_formal-proof-systems.md) | Chứng minh hình thức, sound/complete, 5 hệ tính toán | 5 |
| 10 | [`topics/04_tableau-method-tableaux-and-atomic-tableaux.md`](topics/04_tableau-method-tableaux-and-atomic-tableaux.md) | Entry T/F, 12 atomic tableau, định nghĩa tableau | 6–12 |
| 11 | [`topics/05_tableau-proofs-and-systematic-tableaux.md`](topics/05_tableau-proofs-and-systematic-tableaux.md) | Chứng minh tableau, systematic tableau, tính hữu hạn | 13–18 |
| 12 | [`topics/06_soundness-and-completeness.md`](topics/06_soundness-and-completeness.md) | Soundness, completeness, phản ví dụ | 19–22 |

Ngoài bảng: [`_inventory.md`](_inventory.md) (kiểm kê nguồn), [`references.md`](references.md) (nguồn không có danh mục tham khảo riêng).

## Bảng trang → nội dung (Page map)

| Trang | Nội dung | Tệp |
|---|---|---|
| 1 | Trang tiêu đề: "Propositional and Predicate Logic - IV", Petr Gregor, KTIML MFF UK, WS 2026/2027 | — |
| 2–3 | unit clause / Horn clause / Horn formula / Horn-SAT; thuật toán 3 bước; trace; Observation; Corollary + proof; Note quadratic/linear | [01](topics/01_satisfiability-horn-sat.md) |
| 4 | Pure literal; Algorithm DPLL(φ) 5 bước; Note exponential | [02](topics/02_satisfiability-dpll-algorithm.md) |
| 5 | Formal proof systems; `T ⊢ φ`; sound; complete; 5 hệ tính toán | [03](topics/03_formal-proof-systems.md) |
| 6–8 | Ngôn ngữ countable; 3 "main features"; hai tableau mở đầu (root `F ((¬q ∨ p) → p)`, `F (((p → q) → p) → p)`); giải thích: entry, `⊗`, `⊢ ((p → q) → p) → p`, phản ví dụ `v(p) = v(q) = 0` | [04](topics/04_tableau-method-tableaux-and-atomic-tableaux.md) |
| 9–12 | 12 atomic tableau; finite tableau từ T (i)–(iii); `τ = ∪τn` + Remark; dựng lại hai tableau; convention "không viết lại entry đã mở rộng" | [04](topics/04_tableau-method-tableaux-and-atomic-tableaux.md) |
| 13–15 | reduced / contradictory / finished; tableau proof; refutation; ví dụ B1/B2/B3; `T ⊢ ψ` từ `{φ, φ → ψ}`; finished tableau vô hạn từ `{pn+1 → pn}` | [05](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| 16–18 | Systematic construction 4 bước; Proposition "every systematic tableau is finished" + proof; Proposition tiền tố hữu hạn (König's lemma); Corollary | [05](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| 19–20 | Agreement; Lemma (model ở root ⇒ có nhánh agrees) + proof; Theorem soundness `T ⊢ φ ⇒ T |= φ` + proof | [06](topics/06_soundness-and-completeness.md) |
| 21–22 | Lemma: nhánh không mâu thuẫn ⇒ assignment `v(p) = 1` nếu `Tp`; Theorem completeness `T |= φ ⇒ T ⊢ φ` + proof | [06](topics/06_soundness-and-completeness.md) |

## Chỉ mục khái niệm (Concept index)

| Khái niệm | Xem |
|---|---|
| agreement (entry/branch agrees with v) | [06 §6.1](topics/06_soundness-and-completeness.md) |
| atomic tableau | [04 §4.2](topics/04_tableau-method-tableaux-and-atomic-tableaux.md) |
| branching (DPLL) | [02 §2.2](topics/02_satisfiability-dpll-algorithm.md) |
| branch / finished / contradictory | [05 §5.1](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| calculus (hệ tính toán) | [03 §3.4](topics/03_formal-proof-systems.md) |
| completeness (tính đầy đủ) | [03 §3.3](topics/03_formal-proof-systems.md), [06 §6.4](topics/06_soundness-and-completeness.md) |
| counterexample (phản ví dụ) | [04 §4.1](topics/04_tableau-method-tableaux-and-atomic-tableaux.md), [06 §6.3](topics/06_soundness-and-completeness.md) |
| DPLL | [02](topics/02_satisfiability-dpll-algorithm.md) |
| empty clause / empty formula | [02 §2.2](topics/02_satisfiability-dpll-algorithm.md) |
| entry (T/F) | [04 §4.1](topics/04_tableau-method-tableaux-and-atomic-tableaux.md) |
| glossary (39 thuật ngữ + 6 ký hiệu) | [`glossary.md`](glossary.md) |
| Horn clause / formula / Horn-SAT | [01 §1.1](topics/01_satisfiability-horn-sat.md) |
| König's lemma | [05 §5.3](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| level (mức của node) | [05 §5.3](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| model (mô hình của T) | [06 §6.3](topics/06_soundness-and-completeness.md) |
| proof (chứng minh) | [03 §3.1](topics/03_formal-proof-systems.md), [05 §5.3](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| pure literal | [02 §2.1](topics/02_satisfiability-dpll-algorithm.md) |
| reduced entry | [05 §5.1](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| refutation (bác bỏ) | [05 §5.2](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| soundness (tính đúng) | [03 §3.3](topics/03_formal-proof-systems.md), [06 §6.2](topics/06_soundness-and-completeness.md) |
| systematic tableau | [05 §5.3](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| theory (T) | [03 §3.1](topics/03_formal-proof-systems.md), [06 §6.1](topics/06_soundness-and-completeness.md) |
| `T ⊢ φ` (provable) | [03 §3.1](topics/03_formal-proof-systems.md), [05 §5.2](topics/05_tableau-proofs-and-systematic-tableaux.md) |
| `T |= φ` (valid in T) | [06 §6.2](topics/06_soundness-and-completeness.md) |
| unit clause | [01 §1.1](topics/01_satisfiability-horn-sat.md) |
| unit propagation | [01 §1.2](topics/01_satisfiability-horn-sat.md), [02 §2.2](topics/02_satisfiability-dpll-algorithm.md) |
| `⊗` (đóng nhánh) | [04 §4.1](topics/04_tableau-method-tableaux-and-atomic-tableaux.md) |
| `τ = ∪τn` | [04 §4.3](topics/04_tableau-method-tableaux-and-atomic-tableaux.md) |

> Câu hỏi nhanh: xem [`faq.md`](faq.md) (22 câu). Điểm mờ & lỗi trích xuất: xem [`_analysis_notes.md`](_analysis_notes.md).
