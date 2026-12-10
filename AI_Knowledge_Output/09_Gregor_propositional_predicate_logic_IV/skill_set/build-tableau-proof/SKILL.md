---
name: build-tableau-proof
description: Build a propositional tableau proof or refutation exactly as defined in Gregor's lecture IV (pages 6–18) — entries with sign T/F, the twelve atomic tableaux, branch closure with ⊗, the reduced/contradictory/finished conditions, and the systematic construction that guarantees a finished tableau. Use when you must produce a formal proof of T ⊢ φ, refute a formula with root T φ, or exhibit a finished tableau whose noncontradictory branch becomes a countermodel. Trigger on "prove this formula by tableaux", "build a semantic tableau", "is there a counterexample branch", "systematic tableau".
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, pages 6–18
topics: [tableau, entries T/F, atomic tableaux, branch closure, tableau proof, systematic tableau, countermodel]
last_processed: 2026-12-10
---

# Mục tiêu (Objective)

Từ một theory T và một proposition φ, dựng một **tableau** đúng định nghĩa của nguồn: cây nhị phân có nhãn là các entry `T ψ` / `Fψ`, mở rộng bằng 12 atomic tableau, đóng nhánh bằng `⊗` khi xuất hiện cặp `T ψ`, `Fψ`. Kết quả là một trong ba:

1. **chứng minh** `T ⊢ φ` — contradictory tableau với root `Fφ`;
2. **bác bỏ** `T ⊢ ¬φ` — contradictory tableau với root `T φ`;
3. **phản ví dụ** — finished tableau có nhánh không mâu thuẫn, chuyển cho [`use-soundness-and-completeness`](../use-soundness-and-completeness/SKILL.md).

# Khi nào dùng / khi nào KHÔNG dùng (When to use / when not to use)

**Dùng khi:** cần chứng minh một công thức **valid** bằng hệ chứng minh mà bài giảng định nghĩa; cần bác bỏ (`⊢ ¬φ`); cần tìm phản ví dụ có hệ thống; cần giải thích nhánh nào đóng, entry nào chưa reduced, vì sao chứng minh hữu hạn.

**KHÔNG dùng khi:** chỉ cần SAT/UNSAT của clause set (dùng [`decide-sat-by-unit-propagation`](../decide-sat-by-unit-propagation/SKILL.md)); cần chuyển CNF hoặc resolution (**không có** trong nguồn — p. 5 chỉ nêu tên); công thức có lượng từ (nguồn chỉ có tableau **mệnh đề**, p. 12); cần chứng minh meta về `⊢`/`|=` (dùng skill 3).

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | φ — proposition cần chứng minh/bác bỏ | ✔ | giữ nguyên ký hiệu `¬`, `∧`, `∨`, `→`, `↔` |
| 2 | T — danh sách axiom (có thể rỗng; có thể vô hạn nhưng phải đánh số được) | ✔ | nếu vô hạn, cần enumeration `φ0, φ1, …` (p. 6, p. 16) |
| 3 | Chế độ: proof (root `Fφ`) hay refutation (root `T φ`) | ✔ | root chọn sai thì kết luận sai |
| 4 | Chiến lược mở rộng (tuỳ ý hoặc systematic) | ✖ | mặc định systematic để bảo đảm finished (p. 16–17) |

# Định nghĩa & ký hiệu (Definitions & notation)

- **entry**: "a formula with a sign T / F representing an assumption that the formula is true / false in some model" (p. 8).
- **atomic tableau**: một trong 12 cây cơ sở ở bảng dưới (p. 9).
- **finite tableau from T**: cây nhị phân có nhãn entry, dựng bằng hữu hạn lần áp dụng (i) bắt đầu bằng một node entry bất kỳ, (ii) nối atomic tableau của entry E vào cuối nhánh B qua E, (iii) nối `T φ` cho axiom φ của T vào cuối nhánh bất kỳ (p. 10).
- **tableau**: dãy `τ0, τ1, …` với `τ = ∪τn` (p. 10).
- **reduced**: E reduced trên B nếu E đã xuất hiện trên B như root của một atomic tableau (p. 13).
- **contradictory branch**: chứa `T ψ` và `Fψ` (p. 13) — ký hiệu đóng nhánh `⊗` (p. 8).
- **finished branch**: contradictory, hoặc mọi entry đã reduced **và** với mọi axiom φ của T nhánh chứa `T φ` (p. 13).
- **tableau proof / refutation**: contradictory tableau với root `Fφ` / `T φ` (p. 13).

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Chọn root và chế độ

1. Muốn `T ⊢ φ` → root **`Fφ`** (giả định φ sai, tìm mâu thuẫn).
2. Muốn `T ⊢ ¬φ` (refute φ) → root **`T φ`** (giả định φ đúng).
3. Viết root thành node duy nhất của `τ0`.

## Bước 2 — Mở rộng entry theo bảng 12 schema (p. 9)

| Entry | Con | Số nhánh |
|---|---|---|
| `Tp` | — | lá |
| `Fp` | — | lá |
| `T (¬ϕ)` | `Fϕ` | 1 |
| `F (¬ϕ)` | `Tϕ` | 1 |
| `T (ϕ ∧ ψ)` | `Tϕ`, `Tψ` | 1 |
| `F (ϕ ∧ ψ)` | `Fϕ` \| `Fψ` | 2 |
| `T (ϕ ∨ ψ)` | `Tϕ` \| `Tψ` | 2 |
| `F (ϕ ∨ ψ)` | `Fϕ`, `Fψ` | 1 |
| `T (ϕ → ψ)` | `Fϕ` \| `Tψ` | 2 |
| `F (ϕ → ψ)` | `Tϕ`, `Fψ` | 1 |
| `T (ϕ ↔ ψ)` | `Tϕ`, `Tψ` \| `Fϕ`, `Fψ` | 2 |
| `F (ϕ ↔ ψ)` | `Tϕ`, `Fψ` \| `Fϕ`, `Tψ` | 2 |

## Bước 3 — Chèn axiom

Với **mọi** axiom φ của T, nối entry `T φ` vào cuối **mọi** nhánh chưa mâu thuẫn và chưa chứa `T φ` (p. 10, rule iii; p. 16, step 4). Bỏ qua bước này thì nhánh không bao giờ "finished" và kết luận `T ⊢ φ` là sai (điều kiện finished, p. 13).

## Bước 4 — Đóng nhánh

Một nhánh đóng (`⊗`) ngay khi chứa `T ψ` và `Fψ` cho **cùng** một ψ (p. 13). Đánh dấu `⊗` và **không** mở rộng nhánh đó nữa.

## Bước 5 — Lặp tới khi mọi nhánh đóng

1. Chọn một entry chưa reduced trên một nhánh chưa đóng.
2. Áp schema tương ứng; ghi lại entry đã mở rộng (đánh dấu reduced).
3. Nếu nhánh mới sinh ra chứa cặp đối lập → đóng.
4. Lặp. Nếu mọi nhánh đóng → **`T ⊢ φ`** (với root `Fφ`) hoặc **`T ⊢ ¬φ`** (với root `T φ`).

## Bước 6 — Nếu không đóng được: dùng systematic construction

1. Đánh số axiom: `T = {φ0, φ1, …}` (p. 16).
2. Chọn entry **trái nhất** ở **mức nhỏ nhất** chưa reduced trên một nhánh không mâu thuẫn đi qua nó (p. 16, step 2).
3. Nối atomic tableau của nó vào **mọi** nhánh không mâu thuẫn đi qua nó (step 3).
4. Nối `T φn` vào mọi nhánh không mâu thuẫn chưa chứa nó (step 4).
5. Lặp. Kết quả **luôn** là finished (p. 17).

## Bước 7 — Kết luận

| Tình huống | Kết luận | Trang |
|---|---|---|
| Mọi nhánh đóng, root `Fφ` | `T ⊢ φ` (φ tableau provable from T) | p. 13 |
| Mọi nhánh đóng, root `T φ` | `T ⊢ ¬φ` (φ tableau refutable) | p. 13 |
| Có nhánh finished **không** đóng | không có chứng minh theo hướng này; chuyển nhánh đó cho skill 3 để đọc phản ví dụ | p. 21 |
| Chứng minh dựng theo systematic | chứng minh là **hữu hạn** (Corollary p. 18) | p. 18 |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Đúng 12 schema, không tự thêm/bớt; chú ý schema **hai nhánh**: `F(ϕ∧ψ)`, `T(ϕ∨ψ)`, `T(ϕ→ψ)`, cả hai schema `↔` | p. 9 |
| 2 | Chỉ đóng nhánh khi có `T ψ` **và** `Fψ` với **cùng** ψ | p. 13 |
| 3 | `T φ` của **mọi** axiom phải có mặt trên mọi nhánh không mâu thuẫn thì nhánh mới finished | p. 13, p. 16 |
| 4 | Root của proof là `Fφ`; root của refutation là `T φ` — không hoán đổi | p. 13 |
| 5 | Reduction là theo nhánh: một entry có thể reduced trên nhánh này, chưa trên nhánh khác | p. 16 |
| 6 | Không "đóng" nhánh chỉ vì thấy `Fψ` hoặc chỉ vì thấy `T ψ` | p. 13 |
| 7 | Việc không viết lại entry đã mở rộng chỉ là convention trình bày (p. 12), không phải quy tắc suy diễn | p. 12 |
| 8 | Không dùng luật resolution, không chuyển CNF — nguồn không có | p. 5 |

# Ví dụ (input → output) (Example)

**Ví dụ A — chứng minh valid (từ nguồn, p. 8):** root `F (((p → q) → p) → p)`.

Kết quả nguồn: **mọi nhánh đóng** (mỗi nhánh chứa một cặp `T ψ`, `Fψ`, ký hiệu `⊗`), nên `⊢ ((p → q) → p) → p` (p. 8). Bản trích xuất không giữ được bố cục cây (xem `_analysis_notes.md` §5.4), nên ở đây chỉ trình bày **dãy mở rộng** khớp với các entry còn đọc được: `F(→)` cho `T ((p → q) → p)`, `Fp`; `T(→)` tách hai nhánh `F (p → q)` và `Tp`; nhánh `Tp` đóng với `Fp`; nhánh `F (p → q)` mở rộng thành `Tp`, `Fq`, rồi đóng vì `Tp` gặp `Fp` ở trên.

**Ví dụ B — tìm phản ví dụ (từ nguồn, p. 8):** root `F ((¬q ∨ p) → p)`.

Kết quả nguồn: tableau **finished** nhưng nhánh trái **không** đóng; nó cho phản ví dụ `v(p) = v(q) = 0` (p. 8). Vì vậy `(¬q ∨ p) → p` **không** valid — không tồn tại chứng minh với root `Fφ`.

**Ví dụ C — dựng mới (do skill này thực hiện, không in trong nguồn):** chứng minh `⊢ (p ∧ q) → p`.

```text
F ((p ∧ q) → p)
└── T (p ∧ q)        [F(→)]
    └── Fp
        └── Tp        [T(∧)]
            └── Tq
⊗  (Tp vs Fp trên cùng nhánh)
```

Mọi nhánh (chỉ một) đóng → `⊢ (p ∧ q) → p`. Đây là **dẫn xuất** áp bảng 12 schema (p. 9); nguồn không in ví dụ này.

**Ví dụ D — có theory (từ nguồn, p. 15):** `T = {φ, φ → ψ}`, root `Fψ`: nhánh `T ψ` đóng với `Fψ`; nhánh `Fφ` đóng với entry `T φ` (axiom) → `T ⊢ ψ` (p. 15).

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Đảo dấu con: `T(ϕ ∧ ψ)` → `Fϕ`, hoặc `F(ϕ ∧ ψ)` → `Tϕ, Tψ` | Bảng 12 schema (p. 9): T của hội là hai entry cùng nhánh; F của hội là hai nhánh |
| 2 | Quên tách nhánh cho `T(ϕ → ψ)` | `T(ϕ → ψ)` → hai nhánh `Fϕ` \| `Tψ` |
| 3 | Chỉ thêm axiom `T φ` trên một nhánh | Rule (iii) cho phép mọi nhánh; điều kiện finished đòi **mọi** nhánh không mâu thuẫn |
| 4 | Đóng nhánh khi thấy `Fψ` ở nhánh này và `Tψ` ở nhánh khác | Cặp đối lập phải **cùng một nhánh** |
| 5 | Kết luận "không chứng minh được" khi tableau chưa finished | Cần finished (systematic bảo đảm, p. 17); chỉ khi đó nhánh không đóng mới là phản ví dụ |
| 6 | Dùng root `T φ` để chứng minh `⊢ φ` | Root `T φ` cho refutation `T ⊢ ¬φ` |
| 7 | Cố chứng minh bằng cách "thêm bớt" entry tuỳ ý | Chỉ được thêm entry qua 12 schema hoặc qua axiom T (p. 10) |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Root đúng chế độ (`Fφ` cho proof, `T φ` cho refutation).
- [ ] Mọi entry không phải lá đều đã được mở rộng bằng đúng schema của nó.
- [ ] Mỗi nhánh kết thúc bằng `⊗` **hoặc** là finished không mâu thuẫn (và khi đó báo là phản ví dụ, không báo proof).
- [ ] Mọi axiom φ của T xuất hiện dưới dạng `T φ` trên mọi nhánh không mâu thuẫn (nếu T ≠ ∅).
- [ ] Kết luận ghi rõ `T ⊢ φ`, `T ⊢ ¬φ`, hay "không có chứng minh; có phản ví dụ".
- [ ] Nếu tuyên bố chứng minh hữu hạn, nêu systematic construction + Corollary p. 18.
- [ ] Không có bước nào vượt quá p. 6–18.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/04_tableau-method-tableaux-and-atomic-tableaux.md`](../../knowledge_base/topics/04_tableau-method-tableaux-and-atomic-tableaux.md) — entry, 12 atomic tableau, định nghĩa tableau.
- [`../../knowledge_base/topics/05_tableau-proofs-and-systematic-tableaux.md`](../../knowledge_base/topics/05_tableau-proofs-and-systematic-tableaux.md) — reduced/contradictory/finished, proof, systematic, finiteness.
- [`../../knowledge_base/topics/03_formal-proof-systems.md`](../../knowledge_base/topics/03_formal-proof-systems.md) — ý nghĩa của `⊢`.
- [`../../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — entry, `⊗`, reduced, finished.
- [`../../knowledge_base/_analysis_notes.md`](../../knowledge_base/_analysis_notes.md) §5.4–5.5 — giới hạn khi đọc lại các cây trong nguồn.

# Nguồn gốc (Provenance)

- `VPL04.pdf`, Petr Gregor (KTIML MFF UK), WS 2026/2027, **trang 6–18**; bản trích xuất: [`raw/pdf/gregor_logic_IV.md`](../../knowledge_base/raw/pdf/gregor_logic_IV.md).
- Định nghĩa entry/atomic tableau/tableau (p. 8–10), điều kiện reduced/contradictory/finished và proof/refutation (p. 13), systematic construction (p. 16) được dùng nguyên văn. Ví dụ C là dẫn xuất mới của người biên soạn, đã ghi rõ.
