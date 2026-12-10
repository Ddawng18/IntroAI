---
name: apply-probability-and-bayes
description: Build a sound probabilistic model of an uncertain domain (full joint distribution, factored via independence or conditional independence), compute conditional probabilities with marginalisation/conditioning and a normalisation constant, and apply Bayes' rule in the causal direction. Use when an agent must reason with degrees of belief instead of certainties — diagnosis, sensor interpretation, evidence combination, base-rate-sensitive decisions.
---

# Mục tiêu (Objective)

Turn a domain described in ordinary language into a **checkable probability model**, and answer queries against it without hand-waving. Concretely, this skill produces:

1. a **variable list** with domains (Boolean / discrete / continuous) and a declared random-variable naming convention;
2. a **joint distribution** — full joint when feasible, otherwise **factored** by independence or conditional independence, with the **number of independent numbers** stated;
3. a **query answer** $P(X \mid e)$ obtained by product rule → marginalisation/conditioning → normalisation, with the arithmetic shown;
4. a **Bayes' rule derivation** when the available numbers are causal $P(\text{effect} \mid \text{cause})$ and the query is diagnostic $P(\text{cause} \mid \text{effect})$;
5. an **explicit complexity statement** ($O(n)$ vs $O(2^n)$) so the reader knows whether the model scales.

The deliverable must always be accompanied by the assumptions that make it valid: independence claims, conditional independence claims, and the evidence the probabilities are conditioned on.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when:**
- The domain is uncertain because of **laziness** (too much work to write exceptionless rules) or **ignorance** — **theoretical** (no complete theory, e.g. medicine) or **practical** (tests not run). Logic then yields nothing actionable.
- A **logical** treatment fails the *qualification problem*: you cannot list every condition under which an action has its intended effect, so no plan can be proved to work.
- You need **diagnosis** (cause from effect), **sensor interpretation**, **evidence combination**, or **ranking hypotheses** by plausibility.
- A decision is **base-rate sensitive**: a rare disease with a 99%-accurate test still yields a small posterior — the classic case where intuition fails and Bayes' rule is required.
- You are preparing for decision theory: **Decision theory = probability theory + utility theory**.

**Do NOT use when:**
- The domain is genuinely deterministic and fully specified — plain logic/constraint reasoning is exact and cheaper.
- You want "degree of truth" rather than "degree of belief". Probability assigns a belief to a sentence that is itself true or false; **fuzzy logic** (AIMA §14.7) is the different notion you would be reaching for.
- You need to trade success probability against cost of deliberation — that is **utility/decision theory** (AIMA ch. 16–17), not probability alone.
- You are asked for an exact answer in a domain with hundreds of variables and no independence structure: the full joint is $O(2^n)$ and unusable. Say so and move to a factored representation (Bayesian networks, AIMA ch. 14) rather than pretending a table works.
- The question is *causal* ("if I intervene, what happens?") rather than *evidential*: $P(\text{effect} \mid \text{cause})$ supports diagnosis but not intervention. Flag the distinction.

# Đầu vào cần có (Required inputs)

| # | Input | Why | If missing |
|---|---|---|---|
| 1 | **The query** in the form $P(X \mid e)$ — query variable(s) `X`, evidence `e` | fixes what to compute | stop: an unfocused "what's the probability?" cannot be answered well-posed |
| 2 | **Evidence list** with observed values, and whether it is **all** the evidence | conditional probabilities are only valid for the evidence they are conditioned on | state `[UNKNOWN: evidence set]`; do not silently condition on a subset |
| 3 | **Random variables + domains** (Boolean, discrete with mutually exclusive & exhaustive values, or continuous) | determines notation and whether a table is possible | stop: cannot write a distribution |
| 4 | **Numbers**: priors $P(\text{cause})$, conditionals $P(\text{effect} \mid \text{cause})$, or a full joint table | the raw material | if only qualitative knowledge exists, say so; do not fabricate numbers |
| 5 | **Domain independence judgements** (which variables do not influence which) | source of scaling | assume the worst ($O(2^n)$) and state it |
| 6 | **Causal direction knowledge** (what causes what) | lets you use robust causal conditionals instead of fragile diagnostic ones | prefer collecting $P(e \mid c)$ |
| 7 | **Background evidence `e`** if any, for the conditionalised forms | Eq. (13.10) style generalisation | omit and note it |

# Quy trình từng bước (Step-by-step procedure)

## Step 1 — Fix the vocabulary before writing any number

1.1 List every **random variable** that matters; write names **capitalised** (`Cavity`, `Toothache`, `Weather`, `Catch`, $P_{ij}$, $B_{ij}$). Single lowercase letters are reserved for *unknown* variables in algebraic identities.

1.2 Give each a **domain**:
- Boolean: $\langle \text{true}, \text{false}\rangle$; abbreviate `Cavity = true` as `cavity` and `Cavity = false` as `¬cavity`;
- discrete: a **countable** domain whose values are **mutually exclusive and exhaustive**, e.g. `Weather ∈ ⟨sunny, rainy, cloudy, snow⟩`;
- continuous: a subset of the reals, e.g. $[0,1]$ or $[18,26]$; propositions may be inequalities ($X \le 4.02$).

1.3 Write values in **lowercase**. Fix the reading convention for `P`: $P(\text{Weather})$ is a **vector** over all values of the capitalised variable; $P(\text{Weather}, \text{cavity})$ is the four-element vector of conjunctions with `Cavity = true`.

1.4 Ask: is this domain **discrete**? If yes you may write tables. If continuous, you must write a **probability density function** and remember that $P(X = x)$ is a density, not a probability — $P(X = 20.5) = 0.125/°C$ means the probability of an *interval* around 20.5, in the limit, is $0.125 \times$ width. Density has units; probability has none.

## Step 2 — Enumerate atomic events to bound the problem

2.1 An **atomic event** is a complete assignment of values to all variables in the domain. With $n$ Boolean variables there are $2^n$.

2.2 Check the four properties you will rely on:
- atomic events are **mutually exclusive** (at most one holds);
- the set of all atomic events is **exhaustive** (at least one holds; their disjunction is logically equivalent to `true`);
- each atomic event **decides the truth of every proposition**;
- every proposition is **logically equivalent to the disjunction of the atomic events that entail it**.

2.3 Therefore, by the axioms, $P(a) = \sum_{e \in e(a)} P(e)$ — the probability of any proposition is the **sum of the probabilities of the atomic events in which it holds**. This is the single computational rule behind everything in Steps 4–6.

## Step 3 — Write the distribution (full joint, or factored)

3.1 **Full joint distribution**: a table specifying $P$ for every atomic event. For `Cavity`, `Toothache`, `Weather` that is $2 \times 2 \times 4 = 16$ entries. Declare it a **complete specification of the agent's uncertainty** and note that **every probabilistic query can be answered from it**.

3.2 **Check the axioms on the table** (this catches most transcription errors):
- $0 \le P(a) \le 1$ for every proposition;
- $P(\text{true}) = 1$, $P(\text{false}) = 0$;
- $P(a \vee b) = P(a) + P(b) - P(a \wedge b)$;
- the whole table sums to 1 (any single-variable distribution sums to 1; any joint distribution sums to 1 — view it as one "megavariable" over the cross product of domains);
- consequently $P(\neg a) = 1 - P(a)$ (derive it by substituting $\neg a$ for $b$ in axiom 3; the derivation is: $P(a \vee \neg a) = P(a) + P(\neg a) - P(a \wedge \neg a) \Rightarrow 1 = P(a) + P(\neg a)$).

3.3 **Factor** when independence is available. Independence of propositions `a`, `b` has three equivalent forms:
$$P(a \mid b) = P(a) \qquad P(b \mid a) = P(b) \qquad P(a \wedge b) = P(a)P(b)$$
and of variables `X`, `Y`:
$$P(X \mid Y) = P(X) \qquad P(Y \mid X) = P(Y) \qquad P(X, Y) = P(X)P(Y)$$
So a 32-entry joint over `Toothache, Catch, Cavity, Weather` collapses into an 8-entry table times a 4-entry table when weather is independent of dental problems; $n$ independent coin flips collapse into $n$ one-variable distributions.

3.4 **Be honest about independence.** Clean separation of whole variable sets is **rare**: any indirect connection breaks it, and "independent" subsets can still be large. If independence is unavailable, factor with **conditional independence** instead (Step 6).

3.5 **Count the independent numbers.** A table over $k$ Boolean variables has $2^k - 1$ independent numbers. Record the count before and after factoring (e.g. 7 → 5 in the dentistry example) so the reader can see the gain.

## Step 4 — Answer $P(X \mid e)$: product rule → marginalisation → normalisation

4.1 Start from the definition of conditional probability (valid whenever $P(b) > 0$):
$$P(a \mid b) = \frac{P(a \wedge b)}{P(b)}$$

4.2 Rewrite with the **product rule**, in either direction (conjunction commutes):
$$P(a \wedge b) = P(a \mid b)P(b) = P(b \mid a)P(a); \qquad P(X, Y) = P(X \mid Y)P(Y)$$
(product form is a **set** of equations between table entries, not a matrix product).

4.3 Introduce the **query variable(s) `X`**, the **evidence variables `E` with observed values `e`**, and the **hidden variables `Y`** (all remaining). Then
$$P(X \mid e) = \alpha\, P(X, e) = \alpha \sum_{y} P(X, e, y)$$
where the sum runs over all values of `Y` and $\alpha = 1/P(e)$ is the **normalisation constant** — the same constant for every value of `X`, chosen so the resulting distribution sums to 1. Note $X$, $E$, $Y$ together are the complete variable set, so $P(X,e,y)$ is a subset of the full joint.

4.4 Two mechanical rules you will use repeatedly:
- **marginalisation / summing out**: $P(Y) = \sum_{z} P(Y, z)$ — a distribution over `Y` is obtained by summing out all other variables from any joint containing `Y`;
- **conditioning**: $P(Y) = \sum_{z} P(Y \mid z)P(z)$ — the same move with conditional probabilities, via the product rule.

4.5 Worked pattern (dentistry, evidence `toothache`):
$$P(\text{Cavity} \mid \text{toothache}) = \alpha\,[P(\text{Cavity},\text{toothache},\text{catch}) + P(\text{Cavity},\text{toothache},\neg\text{catch})] = \alpha\,[(0.108, 0.016) + (0.012, 0.064)] = \alpha(0.12, 0.08) = \langle 0.6, 0.4\rangle.$$
Show the numerator sum, show $\alpha$ applied, then show the normalised pair — never jump straight to $\langle 0.6, 0.4\rangle$.

4.6 If you are implementing rather than hand-computing, the enumeration algorithm is:

```text
ENUMERATE-JOINT-ASK(X, e, P):
    for each value x_i of X:
        Q(x_i) ← ENUMERATE-JOINT(x_i, e, Y, [], P)     // Y = hidden variables
    return NORMALIZE(Q(X))

ENUMERATE-JOINT(X, e, vars, values, P):
    if EMPTY?(vars) then return P(x, e, values)
    Y ← FIRST(vars)
    return Σ_y ENUMERATE-JOINT(X, e, REST(vars), [y | values], P)
```

It is **complete** for discrete variables from a full joint and takes $O(2^n)$ time on a table of size $O(2^n)$ — state this, because it is why the method is a theoretical foundation rather than a practical tool.

## Step 5 — Use Bayes' rule when the numbers come in the causal direction

5.1 Equate the two product-rule forms and divide by $P(a)$:
$$P(b \mid a) = \frac{P(a \mid b)\,P(b)}{P(a)}$$
Multi-valued form: $P(Y \mid X) = \dfrac{P(X \mid Y)P(Y)}{P(X)}$. With background evidence `e`:
$$P(Y \mid X, e) = \frac{P(X \mid Y, e)\,P(Y \mid e)}{P(X \mid e)}$$
With normalisation (avoids ever estimating $P(e)$):
$$P(Y \mid X) = \alpha\, P(X \mid Y)\,P(Y)$$

5.2 **Always say which direction your numbers are in.** Diagnostic knowledge $P(\text{symptom} \mid \text{cause})$ is what a doctor usually has; the query is $P(\text{cause} \mid \text{symptom})$. Do not use a diagnostic number as if it were the posterior.

5.3 Worked pattern (meningitis):
$$P(s \mid m)=0.5,\quad P(m)=1/50{,}000,\quad P(s)=1/20 \;\Rightarrow\; P(m \mid s) = \frac{0.5 \times \frac{1}{50{,}000}}{\frac{1}{20}} = \frac{1}{5{,}000} = 0.0002.$$
Interpret it: even though meningitis indicates a stiff neck *strongly* (0.5), the posterior stays tiny because the **prior on stiff necks is much higher** than the prior on meningitis.

5.4 Prefer the normalised form when $P(e)$ is unknown:
$$P(M \mid s) = \alpha\,\langle P(s \mid m)P(m),\ P(s \mid \neg m)P(\neg m)\rangle .$$
Note the trade: you now need $P(s \mid \neg m)$ instead of $P(s)$ — "no free lunch", sometimes easier, sometimes harder. Say which you chose.

5.5 **Why use Bayes' rule at all?** Because causal knowledge is **robust** and diagnostic knowledge is **fragile**. If an epidemic raises $P(m)$, a doctor who knows $P(m \mid s)$ from pre-epidemic statistics cannot update it; a doctor who computes $P(m \mid s)$ from $P(s \mid m)$, $P(m)$, $P(s)$ sees the posterior rise proportionally. Crucially $P(s \mid m)$ is **unaffected** by the epidemic, because it reflects how the disease works. This model-based robustness is the reason probabilistic systems are feasible in the real world — use it as the argument whenever you choose the causal direction.

## Step 6 — Combine multiple pieces of evidence correctly

6.1 Brute force is $P(\text{Cavity} \mid \text{toothache} \wedge \text{catch}) = \alpha\langle 0.108, 0.016\rangle \approx \langle 0.871, 0.129\rangle$ — fine for two evidence variables, fatal in general.

6.2 Beware the naive reformulation:
$$P(\text{Cavity} \mid \text{toothache} \wedge \text{catch}) = \alpha\,P(\text{toothache} \wedge \text{catch} \mid \text{Cavity})\,P(\text{Cavity})$$
It requires the conditional probability of the **conjunction** for every value of `Cavity` — with $n$ evidence variables that is $2^n$ combinations. This is exactly what pushed early AI away from probability; do not reproduce the mistake.

6.3 Use **conditional independence** instead. Definition:
$$P(X, Y \mid Z) = P(X \mid Z)\,P(Y \mid Z), \qquad\text{equivalently}\quad P(X \mid Y, Z) = P(X \mid Z) \ \text{or}\ P(Y \mid X, Z) = P(Y \mid Z).$$
In the dentistry domain, toothache and catch are **not** independent (both are caused by a cavity) but **are** independent **given** `Cavity`:
$$P(\text{toothache} \wedge \text{catch} \mid \text{Cavity}) = P(\text{toothache} \mid \text{Cavity})\,P(\text{catch} \mid \text{Cavity}).$$
Note this is **stronger** than asserting independence for particular values only. Conceptually, `Cavity` **separates** the two effects because it is a direct cause of both.

6.4 Derive the factorisation and show it:
$$P(\text{Toothache},\text{Catch},\text{Cavity}) = P(\text{Toothache},\text{Catch} \mid \text{Cavity})P(\text{Cavity}) = P(\text{Toothache} \mid \text{Cavity})P(\text{Catch} \mid \text{Cavity})P(\text{Cavity}).$$
Then state the scaling consequence: with $n$ symptoms conditionally independent given the cause, the representation grows as $O(n)$, not $O(2^n)$.

6.5 If the domain matches the **one cause, many effects** pattern, write the **naive Bayes model** and name the assumption explicitly:
$$P(\text{Cause}, \text{Effect}_1, \ldots, \text{Effect}_n) = P(\text{Cause})\prod_{i=1}^{n} P(\text{Effect}_i \mid \text{Cause}).$$
Say plainly: "naive" because it is often used where the effects are **not** actually conditionally independent; in practice such systems can work surprisingly well even then. (Also known as a Bayesian classifier, or — by purists — the idiot Bayes model.)

## Step 7 — Sanity-check the answer

Run all six checks and report the ones that matter:

| Check | What it catches |
|---|---|
| Does $P(X \mid e)$ **sum to 1** over values of `X`? | missing normalisation |
| Is the **denominator** $P(e) > 0$? Did you actually compute $1/P(e)$ or fold it into $\alpha$? | division by zero / silently dropped constant |
| Are the **priors** consistent with the evidence base rate? | base-rate neglect |
| Does the answer **move in the right direction** with the evidence? | inverted conditionals |
| Did you condition on **exactly** the stated evidence, no more? | over-conditioning; treating $P(a\mid b)$ as an implication |
| For continuous variables: is the quantity a **density** (with units) or a **probability** (unitless)? | reporting $P(X = x)$ as a probability |

Also verify monotonic behaviour where the source gives it: if $P(m)$ rises (epidemic), $P(m \mid s)$ must rise.

## Step 8 — Reduce the state space before computing (the real skill)

8.1 Partition variables into **query**, **known**, **fringe** (adjacent to observed evidence) and **other**.

8.2 Exploit the fact that the evidence is **conditionally independent of `other` given `known`, `fringe`, and `query`**. Sum out `other` first: $\sum_{\text{other}} P(\text{other}) = 1$, so `other` disappears entirely.

8.3 Worked pattern (wumpus world, evidence `known ∧ b`):
$$P(P_{1,3} \mid \text{known}, b) = \alpha' \sum_{\text{fringe}} P(P_{1,3})\,P(b \mid \text{known}, P_{1,3}, \text{fringe})\,P(\text{fringe})$$
The sum over 12 unknown squares ($2^{12} = 4096$ terms) becomes a sum over a **2-variable fringe** — **four** terms. $P(b \mid \text{known}, \text{fringe})$ is 1 when the fringe is consistent with the observed breezes and 0 otherwise, so you are summing only over the **logical models** of the fringe that are consistent with the evidence.

8.4 Plug in priors and normalise: with the pit prior 0.2 per square (independent, so a configuration with $n$ pits has prior $0.2^n \times 0.8^{16-n}$),
$$P(P_{1,3} \mid \text{known}, b) = \alpha'\langle 0.2(0.04+0.16+0.16),\ 0.8(0.04+0.16)\rangle = \alpha'\langle 0.072, 0.16\rangle = \langle 0.31, 0.69\rangle,$$
and the analogous computation gives $P(P_{2,2} \mid \text{known}, b) \approx 0.86$. Say what it means operationally: **avoid $[2,2]$**. Probabilities are only useful when converted into a decision.

## Step 9 — Report the model, not just the number

Emit a report with: variable list & domains; evidence list; distribution (table or factorisation) with the independent-number count; the query; the derivation line by line; $\alpha$; the final normalised distribution; the complexity statement; and an explicit **assumptions** list (independence claims, conditional independence claims, what the priors mean). If any number was assumed rather than given, label it.

# Quy tắc & ràng buộc (Rules & constraints)

1. **Probability is degree of belief, not degree of truth.** $P(\text{cavity}) = 0.8$ means an 80% degree of belief in a sentence that is either true or false. Never write "80% true" for a probabilistic claim; that is fuzzy logic's notion, not this one.
2. **Every probability statement must name its evidence.** $P(a)$ is only valid with no other information; as soon as evidence arrives you must use $P(a \mid b)$. If evidence arrives *after* you quoted $P(a)$, restate the conditioned value.
3. **$P(a \mid b) = 0.8$ is not an inference rule.** It does not license "whenever `b`, conclude $P(a) = 0.8$": $P(a)$ is always the **prior**, and the statement is directly relevant **only when `b` is the only evidence**. With extra evidence `c`, the belief is $P(a \mid b \wedge c)$, which may bear little relation to $P(a \mid b)$ — `c` may settle `a` outright.
4. **Never violate the axioms.** An agent that does will behave irrationally in some circumstances: by de Finetti's argument (1931), inconsistent degrees of belief admit a set of bets that make it lose **every** time. Refusing to bet does not escape the argument, because every action (including inaction) is a bet and refusing to bet is like refusing to let time pass.
5. **Respect the $|$ precedence convention**: `|` has the lowest precedence, so $P(a \wedge b \mid c \vee d)$ means $P((a \wedge b) \mid (c \vee d))$. Parenthesise when in doubt.
6. **Normalise.** $1/P(e)$ is a constant across the values of the query variable; if your answers do not sum to 1, you dropped it or mis-summed.
7. **Distinguish independence from conditional independence.** Absolute independence says $P(X, Y) = P(X)P(Y)$ and is rare; conditional independence says $P(X,Y \mid Z) = P(X\mid Z)P(Y\mid Z)$ and is common. Two variables can be marginally dependent and conditionally independent given their common cause — and the converse failure mode (assuming conditional independence where it does not hold) is what makes naive Bayes "naive".
8. **Do not silently substitute one conditional direction for the other.** $P(e \mid c) \neq P(c \mid e)$. If you only have one, use Bayes' rule and say so.
9. **Prefer causal numbers.** $P(\text{effect} \mid \text{cause})$ is stable under changes in the prior of the cause; diagnostic statistics are not. Choose the robust direction and derive the other.
10. **State the complexity.** Any claim of practicality must be accompanied by $O(n)$ vs $O(2^n)$. Full joint tables are a theoretical foundation, not a practical tool.
11. **Continuous variables**: report densities as densities (with units) and probabilities as probabilities (unitless). Do not present $P(X = x)$ as a probability.
12. **Do not invent numbers.** If a prior or conditional is not in the source or supplied by the user, write `[UNKNOWN: no data]` and either stop or show the formula with the symbol unbound.
13. **Mark out-of-source reasoning** explicitly (`> Out-of-source note: …`) and cite pages for every factual claim.

# Ví dụ (input → output)

## Example A — the meningitis query

**Input.** "Meningitis causes a stiff neck 50% of the time. 1 in 50,000 patients has meningitis. 1 in 20 patients has a stiff neck. What is the probability a patient with a stiff neck has meningitis?"

**Output.**
- Variables: $M$ (Boolean), $S$ (Boolean). Query $P(M \mid s)$; evidence $s$; hidden variables: none.
- Given: $P(s \mid m) = 0.5$; $P(m) = 1/50{,}000 = 2\times10^{-5}$; $P(s) = 1/20 = 0.05$.
- Bayes: $P(m \mid s) = \dfrac{0.5 \times 2\times10^{-5}}{0.05} = \dfrac{10^{-5}}{0.05} = 2\times10^{-4} = 1/5000$.
- Check: $P(m \mid s) + P(\neg m \mid s) = 1$ (the complement is $1 - 0.0002$).
- Interpretation: 1 in 5000. The strong likelihood ratio (0.5) is swamped by the **base rate**: stiff necks are 2500× more common than meningitis.
- Robustness note: if an epidemic raises $P(m)$, this posterior rises proportionally; $P(s \mid m)$ does not change.

## Example B — two pieces of evidence in the dentistry domain

**Input.** Full joint table for `Toothache`, `Catch`, `Cavity`; query $P(\text{Cavity} \mid \text{toothache} \wedge \text{catch})$.

**Output.**
- Variables: three Boolean; full joint is a $2\times2\times2$ table summing to 1 (verified: cavity row 0.2, ¬cavity row 0.8).
- Direct route: $\alpha\langle 0.108, 0.016\rangle = \langle 0.108/0.124,\ 0.016/0.124\rangle \approx \langle 0.871, 0.129\rangle$.
- Bayes route: $\alpha P(\text{toothache} \wedge \text{catch} \mid \text{Cavity})P(\text{Cavity})$ — requires the conditional of a **conjunction**, which needs $2^n$ numbers for $n$ evidence variables. Escalate to conditional independence:
$$P(\text{Cavity} \mid \text{toothache} \wedge \text{catch}) = \alpha\,P(\text{toothache}\mid\text{Cavity})\,P(\text{catch}\mid\text{Cavity})\,P(\text{Cavity}).$$
- Information needed now equals the per-evidence case: the prior plus one conditional per effect. Independent-number count: 7 (raw table) → 5 (factored).
- Assumption to state: toothache and catch are conditionally independent given cavity (they have a common cause and no direct influence on each other).

## Example C — "is [2,2] safe?" in the wumpus world

**Input.** Breeze observed in `[1,2]` and `[2,1]`, no breeze in `[1,1]`; `[1,1]`, `[1,2]`, `[2,1]` known pit-free; each other square has a pit with independent probability 0.2.

**Output.**
- Variables: $P_{ij}$ for every square; $B_{ij}$ only for observed squares.
- Full joint factorisation: $P(\text{breezes} \mid \text{pits}) \times \prod P(P_{ij})$, where the first factor is 1 iff the breezes are exactly adjacent to the pits.
- Naive summation: 12 unknown squares ⇒ $2^{12} = 4096$ terms.
- Reduced: `fringe` = $\{P_{2,2}, P_{3,1}\}$ (2 variables ⇒ 4 terms), `other` = 10 squares summed to 1.
- Result: $P(P_{1,3}) = \langle 0.31, 0.69\rangle$; $P(P_{2,2} \text{ has pit}) \approx 0.86$.
- Decision: move to `[1,3]` or `[3,1]`; avoid `[2,2]`. The logical agent had no basis for this choice at all.
- Complexity: $O(2^{12})$ → $O(2^2)$ for the fringe summation, thanks to conditional independence of the breezes given the fringe.

## Example D — the base-rate trap (a 99%-accurate test for a rare disease)

**Input.** "I tested positive; the test is 99% accurate both ways; the disease strikes 1 in 10,000."

**Output.**
- Variables: $D$ (disease), $T$ (test positive). Given $P(t \mid d) = 0.99$, $P(\neg t \mid \neg d) = 0.99$, $P(d) = 10^{-4}$.
- Derive the required complement: $P(t \mid \neg d) = 1 - P(\neg t \mid \neg d) = 0.01$.
- Bayes: $P(d \mid t) = \dfrac{0.99 \times 10^{-4}}{0.99 \times 10^{-4} + 0.01 \times (1 - 10^{-4})} = \dfrac{9.9\times10^{-5}}{9.9\times10^{-5} + 9.999\times10^{-3}} \approx 0.0098$.
- So roughly **1%**, not 99%. The rarity is the good news: false positives from the huge healthy population dominate.
- State the assumption: the two error rates are the only relevant numbers, and the test result is the only evidence.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Error | Symptom | Fix |
|---|---|---|---|
| 1 | **Base-rate neglect** | "99% accurate test ⇒ 99% chance I have it" | Always combine with the prior via Bayes' rule; compute the denominator explicitly (Example D: ≈1%) |
| 2 | **Inverting the conditional** | Reporting $P(e \mid c)$ as $P(c \mid e)$ | Use Bayes' rule; label which direction each number is in |
| 3 | **Treating $P(a \mid b)$ as an implication** | "Whenever `b`, $P(a) = 0.8$" | $P(a)$ is the prior; the statement is relevant only when `b` is the sole evidence; with `c` use $P(a\mid b\wedge c)$ |
| 4 | **Forgetting the normalisation constant** | Answers do not sum to 1 | Apply $\alpha = 1/P(e)$; verify the sum |
| 5 | **Conditioning on more evidence than stated** | Posterior too sharp | Condition on exactly `e`; if more evidence is available, incorporate it explicitly |
| 6 | **Assuming absolute independence where only conditional independence holds** | Wrong factored table | Check the direction: cavity makes toothache and catch dependent, not independent; the independence appears only *given* the cause |
| 7 | **Assuming conditional independence where it does not hold** | Overconfident naive Bayes | Say the assumption out loud; the source notes naive Bayes often survives violations but you must not hide the assumption |
| 8 | **Writing the conditional of a conjunction** | Model needs $2^n$ numbers | Factor by conditional independence *before* estimating |
| 9 | **Confusing density with probability** | "There is a 12.5% chance it is exactly 20.5 °C" | $P(X=20.5)$ is a density; probabilities come from intervals |
| 10 | **Confusing degree of belief with degree of truth** | "80% true" | Probability is about the agent's belief; truth is bivalent |
| 11 | **Ignoring which evidence set a published number belongs to** | Prior used as posterior (e.g. quoting $P(m)$ when asked $P(m\mid s)$) | Re-derive with Bayes' rule from the stated evidence |
| 12 | **Beliefs violating the axioms** | Incoherent set of probabilities | Check $P(a \vee b) = P(a)+P(b)-P(a\wedge b)$; a violating agent is exploitable by a Dutch book |
| 13 | **Using a full joint table at scale** | $O(2^n)$ blow-up in a realistic domain | Move to a factored representation; state the complexity |
| 14 | **Quoting an answer without the decision it supports** | Numbers no one can act on | Convert to a choice (e.g. "avoid $[2,2]$") |
| 15 | **Inventing a prior to make the arithmetic work** | Confident number with no source | Write `[UNKNOWN: no data]` and leave the symbol unbound |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Every random variable listed with a **capitalised** name, a **declared domain**, and **lowercase** values.
- [ ] Query stated as $P(X \mid e)$; evidence set written out explicitly.
- [ ] Distribution written as a table **or** as an explicit factorisation; **independent-number count** given before and after factoring.
- [ ] The distribution is verified to **sum to 1**, and $P(\neg a) = 1 - P(a)$ is available where used.
- [ ] The derivation uses the **product rule**, then **marginalisation/conditioning**, then **$\alpha$**; each step is shown with numbers.
- [ ] Final distribution **sums to 1** over the query variable.
- [ ] Any Bayes' rule use **names the direction** of each supplied number, and (when relevant) argues the **causal robustness** reason.
- [ ] Multiple evidence is combined using **conditional independence**, not the conditional of a conjunction; the independence claim is stated as an assumption.
- [ ] If a naive Bayes model is used, the conditional-independence assumption is **labelled**, including the warning that it may be false.
- [ ] Complexity stated: $O(2^n)$ for table enumeration; $O(n)$ when conditional independence is exploited.
- [ ] Continuous quantities identified as densities; no density reported as a probability.
- [ ] All numbers traceable to the source or to the user; assumed numbers labelled; nothing invented.
- [ ] The answer includes an operational reading (what to do with the probability).
- [ ] No `TODO`; page references present for claims drawn from the book.

# Tham chiếu knowledge base (KB references)

- [Chapter 13 — Uncertainty](../../knowledge_base/topics/13_uncertainty.md) — the primary source: §13.1 degrees of belief and decision theory, §13.2 notation/atomic events/product rule, §13.3 axioms and de Finetti, §13.4 inference and `ENUMERATE-JOINT-ASK`, §13.5 independence, §13.6 Bayes' rule and conditional independence, §13.7 the wumpus computation.
- [Chapter 12 — Planning and acting in the real world](../../knowledge_base/topics/12_planning_real_world.md) — why purely logical agents cannot act under uncertainty, and the non-probabilistic regimes that Chapter 13 supersedes.
- [Chapter 14 — Probabilistic reasoning](../../knowledge_base/topics/14_probabilistic_reasoning.md) — Bayesian networks: the formal representation of the conditional independences this skill exploits by hand.
- [Chapter 7 — Logical agents](../../knowledge_base/topics/07_logical_agents.md) — the wumpus world used in Example C, and the logical treatment the probabilistic one improves on.
- [Chapter 5 — Constraint satisfaction](../../knowledge_base/topics/05_constraint_satisfaction.md) — random variables play a role analogous to CSP variables (the source makes this comparison explicitly).
- [Skill: plan-under-uncertainty](../plan-under-uncertainty/SKILL.md) — the sibling skill for the planning side; escalate here when success probabilities and utilities must be traded.

# Nguồn gốc (Provenance)

- Russell & Norvig, *Artificial Intelligence: A Modern Approach*, 2nd ed., **Chapter 13** "Uncertainty", book pages **462–491** / PDF pages **491–520**.
- Raw extraction: `knowledge_base/raw/book/chapters/13_uncertainty.md`. Book page = PDF page − 29.
- Page anchors for the rules above: degrees of belief and laziness/ignorance (PDF 492–493); decision theory and MEU (494–495); `DT-AGENT` (495); propositions/domains (496–497); atomic events (497–498); prior and full joint (497–499); density example (499); conditional probability and product rule (499–500); axioms (500–501); the probability-interpretation box, reference class, principle of indifference (501–502); $P(\neg a)$ derivation and Eq. (13.2) (502–503); de Finetti and the betting table (503–504); marginalisation, conditioning, $\alpha$, Eq. (13.6) (504–506); `ENUMERATE-JOINT-ASK` and $O(2^n)$ (506); independence (506–508); Bayes' rule (508–509); meningitis (509–510); conditional independence and naive Bayes (510–512); wumpus computation (512–515); summary (515–516).
- **Known extraction gap**: every *display equation* in this chapter is missing from the text layer (equations were images). The formulas in this skill are the book's formulas, reconstructed from (a) the sentence immediately following each gap, (b) the equation numbers the book re-cites, and (c) the arithmetic the book itself performs. Each reconstruction is justified at the corresponding point in the Chapter 13 topic's "Ngoại lệ & cảnh báo" section. Two OCR number errors are corrected with arithmetic proof: "1150,000" → **1/50 000** and "1120" → **1/20** (they must yield 1/5000); the joint-table cell "0.0108" → **0.008** (the cavity row must sum to 0.2).
- Out-of-source note: the six-row sanity-check table in Step 7, the Step 9 report structure, and Example D's framing are editorial devices of this skill, not text from the book (the numbers in Example D are computed from the inputs given in the example, not quoted from AIMA).
