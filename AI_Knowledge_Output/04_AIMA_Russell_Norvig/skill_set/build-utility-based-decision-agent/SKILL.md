---
name: build-utility-based-decision-agent
description: Represent preferences as a utility function, check the axioms that license it, build a decision network, compute maximum expected utility, price information with VPI, and detect risk aversion. Use when a choice must be made under uncertainty and outcomes differ in desirability, not only in probability.
---

# Mục tiêu (Objective)

Turn desires plus beliefs into a defensible choice: the outcome space (complete states); a utility assignment with its **scale** stated; a check of the **axioms of utility theory**; a **decision network**; **EU for every action** and the **MEU** action; **VPI** per observation net of cost; and a risk-attitude verdict with the certainty equivalent.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when:** a one-shot choice trades probability against desirability; goals conflict so "achieve the goal" is not enough; a test or sensor could be bought before acting; money outcomes are large enough that expected monetary value misleads.

**Do NOT use when:** one goal dominates and is certain to be reached; the decision is **sequential** — utility then depends on a whole sequence of decisions, so an MDP/POMDP is required (Chapter 17) and this skill covers only the **one-shot** case; the probabilities are missing (fix the model first); no preference information exists — any utility would be invented.

# Đầu vào cần có (Required inputs)

| # | Input | If missing |
|---|---|---|
| 1 | Action set $A$ and evidence $E$ | stop — no choice to evaluate |
| 2 | Outcome space: complete states | stop — utilities attach to outcomes |
| 3 | $P(Result_i(A)\mid Do(A),E)$ from a causal model | stop — do not guess |
| 4 | Preferences, or a scale with anchors | `[KHÔNG RÕ: no preference data]` |
| 5 | Cost of each candidate observation | assume 0 and say so |

# Quy trình từng bước (Step-by-step procedure)

1. **Fix the frame.** Enumerate actions; make each outcome a **completely specified state** (airport case: catching the flight *and* the wait length); write $EU(A\mid E)=\sum_iP(Result_i(A)\mid Do(A),E)U(Result_i(A))$ (Eq. 16.1) and state that the agent is rational iff it picks the **MEU** action.
2. **Check the six axioms** on states or **lotteries** $L=[p_1,C_1;\dots;p_n,C_n]$: **Orderability** (one of $A\succ B$, $B\succ A$, $A\sim B$); **Transitivity**; **Continuity** $A\succ B\succ C\Rightarrow\exists p:[p,A;1-p,C]\sim B$; **Substitutability** $A\sim B\Rightarrow[p,A;1-p,C]\sim[p,B;1-p,C]$; **Monotonicity** $A\succ B\Rightarrow(p>q\iff[p,A;1-p,B]\succeq[q,A;1-q,B])$; **Decomposability** of nested lotteries into their compound probabilities. A non-transitive cycle $A\succ B\succ C\succ A$ over exchangeable goods is a **money pump** — repair the preferences before computing.
3. **Invoke the utility principle.** The axioms imply a real $U$ with $U(A)>U(B)\iff A\succ B$ and $U(A)=U(B)\iff A\sim B$, and $U([p_1,S_1;\dots])=\sum_ip_iU(S_i)$.
4. **Pin the scale.** With $u_\top=1$, $u_\bot=0$, assess a state against the **standard lottery** $[p,u_\top;(1-p),u_\bot]$: the indifferent $p$ **is** $U(S)$. Only $U'=k_1+k_2U$ is behaviour-neutral, so any monotonic transform (log money) gives a **value function**, not a utility. If $u_\bot$ is death, refusing to price a life undervalues it.
5. **Test the money trap.** Monotonic preference for money says nothing about lotteries: with $u(\$k)=5$, $u(\$k+3\text{M})=10$, $u(\$k+1\text{M})=8$, a coin flip for \$0/\$3M has EMV **\$1.5M** yet $EU(\text{accept})=7.5<8=EU(\text{decline})$. Empirically $U(S_{k+n})=-263.31+22.09\log(n+150{,}000)$: **logarithmic**, and reversed in debt.
6. **Classify risk attitude.** A decreasing slope gives $U(L)<u(S_{\text{EMV}(L)})$: **risk-averse**. Compute the **certainty equivalent** (50–50 \$1000/\$0 → **\$400**) and the **insurance premium** $=\text{EMV}-\text{CE}>0$, which justifies insurance. Near-linear $U$ over the range ⇒ **risk-neutral**, and EMV is then usable.
7. **Draw the decision network.** **Chance** node = oval (random variable whose distribution is indexed by its parents, decision nodes allowed); **decision** = rectangle (one here); **utility** = diamond (tabular or parameterised). Dropping outcome chance nodes gives a compiled **action-utility table**. **Future states are never evidence.**
8. **Evaluate.** Set evidence; for each decision value infer the posteriors of the utility node's parents; compute EU per action; return the argmax; state the inference cost (Chapter 14).
9. **Price information.** $\mathrm{VPI}_E(E_j)=\sum_kP(E_j{=}e_{jk}\mid E)EU(a_{e_{jk}}\mid E,E_j{=}e_{jk})-EU(a\mid E)$. Properties: always $\ge0$; **not additive**; **order-independent** ($\mathrm{VPI}_E(E_j,E_k)=\mathrm{VPI}_E(E_j)+\mathrm{VPI}_{E,E_j}(E_k)$). Sanity check: with $n$ blocks, one worth $C$, information is worth at most **$C/n$**. Choose the observation maximising $\mathrm{VPI}-\mathrm{Cost}$, else act — and flag the **myopic** limitation, since two observations together may pay where neither does alone.
10. **Report.** Recommended action, its EU, the runner-up gap, CE and risk verdict, the VPI table, and a sensitivity note. Check multiattribute structure before demanding $d^n$ numbers: **strict** and **stochastic dominance** first; **preference independence** ⇒ additive value $V=\sum_iV_i(x_i)$; **utility independence** ⇒ multiplicative utility. State that the theory is **normative, not descriptive**: in Allais (\$3000 surely vs 80% of \$4000, alongside 25% vs 20% of \$4000) **no $U$ fits**, read as irrationality or **regret**.

# Quy tắc & ràng buộc (Rules & constraints)

- Utilities attach to **complete states**; a partial-outcome score needs preference independence (additive) or utility independence (multiplicative) first.
- Never present EMV as MEU when amounts are large relative to wealth — show the curve.
- A utility number without its anchor pair is meaningless; publish $u_\top,u_\bot$ every time.
- Likelihood is not importance: the most probable diagnosis is worthless if a less likely one is fatal.

# Ví dụ (input → output)

**Input.** "A coin flip pays \$3M on heads, nothing on tails; or take \$1M certain. My utility: \$0→5, \$1M→8, \$3M→10."

**Output.** $EU(\text{bet})=0.5(10)+0.5(5)=7.5$; $EU(\text{take})=8$; **MEU = take the \$1M** although EMV says \$1.5M versus \$1M. Decreasing slope ⇒ **risk-averse**; the certainty equivalent lies below the EMV, so the premium paid for certainty is positive. Axioms assumed satisfied, so the comparison is legitimate; nothing is for sale, so VPI = 0.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Error | Fix |
|---|---|---|
| 1 | Using EMV as utility | Plot $U$; large stakes need a concave curve |
| 2 | Scoring partial outcomes as additive | Justify preference independence first |
| 3 | Comparing utilities from different scales | Compare only on one anchor pair |
| 4 | Claiming VPI is additive over observations | It is order-independent, not additive |
| 5 | Treating a future state as observed evidence | Future states are never evidence |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Outcomes are complete states; utility scale with both anchors published.
- [ ] Six axioms checked or explicitly assumed, with the consequence stated.
- [ ] EU computed for **every** action from Eq. 16.1; MEU action named with its EU and gap.
- [ ] Risk verdict derived from the shape of $U$, with CE and premium where money is involved.
- [ ] Decision network shows chance / decision / utility nodes and the evaluation order.
- [ ] VPI computed per observation, shown $\ge0$, compared with cost; myopia flagged; numbers traceable, nothing invented.

# Tham chiếu knowledge base (KB references)

- [Chapter 16 — Making simple decisions](../../knowledge_base/topics/16_making_simple_decisions.md) — primary source: Eq. 16.1, the six axioms, utility of money, CE/premium, scales, Allais box, multiattribute utility, decision networks, VPI.
- [Chapter 13 — Uncertainty](../../knowledge_base/topics/13_uncertainty.md) — decision theory as probability plus utility, and the `DT-AGENT` loop this skill fills in.
- [Chapter 14 — Probabilistic reasoning](../../knowledge_base/topics/14_probabilistic_reasoning.md) — the inference supplying $P(Result_i\mid Do(A),E)$.
- [Chapter 17 — Making complex decisions](../../knowledge_base/topics/17_making_complex_decisions.md) — sequential decisions, where one-shot MEU fails.

# Nguồn gốc (Provenance)

- Russell & Norvig, *AIMA*, 2nd ed., **Ch. 16** "Making Simple Decisions", PDF pp. 613–641 / book pp. 584–612 (book = PDF − 29); raw: `knowledge_base/raw/book/chapters/16_making_simple_decisions.md`.
- Quoted: \$400 certainty equivalent for 50–50 \$1000/\$0; $u$ = 5/10/8 with $EU=7.5$; $U=-263.31+22.09\log(n+150{,}000)$; Allais 80% of \$4000 vs \$3000; oil-block value $C/n$.
- Carried gaps: most display equations are missing from the text layer; three are marked `[KHÔNG RÕ]` in the topic file (stochastic-dominance definition, three-attribute multiplicative form, VPI display). The VPI formula here is that file's reconstruction, not a verbatim quote.
