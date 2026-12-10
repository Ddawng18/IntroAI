---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [skill, dòng phát triển thuật toán, lineage, DPLL, resolution, local search, BDD, mốc lịch sử]
last_processed: 2026-12-10
---

# Skill: trace-sat-algorithm-lineage

**Skill contract — the eleven headings below are mandatory and fixed.** 1 Purpose, 2 When to use, 3 Inputs, 4 Outputs, 5 Procedure, 6 Decision rules, 7 Worked example, 8 Response template, 9 Quality criteria, 10 Source links, 11 Change log.

## 1. Mục đích (Purpose)

Derive an algorithm's lineage **only** from the milestones the chapter actually states, so that a diagram of "DPLL → clause learning → VSIDS" or "GSAT → WalkSAT → Novelty+" is defensible edge by edge. The skill forbids adding edges that "everyone knows" but the excerpt never draws, and it forces each edge to carry a page.

## 2. Khi nào dùng (When to use)

- You need a lineage, a timeline or a dependency graph of SAT algorithms for teaching, a slide, or a literature review.
- Someone claims "X is the ancestor of Y" and you must test that claim against the Handbook.
- You are writing the history section of a paper and want each arrow to be traceable.
- You must decide whether a modern term (CDCL, look-ahead solver, portfolio) can be attached to a node of the chapter's tree — usually it cannot.

## 3. Đầu vào (Inputs)

1. The lineage question, phrased as "is A an ancestor of B?" or "what did A enable?".
2. [topics/03-dpll-resolution-and-solver-refinement.md](../../knowledge_base/topics/03-dpll-resolution-and-solver-refinement.md) — the DPLL/resolution spine, §1.14–1.18.
3. [topics/02-history-by-period.md](../../knowledge_base/topics/02-history-by-period.md) — the decade skeleton and its caveats about Figure 1.2.
4. [topics/04-tractable-classes-and-bdds.md](../../knowledge_base/topics/04-tractable-classes-and-bdds.md) and [topics/05](../../knowledge_base/topics/05-probabilistic-analysis-thresholds-and-local-search.md) — BDD and SLS branches.
5. [facts_and_data.md](../../knowledge_base/facts_and_data.md) §7 — the algorithm/system table with years and pages.
6. Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`.

## 4. Đầu ra (Outputs)

A **lineage table**: `from → to | relation type | evidence (trang N) | confidence`. Relation types are limited to four: *stated influence*, *stated replacement*, *stated extension*, *inferred co-evolution* (used only when the chapter describes both nodes in adjacent text without asserting a link). Plus a list of **forbidden edges** — plausible links the source does not support.

## 5. Quy trình (Procedure)

1. **Anchor both endpoints.** Find each node in [facts_and_data.md](../../knowledge_base/facts_and_data.md) §7 and note year + page.
2. **Search the chapter's own connectives** near the endpoints: "succeeded", "generalized", "extended", "replaced", "was shown to", "led to", "gave rise to". Example: DPP's ground resolution "used too much RAM", so Logemann and Loveland "changed the way variables are eliminated by employing the splitting rule" (trang 24) — that is a *stated replacement* edge DPP → DPLL.
3. **Record the page for each edge**, not for the pair.
4. **Test the reverse direction.** If the text only says "B was extended by A", you may write B → A (extension) but not A is the origin of B.
5. **Check for named mechanisms, not just names.** Clause learning exists because "tree resolution may contain a lot of redundancy" and DPLL discards branch information (trang 27, 29); the mechanism gives you the edge DPLL → clause learning even though no single sentence says "DPLL led to clause learning".
6. **Mark the cut-off.** Nothing after 2006 is dated (trang 57–58); an edge into 2007+ cannot be sourced here.
7. **Publish the forbidden edges** you rejected, with the reason.

## 6. Quy tắc quyết định (Decision rules)

| Evidence pattern in the text | Allowed edge | Example |
|---|---|---|
| "B was replaced by A because …" | B → A, replacement | DPP → DPLL (trang 24) |
| "A generalized B" | B → A, extension | Robinson's resolution generalised ground resolution (trang 24) |
| "A was extended by B" | A → B, extension | Resolution extended by Tseitin's rule (trang 24) |
| "the success of A sparked interest in B" | A → B, influence | GSAT → SLS research (trang 46) |
| Both described in one paragraph, no verb linking them | at most "inferred co-evolution", flagged | ZDD vs BDD (trang 36) |
| Node absent from the chapter (CDCL, DRAT, cube-and-conquer) | forbidden | — |
| Edge would rely on Figure 1.2's node positions | forbidden — the figure's layout is not machine-readable `[KHÔNG RÕ: Hình 1.2, tr.57–58]` | — |

## 7. Ví dụ (Worked example)

Question: *"Is DPLL the ancestor of VSIDS?"*

- DPLL is 1962 (89) (trang 24); DPLL left "variable choices in case no unit clauses or pure literals exist … undefined" (trang 28).
- Extensions of that choice were "proposed and analyzed in the 1980s through the early 2000s": shortest-clause (1990), majority rule (1986), probe-order (1997), greedy (2003) (trang 28).
- "Later, it was observed that the activity of variable assignment was an important factor in search space size. This led to the DLIS heuristic of GRASP (204) and eventually to the VSIDS heuristic of Chaff (223)" (trang 28).
- Edge: DPLL → (undefined-variable-choice gap) → activity-based branching → DLIS (GRASP, 1996) → VSIDS (Chaff, 2001). Two stated edges and one stated causal sentence, each with a page.
- Forbidden: "DPLL → CDCL" — "CDCL" never appears in the excerpt; clause learning does (trang 29), so write DPLL → clause learning.

## 8. Mẫu câu trả lời (Response template)

```
Lineage: A → B → C
1. A (year, author, [ref]) — what it established (trang N)
2. A → B: <relation type>; evidence: "<short quotation>" (trang N)
3. B → C: <relation type>; evidence: "<short quotation>" (trang N)
Cut-off: nothing after 2006 is dated (trang 57–58)
Forbidden edges: <plausible but unsupported link> — <reason>
Confidence: stated | inferred
```

## 9. Tiêu chí chất lượng (Quality criteria)

- Every edge has its own `(trang N)`; a page for the pair is not enough.
- Every year and every algorithm name matches [facts_and_data.md](../../knowledge_base/facts_and_data.md) §7.
- No edge rests on Figure 1.2's geometry.
- At least one forbidden edge is reported when the question invites a well-known but unsupported link.
- Relation type is one of the four allowed labels.
- "Inferred co-evolution" never appears without a flag.

## 10. Liên kết nguồn (Source links)

- [topics/03-dpll-resolution-and-solver-refinement.md](../../knowledge_base/topics/03-dpll-resolution-and-solver-refinement.md) — the spine and its proof-complexity ceiling.
- [topics/02-history-by-period.md](../../knowledge_base/topics/02-history-by-period.md) — decade skeleton.
- [facts_and_data.md](../../knowledge_base/facts_and_data.md) §7 — algorithms; §8 — bounds that motivate each step.
- [FAQ](../../knowledge_base/faq.md#5-when-did-dpll-appear-and-what-did-it-change-trang-24) — DPLL's origin.
- Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 22]`–`## [trang 47]`.

## 11. Nhật ký thay đổi (Change log)

| Date | Change |
|---|---|
| 2026-12-10 | Created; four relation types fixed; Figure 1.2 declared unusable for edges |
