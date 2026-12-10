# DPLL algorithm

> Nguồn: trang HTML lưu offline từ Wikipedia (`DPLL algorithm - Wikipedia.html`)

| DPLL |  |
|---|---|
| ![](Dpll11.png)After 5 fruitless attempts *(red)*, choosing the variable assignment *a*=1, *b*=1 leads, after unit propagation *(bottom)*, to success *(green)*: the top left CNF formula is satisfiable. |  |
| Class | Boolean satisfiability problem |
| Data structure | Binary tree |
| Worst-case performance | $O(2^n)$ |
| Best-case performance | $O(1)$ (constant) |
| Worst-case space complexity | $O(n)$ (basic algorithm) |

In logic and computer science, the **Davis–Putnam–Logemann–Loveland** (**DPLL**) **algorithm** is a complete, backtracking-based search algorithm for deciding the satisfiability of propositional logic formulae in conjunctive normal form, i.e. for solving the CNF-SAT problem.

It was introduced in 1961 by Martin Davis, George Logemann and Donald W. Loveland and is a refinement of the earlier Davis–Putnam algorithm, which is a resolution-based procedure developed by Davis and Hilary Putnam in 1960. Especially in older publications, the Davis–Logemann–Loveland algorithm is often referred to as the "Davis–Putnam method" or the "DP algorithm". Other common names that maintain the distinction are DLL and DPLL.


## Implementations and applications

The SAT problem is important both from theoretical and practical points of view. In complexity theory it was the first problem proved to be NP-complete, and can appear in a broad variety of applications such as *model checking*, automated planning and scheduling, and diagnosis in artificial intelligence.

As such, writing efficient SAT solvers has been a research topic for many years. GRASP (1996-1999) was an early implementation using DPLL.[^DPLLT-1] In the international SAT competitions, implementations based around DPLL such as zChaff[^2] and MiniSat[^3] were in the first places of the competitions in 2004 and 2005.[^comp-4]

Another application that often involves DPLL is automated theorem proving or satisfiability modulo theories (SMT), which is a SAT problem in which propositional variables are replaced with formulas of another mathematical theory.


## The algorithm

The basic backtracking algorithm runs by choosing a literal, assigning a truth value to it, simplifying the formula and then recursively checking if the simplified formula is satisfiable; if this is the case, the original formula is satisfiable; otherwise, the same recursive check is done assuming the opposite truth value. This is known as the *splitting rule*, as it splits the problem into two simpler sub-problems. The simplification step essentially removes all clauses that become true under the assignment from the formula, and all literals that become false from the remaining clauses.

The DPLL algorithm enhances over the backtracking algorithm by the eager use of the following rules at each step:

**Unit propagation**
: If a clause is a *unit clause*, i.e. it contains only a single unassigned literal, this clause can only be satisfied by assigning the necessary value to make this literal true. Thus, no choice is necessary. Unit propagation consists in removing every clause containing a unit clause's literal and in discarding the complement of a unit clause's literal from every clause containing that complement. In practice, this often leads to deterministic cascades of units, thus avoiding a large part of the naive search space.

**Pure literal elimination**
: If a propositional variable occurs with only one polarity in the formula, it is called *pure*. A pure literal can always be assigned in a way that makes all clauses containing it true. Thus, when it is assigned in such a way, these clauses do not constrain the search anymore, and can be deleted.

Unsatisfiability of a given partial assignment is detected if one clause becomes empty, i.e. if all its variables have been assigned in a way that makes the corresponding literals false. Satisfiability of the formula is detected either when all variables are assigned without generating the empty clause, or, in modern implementations, if all clauses are satisfied. Unsatisfiability of the complete formula can only be detected after exhaustive search.

The DPLL algorithm can be summarized in the following pseudocode, where Φ is the CNF formula:

```
Algorithm DPLL
    Input: A set of clauses Φ.
    Output: A truth value indicating whether Φ is satisfiable.
```

```
function DPLL(Φ)
    // unit propagation:
    while there is a unit clause {l} in Φ do
        Φ ← unit-propagate(l, Φ);
    // pure literal elimination:
    while there is a literal l that occurs pure in Φ do
        Φ ← pure-literal-assign(l, Φ);
    // stopping conditions:
    if Φ is empty then
        return true;
    if Φ contains an empty clause then
        return false;
    // DPLL procedure:
    l ← choose-literal(Φ);
    return DPLL(Φ ∧ {l}) or DPLL(Φ ∧ {¬l});
```

- "←" denotes assignment. For instance, "*largest* ← *item*" means that the value of *largest* changes to the value of *item*.
- "**return**" terminates the algorithm and outputs the following value.

In this pseudocode, `unit-propagate(l, Φ)` and `pure-literal-assign(l, Φ)` are functions that return the result of applying unit propagation and the pure literal rule, respectively, to the literal `l` and the formula `Φ`. In other words, they replace every occurrence of `l` with "true" and every occurrence of `not l` with "false" in the formula `Φ`, and simplify the resulting formula. The `**or**` in the `**return**` statement is a short-circuiting operator. `Φ **∧** {l}` denotes the simplified result of substituting "true" for `l` in `Φ`.

The algorithm terminates in one of two cases. Either the CNF formula `Φ` is empty, i.e., it contains no clause. Then it is satisfied by any assignment, as all its clauses are vacuously true. Otherwise, when the formula contains an empty clause, the clause is vacuously false because a disjunction requires at least one member that is true for the overall set to be true. In this case, the existence of such a clause implies that the formula (evaluated as a *conjunction* of all clauses) cannot evaluate to true and must be unsatisfiable.

The pseudocode DPLL function only returns whether the final assignment satisfies the formula or not. In a real implementation, the partial satisfying assignment typically is also returned on success; this can be derived by keeping track of branching literals and of the literal assignments made during unit propagation and pure literal elimination.

The Davis–Logemann–Loveland algorithm depends on the choice of *branching literal*, which is the literal considered in the backtracking step. As a result, this is not exactly an algorithm, but rather a family of algorithms, one for each possible way of choosing the branching literal. Efficiency is strongly affected by the choice of the branching literal: there exist instances for which the running time is constant or exponential depending on the choice of the branching literals. Such choice functions are also called heuristic functions or branching heuristics.[^5]


### Formalization

The sequent calculus-similar notation can be used to formalize many rewriting algorithms, including DPLL. The following are the 5 rules a DPLL solver can apply in order to either find or fail to find a satisfying assignment, i.e. $A = (l_1, \neg l_2, l_3, ...)$ .[^6][^7]

If a clause in the formula $\Phi$ has exactly one unassigned literal $l$ in $A$ , with all other literals in the clause appearing negatively, extend $A$ with $l$ . *This rule represents the idea a currently false clause with only one unset variable left forces that variable to be set in such a way as to make the entire clause true, otherwise the formula will not be satisfied.* $\frac{
\begin{array}{c}
\{l_1, \dots, l_n, l\} \in \Phi \;\;\;
\neg l_1, \dots, \neg l_n \in A \;\;\;\;\;
l, \neg l \notin A
\end{array}
}{
A := A \; l
} \text{ (Propagate)}$ If a literal $l$ appears in the formula $\Phi$ but its negation $\neg l$ does not, and $l$ and $\neg l$ are not in $A$ , extend $A$ with $l$ . *This rule represents the idea that if a variable appears only purely positively or purely negatively in a formula, all the instances can be set to true or false to make their corresponding clauses true.* $\frac{
\begin{array}{c}
l \text{ literal of } \Phi \;\;\;
\neg l \text{ not literal of } \Phi \;\;\;\;\;
l, \neg l \notin A
\end{array}
}{
A := A \; l
} \text{ (Pure)}$ If a literal $l$ is in the set of literals of $\Phi$ and neither $l$ nor $\neg l$ is in $A$ , then decide on the truth value of $l$ and extend $A$ with the decision literal $\bullet l$ . *This rule represents the idea that if you aren't forced to do an assignment, you must choose a variable to assign and make note which assignment was a choice so you can go back if the choice didn't result in a satisfying assignment.* $\frac{
\begin{array}{c}
l \in \text{Lits}(\Phi) \;\;\;
l, \neg l \notin A
\end{array}
}{
A := A \;\bullet\; l
} \text{ (Decide)}$ If a clause $\{l_1, \dots, l_n\}$ is in $\Phi$ , and their negations $\neg l_1, \dots, \neg l_n$ are in $A$ , and $A$ can be represented as $A = A' \;\bullet\; l \; N$ where $\bullet \notin N$ , then backtrack by setting $A$ to $A' \; \neg l$ . *This rule represents the idea that if you reach a contradiction in trying to find a valid assignment, you need to go back to where you previously did a decision between two assignments and pick the other one.* $\frac{
\begin{array}{c}
\{l_1, \dots, l_n\} \in \Phi \;\;\;
\neg l_1, \dots, \neg l_n \in A \;\;\;\;\;
A = A' \;\bullet\; l \; N \;\;\;\;\;
\bullet \notin N
\end{array}
}{
A := A' \; \neg l
} \text{ (Backtrack)}$ If a clause $\{l_1, \dots, l_n\}$ is in $\Phi$ , and their negations $\neg l_1, \dots, \neg l_n$ are in $A$ , and there is no conflict marker $\bullet$ in $A$ , then the DPLL algorithm fails. *This rule represents the idea that if you reach a contradiction but there wasn't anything you could have done differently on the way there, the formula is unsatisfiable.* $\frac{
\begin{array}{c}
\{l_1, \dots, l_n\} \in \Phi \;\;\;
\neg l_1, \dots, \neg l_n \in A \;\;\;\;\;
\bullet \notin A
\end{array}
}{
\text{Fail}
} \text{ (Fail)}$


### Visualization

Davis, Logemann, Loveland (1961) had developed this algorithm.
Some properties of this original algorithm are:

- It is based on search.
- It is the basis for almost all modern SAT solvers.
- It *does not* use learning or non-chronological backtracking (introduced in 1996).

An example with visualization of a DPLL algorithm having chronological backtracking:

- ![All clauses making a CNF formula](Dpll1.png)All clauses making a CNF formula
- ![Pick a variable](Dpll2.png)Pick a variable
- ![Make a decision, variable a = False (0), thus green clauses becomes True](Dpll3.png)Make a decision, variable a = False (0), thus green clauses becomes True
- ![After making several decisions, we find an implication graph that leads to a conflict.](Dpll4.png)After making several decisions, we find an implication graph that leads to a conflict.
- ![Now backtrack to immediate level and by force assign opposite value to that variable](Dpll5.png)Now backtrack to immediate level and by force assign opposite value to that variable
- ![But a forced decision still leads to another conflict](Dpll6.png)But a forced decision still leads to another conflict
- ![Backtrack to previous level and make a forced decision](Dpll7.png)Backtrack to previous level and make a forced decision
- ![Make a new decision, but it leads to a conflict](Dpll8.png)Make a new decision, but it leads to a conflict
- ![Make a forced decision, but again it leads to a conflict](Dpll9.png)Make a forced decision, but again it leads to a conflict
- ![Backtrack to previous level](Dpll10.png)Backtrack to previous level
- ![Continue in this way and the final implication graph](Dpll11%281%29.png)Continue in this way and the final implication graph


## Related algorithms

Since 1986, (Reduced ordered) binary decision diagrams have also been used for SAT solving.

In 1989-1990, Stålmarck's method for formula verification was presented and patented. It has found some use in industrial applications.[^8]

DPLL has been extended for automated theorem proving for fragments of first-order logic by way of the DPLL(T) algorithm.[^DPLLT-1]

In the 2010-2019 decade, work on improving the algorithm has found better policies for choosing the branching literals and new data structures to make the algorithm faster, especially the part on *unit propagation*. However, the main improvement has been a more powerful algorithm, Conflict-Driven Clause Learning (CDCL), which is similar to DPLL but after reaching a conflict "learns" the root causes (assignments to variables) of the conflict, and uses this information to perform *non-chronological backtracking* (aka *backjumping*) in order to avoid reaching the same conflict again. Most state-of-the-art SAT solvers are based on the CDCL framework as of 2019.[^9]


## Relation to other notions

Runs of DPLL-based algorithms on unsatisfiable instances correspond to tree resolution refutation proofs.[^RossiBeek2006-10]


## See also

- Proof complexity
- Herbrandization


## References

**General**

- *Davis, Martin; Putnam, Hilary (1960). "A Computing Procedure for Quantification Theory". *Journal of the ACM*. **7** (3): 201–215. doi:10.1145/321033.321034. S2CID 31888376.*
- *Davis, Martin; Logemann, George; Loveland, Donald (1962). "A Machine Program for Theorem Proving". *Communications of the ACM*. **5** (7): 394–397. doi:10.1145/368273.368557. hdl:2027/mdp.39015095248095. S2CID 15866917.*
- *Ouyang, Ming (1998). "How Good Are Branching Rules in DPLL?". *Discrete Applied Mathematics*. **89** (1–3): 281–286. doi:10.1016/S0166-218X(98)00045-6.*
- *John Harrison (2009). *Handbook of practical logic and automated reasoning*. Cambridge University Press. pp. 79–90. ISBN 978-0-521-89957-4.*

**Specific**

1. *Nieuwenhuis, Robert; Oliveras, Albert; Tinelli, Cesar (2004), "Abstract DPLL and Abstract DPLL Modulo Theories" (PDF), *Proceedings Int. Conf. on Logic for Programming, Artificial Intelligence, and Reasoning, LPAR 2004*, pp. 36–50*
2. **zChaff website**
3. *"Minisat website".*
4. **The international SAT Competitions web page*, sat! live*
5. *Marques-Silva, João P. (1999). "The Impact of Branching Heuristics in Propositional Satisfiability Algorithms". In Barahona, Pedro; Alferes, José J. (eds.). *Progress in Artificial Intelligence: 9th Portuguese Conference on Artificial Intelligence, EPIA '99 Évora, Portugal, September 21–24, 1999 Proceedings*. LNCS. Vol. 1695. pp. 62–63. doi:10.1007/3-540-48159-1_5. ISBN 978-3-540-66548-9.*
6. *Nieuwenhuis, Robert; Oliveras, Albert; Tinelli, Cesare (2006-11-01). "Solving SAT and SAT Modulo Theories: From an abstract Davis--Putnam--Logemann--Loveland procedure to DPLL(T)". *J. ACM*. **53** (6): 937–977. doi:10.1145/1217856.1217859. ISSN 0004-5411.*
7. *Krstić, Sava; Goel, Amit (2007). Konev, Boris; Wolter, Frank (eds.). "Architecting Solvers for SAT Modulo Theories: Nelson-Oppen with DPLL". *Frontiers of Combining Systems*. Berlin, Heidelberg: Springer: 1–27. doi:10.1007/978-3-540-74621-8_1. ISBN 978-3-540-74621-8.*`{{cite journal}}`: CS1 maint: periodical has ISBN (link)
8. *Stålmarck, G.; Säflund, M. (October 1990). "Modeling and Verifying Systems and Software in Propositional Logic". *IFAC Proceedings Volumes*. **23** (6): 31–36. doi:10.1016/S1474-6670(17)52173-4.*
9. *Möhle, Sibylle; Biere, Armin (2019). "Backing Backtracking". *Theory and Applications of Satisfiability Testing – SAT 2019* (PDF). Lecture Notes in Computer Science. Vol. 11628. pp. 250–266. doi:10.1007/978-3-030-24258-9_18. ISBN 978-3-030-24257-2. S2CID 195755607.*
10. *Van Beek, Peter (2006). "Backtracking search algorithms". In Rossi, Francesca; Van Beek, Peter; Walsh, Toby (eds.). *Handbook of constraint programming*. Elsevier. p. 122. ISBN 978-0-444-52726-4.*


## Further reading

- *Malay Ganai; Aarti Gupta; Dr. Aarti Gupta (2007). *SAT-based scalable formal verification solutions*. Springer. pp. 23–32. ISBN 978-0-387-69166-4.*
- *Gomes, Carla P.; Kautz, Henry; Sabharwal, Ashish; Selman, Bart (2008). "Satisfiability Solvers". In Van Harmelen, Frank; Lifschitz, Vladimir; Porter, Bruce (eds.). *Handbook of knowledge representation*. Foundations of Artificial Intelligence. Vol. 3. Elsevier. pp. 89–134. doi:10.1016/S1574-6526(07)03002-7. ISBN 978-0-444-52211-5.*

