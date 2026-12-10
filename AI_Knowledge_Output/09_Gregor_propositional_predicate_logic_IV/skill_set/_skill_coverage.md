---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, 22 pages
topics: [skill coverage, ma trận phủ, ánh xạ nguồn → skill, khoảng trống]
last_processed: 2026-12-10
---

# Skill Coverage — Propositional and Predicate Logic IV

Ánh xạ **mọi mục** của 22 slide → skill thực thi hoặc KB-only, kèm lý do. Nguyên tắc: một mục chỉ được giao cho skill nếu nguồn **thực sự** mô tả quy trình đủ để thực thi; định nghĩa/định lý thuần khái niệm ở lại KB.

## 1. Cách đọc

| Cột | Nghĩa |
|---|---|
| Trang | trang PDF (1-based) |
| Loại | Định nghĩa / Thuật toán / Định lý / Ví dụ / Khái niệm |
| Phủ bởi | skill nào, mục nào trong skill (KB-only = chỉ tri thức) |

## 2. Ma trận phủ (Coverage matrix)

| Trang | Mục | Loại | Phủ bởi |
|---|---|---|---|
| 1 | Trang tiêu đề (tác giả, đơn vị, học kỳ) | Khái niệm | KB-only — `index.md` bảng trang |
| 2 | unit clause | Định nghĩa | KB-only (topic 01 §1.1); skill 1 dùng ở Bước 0 |
| 2 | Horn clause + dạng `¬p1 ∨ ··· ∨ ¬pn ∨ q ∼ (p1 ∧ ··· ∧ pn) → q` | Định nghĩa | skill 1 — Bước 0 (phân loại Horn) |
| 2 | Horn formula | Định nghĩa | skill 1 — Bước 0 |
| 2 | Horn-SAT | Định nghĩa | skill 1 — toàn bộ nhánh A |
| 2 | Thuật toán Horn-SAT (1)(2)(3) | Thuật toán | skill 1 — nhánh A, Bước A.1–A.3 |
| 2 | "Step (2) is called unit propagation" | Khái niệm | skill 1 — Bước A.2; skill 2 không dùng |
| 3 | Trace unit propagation 3 dòng | Ví dụ | skill 1 — Ví dụ (Horn) |
| 3 | Observation `φl` | Định lý | KB-only (topic 01); skill 1 dùng làm căn cứ bước A.2 |
| 3 | Corollary "algorithm is correct" | Định lý | KB-only; skill 1 trích dẫn để biện minh bước A.3 |
| 3 | Proof của Corollary | Chứng minh | KB-only (topic 01 §1.3) |
| 3 | Note quadratic/linear | Khái niệm | KB-only; skill 1 cảnh báo 3 |
| 4 | pure literal | Định nghĩa | skill 1 — nhánh B, bước B.2 |
| 4 | `Algorithm DPLL(φ)` 5 bước | Thuật toán | skill 1 — nhánh B |
| 4 | Note exponential + "correctness easy to verify" | Khái niệm | KB-only; skill 1 cảnh báo 3, 6 |
| 5 | Formal proof system (proof hữu hạn, `T ⊢ φ`, tìm được bằng thuật toán) | Định nghĩa | KB-only (topic 03); skill 2 dùng khái niệm `⊢`, skill 3 dùng `⊢`/`|=` |
| 5 | sound | Định nghĩa | skill 3 — Bước 2 |
| 5 | complete | Định nghĩa | skill 3 — Bước 3 |
| 5 | 5 hệ tính toán (tableaux, resolution, Hilbert, Gentzen, natural deduction) | Danh sách | KB-only — **không** có skill cho 4 hệ còn lại (§4) |
| 6 | Ngôn ngữ countable, mọi theory countable | Giả thiết | KB-only (topic 04 §4.1); skill 2 dùng khi cần enumeration axiom |
| 6 | 3 "main features" của tableau | Khái niệm | KB-only; skill 2 dùng để giải thích mục tiêu |
| 7 | Hai tableau mở đầu (root `F ((¬q ∨ p) → p)`, `F (((p → q) → p) → p)`) | Ví dụ | skill 2 — Ví dụ A, B |
| 8 | Giải thích: entry, `⊗`, `⊢ ((p → q) → p) → p`, `v(p) = v(q) = 0` | Khái niệm + Ví dụ | skill 2 — Bước 1, 4, 7; skill 3 — Ví dụ 1, 2 |
| 9 | 12 atomic tableau | Định nghĩa | skill 2 — bảng ở Bước 2 (điều kiện thực thi) |
| 10 | finite tableau từ T, rules (i)–(iii) | Định nghĩa | skill 2 — Bước 1, 3 (rule iii) |
| 10 | tableau `τ = ∪τn` | Định nghĩa | KB-only; skill 2 dùng khi trình bày |
| 10 | Remark: chưa xác định entry/nhánh/axiom | Khái niệm | skill 2 — Bước 6 (systematic để cố định) |
| 11 | Dựng lại hai tableau mở đầu | Ví dụ | skill 2 — Ví dụ A, B |
| 12 | Convention: không viết lại entry đã mở rộng | Quy ước | skill 2 — ràng buộc 7 |
| 13 | reduced / contradictory / finished | Định nghĩa | skill 2 — Bước 4, 5, 7; skill 3 — điều kiện áp lemma p. 21 |
| 13 | tableau proof / refutation | Định nghĩa | skill 2 — Bước 1, 7; skill 3 — Bước 2, 3 |
| 14 | Ví dụ a) B1/B2/B3; b) refutation `(p → q) ↔ (p ∧ ¬q)` | Ví dụ | skill 2 — minh hoạ trạng thái nhánh (§5 cảnh báo đọc) |
| 15 | (a) `T ⊢ ψ` từ `T = {φ, φ → ψ}` | Ví dụ | skill 2 — Ví dụ D; skill 3 — Ví dụ 3 |
| 15 | (b) finished tableau vô hạn từ `{pn+1 → pn}`, model duy nhất làm `p0` sai | Ví dụ | skill 2 — cảnh báo finished ≠ finite; skill 3 — Bước 4 |
| 16 | Systematic construction 4 bước | Thuật toán | skill 2 — Bước 6 |
| 17 | Proposition "Every systematic tableau is finished" + proof | Định lý | skill 2 — Bước 6.5; skill 3 — Bước 3 |
| 18 | Proposition tiền tố hữu hạn mâu thuẫn + König's lemma | Định lý | KB-only; skill 2 tiêu chí "chứng minh hữu hạn" |
| 18 | Corollary "If a systematic tableau is a proof, it is finite" | Định lý | skill 2 — Bước 7 (bảng kết luận) |
| 19 | agreement (entry/branch) | Định nghĩa | skill 3 — Định nghĩa & Bước 2, 4 |
| 19 | Lemma (model agrees root ⇒ có nhánh agrees) + proof | Định lý | skill 3 — Bước 2 |
| 20 | Theorem on soundness `T ⊢ φ ⇒ T |= φ` + proof | Định lý | skill 3 — Bước 2, tiêu chí |
| 21 | Lemma nhánh không mâu thuẫn ⇒ `v(p) = 1` nếu `Tp` + proof | Định lý | skill 3 — Bước 4 (trích countermodel) |
| 22 | Theorem on completeness `T |= φ ⇒ T ⊢ φ` + proof | Định lý | skill 3 — Bước 3, 4.6 |

Không mục nào của nguồn bị bỏ: 22/22 trang đều có ít nhất một dòng trong bảng (trang 1 là metadata).

## 3. Mục KB-only và lý do

| Mục | Vì sao không giao cho skill |
|---|---|
| Observation p. 3, Corollary p. 3, proof của Corollary | Là **biện minh** cho thuật toán, không phải quy trình người dùng chạy; skill 1 chỉ trích dẫn |
| Note quadratic/linear p. 3, Note exponential p. 4 | Không có quy trình; là tuyên bố độ phức tạp, không đủ để hành động |
| Định nghĩa formal proof system p. 5 | Khái niệm nền; việc "thực thi" là skill 2 |
| Proposition p. 18 + König's lemma | Là kết quả meta về tính hữu hạn; hành động tương ứng (dừng vì đã contradictory) nằm trong skill 2 Bước 7 |
| Định nghĩa `τ = ∪τn`, remark p. 10 | Định nghĩa hình thức; hành động dựng bảng nằm ở skill 2 |
| Trang tiêu đề p. 1 | Metadata |
| Toàn bộ 12 `[KHÔNG RÕ]` | Là ghi nhận độ tin cậy, không phải quy trình (xem §6) |

## 4. Chủ đề KHÔNG có skill — và vì sao

| Chủ đề thường bị gán nhầm | Thực tế trong nguồn | Quyết định |
|---|---|---|
| **Resolution / resolvent / resolution refutation** | "resolution" xuất hiện **một lần** trong danh sách 5 hệ (p. 5); không có luật, không có ví dụ | **Không** có skill resolution. Bất kỳ skill resolution nào gắn với nguồn 09 là bịa |
| **Chuyển CNF / Tseitin / clause-form transformation** | Không có; Horn-SAT và DPLL **giả định** clause form (p. 2, p. 4) | Không có skill; skill 1 Bước 0 yêu cầu clause form từ ngoài |
| **Compactness theorem** | Không xuất hiện | Không có skill |
| **Herbrand theorem / mô hình Herbrand / Skolem hóa** | Không xuất hiện | Không có skill |
| **Tableau cho logic vị từ** | Chỉ nhắc "predicate tableau method" như nội dung sau (p. 12) | Không có skill; cả 3 skill đều mệnh đề |
| **Branching heuristic / CDCL / học mệnh đề** | Không có; chọn biến là tự do (p. 4) | Không có skill; skill 1 cảnh báo 2 |
| **Đo hiệu năng / benchmark** | Không có số liệu thực nghiệm | Không có skill |

## 5. Kiểm tra ngược (Skill → nguồn)

| Skill | Trang nguồn dùng | Không vượt phạm vi? |
|---|---|---|
| `decide-sat-by-unit-propagation` | 2, 3, 4 | ✔ — mọi quy tắc đến từ 3 bước Horn-SAT và 5 bước DPLL |
| `build-tableau-proof` | 6–18 | ✔ — 12 schema, 3 rule, reduced/finished, systematic, Corollary p. 18 |
| `use-soundness-and-completeness` | 19–22 (+ 13, 16–17, 18 để kiểm điều kiện) | ✔ — agreement, 2 Lemma, 2 Theorem |

## 6. Điểm mờ ảnh hưởng tới skill

| Điểm mờ | Ảnh hưởng | Skill xử lý thế nào |
|---|---|---|
| Bước (1) Horn-SAT in "l and l" (p. 2) | Nếu đọc nguyên văn, thuật toán vô nghĩa | skill 1 Bước A.1 ghi rõ phải là `l`, `¬l` (`_analysis_notes.md` §5.1) |
| pure literal in "l does not occur" (p. 4) | Nếu đọc nguyên văn, không literal nào pure | skill 1 Bước B.2 ghi rõ `¬l` không xuất hiện |
| Bố cục cây tableau p. 7/11/14/15 | Không thể "chép" cây; chỉ dùng kết luận văn xuôi | skill 2 Ví dụ A–D ghi rõ phần nào từ nguồn, phần nào là dẫn xuất mới |
| `|=`, `theory` không định nghĩa (p. 5, 20, 22) | Không thể phát biểu định lý tự đủ | skill 3 ràng buộc 7 + cảnh báo; KB ghi `[KHÔNG RÕ]` |

## 7. Tổng kết phủ

3 skill × 11 heading; 3 mục nguồn có quy trình thực thi (Horn-SAT, DPLL, tableau/systematic); 8 nhóm KB-only (§3); 7 chủ đề bị loại vì không có trong nguồn (§4).
