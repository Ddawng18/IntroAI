---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [analysis notes, OCR, tái dựng, độ tin cậy, open questions, worklog]
last_processed: 2026-12-10
---

# Analysis notes / Ghi chú phân tích

Audit trail for the KB: what the OCR destroyed, how each damaged passage was
reconstructed, and what remains unknown. Every `[KHÔNG RÕ]` marker in the KB is
justified here.

## 1. Phương pháp / Method

1. Read the full 21-page extract plus `_inventory.md`.
2. Identified the structural units: §1, §2.1–2.3, §3.1–3.4, §4.1–4.3, Appendix A,
   Appendix B Experiments 1–4, references.
3. Transcribed all nine tables **before** writing prose, then recomputed every ratio, the
   clause-count formula, and the tree-size recursion (§5).
4. Wrote prose only from passages that survived transcription; everything else became a
   `[KHÔNG RÕ]` marker with the reason.
5. Cross-checked: every numeric claim in the topics traces to `facts_and_data.md`; every
   table cell traces to a line range of the raw file.

## 2. Bản chất lỗi OCR / OCR defect taxonomy

| Defect class | Examples | Effect | Handling |
|---|---|---|---|
| Symbol substitution | `v` for $\vee$; `/x`, `^` for $\wedge$; `--1`, `--,`, `7`, `~`, `n` for $\neg$; `5:` for $P_j$ | Formulas unreadable as printed | Normalised to the page-169 notation |
| Superscript/subscript loss | `2 -2` for $2^{-2}$; `N b_a` for $N_{b-1}$ | Formula ambiguity | Reconstructed from arithmetic (§3) |
| Table column collapse | Tables 5, 8 headers; Table 1 last rows | Column assignment ambiguous | Resolved by ratio arithmetic (§5) |
| Line-break interleaving | "Terminated / without / conclusion / at node / 748" | Numbers detached from cells | Re-paired using the printed ratio |
| Digit/letter confusion | `0.i82` → 0.182; `0.!09` → 0.109; `l/4` → 1/4 | Wrong digits if copied blindly | Cross-checked against the same instance in another table |
| Lost fields | Table 3 rows 1 and 7; Table 5 block labels | Missing metadata | Flagged, numbers preserved |
| Garbled clause structure | Fig. 1 fragment `-PnJ \P11` | Figure contents lost | Only the caption's facts are used |

## 3. Tái dựng / Reconstructions

| Reconstruction | Raw text | Justification |
|---|---|---|
| $W(S) = 3\cdot2^{-2} + 2^{-3} = 7/8$ | `3  2 -2 + 2 -3 = 7/8` (172) | With $N_2=3, N_3=1$: $3/4+1/8$ is the only reading giving 7/8 |
| $w(S_1^T)=w(S_2^T)=w(S_3^F)=1/8$; $w(S_2^F)=w(S_3^T)=1/4$ | `w(S2r)=w(S3 r)=1/8 ... w(Sf)= l/4` (173) | Unique assignment consistent with the clauses and with the paper naming $P_2{:=}F$, $P_3{:=}T$ |
| `letterlist(4) = {3}`, not `letterlist(5)` | `letterlist(5) = {3}` (173) | The four example clauses put $P_4$ in clause 3 only; no $P_5$ occurs |
| Table 1 rows 6–7: APEX 406 s / 940 s, cut-off nodes 748 / 838 | `Terminated 406 > 57 … at node 748` (177) | $406/7.083=57.3>57$, $940/5.020=187.3>187$; the ratio fixes the time column |
| Table 2 rows 3, 7: APEX 91.971 s / 456 s, nodes 201 / 618 | `Terminated 91.971 > 265` (178) | $91.971/0.347=265.0$, $456/2.140=213.1$ |
| Table 8: first pair standard, second non-standard; "Nodes" = APEX nodes | jumbled header (184) | The values 4, 43, 29, 41, 19, 7, 6 equal Table 4's APEX node counts |
| Table 8's `7 0.853` row is 100×10×3 | size field lost (184) | Table 4's 100×10×3 row is exactly `7 / 0.077 / 7 / 0.853` |
| Clause count $b + b\binom{s}{2} + s\binom{b}{2}$ | `b + b(2) + s(2) = 89 + s2 - 2s + sb` (185) | Reproduces the printed 372, 549, 775 at $(8,7),(9,8),(10,9)$ |
| $N_b = (N_{b-1}+1)(b-1)-1$ | `Nb=(Ub_a+l)(b-1)-I` (186) | Reproduces every printed 3, 11, 47, 239, 1439 and the extrapolations |
| DPLH-SEQ at $b=7$: 1439 nodes / 3.293 s | Table 9 column order (185) | The recursion reproduces the *first* node column |

## 4. Điểm chưa rõ / Consolidated `[KHÔNG RÕ]` list

1. **"Fathomed"** — used as a node flag, never defined (175–176, 181).
2. **Formal definition of satisfiability** — assumed, never stated (167, 169).
3. **Monotone-letter value** — spelled out for unit clauses, not for monotone letters (170).
4. **Heuristic cost / incremental scoring** — no complexity statement, no rescoring rule
   (172, 174).
5. **Tie-break for the $m_j$ rule** — unspecified (182).
6. **Table 3 rows 1 and 7** — letter count lost (178).
7. **Table 5 blocks 2–3** — size labels lost; only the stray "100x40" survives (180).
8. **Table 8 header** — column semantics reconstructed here, not printed cleanly (184);
   and 100×5×3 shows 6 standard nodes vs Table 4's 7 DPLH / 6 APEX (179, 184).
9. **"The trivial problem which our algorithm did not solve"** (168–169) — never attached to
   a specific Appendix B experiment; balls-and-slots is the most plausible referent.
10. **LOOP-II/III scoping** — the fathom test's nesting and "Current-Problem - the opposite
    of the existing child problem" (181).
11. **Contents of references [1], [2], [8], [10], [11]** — cited, not in this source; [1]
    is the acknowledged origin of the weight concept (173, 186).
12. **Generator details** — no seeds, no RNG, no repetition (176–177).
13. **The "Nodes" column of Table 6** — a single column whose ten values (14, 79, 33, 11,
    18, 46, 33, 30, 17, 27) equal the DPLH counts printed elsewhere (177–179); the paper
    does not say whether `XTT3` passes the same nodes (182).
14. **`L(i) = 0` handling** — page 173 says such a clause "is dropped", but a clause whose
    literals are all falsified is an inconsistency; dropping it would let an unsatisfiable
    branch report SAT. The skills prescribe the sound reading.
15. **Whether Mon can create units requiring another CC pass** — §2.2 stops CC then runs
    Mon (169–170); LOOP-I loops back to CC (181), suggesting iteration to fixpoint.

## 5. Kiểm chứng số học / Arithmetic verification

- All ratio columns were recomputed and reproduce every printed value to two decimals
  (disagreements are ≤0.01, consistent with rounding); full table in
  [facts_and_data.md](facts_and_data.md) §10.
- The tree-size recursion and its three extrapolations were checked term by term.
- The balls-and-slots clause formula was checked against all three extrapolation rows.
- Table 6's ten out-of-core/in-core ratios were computed: 2.89×–9.51×, consistent with
  "≈3 times or more".
- Table 2's `> 265` and `> 213` bounds were checked against the printed seconds.

## 6. Mức độ tin cậy / Confidence

| Claim class | Confidence | Basis |
|---|---|---|
| Table cells (after reconstruction) | High | Arithmetic cross-checks reproduce printed ratios and cross-table node counts |
| Algorithm statements (§2.2, §3.1, §3.4, Appendix A) | High | Prose well preserved; ambiguities local and flagged |
| Prose numbers (90 s, ⅓ s, 7 min, 2 s, 8–10×) | High | Plain prose on 168, 180 |
| Heuristic motivation | Medium | "Minimum weight" phrasing and the OCR of the per-letter example (172–173) |
| Fig. 1 contents | Low | Only the caption survives |
| Appendix B Experiment 3 | Medium | 5-step procedure legible; the worked example's constraints partly garbled (183–184) |

## 7. Những gì đã bỏ / Deliberate omissions

- OCR-mangled clause strings are not reproduced verbatim (e.g. Fig. 1's `-PnJ \P11`).
- Reference [1] is not summarised (unpublished, not in source).
- No CDCL, modern JW variants, or phase-transition theory: none is in this paper, and
  adding it would violate the no-invention rule.

## 8. Việc đã làm / Worklog

Read source + inventory (21 pages, 44 442 characters) → transcribed all nine tables →
recomputed ratios and formulas → wrote 6 topic files, routing, glossary, FAQ, these notes
→ derived 3 skills. Outputs: [facts_and_data.md](facts_and_data.md),
[topics/](topics/), [index.md](index.md), [glossary.md](glossary.md), [faq.md](faq.md),
[../../skill_set/README.md](../skill_set/README.md).
