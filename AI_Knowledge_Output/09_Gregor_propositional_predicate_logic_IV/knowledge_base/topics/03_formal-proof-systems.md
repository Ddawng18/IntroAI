---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, page 5
topics: [formal proof system, calculus, soundness, completeness, T ⊢ φ, tableaux, resolution, Hilbert system, Gentzen system, natural deduction]
last_processed: 2026-12-10
---

# 03 — Formal proof systems

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 5 | What a (standard) formal proof system is: proof is a finite object built from axioms; `T ⊢ φ`; provability searchable algorithmically; required properties sound / complete; five named calculi |

## Tóm tắt (Summary)

Slide 5 is the pivot of the lecture: after two satisfiability procedures it states what it means to *prove* a proposition. The aim is declared — "We formalize precisely the notion of proof as a syntactical procedure" (p. 5) — and four features of standard formal proof systems are listed: a proof is a finite object, it can be built from axioms of a given theory, `T ⊢ φ` denotes that φ is provable from a theory T, and a proof can be found "algorithmically" if T is given algorithmically (p. 5). Two semantic requirements follow: soundness (provable ⇒ valid in T) and completeness (valid in T ⇒ provable) (p. 5). Five families of calculi are named — tableaux, resolution, Hilbert, Gentzen, natural deduction — and nothing more; only the tableau method is developed later (p. 6–22).

## Nội dung chi tiết (Detailed content)

### 3.1 Proof as a syntactic object

The first feature separates a proof from a model-theoretic argument: a proof is **finite** and built from the **axioms of a given theory** (p. 5). Hence a proof is checkable without semantics, and `T ⊢ φ` relates a set of formulas to a formula syntactically. No inductive definition of "proof" is given here; it is delegated to the concrete calculus, here tableaux from slide 10 onwards.

### 3.2 The algorithmic clause

The fourth feature says a formula with a proof can be found "algorithmically", with the proviso "(If T is 'given algorithmically.')" (p. 5). The parenthetical is a genuine restriction: search presupposes an effective presentation of the axioms. The deck never examines theories without one, so decidability of provability is not discussed. `[KHÔNG RÕ: nguồn không nói gì về T không cho được bằng thuật toán]`

### 3.3 Soundness and completeness as requirements

The properties are phrased as requirements on the system ("We usually require that a formal proof system is …"), each with an informal gloss: sound means "every formula provable from a theory T is also valid in T"; complete means "every formula valid in T is also provable from T" (p. 5). Both are stated in words only — the arrow forms `T ⊢ φ ⇒ T |= φ` and `T |= φ ⇒ T ⊢ φ` appear later as the theorems of p. 20 and p. 22. The requirement is on the *system*, whereas those theorems certify that the tableau system meets it.

### 3.4 The list of calculi, and its limit

Five families are named in one sentence (p. 5). The list is a menu, not a comparison: no calculus is defined, none is preferred, nothing is said about relative strength or about which logic each is complete for. Only "tableaux methods" is used afterwards; **resolution appears in this deck solely as a name in this list** — no resolvent, no resolution rule, no refutation procedure occurs anywhere in the 22 slides. Any resolution content attributed to this source is external.

## Định nghĩa & định lý (Definitions & theorems)

**Definition (formal proof system, p. 5).** "We formalize precisely the notion of proof as a syntactical procedure. In (standard) formal proof systems, a proof is a finite object, it can be built from axioms of a given theory, T ⊢ φ denotes that φ is provable from a theory T , if a formula has a proof, it can be found “algorithmically”, (If T is “given algorithmically”.)" (p. 5)

**Requirement (sound, p. 5).** "sound, i.e. every formula provable from a theory T is also valid in T" (p. 5)

**Requirement (complete, p. 5).** "complete, i.e. every formula valid in T is also provable from T" (p. 5)

**Examples (p. 5).** "Examples of formal proof systems (calculi): tableaux methods, resolution, Hilbert systems, Gentzen systems, natural deduction systems." (p. 5)

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **"Theory" and "valid in T" are undefined here.** The slide uses both without definition, and `|=` is never written on p. 5; the arrow form appears only in the theorems of p. 20 and p. 22. `[KHÔNG RÕ: định nghĩa hình thức của "theory" và của "valid in T" thuộc phần trước của chuỗi bài]`
2. **Resolution is named, never used** (see 3.4) — reading the list as coverage would be an error.
3. **Soundness/completeness here are requirements, not theorems**; the theorems concern the tableau method specifically (p. 20, p. 22). Do not attribute `T ⊢ φ ⇔ T |= φ` for *all* calculi to this slide.
4. **"Algorithmically" is qualified** by "(If T is 'given algorithmically.')"; the unqualified case is not discussed (p. 5).
5. **No strength or equivalence claim** about the five calculi.

## Nguồn gốc (Provenance)

- `raw/pdf/gregor_logic_IV.md`, trang 5 (dòng 71–86); header mục: "Proof systems Formal proof systems".
- Bốn đặc điểm, hai yêu cầu sound/complete và danh sách 5 hệ tính toán chép nguyên văn, giữ dấu ngoặc kép của bản gốc.

## Chủ đề liên quan (Related topics)

- [02 — DPLL algorithm](02_satisfiability-dpll-algorithm.md): thủ tục quyết định, đối lập với khái niệm chứng minh hình thức.
- [04 — Tableaux, entries and atomic tableaux](04_tableau-method-tableaux-and-atomic-tableaux.md): hệ chứng minh duy nhất được triển khai.
- [06 — Soundness and completeness](06_soundness-and-completeness.md): hai định lý biến các yêu cầu ở trang 5 thành kết quả.
- [../faq.md](../faq.md): "bài này có dạy resolution không?"
