---
name: use-soundness-and-completeness
description: Use the two metatheorems of Gregor's lecture IV — soundness T ⊢ φ ⇒ T |= φ (page 20) and completeness T |= φ ⇒ T ⊢ φ (page 22) — to move between proofs and models, to extract a countermodel from a noncontradictory branch of a finished tableau (page 21), and to check whether a claimed proof or claimed counterexample is legitimate. Use when you must justify "provable ⇒ valid" or "invalid ⇒ no proof", or when you must build a model that falsifies φ while satisfying T. Trigger on "is this formula valid", "does a proof exist", "extract a countermodel", "apply soundness", "apply completeness".
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, pages 19–22
topics: [soundness, completeness, agreement, countermodel, model of a theory, validity]
last_processed: 2026-12-10
---

# Mục tiêu (Objective)

Dùng hai định lý của bài giảng để trả lời bốn loại câu hỏi, mỗi câu trả lời kèm căn cứ trang:

1. **`T ⊢ φ` ⇒ `T |= φ`** — có chứng minh tableau thì φ valid trong T (soundness, p. 20).
2. **`T |= φ` ⇒ `T ⊢ φ`** — φ valid trong T thì có chứng minh tableau (completeness, p. 22).
3. **Phản ví dụ** — từ nhánh không mâu thuẫn của một **finished** tableau, đọc ra assignment `v` làm φ sai và làm mọi axiom của T đúng (p. 21–22).
4. **Kiểm tra** — một "chứng minh" hay một "phản ví dụ" được báo cáo có thoả đúng các điều kiện của nguồn hay không.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / when not to use)

**Dùng khi:** đã có (hoặc sẽ có) một tableau proof và cần kết luận về **validity**; cần chứng minh **không tồn tại** chứng minh bằng cách chỉ ra phản ví dụ rồi dùng completeness; cần dựng model của T làm φ sai; cần phân biệt "valid" với "provable" và giải thích vì sao chúng trùng nhau **cho tableau mệnh đề**; cần kiểm tra một assignment được đề xuất có thật sự là phản ví dụ.

**KHÔNG dùng khi:** cần **dựng** chứng minh từng bước (dùng [`build-tableau-proof`](../build-tableau-proof/SKILL.md)); cần quyết định SAT/UNSAT của clause set (dùng [`decide-sat-by-unit-propagation`](../decide-sat-by-unit-propagation/SKILL.md)); cần kết luận cho resolution, Hilbert, Gentzen hay natural deduction (hai định lý chỉ nói về **tableau method**, p. 20, p. 22; năm hệ kia chỉ được nêu tên ở p. 5); cần định nghĩa hình thức của `|=` (**không có** trong 22 slide — xem `_analysis_notes.md` §5.7).

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | φ (proposition) và T (danh sách axiom, có thể rỗng) | ✔ | |
| 2 | Một trong: (a) contradictory tableau với root `Fφ`; (b) finished tableau với root `Fφ`; (c) assignment `v` cần kiểm tra | ✔ | (a) cho soundness; (b) cho countermodel; (c) cho kiểm chứng |
| 3 | Biết tableau đã **finished** hay chưa | ✔ | lemma p. 21 chỉ đúng cho finished tableau |
| 4 | Toàn bộ danh sách axiom của T | ✔ | bước "B chứa `T ψ` với mọi ψ ∈ T" cần T tường minh |

# Định nghĩa & ký hiệu (Definitions & notation)

- **agreement**: entry E agrees với `v` nếu `E = T φ` và `v(φ) = 1`, hoặc `E = Fφ` và `v(φ) = 0`; branch agrees nếu mọi entry agrees (p. 19).
- **Lemma (p. 19)**: nếu `v` là model của T và agrees với root của `τ = ∪τn` thì τ chứa một nhánh agrees với `v`.
- **Theorem on soundness (p. 20)**: `T ⊢ φ ⇒ T |= φ`.
- **Lemma (p. 21)**: nhánh B **không** mâu thuẫn của một **finished** tableau agrees với assignment `v(p) = 1` nếu `Tp` có trên B, `0` nếu không.
- **Theorem on completeness (p. 22)**: `T |= φ ⇒ T ⊢ φ`.
- `T ⊢ φ`: tồn tại contradictory tableau từ T với root `Fφ` (p. 13).
- `T |= φ`: φ valid trong T — ký hiệu được dùng trong hai định lý (p. 20, p. 22); định nghĩa hình thức không có trong bài.

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Xác định mục tiêu

| Mục tiêu | Cần | Định lý dùng |
|---|---|---|
| Chứng minh φ valid trong T | một contradictory tableau root `Fφ` | soundness (p. 20) |
| Chứng minh φ **không** valid trong T | một model `v` của T với `v(φ) = 0` | định nghĩa validity + lemma p. 21 |
| Chứng minh φ **không** provable từ T | countermodel + completeness (p. 22) | completeness |
| Chứng minh φ provable mà không dựng chứng minh | chứng minh `T |= φ` bằng lập luận ngữ nghĩa | completeness (p. 22) |

## Bước 2 — Chiều soundness (proof → valid)

1. Nhận một contradictory tableau τ từ T với root `Fφ` (từ skill 2).
2. Giả sử phản chứng: có model `v` của T làm φ sai.
3. Vì root `Fφ` agrees với `v`, Lemma p. 19 cho một nhánh của τ agrees với `v`.
4. Nhưng mọi nhánh của τ chứa `T ψ` và `Fψ` với cùng ψ (p. 13) — không thể cùng agrees với một `v`. Mâu thuẫn.
5. Kết luận `T |= φ` (p. 20).

## Bước 3 — Chiều completeness (valid → proof)

1. Giả thiết `T |= φ` và lấy một **finished** tableau tuỳ ý (ví dụ systematic) τ từ T với root `Fφ` (p. 16–17 bảo đảm có).
2. Nếu τ **không** contradictory, tồn tại nhánh B không mâu thuẫn.
3. Lemma p. 21 cho `v` với `v(p) = 1` khi `Tp` trên B, ngược lại `0`; B agrees với `v`, nên `v(φ) = 0`.
4. Vì B finished, nó chứa `T ψ` cho **mọi** ψ ∈ T, nên `v` là model của T (p. 22).
5. Điều này mâu thuẫn `T |= φ`. Vậy τ contradictory, tức `T ⊢ φ` (p. 22).

## Bước 4 — Trích countermodel từ nhánh (p. 21)

1. Lấy **finished** tableau τ từ T với root `Fφ` và một nhánh B **không** mâu thuẫn.
2. Khởi tạo `v(p) = 0` cho mọi letter p.
3. Với mỗi entry `Tp` trên B: đặt `v(p) = 1`.
4. Kiểm tra `v(φ) = 0`: suy từ root `Fφ` và agreement.
5. Kiểm tra `v ⊨ T`: B finished nên B chứa `T ψ` với mọi ψ ∈ T, và B agrees với `v`.
6. Ghi rõ: `v` là phản ví dụ, nên `T ⊬ φ` (nhờ completeness, p. 22).

## Bước 5 — Kiểm chứng chéo một assignment được đề xuất

1. Thay `v` vào từng axiom của T; nếu có axiom sai → `v` **không** là model của T, không dùng làm countermodel.
2. Thay `v` vào φ; nếu `v(φ) = 1` → không phải phản ví dụ.
3. Kiểm tra `v` xác định trên **mọi** letter xuất hiện; nếu thiếu, bổ sung 0 theo quy ước p. 21 và ghi rõ.
4. Nếu cần chứng minh sự tồn tại của phản ví dụ một cách hình thức, chỉ ra nhánh B sinh ra nó trong một finished tableau.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Lemma p. 21 chỉ áp dụng cho nhánh của **finished** tableau | p. 21 |
| 2 | `v` được định nghĩa **toàn phần**: letter không có `Tp` trên B nhận 0 | p. 21 |
| 3 | Chiều soundness cần `v` là **model của T**, không chỉ là assignment tuỳ ý | p. 19–20 |
| 4 | Chiều completeness cần root `Fφ` và cần B chứa **mọi** `T ψ` của T | p. 22 |
| 5 | Kết luận `T ⊬ φ` phải đi qua phản ví dụ + completeness, không được suy trực tiếp từ "tableau chưa đóng" nếu tableau **chưa finished** | p. 21–22 |
| 6 | Hai định lý chỉ cho **tableau method mệnh đề**, không cho 5 hệ ở p. 5 | p. 20, p. 22 |
| 7 | Không định nghĩa lại `|=`; nếu cần, ghi rõ là ngoài nguồn | p. 20, p. 22 |

# Ví dụ (input → output) (Example)

**Ví dụ 1 — phản ví dụ từ nguồn (p. 8):** φ = `(¬q ∨ p) → p`, T = ∅.

- Tableau với root `Fφ` là finished và có nhánh không mâu thuẫn; nguồn đọc ra `v(p) = v(q) = 0` (p. 8).
- Kiểm chứng bằng Bước 5: `¬q ∨ p` = `1 ∨ 0` = 1; `1 → 0` = 0, vậy `v(φ) = 0`.
- Kết luận: φ **không** valid, nên (completeness, p. 22) **không** có chứng minh `⊢ φ`.

**Ví dụ 2 — soundness với công thức của nguồn (p. 8):** φ = `((p → q) → p) → p`, T = ∅.

- Nguồn cho tableau proof với mọi nhánh đóng, tức `⊢ φ` (p. 8).
- Theo soundness (p. 20): `|= φ`. Vì vậy **không** tồn tại assignment nào làm φ sai — mọi finished tableau với root `Fφ` buộc phải contradictory.

**Ví dụ 3 — có theory (p. 15):** `T = {φ, φ → ψ}`, nguồn cho `T ⊢ ψ`. Theo soundness (p. 20): mọi model của T đều làm ψ đúng. Vì vậy một assignment làm `φ` và `φ → ψ` đúng nhưng `ψ` sai là **không thể** — nếu ai đó đề xuất, nó vi phạm Bước 5.

> Lưu ý về tính duy nhất: nguồn chỉ nói "the (only one) model" cho ví dụ p. 15; không được khẳng định một countermodel là **duy nhất** trừ khi bản thân nguồn nói vậy.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Rút countermodel từ tableau **chưa** finished | Chỉ dùng finished (p. 21); nếu chưa, dựng tiếp theo systematic (p. 16–17) |
| 2 | Bỏ qua axiom của T khi kiểm tra countermodel | B finished ⇒ B chứa `T ψ` mọi ψ ∈ T ⇒ v là model của T (p. 22) |
| 3 | Kết luận "không valid" từ một assignment tuỳ ý | Phải kiểm tra assignment làm **mọi** axiom của T đúng và φ sai |
| 4 | Dùng soundness để suy `T ⊢ φ` từ `T |= φ` | Đó là **completeness** (p. 22), và cần finished tableau |
| 5 | Áp hai định lý cho resolution/Hilbert | Chúng nói về tableau method (p. 20, p. 22) |
| 6 | Trình bày `|=` như định nghĩa của nguồn | Nguồn không định nghĩa (p. 20, p. 22); ghi chú ngoài nguồn |
| 7 | Cho rằng mọi contradictory tableau đều **hữu hạn** | Chỉ tiền tố hữu hạn tồn tại (p. 18); dùng Corollary p. 18 cho systematic |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Mục tiêu (valid / invalid / provable / unprovable) được nêu rõ trước khi lập luận.
- [ ] Mỗi bước dẫn định lý/bổ đề kèm trang: Lemma p. 19, Theorem p. 20, Lemma p. 21, Theorem p. 22.
- [ ] Nếu kết luận valid: có (hoặc chỉ rõ cần) contradictory tableau với root `Fφ`.
- [ ] Nếu kết luận invalid: `v` được viết đầy đủ trên mọi letter, kiểm tra `v(φ) = 0` và `v ⊨ T` từng axiom.
- [ ] Nếu dùng countermodel để kết luận `T ⊬ φ`: nêu rõ bước đi qua completeness (p. 22).
- [ ] Không có khẳng định nào về các hệ chứng minh khác ngoài tableau.
- [ ] Mọi chỗ nguồn không định nghĩa (`|=`) được đánh dấu, không bịa định nghĩa.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/06_soundness-and-completeness.md`](../../knowledge_base/topics/06_soundness-and-completeness.md) — agreement, hai Lemma, hai Theorem, proof đầy đủ.
- [`../../knowledge_base/topics/05_tableau-proofs-and-systematic-tableaux.md`](../../knowledge_base/topics/05_tableau-proofs-and-systematic-tableaux.md) — finished/reduced/contradictory, systematic tableau, tính hữu hạn.
- [`../../knowledge_base/topics/03_formal-proof-systems.md`](../../knowledge_base/topics/03_formal-proof-systems.md) — sound/complete như **yêu cầu** đặt ra ở p. 5.
- [`../../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — agreement, model, valid in T, counterexample.
- [`../../knowledge_base/_analysis_notes.md`](../../knowledge_base/_analysis_notes.md) §5.7 — vì sao `|=` không được định nghĩa trong bài.

# Nguồn gốc (Provenance)

- `VPL04.pdf`, Petr Gregor (KTIML MFF UK), WS 2026/2027, **trang 19–22**; bản trích xuất: [`raw/pdf/gregor_logic_IV.md`](../../knowledge_base/raw/pdf/gregor_logic_IV.md).
- Định nghĩa agreement (p. 19), Lemma p. 19, Theorem p. 20, Lemma p. 21, Theorem p. 22 được dùng nguyên văn; quy trình 5 bước là cách hệ thống hoá của người biên soạn. Ví dụ 3 là ví dụ minh hoạ mới, đã ghi rõ.
