---
source: VPL04.pdf
pages: 22
---

# Trích xuất văn bản: VPL04.pdf

> Trích xuất tự động bằng pypdf, giữ nguyên thứ tự trang (1-based).

## [trang 1]

Propositional and Predicate Logic - IV
Petr Gregor
KTIML MFF UK
WS 2026/2027
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 1 / 22

## [trang 2]

Satisfiability Horn-SAT
Horn-SAT
A unit clause is a clause containing a single literal,
a Horn clause is a clause containing at most one positive literal,
¬p1 ∨ ··· ∨ ¬pn ∨ q ∼ (p1 ∧ ··· ∧ pn) → q
a Horn formula is a conjunction of Horn clauses,
Horn-SAT is the problem of satisfiability of a given Horn formula.
Algorithm
(1) if φ contains a pair of unit clauses l and l, then it is not satisfiable,
(2) if φ contains a unit clause l, then assign 1 to l, remove all clauses
containing l, remove l from all clauses, and repeat from the start,
(3) if φ does not contain a unit clause, then it is satisfied by assigning 0
to all remaining propositional variables.
Step (2) is called unit propagation.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 2 / 22

## [trang 3]

Satisfiability Horn-SAT
Unit propagation
(¬p ∨ q) ∧ (¬p ∨ ¬q ∨ r) ∧ (¬r ∨ ¬s) ∧ (¬t ∨ s) ∧ s v(s) = 1
(¬p ∨ q) ∧ (¬p ∨ ¬q ∨ r) ∧ ¬r v(¬r) = 1
(¬p ∨ q) ∧ (¬p ∨ ¬q) v(p) = v(q) = v(t) = 0
Observation Let φl be the proposition obtained from φ by unit propagation.
Then φl is satisfiable if and only if φ is satisfiable.
Corollary The algorithm is correct (it solves Horn-SAT).
Proof The correctness in Step (1) is obvious, in Step (2) it follows from
the observation, in Step (3) it follows from the Horn form since every
remaining clause contains at least one negative literal.
Note A direct implementation requires quadratic time, but with an appropriate
representation in memory, one can achieve linear time (w.r.t. the length of φ).
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 3 / 22

## [trang 4]

Satisfiability DPLL algorithm
DPLL algorithm
A literal l is pure in a CNF formula φ if l occurs in φ and l does not occur in φ.
Algorithm DPLL(φ)
(1) while φ contains a unit clause l, assign 1 to l, remove all clauses
containing l, remove l from all clauses, and repeat, (unit propagation)
(2) while φ contains a pure literal l, assign 1 to l, remove all clauses
containing l and repeat, (pure literal elimination)
(3) if φ contains an empty clause, then it is not satisfiable,
(4) if φ does not contain any clause, then it is satisfiable,
(5) choose an unassigned propositional letter p and run DPLL(φ ∧ p) and
DPLL(φ ∧ ¬p). (branching)
Note The algoritm runs in exponentional time in the worst case. Its
correctness is easy to verify.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 4 / 22

## [trang 5]

Proof systems
Formal proof systems
We formalize precisely the notion of proof as a syntactical procedure.
In (standard) formal proof systems,
a proof is a finite object, it can be built from axioms of a given theory,
T ⊢ φ denotes that φ is provable from a theory T ,
if a formula has a proof, it can be found “algorithmically”,
(If T is “given algorithmically”.)
We usually require that a formal proof system is
sound, i.e. every formula provable from a theory T is also valid in T ,
complete, i.e. every formula valid in T is also provable from T .
Examples of formal proof systems (calculi): tableaux methods, resolution,
Hilbert systems, Gentzen systems, natural deduction systems.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 5 / 22

## [trang 6]

Tableau method Introduction
Tableau method - introduction
We assume that the language is fixed and countable, i.e. the set P of
propositional letters is countable. Then every theory over P is countable.
Main features of the tableau method (informally)
a tableau for a formula φ is a binary labeled tree representing systematic
search for counterexample to φ, i.e. a model of theory is which φ is false,
a formula is proved if every branch in tableau ‘fails’, i.e counterexample
was not found. In this case the (systematic) tableau will be finite,
if a counterexample exists, there will be a branch in a (finished) tableau
that provides us with this counterexample, but this branch can be infinite.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 6 / 22

## [trang 7]

Tableau method Introduction
Introductory examples
F ((¬q ∨ p) → p)F (((p → q) → p) → p)
T ((p → q) → p)
Fp
T ((p → q) → p)
F (p → q) Tp
F (p → q)
Tp
Fq
⊗
⊗
T (¬q ∨ p)
Fp
T (¬q ∨ p)
T (¬q)
Tp
Fq
⊗
T (¬q)
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 7 / 22

## [trang 8]

Tableau method Introduction
Explanation to examples
Nodes in tableaux are labeled by entries. An entry is a formula with a sign
T / F representing an assumption that the formula is true / false in some
model. If this assumption is correct, then it is correct also for all the entries
in some branch below that came from this entry.
In both examples we have finished (systematic) tableaux from no axioms.
On the left, there is a tableau proof for ((p → q) → p) → p. All branches
“failed”, denoted by ⊗, as each contains a pair T φ, Fφ for some φ
(counterexample was not found). Thus the formula is provable, written by
⊢ ((p → q) → p) → p
On the right, there is a (finished) tableau for (¬q ∨ p) → p. The left
branch did not “fail” and is finished (all its entries were considered)
(it provides us with a counterexample v(p) = v(q) = 0).
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 8 / 22

## [trang 9]

Tableau method Tableaux
Atomic tableaux
An atomic tableau is one of the following trees (labeled by entries), where p is
any propositional letter and φ, ψ are any propositions.
Tp Fp
T (¬ϕ)
Fϕ
F (¬ϕ)
Tϕ
T (ϕ ∧ ψ)
Tϕ
Tψ
F (ϕ ∧ ψ)
Fϕ Fψ
T (ϕ ∨ ψ)
Tϕ Tψ
F (ϕ ∨ ψ)
Fϕ
Fψ
T (ϕ → ψ)
Fϕ Tψ
F (ϕ → ψ)
Tϕ
Fψ
T (ϕ ↔ ψ)
Tϕ
Tψ
Fϕ
Fψ
F (ϕ ↔ ψ)
Tϕ
Fψ
Fϕ
Tψ
All tableaux will be formally defined with atomic tableaux and rules how to
expand them.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 9 / 22

## [trang 10]

Tableau method Tableaux
Tableaux
A finite tableau from a theory T is a binary tree labeled with entries obtained
by applying finitely many of the following rules:
(i) start with a single node labeled with any entry,
(ii) for any entry E on any branch B, append the atomic tableau for E
at the end of branch B,
(iii) for any axiom φ of T , append the entry T φ at the end of any branch.
A tableau from T is a sequence τ0, τ1, . . . , τn, . . . (finite or infinite) of finite
tableaux from T such that τn+1 is formed from τn by an application of (ii)
or (iii), formally τ = ∪τn.
Remark It is not specified how to choose the entry E and the branch B, or
an axiom φ of T for expansion. This will be specified in systematic tableaux.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 10 / 22

## [trang 11]

Tableau method Tableaux
Construction of tableaux
F ((¬q ∨ p) → p)F (((p → q) → p) → p)
T ((p → q) → p)
Fp
T ((p → q) → p)
F (p → q) Tp
F (p → q)
Tp
Fq
⊗
⊗
T (¬q ∨ p)
Fp
T (¬q ∨ p)
T (¬q)
Tp
Fq
⊗
T (¬q)
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 11 / 22

## [trang 12]

Tableau method Tableaux
Convention
F ((¬q ∨ p) → p)F (((p → q) → p) → p)
T ((p → q) → p)
Fp
F (p → q) Tp
Tp
Fq
⊗
⊗
T (¬q ∨ p)
Fp
Tp
Fq ⊗
T (¬q)
We will not write the entry that is expanded again on the branch.
Remark They will actually be needed later in predicate tableau method.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 12 / 22

## [trang 13]

Tableau method Proof
Tableau proofs
Let E be an entry on a branch B in a tableau τ from T . We say that
E is reduced on B if it occurs on B as a root of an atomic tableau,
i.e., it was already expanded on B during the construction of τ,
B is contradictory if it contains entries T φ and Fφ for some proposition φ,
B is finished if it is contradictory, or every entry on B is already reduced
on B and for every axiom φ of T , B contains the entry T φ,
τ is contradictory if every branch in τ is contradictory,
τ is finished if every branch in τ is finished.
A tableau proof of φ from T is a contradictory tableau from T with the root Fφ.
If it exists, φ is tableau provable from T , denoted by T ⊢ φ.
Similarly, a tableau refutation of φ from T is a contradictory tableau from T
with the root T φ. It it exists, φ is tableau refutable from T , i.e. T ⊢ ¬φ.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 13 / 22

## [trang 14]

Tableau method Proof
Examples
T ((p → q) ↔ (p ∧ ¬q))
F (((¬p ∧ ¬q) ∨ p) → (¬p ∧ ¬q))
T (¬p ∧ ¬q)
Tp
⊗
T (p → q)
T (p ∧ ¬q)
Tq
Tp
Fp
⊗
Tp
T (¬q)
T (¬q)
Fq
⊗
F (p → q)
F (p ∧ ¬q)
Tp
Fp
⊗
Tq
F (¬q)
Fq
⊗
T ((¬p ∧ ¬q) ∨ p)
F (¬p ∧ ¬q)
F (¬p)
F (¬q)
Tp
B1
B2
B3
a)
b)
a) F (¬p ∧ ¬q) not reduced on B1, B1 contradictory, B2 finished, B3
unfinished,
b) a (tableau refutation of φ : (p → q) ↔ (p ∧ ¬q), i.e. ⊢ ¬φ.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 14 / 22

## [trang 15]

Tableau method Proof
Examples of tableaux from T
Fp0Fψ
T (p1 →p0)
Tp0Fp1
T (ϕ→ψ)
Fϕ Tψ
Tϕ
a) b)
⊗
⊗
⊗T (p2 →p1)
Tp1Fp2
⊗
a) A tableau proof of ψ from T = {φ, φ → ψ}, so T ⊢ ψ.
b) A finished tableau with the root Fp0 from T = {pn+1 → pn | n ∈ N}.
All branches are finished, the leftmost branch is noncontradictory and
infinite. It provides us with the (only one) model of T in which p0 is false.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 15 / 22

## [trang 16]

Tableau method Systematic tableaux
Systematic tableaux
We describe a systematic construction that leads to a finished tableau.
Let R be an entry and T = {φ0, φ1, . . . } be a (possibly infinite) theory.
(1) We take the atomic tableau for R as τ0. Till possible, proceed as follows.
(2) Let E be the leftmost entry in the smallest level as possible of the tableau
τn s.t. E is not reduced on some noncontradictory branch through E.
(3) Let τ ′ n be the tableau obtained from τn by appending the atomic tableau
for E to every noncontradictory branch through E. (If E does not exists,
we take τ ′ n = τn.)
(4) Let τn+1 be the tableau obtained from τ ′ n by appending T φn to every
noncontradictory branch that does not contain T φn yet. (If φn does not
exists, we take τn+1 = τ ′ n.)
The systematic tableau from T for the entry R is the result of the above
construction, i.e. τ = ∪τn.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 16 / 22

## [trang 17]

Tableau method Systematic tableaux
Systematic tableau - being finished
Proposition Every systematic tableau is finished.
Proof Let τ = ∪τn be a systematic tableau from T = {φ0, φ1, . . . } with root R.
If a branch is noncontradictory in τ, its prefix in every τn is
noncontradictory as well.
If an entry E in unreduced on some branch in τ, it is unreduced on its
prefix in every τn as well (assuming E occurs on this prefix).
There are only finitely many entries in τ in levels up to the level of E.
Thus, if E was unreduced on some noncontradictory branch in τ, it would
be considered in some step (2) and reduced by step (3).
By step (4) every φn ∈ T will be (no later than) in τn+1 on every
noncontradictory branch.
Hence the systematic tableau τ has all branches finished.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 17 / 22

## [trang 18]

Tableau method Systematic tableaux
Finiteness of proofs
Proposition For every contradictory tableau τ = ∪τn there is some n such
that τn is a contradictory finite tableau.
Proof Let S be the set of nodes in τ that have no pair of contradictory
entries T φ, Fφ amongst their predecessors.
If S was infinite, then by König’s lemma, the subtree of τ induced by S
would contain an infinite brach, and thus τ would not be contradictory.
Since S is finite, for some m all nodes of S belong to levels up to m.
Thus every node in level m + 1 has a pair of contradictory entries
amongst its predecessors.
Let n be such that τn agrees with τ at least up to the level m + 1.
Then every branch in τn is contradictory.
Corollary If a systematic tableau (from a theory) is a proof, it is finite.
Proof In its construction, only noncontradictory branches are extended.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 18 / 22

## [trang 19]

Soundness and completeness Soundness
Soundness
We say that an entry E agrees with an assignment v, if E = T φ and v(φ) = 1,
or E = Fφ and v(φ) = 0. A branch B agrees with v, if every entry on B
agrees with v.
Lemma Let v be a model of a theory T that agrees with the root entry
of a tableau τ = ∪τn from T . Then τ contains a branch that agrees with v.
Proof By induction we find a sequence B0, B1, . . . so that for every n,
Bn is a branch in τn agreeing with v and Bn is contained in Bn+1.
By considering all atomic tableaux we verify that base of induction holds.
If τn+1 is obtained from τn without extending Bn, we put Bn+1 = Bn.
If τn+1 is obtained from τn by appending T φ to Bn for some φ ∈ T , let
Bn+1 be this branch. Since v is a model of φ, Bn+1 agrees with v.
Otherwise τn+1 is obtained from τn by appending the atomic tableau for
some entry E on Bn to the end of Bn. Since E agrees with v and atomic
tableaux are verified, Bn can be extended to Bn+1 as required.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 19 / 22

## [trang 20]

Soundness and completeness Soundness
Theorem on soundness
We will show that the tableau method in propositional logic is sound.
Theorem For every theory T and proposition φ, if φ is tableau provable
from T , then φ is valid in T , i.e. T ⊢ φ ⇒ T |= φ.
Proof
Let φ be tableau provable from a theory T , i.e. there is a contradictory
tableau τ from T with the root entry Fφ.
Suppose for a contradiction that φ is not valid in T , i.e. there exists
a model v of the theory T if which φ is false (a counterexample).
Since the root entry Fφ agrees with v, by the previous lemma, there is
a branch in the tableau τ that agrees with v.
But this is impossible, since every branch of τ is contradictory, i.e.
it contains a pair of entries T ψ, Fψ for some ψ.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 20 / 22

## [trang 21]

Soundness and completeness Completeness
Completeness
A noncontradictory branch in a finished tableau gives us a counterexample.
Lemma Let B be a noncontradictory branch of a finished tableau τ.
Then B agrees with the following assignment v.
v(p) =
{
1 if Tp occurs on B
0 otherwise
Proof By induction on the structure of formulas in entries occurring on B.
For an entry Tp on B, where p is a letter, we have v(p) = 1 by definition.
For an entry Fp on B, Tp in not on B since B is noncontradictory, thus
v(p) = 0 by definition of v.
For an entry T (φ ∧ ψ) on B, we have T φ and T ψ on B since τ is finished.
By induction, we have v(φ) = v(ψ) = 1, and thus v(φ ∧ ψ) = 1.
For an entry F (φ ∧ ψ) on B, we have Fφ or Fψ on B since τ is finished.
By induction, we have v(φ) = 0 or v(ψ) = 0, and thus v(φ ∧ ψ) = 0.
For other entries similarly as in previous two cases.
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 21 / 22

## [trang 22]

Soundness and completeness Completeness
Theorem on completeness
We will show that the tableau method in propositional logic is complete.
Theorem For every theory T and proposition φ, if φ is valid in T , then
φ is tableau provable from T , i.e. T |= φ ⇒ T ⊢ φ.
Proof Let φ be valid in T . We will show that an arbitrary finished tableau
(e.g. systematic) τ from theory T with the root entry Fφ is contradictory.
If not, let B be some noncontradictory branch in τ.
By the previous lemma, there exists an assignment v such that
B agrees with v, in particular in the root entry Fφ, i.e. v(φ) = 0.
Since B is finished, it contains T ψ for every ψ ∈ T .
Thus v is a model of the theory T (since B agrees with v).
But this contradicts the assumption that φ is valid in T .
Hence the tableau τ is a proof of φ from T .
Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 22 / 22
