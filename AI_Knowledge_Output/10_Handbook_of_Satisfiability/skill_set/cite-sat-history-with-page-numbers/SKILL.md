---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [skill, trích dẫn, số trang, kiểm chứng nguồn, OCR, mâu thuẫn thư mục]
last_processed: 2026-12-10
---

# Skill: cite-sat-history-with-page-numbers

**Skill contract — the eleven headings below are mandatory and fixed.** 1 Purpose, 2 When to use, 3 Inputs, 4 Outputs, 5 Procedure, 6 Decision rules, 7 Worked example, 8 Response template, 9 Quality criteria, 10 Source links, 11 Change log.

## 1. Mục đích (Purpose)

Make every claim about this excerpt traceable to a page, and make every doubtful number traceable to a *decision*. The excerpt has five blank pages, two destroyed figures and at least eight text/bibliography mismatches; a citation that ignores them silently transfers the source's errors to the reader. This skill supplies the citation form, the verification loop, and the escalation rules for damaged or contradictory evidence.

## 2. Khi nào dùng (When to use)

- Any output that quotes Chapter 1 or Chapter 2 — notes, answers, slides, review comments.
- A date, name or bound is about to be stated and you have not yet seen it on a page.
- Two parts of the source disagree (text vs bibliography; text vs figure).
- The value you need sits on a page with no text layer, or inside Figure 1.1/1.2.
- You must answer "as of when?" — the chapter stops at 2006 (trang 57–58).

## 3. Đầu vào (Inputs)

1. The draft claim, ideally with its number, name and year separated.
2. [facts_and_data.md](../../knowledge_base/facts_and_data.md) — the register, where every row already carries a page; the "biblio" note marks dates available only from the reference list.
3. [_analysis_notes.md](../../knowledge_base/_analysis_notes.md) §3–§6 — damage and inconsistency registers.
4. [README.md](../../knowledge_base/README.md) — citation conventions.
5. Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`; page markers `## [trang N]`.

## 4. Đầu ra (Outputs)

A **cited claim block**: claim, page, verification status (verified / bibliography-only / damaged / contested), and the exact wording when the claim is a quotation. Plus a **discrepancy note** whenever the source disagrees with itself.

## 5. Quy trình (Procedure)

1. **Split the claim** into its atomic parts: the assertion, the number, the year, the person, the venue.
2. **Locate each part on a page** in [facts_and_data.md](../../knowledge_base/facts_and_data.md). If a part is missing from the register, go to the raw marker and find it — the register is an index, not an authority.
3. **Classify the evidence** with the four statuses in §6.
4. **Attach `(trang N)`** to the sentence, not to the paragraph. A sentence carrying three claims needs three pages, or must be split.
5. **Quote when the wording matters** — definitions, slogans ("none of the classes above covers a significant proportion of unsatisfiable expressions", trang 34), and numbers in formulas. Paraphrase otherwise.
6. **Check the four hazards**: blank pages (2, 4, 5, 6, 62), Figure 1.1 (trang 39), Figure 1.2 (trang 57–58), and OCR-mangled symbols (`O((2 − 2 k + 1)n)`, trang 30; `⌋oNP`, trang 55–56).
7. **Reconcile or flag** any text/bibliography mismatch; never average the two.
8. **Date-stamp the claim** when the source's "currently" is involved: "as of the chapter's writing" (trang 30, 44, 51).

## 6. Quy tắc quyết định (Decision rules)

| Status | Meaning | How to write it |
|---|---|---|
| verified | Found in the running text on the cited page | `<claim> (trang N)` |
| bibliography-only | Date/venue known only from the reference list | `<claim> (biblio [n], trang M)` — and say so |
| damaged | Page/symbol unreadable or reconstructed | `<claim> (trang N)` + `[KHÔNG RÕ: …]` at the point of use |
| contested | Text and bibliography disagree | State both, cite both pages, then state which you follow and why |

- **Never** invent a page to fill a gap; write `[KHÔNG RÕ: …]`.
- **Never** cite Chapter 2 for a term that is not one of its eleven headwords (trang 59–61).
- **Never** present a figure-derived fact as if it were text-derived.
- **Numbers** keep the source's precision: `r3 ≈ 4.25` is experimental (trang 41), the proved lower bound is `3.52` (trang 42) and the upper bound is "just over 4.5" (trang 44) — do not collapse these into "about 4.25 is proved".
- **Years** follow the text unless only the bibliography has one; then label it (e.g. Haken 1985, trang 26 vs biblio [135]).
- **Unanswerable questions** are answered with the reason: "not in the excerpt (trang 3)".

## 7. Ví dụ (Worked example)

Draft: *"Haken proved in 1985 that resolution requires exponential time on the pigeonhole clauses, and the chapter dates the result to 1985."*

Verification:
- "Haken showed that any resolution refutation of `PHCn` contains `2^Ω(n)` clauses" — verified on trang 26.
- The year 1985 — **not** in the running text; it comes from bibliography [135] (trang 71).
- "requires exponential time" overstates it: the claim is about resolution *size*, `2^Ω(n)` clauses (trang 26).

Rewrite: *"Haken (135) showed that any resolution refutation of the pigeonhole clauses `PHCn` contains `2^Ω(n)` clauses (trang 26); the year 1985 is not stated in the text and comes from the bibliography ([135], trang 71)."*

Status: mixed (verified claim + bibliography-only date). No `[KHÔNG RÕ]` needed because the bibliography is inside the excerpt.

## 8. Mẫu câu trả lời (Response template)

```
Claim: <one assertion>
Evidence: "<quotation>" (trang N) | biblio [n] (trang M)
Status: verified | bibliography-only | damaged | contested
Caveat: <blank page | figure | OCR | text-vs-biblio mismatch> — [KHÔNG RÕ: …]
As-of: <chapter's writing, cut-off 2006 (trang 57–58)>
```

## 9. Tiêu chí chất lượng (Quality criteria)

- No unsourced number, year, name or venue survives in the output.
- Every `(trang N)` falls in 1–80 and points at the page where the claim is printed.
- Bibliography-only facts are labelled as such.
- Damaged evidence carries an inline `[KHÔNG RÕ]`, not a footnote elsewhere.
- Contested evidence states both readings and the chosen one.
- Quotations match the source wording (ligatures normalised only).
- "Currently" claims are converted to "as of the chapter's writing".

## 10. Liên kết nguồn (Source links)

- [facts_and_data.md](../../knowledge_base/facts_and_data.md) — every row already page-cited.
- [_analysis_notes.md](../../knowledge_base/_analysis_notes.md) — damage (§3), inconsistencies (§4), `[KHÔNG RÕ]` register (§6).
- [README.md](../../knowledge_base/README.md) — citation conventions.
- [index.md](../../knowledge_base/index.md) — section-to-topic map for finding the right anchor.
- Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 1]`–`## [trang 80]`.

## 11. Nhật ký thay đổi (Change log)

| Date | Change |
|---|---|
| 2026-12-10 | Created; four evidence statuses fixed; discrepancy register linked |
