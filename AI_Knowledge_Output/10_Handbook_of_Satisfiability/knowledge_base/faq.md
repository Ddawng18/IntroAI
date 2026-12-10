---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [FAQ, câu hỏi thường gặp, tra cứu nhanh, ngưỡng, DPLL, glossary, giới hạn nguồn]
last_processed: 2026-12-10
---

# FAQ — 14 questions answered from the excerpt (Câu hỏi thường gặp)

Answers are ordered from concept to caveat; question 14 states what the source cannot answer.

## 1. What is satisfiability, exactly? (trang 8)

It is the **semantic version of consistency**. A set `{p1,...,pn}` is satisfiable iff there is some structure `A` in which all its formulas are true: `A |= p1` and … and `A |= pn` (trang 8). Because validity and consistency are interdefinable through negation, satisfiability also "characterizes" validity: `p1,...,pn |= q` iff `{p1,...,pn, ¬q}` is unsatisfiable (trang 8).

## 2. Who wrote Chapter 1 and who contributed? (trang 7)

**John Franco and John Martin**, "with sections contributed by Miguel Anjos, Holger Hoos, Hans Kleine Büning, Ewald Speckenmeyer, Alasdair Urquhart, and Hantao Zhang" (trang 7). The chapter's own byline credits Urquhart with Section 1.16, Speckenmeyer with 1.18, Hoos with 1.23, Zhang with 1.24, Anjos with 1.25 and Kleine Büning with 1.27 (trang 25, 29, 46, 47, 48, 54).

## 3. When did the formal notion of satisfiability appear? (trang 9–10, 20)

"Over 2000 years" passed before the syntax/semantics distinction "was clearly enunciated by Tarski in the 1930s", so "the formal notion of satisfiability was absent until then, even though it was informally understood since Aristotle" (trang 9–10). The precise notion for first-order logic is dated to the 1930s in Tarski's work (trang 20).

## 4. Who invented the first logic machine? (trang 14)

Per Gardner (118), "the first logic machine, that is the first machine able to solve problems in formal logic (in this case syllogisms), was invented by Charles Stanhope, 3rd Earl Stanhope (1753-1816)"; it used methods similar to Venn circles and solved numerical syllogisms such as 8 of 10 pigeons in holes (trang 14).

## 5. When did DPLL appear and what did it change? (trang 24)

DPLL is the algorithm of Davis, Logemann and Loveland (89) (1962). DPP eliminated variables by ground resolution; because that "used too much RAM, which was quite limited in those days", they replaced elimination by recursive 0/1 assignment (trang 24). The 1958 unpublished NSA manuscript (90) already contained "all the essentials of modern DPLL variants": the unit-clause rule, the pure-literal rule, elimination of atomic formulas, and splitting (trang 23–24).

## 6. What exactly is in the Glossary? (trang 59–61)

Eleven entries: algebraic structure, Boolean algebra, epistemic modifier, formal language, homomorphism, interpretation, modal modifier, model, prenex form, structure, theory (trang 59–61). Each headword carries the page of Chapter 1 where it is used; every definition is transcribed verbatim in [glossary.md](glossary.md). Notably, the glossary has **no** entry for clause, literal, resolution, DPLL or satisfiability itself (trang 59–61).

## 7. What is the satisfiability threshold, and what are the known values? (trang 41–45)

It is the density `rk` at which random `(n,m,k)`-CNF crosses from probably satisfiable to probably unsatisfiable; Friedgut (115) (1999) proved sharp thresholds exist (trang 45). Known values: `r2 = 1` (trang 44); `rk = 2^k ln(2) − O(k)` (trang 41); for `k = 3` experiments give `r3 ≈ 4.25`, the proved lower bound is `3.52`, and the upper bound is "just over 4.5" (trang 41, 44).

## 8. What is the "easy-hard-easy" phenomenon? (trang 44)

It is the observation, traced to Mitchell, Selman and Levesque (217) (1992), that random formulas are easy far below the threshold, hardest near it, and easy again above it (trang 44). Cheeseman (60) (1991) attributes the hardness to long "backbones", and statistical mechanics drew the analogy with spin-glass phase transitions (220; 213) (trang 44).

## 9. Which algorithms are named after 1990? (trang 28–29, 46–47)

DPLL heuristics: shortest-clause rule (59; 63) (1990), probe-order backtracking (238) (1997), Jeroslow-Wang weights (163) (1990); systems: **GRASP** (204) (1996) and **Chaff** (223) (2001) with VSIDS, watched literals and restarts; local search: **GSAT** (262) (1992), **HSAT** (120) (1993), **GWSAT** (260) (1993), **WalkSAT** (261) (1994), **WalkSAT/Tabu** (206) (1997), **Novelty+** (153; 154) (1998), **Adaptive Novelty+** (155) (2002), **SAPS** (157) (2002), **G2WSAT** (196) (2005), **DDFW** (158) (2006); pseudo-Boolean: **PBS/PBS4** (14; 12), **Galena** (55), **Pueblo** (265) (trang 28–29, 46–47, 54).

## 10. What is clause learning, in one sentence? (trang 29)

Conflict analysis at a falsified node identifies the responsible variables `Vs`, and saving that inference as a clause means "backtracking can immediately be applied to avoid repeating a search that previously ended with no solution"; its "power comes from turning what would be a tree-like search space into a DAG-like search space" (trang 29).

## 11. Why are BDDs in a SAT history? (trang 35–36)

Because they were "considered for a while to be the best way to handle some problems that are rooted in real applications, particularly related to circuit design, testing, and verification", and because they are in some ways complementary to search (trang 35). Their structural advantage — "no subproblem is represented more than once" — is defined against "the tree-like search spaces of DPLL implementations of the 1980s" (trang 35).

## 12. What are the best MAX-SAT and MAX-2-SAT bounds quoted? (trang 47–48)

MAX-SAT: `O(L2^{m/2.36})` and `O(L2^{L/6.89})`, with a branch-and-bound algorithm achieving `O(b2^n)` where `b ≃ L/n` (trang 47–48). MAX-2-SAT: `O(m2^{m/3.44})` (1999) → `O(m2^{m/2.88})` (2000) → `O(m2^{m/5})` (2003), and `O(n2^n)` from branch-and-bound (trang 48). Approximation: 0.87856 (Goemans-Williamson), 0.931 (Feige-Goemans), 0.7846 (Asano-Williamson), against Håstad's `21/22` and `7/8` inapproximability bounds (trang 49–50).

## 13. Does the excerpt cover anything after 2006? (trang 57–58)

No. Figure 1.2's axis ends at 2006 (trang 57–58) and no later event is dated in the running text; the most recent bibliography items run to 2008 (e.g. [286], trang 79) but their content is not described in Chapter 1. So answers must be phrased as "as of the chapter's writing" (trang 47, 51).

## 14. What can I *not* answer from this source? (trang 3, 62)

Anything about Handbook chapters other than Chapter 1, Chapter 2 and the Bibliography: the Contents lists only these three parts in the excerpt (trang 3). Also unavailable: whatever stood on pages 2, 4, 5, 6 and 62, which have no text layer, and the readable structure of Figures 1.1 and 1.2 (trang 39, 57–58) `[KHÔNG RÕ: tr.2, 4, 5, 6, 62 không có lớp văn bản; Hình 1.1/1.2 không đọc được]`.

## Nguồn gốc

Answers are compiled from Chapter 1 (trang 7–58), Chapter 2 (trang 59–61) and the Contents page (trang 3). Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`.
