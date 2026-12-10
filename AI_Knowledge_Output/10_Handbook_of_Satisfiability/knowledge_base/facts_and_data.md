---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [dữ kiện, số liệu, mốc thời gian, chỉ mục tác giả, chỉ mục tạp chí, hội nghị, thuật toán]
last_processed: 2026-12-10
---

# Facts and Data — Chapter 1 inventory (Dữ kiện và số liệu)

**Purpose.** This file is the exhaustive register that the topic files summarise. It carries every date, person, algorithm and venue named in Chapter 1 (trang 7–58) and in the chapter's own cross-references. Every row cites the page it comes from. Bibliography numbers in brackets `[n]` follow the printed list (trang 63–80).

**Convention.** `(trang N)` = PDF page = printed page (the two coincide: Chapter 1 starts on trang 7, per the Contents on trang 3). Where a detail is available only from a bibliography entry, the row says "biblio". Raw signpost for every row: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 7]`–`## [trang 80]`.

## 1. Pre-modern chronology (trang 10–17)

| Date | Event / work | People | Page |
|---|---|---|---|
| 384-322 B.C. | Logic founded; *Organon*; syllogistic (categorical) logic | Aristotle | 10 |
| c. 300s-200s BC | Sentential logic with `→, ∧, ¬, ∨`; modus ponens, modus tollens, disjunctive and hypothetical syllogism | The Stoics | 12 |
| 1232-1315 | First diagram-and-wheel logic; influence on Leibniz | Ramon Lull | 13 |
| 17th c. | Algebra applied to scientific reasoning; concept inclusion `≼`, real addition `⊕`; dual intensional/extensional interpretations; Stepped Reckoner | Descartes, Leibniz | 13–14 |
| 1753-1816 | First machine able to solve formal-logic problems; numerical syllogisms (8 of 10 pigeons) | Charles Stanhope, 3rd Earl Stanhope | 14 |
| 1815-1864 | Boolean algebra `⟨B, ∨, ∧, ¬, 0, 1⟩`; equations for A/E/I/O propositions | George Boole | 14–15 |
| 1835-1882 | "Method of indirect inference"; class-explanation triples; "logic piano" (1870) solving five-term problems | William Stanley Jevons | 15 |
| 1834-1923 | Diagrammatic method for Boolean class algebra (1880) | John Venn | 15–16 |
| 1845-1918 | Global set theory | George Cantor | 16 |
| 1848-1925 | Logicism; *Begriffsschrift*; *Grundgesetze der Arithmetik* (1890) | Gottlob Frege | 16–17 |
| 1882-1970 | Russell's paradox; *Principia Mathematica* (1910-13) with n-place predicates | Bertrand Russell, A.N. Whitehead | 17 |
| 1566 | Attempt to reproduce geometrical proofs by syllogisms (the only one in 2000 years; unsuccessful) | Herlinus and Dasypodius (biblio [148]) | 17, 71 |

## 2. 1900–1949 (trang 17–22)

| Year | Event | People | Page |
|---|---|---|---|
| 1929 | Completeness of first-order logic under suitable axiom systems | Gödel | 21 |
| 1931 | Incompleteness theorem; primitive recursive functions | Kurt Gödel | 17–18 |
| 1930s | Precise notion of satisfiability; *satisfaction* relative to a variable assignment | Alfred Tarski (1902-1983) | 9, 20–21 |
| 1930s | "First-order" and "higher-order" logic christened | Hilbert and Bernays | 18 |
| 1936 | Representation theorem for Boolean algebras (filter) | Marshall Stone ([269]) | 20 |
| 1936 | Definitions of the effectively computable functions | Church ([62]), Turing ([279]) | 18–19 |
| 1937 | Consensus for minimal DNF; prime implicants | Archie Blake ([36]) | 23 |
| 1940 | Boolean logic applied to relay/switching circuits; Shannon expansion; DNF/CNF canonical forms | Claude Shannon ([264], MIT master's thesis) | 22 |
| 1943 | Equivalence of Church's and Gödel's definitions | Kleene ([179]) | 19 |
| 1949 | Completeness via maximally consistent saturated sets | Leon Henkin (1921-2006) ([147]) | 21 |

## 3. 1950–1979 (trang 22–26)

| Year | Event | People | Page |
|---|---|---|---|
| 1954 | Consensus rediscovered | Samson and Mills ([248]) | 23 |
| 1955 | Consensus / truth-function simplification | Quine ([240]) | 23 |
| 1957 | "Logic Theory Machine" with a search heuristic | Newell, Shaw, Simon ([225]) | 23 |
| 1958 | CNF for satisfiability testing; the four DPLL essentials (unpublished NSA report) | Davis and Putnam ([90]) | 23–24 |
| 1959 | Geometry machine exploiting symmetry | Gelernter ([119]) | 23 |
| 1959 | BDD as a data structure from the Shannon expansion | Lee ([193]) | 35–36 |
| 1959 | Prime implicants / essential prime implicants; DNF minimisation as covering | Quine ([241]), McCluskey ([207]) | 23 |
| 1960 | First automated-deduction system based on DNF/truth tables | Gilmore ([121]) | 23 |
| 1960 | Modified semantic tableaux | Prawitz ([235]) | 23 |
| 1960 | "A computing procedure for quantification theory" — DPP | Davis and Putnam ([91]) | 24 |
| 1962 | DPLL: splitting instead of ground resolution | Davis, Logemann, Loveland ([89]) | 24 |
| 1963, 1965 | Resolution lifted to Skolem/first-order form | J.A. Robinson ([243], [244]) | 24 |
| 1963 | Basic algorithm for pseudo-Boolean optimisation (biblio dates) | Hammer, Rosenberg, Rudeanu ([138], [139]) | 53 |
| 1966 | Evolutionary algorithms (biblio dates; chapter says 1966–1981) | Fogel, Owens, Walsh ([106]) | 46 |
| 1968 | Extension rule `z ⇔ f(a,b,...)`; `2^Ω(n)` tree-resolution lower bounds; linear-time CNF translation | G. Tseitin ([278]) | 24–26 |
| 1968 | *Boolean Methods in Operations Research* | Hammer and Rudeanu ([140]) | 53 |
| 1971 | NP-completeness of theorem proving | Cook ([68]) | 25 |
| 1972 | Polynomial-time hierarchy | Meyer and Stockmeyer ([211]) | 55 |
| 1972 | Reduction of bivalent maximisation to the quadratic case | Rosenberg ([246]) | 53 |
| 1972 | Reducibility among combinatorial problems | Karp ([172]) | 53 |
| 1973 | Lin-Kernighan heuristic for the Traveling Salesman problem | Lin and Kernighan ([199]) | 46 |
| 1976 | 2-SAT algorithm (implication graph / timetable problems) | Even, Itai, Shamir ([103]) | 31–32 |
| 1976 | BDD publicised ("binary decision machine") | Boute ([43]) | 35–36 |
| 1977 | Truly exponential lower bound for regular resolution on expanders | Zvi Galil ([117]) | 26 |
| 1978 | BDD publicised | Akers ([10]) | 35–36 |
| 1978 | Recognising renameable ("disguised") Horn in linear time | H.R. Lewis ([195]) | 32 |
| 1979 | Average-case analysis of a DPLL variant on random `(n,m,p)`-CNF | Goldberg ([125]) | 37 |
| 1979 | Linear-time 2-SAT and Q2-CNF algorithm | Aspvall, Plass, Tarjan ([23]) | 32, 56 |
| 1979 | Theta function as a bound for the stability number | Lovász ([200]) | 48 |
| 1979 | First non-trivial `k`-SAT upper bound | Monien and Speckenmeyer ([221]) | 29 |

## 4. 1980–1989 (trang 26–40)

| Year | Event | People | Page |
|---|---|---|---|
| 1980 | Recognising disguised NR(1) instances | Aspvall ([22]) | 32 |
| 1982 | Horn satisfiability complexity | Itai and Makowsky ([159]) | 32 |
| 1982 | Planar formulae and their uses (later inspires nested satisfiability) | Lichtenstein ([197]) | 34 |
| 1982 | Average time of simplified Davis-Putnam procedures | Goldberg, Purdom, Brown ([126]) | 37 |
| 1983 | Constant width distribution; random `(n,m,k)`-CNF hardness; `m/n > 5.19` at `k = 3` | Franco and Paull ([112]) | 40 |
| 1983 | Simulated annealing | Kirkpatrick, Gelatt, Vecchi ([175]) | 46 |
| 1983 | Search rearrangement backtracking; polynomial average time | Purdom ([236]) | 40 |
| 1984 | Integer programs solvable by simple rounding (extended Horn) | Chandrasekaran ([56]) | 32 |
| 1984 | Linear-time Horn satisfiability | Dowling and Gallier ([97]) | 32 |
| 1984 | A simplified NP-complete satisfiability problem (matched expressions) | Tovey ([275]) | 34 |
| 1984 | Roof duality, complementation, persistency | Hammer, Hansen, Simeone ([137]) | 53 |
| 1985 | Exponential lower bounds for the pigeonhole clauses `PHCn` | Armin Haken ([135]) | 26 |
| 1985 | The pure literal rule and polynomial average time | Purdom and Brown ([237]) | 40 |
| 1985 | Solving satisfiability in less than `2^n` steps | Monien and Speckenmeyer ([222]) | 29 |
| 1986 | Minimal non-two-colourable hypergraphs / minimally unsatisfiable formulas (`n+1` clauses) | Aharoni and Linial ([9]) | 34 |
| 1986 | Probabilistic analysis of two heuristics for 3-SAT (majority rule; UC) | Chao and Franco ([58]) | 28, 40 |
| 1986 | On the probabilistic performance of SAT algorithms; elimination of infrequent variables; null clauses | J. Franco ([108], [107], [109]) | 37–38 |
| 1986 | Reduced ordered BDDs | Randal Bryant ([48]) | 35–36 |
| 1987 | Hard examples for resolution (expander clauses) | Urquhart ([282]) | 26 |
| 1987 | Correction to probabilistic analysis of Davis-Putnam | Plotkin, Rosenthal, Franco ([234]) | 40 |
| 1988 | Many hard examples for resolution; exponential bound for random clause sets | Chvátal and Szemerédi ([64]) | 27, 42 |
| 1988 | Probabilistic performance of a heuristic (`p = c ln(m)/n`) | Franco and Ho ([110]) | 37–38 |
| 1989 | CNF satisfiability test by counting, polynomial average time | Iwama ([160]) | 38 |
| 1989 | DDT method for quadratic 0-1 optimisation | Boros, Hammer, Sun ([41]) | 53–54 |

## 5. 1990–1999 (trang 27–54)

| Year | Event | People | Page |
|---|---|---|---|
| 1990 | Shortest-clause rule; generalisation of unit propagation (GUC) | Chao and Franco ([59]) | 28, 40 |
| 1990 | Polynomial-time inference for Horn and related formulae | Boros, Crama, Hammer ([39]) | 33 |
| 1990 | Recognition of q-Horn formulae in linear time | Boros, Hammer, Sun ([42]) | 33 |
| 1990 | Jeroslow-Wang variable weights | Jeroslow and Wang ([163]) | 28 |
| 1990 | Algorithms for the maximum satisfiability problem | Hansen and Jaumard ([142]) | 46–47 |
| 1990 | Restrict / constrain operations on BDDs | Coudert, Berthet, Madre ([72]); Coudert and Madre ([73]) | 36 |
| 1990 | Efficient BDD package (subproblem sharing) | Brace, Rudell, Bryant ([44]) | 36 |
| 1990 | Nested satisfiability | Knuth ([185]) | 34 |
| 1990 | Basic algorithm for pseudo-Boolean programming revisited (FPT) | Crama, Hansen, Jaumard ([75]) | 54 |
| 1990 | Sherali-Adams reformulation-linearisation hierarchy | Sherali and Adams ([266]) | 48 |
| 1990 | Lovász-Schrijver matrix cuts | Lovász and Schrijver ([201]) | 48 |
| 1990 | Heuristic repair for large-scale constraint satisfaction | Minton, Johnston, Philips, Laird ([216]) | 46 |
| 1991 | Extended Horn sets | Chandru and Hooker ([57]) | 32 |
| 1991 | Limited resolution / elimination of infrequent variables | J. Franco ([107]) | 38 |
| 1991 | Selecting a satisfying truth assignment (random walk for 2-CNF, `O(n²)`) | Papadimitriou ([229]) | 46–47 |
| 1992 | Sharp 2-SAT threshold `r2 = 1`; SC heuristic | Chvátal and Reed ([63]) | 41, 44 |
| 1992 | Efficient local search for very large scale SAT (GSAT) | Gu ([133]) | 46 |
| 1992 | A new method for solving hard satisfiability problems (GSAT) | Selman, Levesque, Mitchell ([262]) | 46 |
| 1992 | Report on a SAT competition | Buro and Kleine Büning ([54]) | 28 |
| 1992 | Prover: breadth-first lookahead (patents 1992-1995) | Stålmarck ([267]) | 28 |
| 1992 | Symbolic model checking (1020 states) | Burch, Clarke, McMillan, Dill, Hwang ([52]) | 36 |
| 1992 | Hard and easy distributions for SAT problems (easy-hard-easy) | Mitchell, Selman, Levesque ([217]) | 44 |
| 1992 | Symbolic Boolean manipulation with OBDDs | Bryant ([49]) | 35–36 |
| 1993 | On the satisfiability and maximum satisfiability of random 3-CNF (pure literals, `m/n ≤ 1.63`) | Broder, Frieze, Upfal ([45]) | 42 |
| 1993 | Domain-independent extensions to GSAT (clause weighting, GWSAT) | Selman and Kautz ([260]) | 46 |
| 1993 | Empirical analysis of search in GSAT (HSAT) | Gent and Walsh ([120]) | 46 |
| 1993 | ZDDs for set manipulation | Minato ([214]) | 36 |
| 1993 | Algebraic decision diagrams | Bahar, Frohm, Gaona, Hachtel, Macii, Pardo, Somenzi ([24]) | 36 |
| 1993 | Implicit prime cover computation | Coudert, Madre, Fraisse, Touati ([74]) | 36 |
| 1993 | On the occurrence of null clauses in random instances | J. Franco ([109]) | 40 |
| 1993 | Extension of nested satisfiability | Hansen, Jaumard, Plateau ([143]) | 34 |
| 1993 | Lift-and-project cutting planes for mixed 0-1 programs | Balas, Ceria, Cornuéjols ([25]) | 48 |
| 1994 | A complexity index for satisfiability problems | Boros, Crama, Hammer, Saks ([40]) | 33 |
| 1994 | Balanced matrices / CC-balanced formulas | Conforti, Cornuéjols, Kapoor, Vušković, Rao ([67]) | 32 |
| 1994 | Critical behavior in the satisfiability of random formulas (2+p distribution) | Kirkpatrick and Selman ([176]) | 45 |
| 1994 | Two-level logic minimisation | Coudert ([71]) | 36 |
| 1995 | SLUR class (Single Lookahead Unit Resolution) | Schlipf, Annexstein, Franco, Swaminathan ([252]) | 32–33 |
| 1995 | Improved approximation for MAX CUT and MAX SAT (0.87856) | Goemans and Williamson ([122]) | 49 |
| 1995 | Approximating two-prover proof systems (MAX-2-SAT 0.931) | Feige and Goemans ([104]) | 49 |
| 1995 | Binary moment diagrams | Bryant and Chen ([50]) | 36 |
| 1995 | OPBDP (Davis-Putnam-based enumeration for pseudo-Boolean) | Barth ([29]) | 54 |
| 1995 | Resolution for quantified Boolean formulas (Q-resolution) | Kleine Büning, Karpinski, Flögel ([182]) | 56 |
| 1995 | Arborescence-realization problem (class of (270)) | Swaminathan and Wagner ([270]) | 33 |
| 1995 | Differential equations for random processes and random graphs | Wormald ([291]) | 40 |
| 1995 | Analysis of two simple heuristics on random `k`-SAT (`3.003`) | Frieze and Suen ([116]) | 41 |
| 1995 | Tail bounds for occupancy and the satisfiability conjecture | Kamath, Motwani, Palem, Spirakis ([168]) | 44 |
| 1996 | GRASP: DLIS heuristic, conflict analysis, non-chronological backtracking | Marques-Silva and Sakallah ([204]) | 28–29 |
| 1996 | Gröbner-basis proofs of unsatisfiability | Clegg, Edmonds, Impagliazzo ([66]) | 54 |
| 1996 | Simplified and improved resolution lower bounds | Beame and Pitassi ([32]) | 42 |
| 1996 | Upper bound for the unsatisfiability threshold | Kirousis, Kranakis, Krizanc ([177]) | 44 |
| 1996 | Comparative studies of CSP and Davis-Putnam for MAX-SAT (Lisp) | Wallace and Freuder ([288]) | 48 |
| 1996 | A threshold for unsatisfiability | Goerdt ([123]) | 44 |
| 1997 | Probe order backtracking | Purdom and Haven ([238]) | 28, 40 |
| 1997 | Evidence for invariants in local search (WalkSAT/Tabu; Novelty) | McAllester, Selman, Kautz ([206]) | 46 |
| 1997 | Safe BDD minimisation using don't cares | Hong, Beerel, Burch, McMillan ([151]) | 36 |
| 1997 | Planning via model checking | Cimatti, Giunchiglia, Giunchiglia, Traverso ([65]) | 36 |
| 1997 | Tight thresholds for the pure literal rule | Mitzenmacher ([218]) | 42 |
| 1998 | Stochastic local search (dissertation; Novelty+) | Hoos ([153]) | 46 |
| 1998 | Discrete Lagrangian method for SAT | Shang and Wah ([263]) | 47 |
| 1998 | Approximating the unsatisfiability threshold | Kirousis, Kranakis, Krizanc, Stamatiou ([178]) | 44 |
| 1998 | Effective logic computation (q-Horn in four quadrants) | Truemper ([277]) | 33 |
| 1999 | On cores and prime implicants / readback: Hoos on run-time behaviour (Novelty+) | Hoos ([154]) | 46 |
| 1999 | Upper bound for minimal resolution refutations | Kleine Büning ([180]) | 34 |
| 1999 | Propositional logic: deduction and algorithms | Kleine Büning and Lettmann ([183]) | 56 |
| 1999 | Probabilistic algorithm for `k`-SAT and CSP | Schöning ([253]) | 30, 47 |
| 1999 | Satisfiability coding lemma | Paturi, Pudlak, Zane ([231]) | 30 |
| 1999 | Sharp thresholds of graph properties and the `k`-SAT problem | Friedgut ([115]) | 45 |
| 1999 | 2+p-SAT and phase transitions | Monasson, Zecchina, Kirkpatrick, Selman, Troyansky ([219], [220]) | 44–45 |
| 1999 | Symbolic model checking without BDDs (Bounded Model Checking) | Biere, Cimatti, Clarke, Zhu ([35]) | 36 |
| 1999 | Upper bounds for MAXSAT | Bansal and Raman ([26]) | 47–48 |
| 1999 | A two-phase exact algorithm for MAX-SAT | Borchers and Furman ([38]) | 48 |
| 1999 | Parameterizing above guaranteed values (MAX-SAT/MAX-CUT) | Mahajan and Raman ([202]) | 48 |
| 1999 | Exact algorithms for MAX-2-SAT (diploma thesis) | Gramm ([127]) | 48 |
| 1999 | Derandomising SDP approximation | Mahajan and Ramesh ([203]) | 49 |
| 1999 | Unsatisifiability proofs for random `k`-CNF | Beame, Karp, Pitassi, Saks ([30]) | 42 |
| 1999 | Elliptic approximations of propositional formulae | van Maaren ([283]) | 50 |

## 6. 2000–2008 (trang 27–56)

| Year | Event | People | Page |
|---|---|---|---|
| 2000 | Autark assignments (linear autarkies) | Kullmann ([187]) | 33 |
| 2000 | Tractable classes / linear autarkies include q-Horn | van Maaren ([284]) | 28, 33 |
| 2000 | Setting 2 variables at a time (`3.145` lower bound) | Achlioptas ([1]) | 41 |
| 2000 | Optimal myopic algorithms for random 3-SAT (`3.26` barrier) | Achlioptas and Sorkin ([8]) | 41 |
| 2000 | A new algorithm for MAX-2-SAT | Hirsch ([149]) | 47 |
| 2000 | New upper bounds for maximum satisfiability | Niedermeier and Rossmanith ([227]) | 48 |
| 2000 | Typical random 3-SAT formulae and the threshold | Dubois, Boufkhad, Mandler ([100]) | 44 |
| 2000 | Subclasses of minimal unsatisfiable formulas | Kleine Büning ([181]) | 34 |
| 2000 | Lasserre LMI relaxations for 0-1 programs | Lasserre ([189]) | 49 |
| 2001 | Lower bounds for random 3-SAT via differential equations | Achlioptas ([2]) | 40 |
| 2001 | Rigorous results for random (2+p)-SAT (`0.4 < pc < 0.696`) | Achlioptas, Kirousis, Kranakis, Krizanc ([5]) | 45 |
| 2001 | Phase transition in 1-in-k SAT and NAE 3-SAT | Achlioptas, Chtcherba, Istrate, Moore ([4]) | 45 |
| 2001 | Scaling window of the 2-SAT transition (`n + λn^{2/3}`) | Bollobás, Borgs, Chayes, Kim, Wilson ([37]) | 45 |
| 2001 | Upper bounds on the satisfiability threshold | Dubois ([98]) | 44 |
| 2001 | Optimal inapproximability (`21/22`, `7/8`) | Håstad ([144]) | 49 |
| 2001 | Efficient recognition of random unsatisfiable `k`-SAT by spectral methods | Goerdt and Krivelevich ([124]) | 42–43 |
| 2001 | Exponentiated subgradient algorithm (SAPS) | Schuurmans, Southey, Holte ([257]) | 47 |
| 2001 | Improved randomised algorithm for 3-SAT | Schuler, Schöning, Watanabe ([256]) | 47 |
| 2001 | Chaff: VSIDS, watched literals, restarts | Moskewicz, Madigan, Zhao, Zhang, Malik ([223]) | 28–29 |
| 2001 | Computing logic-stage delays | McDonald and Bryant ([208]) | 36 |
| 2001 | Unate decomposition of Boolean functions | Jacob and Mishchenko ([162]) | 36 |
| 2001 | Approximation for MAX 4-SAT and SDP rounding | Halperin and Zwick ([136]) | 50 |
| 2002 | Asymptotic order of random `k`-SAT thresholds | Achlioptas and Moore ([6]) | 41 |
| 2002 | Probabilistic analysis of a greedy SAT algorithm (`3.42`) | Kaporis, Kirousis, Lalas ([170]) | 41–42 |
| 2002 | Scaling and probabilistic smoothing (SAPS) | Hutter, Tompkins, Hoos ([157]) | 47 |
| 2002 | Mixture model for SLS behaviour (Adaptive Novelty+) | Hoos ([155]) | 46 |
| 2002 | Improved approximation for MAX SAT (0.7846) | Asano and Williamson ([21]) | 50 |
| 2002 | PBS: a backtrack-search pseudo-Boolean solver | Aloul, Ramani, Markov, Sakallah ([14]) | 54 |
| 2002 | sub-SAT formulation for routing | Xu, Rutenbar, Sakallah ([295]) | 48 |
| 2002 | Compressed breadth-first search for satisfiability | Motter and Markov ([224]) | 35 |
| 2002 | Explicit equivalent PSD program for nonlinear 0-1 programs | Lasserre ([190]) | 49 |
| 2002 | Complexity of semialgebraic proofs; exponential lower bound | Grigoriev, Hirsch, Pasechnik ([129], [130]) | 49 |
| 2002 | Generalised satisfiability problems: minimal elements and phase transitions | Creignou and Daudé ([81]) | 45 |
| 2002 | Improved SDP relaxation for SAT (`R2` in 2004) | Anjos ([16]) | 50–51 |
| 2003 | On the power of clause learning | Beame, Kautz, Sabharwal ([31]) | 27 |
| 2003 | Minimal unsatisfiable formulas with bounded clause-variable difference (`O(2^k)n^4`) | Szeider ([271]) | 34 |
| 2003 | Lean clause-sets | Kullmann ([188]) | 34 |
| 2003 | Perspective on polynomial-time solvable classes | Franco and Van Gelder ([113]) | 33–34 |
| 2003 | Satisfiability threshold at least 3.52 | Hajiaghayi and Sorkin ([134]) | 28, 42 |
| 2003 | Selecting complementary pairs of literals | Kaporis, Kirousis, Lalas ([169]) | 28, 42 |
| 2003 | Improved upper bounds for 3-SAT (`O(1.324^n)`) | Iwama and Tamaki ([161]) | 31 |
| 2003 | New worst-case bounds for MAX-2-SAT | Gramm, Hirsch, Niedermeier, Rossmanith ([128]) | 48 |
| 2003 | On SDP relaxations of (2+p)-SAT | de Klerk and van Maaren ([94]) | 50 |
| 2003 | Galena: fast pseudo-Boolean constraint solver | Chai and Kuehlmann ([55]) | 54 |
| 2003 | Checking satisfiability of a conjunction of BDDs | Damiano and Kukula ([84]) | 35 |
| 2003 | Exact algorithms for MAX-SAT | Zhang, Shen, Manyà ([296]) | 48 |
| 2003 | SDP relaxations for semialgebraic problems | Parrilo ([230]) | 51 |
| 2003 | Comparison of Sherali-Adams, Lovász-Schrijver, Lasserre | Laurent ([191]) | 49 |
| 2003 | Rank bounds for cutting-plane procedures | Buresh-Oppenheim, Galesi, Hoory, Magen, Pitassi ([53]) | 49 |
| 2003 | Resolution and BDDs cannot simulate each other | Groote and Zantema ([131]) | 35 |
| 2004 | Sharp threshold in proof complexity (`2+p` lower bounds) | Achlioptas, Beame, Molloy ([3]) | 46 |
| 2004 | Threshold for random `k`-SAT is `2^k(ln 2 + o(1))` | Achlioptas and Peres ([7]) | 41 |
| 2004 | Near-optimal separation of tree-like and general resolution | Ben-Sasson, Impagliazzo, Wigderson ([33]) | 27 |
| 2004 | Improved local search for 3-SAT (`O(1.473^n)`) | Brueggemann and Kern ([47]) | 30 |
| 2004 | Improved SDP relaxation for SAT (`R3`) | Anjos ([18]) | 50–51 |
| 2004 | Proofs of unsatisfiability via SDP | Anjos ([17]) | 51 |
| 2004 | Derandomisation of Schuler's algorithm | Dantsin and Wolpert ([86]) | 31 |
| 2004 | Good elimination orders for symbolic SAT solving | Huang and Darwiche ([156]) | 35 |
| 2004 | SBSAT: state-based, BDD-based solver | Franco, Kouril, Schlipf, Ward, Weaver, Dransfield, Vanfleet ([111]) | 35 |
| 2004 | Efficient algorithm for maximum Boolean satisfiability | Zhao and Zhang ([297]) | 48 |
| 2004 | Random MAX SAT, random MAX CUT and phase transitions | Coppersmith, Gamarnik, Hajiaghayi, Sorkin ([69]) | 48 |
| 2004 | Combinatorial sharpness criterion for random CSPs | Creignou and Daudé ([78]) | 45 |
| 2005 | Improved SDP relaxation (published) | Anjos ([18]) | 51 |
| 2005 | Diversification and determinism in local search (G2WSAT) | Li and Huang ([196]) | 47 |
| 2005 | Old resolution meets modern SLS | Anbulagan, Pham, Slaney, Sattar ([15]) | 47 |
| 2005 | Quantifier rewriting and equivalence models for quantified Horn | Bubeck, Kleine Büning, Zhao ([51]) | 56 |
| 2005 | Compressing BMC encodings with QBF | Jussila and Biere ([167]) | 55 |
| 2005 | Circus: hybrid satisfiability solver | Jin and Somenzi ([165]) | 35 |
| 2005 | Search vs. symbolic techniques in SAT solving | Pan and Vardi ([228]) | 35 |
| 2005 | Sums of squares, satisfiability and maximum satisfiability | van Maaren and van Norden ([285]) | 51 |
| 2005 | An algorithm for CNF satisfiability | Schuler ([255]) | 31 |
| 2005 | Improved upper bound for SAT | Dantsin and Wolpert ([87]) | 31 |
| 2005 | Sharp threshold for renameable Horn and q-Horn | Creignou, Daudé, Franco ([79]) | 45 |
| 2005 | *Stochastic Local Search: Foundations and Applications* (survey, Chapter 6) | Hoos and Stützle ([152]) | 47 |
| 2006 | Adaptive clause weight redistribution (DDFW) | Ishtaiwi, Thornton, Anbulagan, Pham ([158]) | 47 |
| 2006 | Probabilistic analysis of a greedy SAT algorithm (journal version) | Kaporis, Kirousis, Lalas ([170]) | 41–42 |
| 2006 | Pueblo: hybrid pseudo-Boolean SAT solver | Sheini and Sakallah ([265]) | 54 |
| 2006 | Translating pseudo-Boolean constraints into SAT | Eén and Sörensson ([101]) | 54 |
| 2006 | Explicit SDP characterisation for Tseitin instances on toroidal grids | Anjos ([19]) | 52–53 |
| 2006 | Complexity of QBF over complete propositional languages | Coste-Marquis, Le Berre, Letombe, Marquis ([70]) | 56 |
| 2006 | Boolean functions as models for QBF | Kleine Büning, Subramani, Zhao ([184]) | 56 |
| 2007 | Boolean functions as models for QBF (journal) | Kleine Büning, Subramani, Zhao ([184]) | biblio 73–74 |
| 2008 | Sums-of-squares approximation algorithms for MAX-SAT | van Maaren, van Norden, Heule ([286]) | biblio 79 |

## 7. Named algorithms and systems

| Name | What it is | Year | Page |
|---|---|---|---|
| DPLL | splitting-based DPLL | 1962 | 24 |
| DPP | Davis-Putnam procedure (ground resolution elimination) | 1960 | 24 |
| GSAT | greedy local search with static restarts | 1992 | 46 |
| GWSAT | GSAT with random walk | 1993 | 46 |
| HSAT | GSAT with limited search memory | 1993 | 46 |
| WalkSAT / WalkSAT-SKC | clause-directed local search | 1994 | 46 |
| WalkSAT/Tabu | WalkSAT with tabu memory | 1997 | 46 |
| Novelty / Novelty+ | memory-based SLS with noise | 1997, 1998 | 46 |
| Adaptive Novelty+ | Novelty+ with adaptive noise | 2002 | 46 |
| Discrete Lagrangian Method | clause weighting via Lagrangian | 1998 | 47 |
| SAPS | scaling and probabilistic smoothing | 2001–2002 | 47 |
| G2WSAT | GSAT + WalkSAT hybrid | 2005 | 47 |
| DDFW | dynamic clause-weight redistribution | 2006 | 47 |
| GRASP | DLIS + conflict analysis | 1996 | 28–29 |
| Chaff | VSIDS, watched literals, restarts | 2001 | 28–29 |
| Prover | breadth-first lookahead | 1992 | 28 |
| OPBDP | pseudo-Boolean DP enumeration | 1995 | 54 |
| PBS / PBS4 | pseudo-Boolean solver | 2002 / 2005 | 54 |
| Galena | pseudo-Boolean solver | 2003 | 54 |
| Pueblo | hybrid pseudo-Boolean solver | 2006 | 54 |
| SBSAT | state-based BDD-based solver | 2004 | 35 |
| Circus | hybrid SAT solver | 2005 | 35 |
| sub-SAT | SAT formulation for routing | 2002 | 48 |
| Logic Theory Machine | heuristic first-order prover | 1957 | 23 |
| Geometry machine | symmetry-reducing prover | 1959 | 23 |
| ZDD / BMD / ADD / XDD | BDD variants | 1993–1995 | 36 |
| Gap relaxation, R2, R3 | SDP relaxations | 2000–2005 | 50–51 |
| SOSGW, SOSp, SOSap, SOSt, SOSpt | sum-of-squares relaxations | 2005 | 51–52 |

## 8. Numbers worth quoting

| Quantity | Value as printed | Page |
|---|---|---|
| Unsat threshold, `k = 3` (Franco-Paull) | `m/n > 5.19` | 40 |
| General unsat bound | `m/n > −ln(2)/ln(1−2^{−k})` ≈ `2^k ln(2)` | 40–41 |
| Satisfiable below | `m/n < O(1)·2^k/k` | 40–41 |
| Random `k`-SAT threshold | `rk = 2^k ln(2) − O(k)` | 41 |
| `r2` | `= 1` | 44 |
| `r3` (experimental) | `≈ 4.25` | 41, 44 |
| `r3` lower bounds | `8/3 = 2.66`; `2.9`; `3.003`; `3.145`; `3.26`; `3.42`; `3.52` | 41–42 |
| `r3` upper bound | "just over 4.5" | 44 |
| Pure literal bound | `m/n ≤ 1.63` (tight) | 42 |
| Matched class threshold | `m/n < 0.64` | 45 |
| q-Horn threshold | `m/n < O(1)/(k2^{−k})` | 45 |
| 2+p crossover | `pc ≈ 0.417`, `0.4 < pc < 0.696` | 45 |
| Deterministic `k`-SAT upper bounds | `α3 ≥ 1.681`, `α4 ≥ 1.8393`, `α5 ≥ 1.9276`; `1.497`; `1.473` | 29–30 |
| `(2 − 2/(k+1))^n` values | `1.5`, `1.6`, `1.666...` | 30 |
| Paturi-Pudlak-Zane bases | `1.36406`, `1.49579`, `1.56943` | 30 |
| Schöning bases | `1.3334`, `1.5`, `1.6`; `1.324` | 30–31 |
| Unrestricted-clause bound | `O(2^{n(1−1/log(2m))})` | 31 |
| Resolution size/width | `S(Σ) = exp(Ω((w(Σ⊢0) − w(Σ))²/|V|))` | 27 |
| Haken | `2^Ω(n)` clauses for `PHCn`, `O(n³)` binary clauses | 26 |
| Chvátal-Szemerédi condition | `c2^{−k} ≥ 0.7`, complexity `(1+ǫ)^n` | 27 |
| 2-level minimisation cost | `O(3^n/√n)` | 23 |
| MAX-SAT bounds | `O(L2^{m/2.36})`, `O(L2^{L/6.89})`, `O(b2^n)` | 47–48 |
| MAX-2-SAT bounds | `O(m2^{m/3.44})`, `O(m2^{m/2.88})`, `O(m2^{m/5})`, `O(n2^n)` | 48 |
| Approximation ratios | `1/2`, `21/22`, `7/8`, `0.87856`, `0.931`, `0.7846` | 49–50 |
| SDP for Tseitin grids | matrix `14pq`, `23pq − 1` equalities | 52 |
| Minimally unsatisfiable | at least `n + 1` clauses; `O(2^k)n^4` | 34 |
| k-BRLR | `2^k(n choose k)` | 35 |
| Nested expressions | at most `2m + n` literals | 34 |
| Glossary size | 11 entries | 59–61 |
| Bibliography size | 297 items | 63–80 |

## 9. Journals named in Chapter 1's prose or bibliography

*Journal of the Association for Computing Machinery*; *Communications of the ACM*; *SIAM Journal on Computing*; *SIAM Journal on Discrete Mathematics*; *SIAM Journal on Optimization*; *Journal of Computer and System Sciences*; *Journal of Computer System Science*; *Information Processing Letters*; *Information Sciences*; *Information and Computation*; *Theoretical Computer Science*; *Theoretical Informatics and Applications*; *Discrete Applied Mathematics*; *Discrete Mathematics*; *Journal of Combinatorial Theory, Series A*; *Combinatorica*; *Random Structures and Algorithms*; *Annals of Applied Probability*; *Annals of Mathematics and Artificial Intelligence*; *Artificial Intelligence*; *Journal of Artificial Intelligence Research*; *Journal of Automated Reasoning*; *Journal of Algorithms*; *Journal of Global Optimization*; *Journal of Combinatorial Optimization*; *Journal of Logic Programming*; *Journal of Symbolic Logic*; *Journal of the American Mathematical Society*; *Journal of the American Statistical Association*; *Transactions of the American Mathematical Society*; *Proceedings of the London Mathematical Society*; *Philosophy and Phenomenological Research*; *Indagationes Mathematicae*; *Mathematical Programming*; *Mathematics of Operations Research*; *Operations Research*; *Operational Research*; *Computing*; *Acta Informatica*; *Algorithmica*; *Networks*; *Integration*; *Mathematical Methods of Operations Research*; *Mathematical Gazette*; *Dublin Philosophical Magazine and Journal of Science*; *Philosophical Transactions of the Royal Society of London*; *Fundamental Mathematics*; *Bell System Technical Journal*; *Bell Systems Technical Journal*; *IBM Journal of Research and Development*; *IEEE Transactions on Computers*; *IEEE Transactions on Computer Aided Design*; *IEEE Transactions on Information Theory*; *ACM Computing Surveys*; *Nature*; *Science*; *Physical Review E*; *SIGART Bulletin*; *Machine Intelligence*; *Revue Roumaine de Mathématiques Pures et Appliquées*; *Studii si Cercetari Matematice*; *Cahiers du Centre d'Études de Recherche Opérationnelle*; *Theory and Decision*; *Monographs on Discrete Applied Mathematics*; *Journal on Satisfiability, Boolean Modeling and Computation*; *Electronic Notes in Theoretical Computer Science*; *Electronic Notes in Discrete Mathematics* (trang 63–80).

## 10. Conferences and workshops named

ACM Symposium on Theory of Computing (STOC); IEEE Symposium on Foundations of Computer Science (FOCS); ACM-SIAM Symposium on Discrete Algorithms (SODA); AAAI National Conference on Artificial Intelligence; International Joint Conference on Artificial Intelligence (IJCAI); International Conference on the Theory and Applications of Satisfiability Testing (SAT); International Conference on Principles and Practice of Constraint Programming (CP); ACM/IEEE Design Automation Conference (DAC); International Conference on Computer-Aided Design (ICCAD); International Conference on Tools and Algorithms for the Construction and Analysis of Systems (TACAS); Computer Science Logic (CSL); International Colloquium on Automata, Languages and Programming (ICALP); Symposium on Theoretical Aspects of Computer Science (STACS); Computing and Combinatorics (COCOON); Conference on Current Trends in Theory and Practice of Informatics (SOFSEM); Workshop on Automated Deduction; Western Joint Computer Conference; Israel Symposium on the Theory of Computing and Systems; EUROMICRO; Workshop on Synthesis And System Integration of Mixed Information technologies; European Conference on Recent Advances in AI Planning (ECP); International Workshop on First-order Theorem Proving (FTP); International Workshop on Logic and Synthesis; Workshop on Automatic Verification Methods for Finite State Systems; International Workshop on Algorithm Engineering and Experiments; International Symposium on Physical Design; International Conference on Information Processing (UNESCO House); IEEE International Conference on Tools with Artificial Intelligence; International Workshop on Bounded Model Checking (trang 63–80).

## 11. Persons with dates given (trang 10–21)

Aristotle 384-322 B.C. (10); Ramon Lull 1232-1315 (13); Charles Stanhope 1753-1816 (14); George Boole 1815-1864 (14); John Venn 1834-1923 (15); William Stanley Jevons 1835-1882 (15); George Cantor 1845-1918 (16); Gottlob Frege 1848-1925 (16); Bertrand Russell 1882-1970 (17); Jan Łukasiewicz 1878-1956 (20); Alfred Tarski 1902-1983 (20); Emil Post 1897-1954 (19); Andrei Markov 1903-1979 (19); Leon Henkin 1921-2006 (21). These are the only life dates printed in the chapter; every other person is named without dates.

## 12. Warnings about this register

- `[KHÔNG RÕ: một số dòng lấy năm từ thư mục chứ không từ thân bài — đã ghi "biblio" ở cột ghi chú khi áp dụng]`.
- The chapter's citation numbers are not unique keys across editions; they resolve only against trang 63–80 of this excerpt.
- `[KHÔNG RÕ: [107] và [108] cùng mang trang 103–106; [110] ghi "1988/89" trong thư mục nhưng tr.37 ghi 1988]`.
- Repeated-author bibliography entries print as `[n] ,` (trang 63, 71).
- Nothing in this file supports claims about chapters of the Handbook outside the excerpt (trang 3).
