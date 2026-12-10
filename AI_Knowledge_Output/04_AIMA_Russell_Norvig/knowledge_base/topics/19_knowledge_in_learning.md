---
source: AIMA 2nd edition PDF, Chapter 19 "Knowledge in Learning", PDF pp. 707-740 (book pp. 678-711)
topics: [knowledge in learning, prior knowledge, entailment constraint, explanation-based learning, relevance-based learning, determinations, inductive logic programming, FOIL, inverse resolution, inductive bias]
last_processed: 2026-12-09
---

# Chapter 19 — Knowledge in Learning (Kiến thức trong học)

## Bản đồ tiết mục (Section map)

|Mục|Tiêu đề|Tóm tắt 1 dòng|Trang PDF|
|---|---|---|---|
|19|Knowledge in Learning (intro)|Prior knowledge|707|
|19.1|A Logical Formulation of Learning|Logical hypotheses|708|
|19.1.1|Examples and hypotheses|Descriptions; extension|707|
|19.1.2|Current-best-hypothesis search|Repaired single hypothesis|709|
|19.1.3|Least-commitment search|Version space; S and G sets|712|
|19.2|Knowledge in Learning|Entailment constraint|716|
|19.2.1|Some simple examples|Four fast generalizations|716|
|19.2.2|Some general schemes|EBL, RBL, KBIL|717|
|19.3|Explanation-Based Learning|Rules from one example|719|
|19.3.1|Extracting general rules from examples|Variabilized proof tree|720|
|19.3.2|Improving efficiency|Operationality|722|
|19.4|Learning Using Relevance Information|Determinations|723|
|19.4.1|Determining the hypothesis space|Basis vocabulary|724|
|19.4.2|Learning and using relevance information|RBDTL; NP-complete|724|
|19.5|Inductive Logic Programming|KBIL in Horn clauses|726|
|19.5.1|An example|Grandparent relational|728|
|19.5.2|Top-down inductive learning methods|FOIL|730|
|19.5.3|Inductive learning with inverse deduction|Inverse resolution|732|
|19.5.4|Making discoveries with inductive logic programming|Predicate invention|734|
|19.6|Summary|Take-aways|736|
|—|Bibliographical and historical notes|Grue; history|737|
|—|Exercises|19.1-19.7|739|

## Tóm tắt (Summary)

Earlier chapters search a hypothesis space from "a bias such as 'simpler is better'", as if "before you can learn something new, you must first forget (almost) everything you know." Chapter 19 adds prior knowledge, mostly first-order theories: find $H$ which, with the descriptions, entails the classifications, often given background $B$. Entailment constraints order the techniques.

## Nội dung chi tiết (Detailed content)

### 19.1 A Logical Formulation of Learning

Descriptions, classifications and hypotheses are sentences. Each hypothesis is $\forall x\ Q(x)\Leftrightarrow C_i(x)$, with $C_i$ a **candidate definition** whose examples form the **extension**, so differing extensions are inconsistent; the space holds "all hypotheses $(H_1,\dots,H_n)$ that the learning algorithm is designed to entertain". A **false negative** (predicted negative, actually positive) or **false positive** eliminates the hypothesis as resolution eliminates a literal. (trang 707-709)

### 19.1.1 Examples and hypotheses

Example $X_i$ has description $D_i(X_i)$ and classification $Q(X_i)$ or $\neg Q(X_i)$; attributes are unary predicates. The Figure 18.6 tree gives Eq. 19.1:

$$\forall r\ WillWait(r)\Leftrightarrow Patrons(r,Some)\lor[Patrons(r,Full)\land Hungry(r)\land Type(r,French)]\lor[Patrons(r,Full)\land Hungry(r)\land Type(r,Thai)]\lor[Patrons(r,Full)\land Hungry(r)\land Type(r,Burger)] \tag{19.1}$$

[KHÔNG RÕ: raw còn liên từ $\neg Fri/Sat$ bị tách dòng, không rõ thuộc nhánh nào.] (trang 707-708)

### 19.1.2 Current-best-hypothesis search

A **generalization** enlarges the extension for a false negative, a **specialization** shrinks it for a false positive; since $C_1$ generalizes $C_2$ iff $\forall x\ C_2(x)\Rightarrow C_1(x)$, dropping conditions generalizes and adding them specializes (Mill, 1843).

```
CURRENT-BEST-LEARNING(examples):
  H <- hypothesis consistent with first example
  for each e: if false positive then H <- consistent specialization
              if false negative then H <- consistent generalization
              if none exists then fail
```

On restaurant data: $H_1=Alternate$; $H_2$ adds $Patrons(Some)$; $H_3$ drops $Alternate$; $H_4$ adds $Patrons(Full)\land Fri/Sat$. It is nondeterministic and backtracks in a doubly exponential space. (trang 709-711)

### 19.1.3 Least-commitment search

Keep all consistent hypotheses: the **version space** of candidate elimination, bounded by the most general **G-set** and most specific **S-set**, initialized to $\{True\}$ and $\{False\}$; nothing consistent lies outside, nothing inconsistent inside. A false positive kills $S_i$, a false negative replaces $S_i$ by its immediate generalizations, and symmetrically for $G_i$. Noise collapses the space and unlimited disjunction leaves one S- and one G-member. (trang 712-715)

### 19.2 Knowledge in Learning

An explanatory hypothesis satisfies the **entailment constraint**

$$Hypothesis \land Descriptions \models Classifications \tag{19.3}$$

with Hypothesis the unknown. Unrestrained, $Hypothesis=Classifications$ satisfies it trivially, so Ockham's razor prefers small consistent hypotheses. (trang 715-716)

### 19.2.1 Some simple examples

Zog toasting a lizard on a stick convinces onlookers of a general principle of painless cooking; a traveller hearing one Brazilian speak Portuguese concludes Brazilians speak Portuguese but not that all are named Fernando; a student generalizes copper's density but not its mass. (trang 716-717)

### 19.2.2 Some general schemes

With $E=Descriptions\land Classifications$ the evidence, $H$ the hypothesis and $B$ the background, the evidential relation is entailment.

- **EBL**: $H\land Descriptions\models Classifications$, with $B$ sufficient to explain $H$, so nothing factually new is learned.
- **RBL**: additionally $B\land Descriptions\land Classifications\models H$, with $B$ about feature *relevance*; deductive.
- **KBIL**: $B\land H\land Descriptions\models Classifications$ — knowledge-based inductive learning, studied as inductive logic programming (ILP).

[KHÔNG RÕ: thuật ngữ "evidential relations" không có trong raw; chương dùng "entailment constraint".] (trang 717-719)

### 19.3 Explanation-Based Learning

EBL generalizes from a single explanation: memoization only caches the derivative of $x^2$ as $2X$, while EBL extracts $\forall u\ ArithmeticUnknown(u)\Rightarrow Derivative(u^2,u)=2u$. Differentiating $x^2$ costs "136 proof steps, of which 99 are on dead-end branches". (trang 719-720)

### 19.3.1 Extracting general rules from examples

On $Simplify(1\times(0+X))$ the rules $Rewrite(1\times u,u)$, $Rewrite(0+u,u)$ and $Primitive(u)\Rightarrow Simplify(u,u)$ prove the answer $X$, while a parallel variabilized proof binds $x$ to 1 and $y$ to 0. Its leaves give $Rewrite(1\times(0+z),0+z)\land Rewrite(0+z,z)\land ArithmeticUnknown(z)\Rightarrow Simplify(1\times(0+z),z)$; the first two conditions hold for all $z$ and drop out, but $ArithmeticUnknown(z)$ stays because $z=2\times3$ simplifies to 6, not $2\times3$. (trang 720-722)

### 19.3.2 Improving efficiency

Any partial subtree yields a rule: pruning at $Primitive$ gives $Primitive(z)\Rightarrow Simplify(1\times(0+z),z)$. Extra rules raise the branching factor, derived rules must repay it, and **operationality** (a subgoal is "easy") guides pruning while trading against generality; speedup assumes future problems resemble past ones, and Minton (1988) showed EBL can slow a program. (trang 722-723)

### 19.4 Learning Using Relevance Information

A **determination** (functional dependency), in Davies's (1985) notation $Nationality(x,n)\longrightarrow Language(x,l)$, makes one predicate a function of others. Likewise $Material(x,m)\land Temperature(x,t)\longrightarrow Conductance(x,p)$; generalizations follow deductively. A footnote limits the language rule to one language per person, needing amendment for Switzerland and India. (trang 723-724)

### 19.4.1 Determining the hypothesis space

Determinations cannot predict all nationalities from one example; they limit hypotheses. For conductance one ignores mass, ownership and the current president, while terms determined by material and temperature (molecular structure, thermal energy) stay admissible; they "specify a sufficient basis vocabulary", provably equivalent to restricting definitions to the left-hand predicates (Russell, 1988). Boolean learning needs $\log|H|$ examples with $|H|=O(2^n)$; with $d$ predicates $O(2^{n-d})$. [KHÔNG RÕ: hệ số giảm ghi "O(2n-d)" trong raw.] (trang 724-725)

### 19.4.2 Learning and using relevance information

A determination $P\longrightarrow Q$ is consistent when every example pair matching on $P$ matches on $Q$; the minimal one is $Material\land Temperature\longrightarrow Conductance$. [KHÔNG RÕ: bảng số liệu conductance Copper/Lead bị lỗi trích xuất.] MINIMAL-CONSISTENT-DET tests subsets of increasing size, exponential in the minimal size ($O(n^p)$) and NP-complete. With decision trees it yields RBDTL, which wins when a target depends on 5 of 16 attributes. This **inductive bias**, declared rather than hard-wired, leaves open noise and continuous variables. (trang 724-726)

### 19.5 Inductive Logic Programming

ILP combines induction with first-order representations, especially theories as logic programs (Horn clauses, unification, resolution: Chapter 9); it learns relational domains where attribute-based methods fail and yields hypotheses readable by scientists. Figure 19.10 codes proteins as about 100 conjuncts such as $TotalLength(D2mhr,118)\land NumberHelices(D2mhr,6)$; PROGOL (Muggleton, 1995) learned a rule with head $Fold(\text{Four-helical-up-and-down-bundle},p)$ asserting a long helix at position $n$ with $1\le n<3$, adjacent to a second helix. (trang 726-727)

### 19.5.1 An example

From the Figure 19.11 family tree, learn Grandparent; the full classification set has $20\times20=400$ conjuncts, and with empty Background a solution is a four-way disjunction over $\exists z$ of Mother and Father combinations. Attribute-based learners fail, listing cases without generalizing — "attribute-based learning algorithms are incapable of learning relational predicates." Adding $Parent(x,y)\Leftrightarrow Mother(x,y)\lor Father(x,y)$ shrinks it to $Grandparent(x,y)\Leftrightarrow\exists z\ Parent(x,z)\land Parent(z,y)$: background "dramatically reduce[s] the size of hypotheses". (trang 728-729)

### 19.5.2 Top-down inductive learning methods

FOIL (Quinlan, 1990) grows clauses top-down. For $Grandfather(x,y)$ there are 12 positive and 388 negative pairs; the empty-bodied clause covers everything, while adding $Father(x,y)$ loses all positives. $Parent(x,z)$ and $Father(x,z)$ keep them, but $Parent$ errs on twice as many negatives (it admits mothers), so $Father(x,z)$ wins; adding $Parent(z,y)$ gives $Father(x,z)\land Parent(z,y)\Rightarrow Grandfather(x,y)$. FOIL adds literals by an information-gain-like heuristic until only positives are covered, then recurs; NEW-LITERALS builds predicate, equality and comparison literals, while Ockham's razor discards clauses longer than the positives they explain. (trang 730-732)

### 19.5.3 Inductive learning with inverse deduction

**Inverse resolution** runs deduction backwards: if $Classifications$ follow from $B\land H\land Descriptions$, resolution proves it, so inverting steps recovers $H$. From the empty clause and $\neg Grandparent(George,Anne)$ a step yields $Grandparent(George,Anne)$; with $Parent(George,Elizabeth)$ and $Parent(Elizabeth,Anne)$ it yields $Parent(x,z)\land Parent(z,y)\Rightarrow Grandparent(x,y)$. Search is tamed by eliminating redundant choices, linear resolution, Horn restriction (PROGOL's **inverse entailment** $B\land Descriptions\land\neg Classifications\models\neg Hypothesis$) and model checking. (trang 732-734)

### 19.5.4 Making discoveries with inductive logic programming

A complete inverse resolution system is in principle a complete first-order learner, so it could in principle discover the law of gravity from trajectories. Inverse resolution invents predicates, since resolving $C_1$ and $C_2$ eliminates a shared literal; a fresh $P$ may be hypothesized (Figure 19.14) and later constrained by $Mother(x,y)\Rightarrow P(x,y)$ — $P$ is Parent. PROGOL's protein rules were published in the Journal of Molecular Biology (Turcotte et al., 2001); for mutagenicity (Srinivasan et al., 1994) four features plus linear regression win on 80% of a database, while on the remaining 20% ILP beats regression and decision trees. (trang 734-736)

### 19.6 Summary

Prior knowledge gives cumulative learning: it eliminates consistent-looking hypotheses and fills in explanations, so fewer examples suffice; entailment constraints capture its logical role; EBL compiles first principles into expertise; RBL shrinks the space by determinations; KBIL explains observations with background help; ILP does KBIL in first-order logic and invents predicates. (trang 736)

### Ghi chú lịch sử & bài tập (Notes & exercises)

Goodman (1954) refuted "enough examples" induction with **grue** ("green if observed before time $t$, but blue if observed thereafter") and proposed **overhypotheses**. EBL descends from STRIPS macro-operators (Fikes et al., 1972) and SOAR chunking (Laird et al., 1986); Jevons (1874) saw induction as "an inverse employment of deduction", then Plotkin (1971), FOIL and PROGOL followed. (trang 737-738)

## Số liệu & dữ kiện (Data & facts)

|Dữ kiện|Giá trị|
|---|---|
|Extent|PDF 707-740 = book 678-711|
|Differentiation proof|136 steps, 99 dead ends|
|Grandfather data|12 positive, 388 negative|
|Grandparent classifications|400 conjuncts ($20\times20$)|
|Key dates|Mill 1843; FOIL 1990; PROGOL 1995|

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- Version spaces collapse under noise or insufficient attributes; unlimited disjunction leaves one S- and one G-member; boundaries may be exponential.
- Current-best-hypothesis search may need backtracking from an unrecoverable choice; the space is doubly exponential.
- EBL learns nothing factually new, raises the branching factor, and trades operationality against generality; FOIL's clause-length test is only a noise heuristic.
- One language per person fails for Switzerland and India; the conductance table and the Eq. 19.1 conjunction order are flagged [KHÔNG RÕ].

## Nguồn gốc (Provenance)

Single source: `raw/book/chapters/19_knowledge_in_learning.md`, AIMA 2nd edition, PDF pages 707-740 (book page = PDF page - 29); `(trang N)` markers refer to it.

## Chủ đề liên quan (Related)

- [18_learning_from_observations.md](18_learning_from_observations.md) — pure inductive learning and PAC baseline.
- [20_statistical_learning.md](20_statistical_learning.md) — probabilistic learning and clustering-based discovery.
