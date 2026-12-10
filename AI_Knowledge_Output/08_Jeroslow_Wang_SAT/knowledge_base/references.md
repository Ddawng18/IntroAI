---
source: jeroslow_wang_1990_sat.md
topics: [references, thư mục tham khảo, trích nguyên văn]
last_processed: 2026-12-10
---

# Thư mục tham khảo — 08_Jeroslow_Wang_SAT

> **Trích nguyên văn** phần tham khảo/bibliography từ bản trích xuất thô (trang PDF 20–21).
> Mục đích: bảo đảm **không bỏ sót metadata** (tên tác giả, năm, tạp chí, trang, DOI, URL).
> References (Annals of Mathematics and AI, 1990)

### Trang PDF 20

186 R. G. Jeroslow, J. Wang / Solving propositional satisfiability problems 
splitting. In DPLH-SEQ, whenever we need to branch, we use the lowest-indexed 
available branching variable, with this ordering among indices: 
(i, j)<(i', j') if(l)i'>i, or(2)i'=i, j'>j. 
Remarks on the results: 
(1) Based on the above data, the empirical formula for the size, N b, of the 
search tree by the code DPLH-SEQ may be put into a recursive form: 
N2=1, 
Nb=(Ub_a+l)(b-1)-I for b >~ 3. 
Using this formula for extrapolation, the expected sizes of search trees of larger 
problem are listed below: 
b s tree size clauses variables 
8 7 10079 372 56 
9 8 80639 549 72 
10 9 725759 775 90 
(2) DPLH is always less efficient in our test problems than DPLH-SEQ, due 
to the specific structure of these problems. 
(3) Considering the problem size and tree size, this series of problems is the 
hardest problem we have met. 
Propositional logic codes like DPLH have no means of "recognizing the 
pattern" in the "balls and slots" problem. For example, if the fact that (b - 1) 
balls cannot be put into b- 2 slots were stored in some "long term memory", 
DPLH-SEQ would require only 2b - 3 nodes to discover that b balls cannot be 
put into (b - 1) slots. With "induction schema" in addition (which goes beyond 
propositional logic), proofs for the "balls and slots" problem can be made of 
constant length. 
The deficiency of DPLH as revealed by this experiment, we believe, reflects a 
deficiency of unstructured, memoryless propositional logic to represent general 
forms of human reasoning, rather than any inefficiency of the algorithm itself. 
References 
[1] C.E. Blair and R.G. Jeroslow, unpublished notes. 
[2] C.E. Blair, R.G. Jeroslow and J.K. Lowe, Some results and experiments on programming 
techniques for propositional logic (January 1986) to appear in Comp. Oper. Res. 
[3] S.A. Cook, The complexity of theorem proving procedures, Proc. 3rd SIGACT Symp. (1971) 
pp. 151-158. 
[4] M. Davis and H. Putnam, A computing procedure for quantification theory, J. ACM 8 (1960) 
201-215. 
[5] W.F. Dowling and J.H. Gallier, Linear-time algorithms for testing the satisfiability of proposi- 
tional Horn formulae, Logic Programming 3 (1984) 267-284.

### Trang PDF 21

R.G. Jeroslow, J. Wang / Solving propositional satisfiability problems 187 
[6] J. Franco and M. Paull, Probabilistic analysis of the Davis-Putnam procedure for solving the 
satisfiability problem, Discr. Appl. Math. 5 (1983) 77-87. 
[7] M. Garey and D. Johnson, Computers and lntractibility (W.H. Freeman, 1979). 
[8] R.G. Jeroslow, Notes for Rutgers Lectures, Mixed integer model formulation for logic-based 
decision support (1986). 
[9] R.M. Karp, Reducibility among combinatorial problems, in: Complexity of Computer Computa- 
tions, eds. R.E. Miller and J.W. Thatcher (Plenum, New York, 1972) pp. 85-104. 
[10] D.W. Loveland, Automated Theorem Proving: A Logical Basis (North-Holland, Amsterdam, 
1978). 
[11] J.K. Lowe, Modelling with integer variables, Ph.D. Thesis, Georgia Institute of Technology 
(March 1984). 
[12] A.J. Nevins, A human oriented logic for automatic theorem-proving, J.ACM 21 (1974) 
606-621. 
[13] P.W. Purdom, Jr., Solving satisfiability with less searching correspondence, IEEE Trans. 
Pattern Anal. Machine Intell. PAMI-6 (July 1984).
