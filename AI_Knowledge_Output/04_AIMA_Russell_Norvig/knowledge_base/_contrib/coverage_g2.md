---
source: AIMA 2nd edition, Chapters 3-5 (PDF pages 88-189 / book pages 59-160)
topics: [coverage, traceability, section map, algorithm inventory]
last_processed: 2026-12-09
---

# Bảng phủ — Coverage g2 (Chương 3–5)

Every section, figure, table, algorithm and exercise block of Chapters 3–5, and where it is handled. Pages are **PDF pages** (book page = PDF page − 29). Paths are relative to `knowledge_base/` or `skill_set/` as noted.

Abbreviations: **T3** = [topics/03_solving_problems_by_searching.md](../topics/03_solving_problems_by_searching.md); **T4** = [topics/04_informed_search.md](../topics/04_informed_search.md); **T5** = [topics/05_constraint_satisfaction.md](../topics/05_constraint_satisfaction.md); **S1** = [skill_set/choose-search-strategy/SKILL.md](../../skill_set/choose-search-strategy/SKILL.md); **S2** = [skill_set/implement-csp-solver/SKILL.md](../../skill_set/implement-csp-solver/SKILL.md).

## Chương 3 — Solving Problems by Searching

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| 3 mở chương: formulate, search, execute | 88 | T3 §3.1 | — |
| 3.1 Problem-Solving Agents; goal vs problem formulation | 88–89 | T3 §3.1 | Kèm ví dụ Arad/Bucharest |
| Figure 3.1 `SIMPLE-PROBLEM-SOLVING-AGENT` | 90 | T3 §3.1 (pseudocode block) | Mã giả rút gọn, đúng sách |
| Giả định môi trường: static, observable, discrete, deterministic | 90 | T3 §3.1; T3 "Ngoại lệ & cảnh báo" | Gồm khái niệm open-loop |
| 3.1.1 Well-defined problems: 4 thành phần | 91 | T3 §3.1.1 | `c(x, a, y)`, `g(n)` |
| Successor function ví dụ `In(Arad)` | 91 | T3 §3.1.1 | Tập 3 cặp (action, successor) |
| 3.1.2 Formulating problems; abstraction valid/useful | 91–93 | T3 §3.1.2 | — |
| 3.2 Example Problems; toy vs real-world | 93 | T3 §3.2 | — |
| Vacuum world (8 trạng thái, `n · 2^n`) | 93–94 | T3 §3.2.1; facts_g2 | Figure 3.3 mô tả |
| 8-puzzle (định nghĩa, `9!/2`, 15/24-puzzle) | 94–95 | T3 §3.2.1; facts_g2 | Figure 3.4 |
| 8-queens: incremental vs complete-state, 2,057, `10^400` | 95–96 | T3 §3.2.1; facts_g2 | Figure 3.5 |
| Real-world: route-finding (airline), touring, TSP | 96–97 | T3 §3.2.2 | — |
| Real-world: VLSI layout, robot navigation, assembly, protein design, Internet | 97 | T3 §3.2.2 | Figure 3.22 (obstacles) chỉ mô tả |
| 3.3 Searching for Solutions: search tree, node 5 thành phần | 98–99 | T3 §3.3 | Figure 3.6, 3.8 mô tả |
| Fringe, leaf node, queue operations | 99–100 | T3 §3.3 | — |
| Figure 3.7 TREE-SEARCH phiên bản không hình thức | 99 | T3 §3.3 | Được nhắc cùng Figure 3.9 |
| Figure 3.9 `TREE-SEARCH` + `EXPAND` | 101 | T3 §3.3 (pseudocode block) | — |
| 3.3.1 Bốn tiêu chí; `b`, `d`, `m`; search cost vs total cost | 100–102 | T3 §3.3.1 | — |
| 3.4 Uninformed search; informed/heuristic search định nghĩa | 102 | T3 §3.4 | — |
| 3.4.1 `BREADTH-FIRST-SEARCH` | 102–103 | T3 §3.4.1 | Hiện thực `TREE-SEARCH(problem, FIFO-QUEUE())` |
| Figure 3.11 bảng thời gian/bộ nhớ BFS | 103 | T3 §3.4.1 (bảng) + facts_g2 | 7 dòng d = 2..14 |
| 3.4.2 `UNIFORM-COST-SEARCH` | 104 | T3 §3.4.2 | Sách mô tả bằng lời, không có figure mã giả |
| 3.4.3 `DEPTH-FIRST-SEARCH`; backtracking variant; `O(m)` | 104–106 | T3 §3.4.3 | Figure 3.12 mô tả |
| 3.4.4 `DEPTH-LIMITED-SEARCH`; diameter = 9 | 106–107 | T3 §3.4.4 | Figure 3.13 `RECURSIVE-DLS` |
| 3.4.5 `ITERATIVE-DEEPENING-SEARCH`; `N(IDS)`, `N(BFS)` | 107–108 | T3 §3.4.5 | Figure 3.14, 3.15; con số `b=10, d=5` mất trong trích xuất |
| `ITERATIVE-LENGTHENING SEARCH` | 108 | T3 §3.4.5; T3 "Ngoại lệ" | Exercise 3.11 |
| 3.4.6 `BIDIRECTIONAL SEARCH`; `Pred(x)`; 22,200 | 108–110 | T3 §3.4.6 | Figure 3.16 mô tả |
| 3.4.7 Figure 3.17 bảng so sánh 6 chiến lược | 110 | T3 §3.4.7 (bảng đầy đủ) | Tái tạo cả 4 caveat a–d |
| 3.5 Avoiding repeated states; grid `4^d` vs `2d^2` | 110–111 | T3 §3.5 | Figure 3.18 mô tả |
| Figure 3.19 `GRAPH-SEARCH`; closed list / open list | 112 | T3 §3.5 (pseudocode block) | Kèm cảnh báo optimality |
| 3.6 Searching with Partial Information: 3 loại bài toán | 112–113 | T3 §3.6 | Figure 3.20 mô tả |
| 3.6.1 Sensorless problems; coercion; 12 và 256 belief state | 113–115 | T3 §3.6.1; facts_g2 | Figure 3.21 mô tả; Murphy's Law |
| 3.6.2 Contingency problems; `if[R,Dirty]`; interleaving | 115–116 | T3 §3.6.2 | Figure 3.19 (dead ends) thuộc Ch.4 |
| 3.7 Summary | 116 | T3 §3.7 | 12 điểm |
| Bibliographical and Historical Notes | 117–118 | T3 §Nguồn gốc | 8-puzzle/Loyd, 15-puzzle, 8-queens/Gauss, TSP/Karp, BFS/Moore, Dijkstra, IDS/Korf, bidirectional/Pohl |
| Exercises 3.1–3.19 | 118–122 | T3 §Ngoại lệ (nhắc 3.5, 3.13, 3.17) | Không giải bài tập, chỉ ghi nhận nội dung |

## Chương 4 — Informed Search and Exploration

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| 4 mở chương; informed vs uninformed | 123 | T4 §Tóm tắt; S1 | — |
| 4.1 `BEST-FIRST-SEARCH`; evaluation function; priority queue | 123–124 | T4 §4.1 | Kèm cảnh báo về tên gọi |
| `HEURISTIC FUNCTION h(n)`; `h(n) = 0` tại goal | 124 | T4 §4.1; glossary_g2 | — |
| 4.1.1 `GREEDY-BEST-FIRST-SEARCH`; Figure 4.1 `h_SLD` | 124 | T4 §4.1.1 (bảng 20 giá trị) | — |
| Figure 4.2 greedy trên Romania | 125 | T4 §4.1.1 | Chênh 32 km |
| Greedy false start Iasi→Fagaras, dao động Neamt/Iasi | 125–126 | T4 §4.1.1; T4 "Ngoại lệ" | — |
| 4.1.2 `A*-SEARCH`; `f = g + h` | 126 | T4 §4.1.2 | Sách không có figure mã giả riêng — ghi rõ |
| Figure 4.3 sáu giai đoạn A\* (`f`, `g`, `h`) | 127–128 | T4 §4.1.2 (bảng) | Toàn bộ giá trị được liệt kê |
| `ADMISSIBLE HEURISTIC` + chứng minh optimality | 126–128 | T4 §4.1.2 | Chứng minh `f(n) ≤ C* < f(G2)` |
| `CONSISTENCY` / `MONOTONICITY`, triangle inequality | 129 | T4 §4.1.2 | `h(n) ≤ c(n,a,n') + h(n')` |
| Chứng minh `f` không giảm; optimality của GRAPH-SEARCH | 129 | T4 §4.1.2 | — |
| `CONTOURS`; Figure 4.4 (380/400/420) | 129–130 | T4 §4.1.2 | — |
| `PRUNING`; optimally efficient | 129–130 | T4 §4.1.2 | — |
| Giới hạn hàm mũ; `\|h − h*\| ≤ O(log h*)` | 130 | T4 §4.1.2; facts_g2 | — |
| 4.1.3 `IDA*` | 130 | T4 §4.1.3; S1 | — |
| Figure 4.5 `RECURSIVE-BEST-FIRST-SEARCH` | 131 | T4 §4.1.3 (pseudocode block) | — |
| Figure 4.6 RBFS trên Romania (417/450/447) | 132 | T4 §4.1.3 | — |
| `MA*`, `SMA*`, `THRASHING` | 132–133 | T4 §4.1.3; S1 | Sách không in mã giả đầy đủ — ghi rõ |
| 4.1.4 `METALEVEL STATE SPACE`; learning to search better | 133–134 | T4 §4.1.4 | — |
| 4.2 Heuristic Functions; 8-puzzle (22 bước, `3^22`, 170,000) | 134 | T4 §4.2.1 | Figure 4.7 |
| `h1` misplaced tiles = 8; `h2` Manhattan = 18; chi phí thật 26 | 135 | T4 §4.2.1; facts_g2 | — |
| 4.2.1 `EFFECTIVE BRANCHING FACTOR b*`; ví dụ 1.92 | 135 | T4 §4.2.2 | `N + 1 = 1 + b* + … + (b*)^d` |
| Figure 4.8 so sánh IDS / A\*(h1) / A\*(h2) | 136 | T4 §4.2.2 (bảng phục hồi) + facts_g2 | Cột/hàng bị OCR xô lệch — đã ghi chú |
| `DOMINATION` `h2` dominates `h1` | 136 | T4 §4.2.2 | — |
| 4.2.2 `RELAXED PROBLEM`; ba bài toán nới lỏng (a)(b)(c) | 136–137 | T4 §4.2.3 | (b) → Exercise 4.9 Gaschnig |
| `ABSOLVER` (Prieditis 1993) | 138 | T4 §4.2.3 | — |
| Tổ hợp heuristic `h = max{h1, …, hm}` | 138 | T4 §4.2.3; S1 | — |
| `SUBPROBLEM`; Figure 4.9 (1-2-3-4) | 138–139 | T4 §4.2.3 | — |
| `PATTERN DATABASES`; combined (1000×), disjoint (10,000×), 24-puzzle (million) | 138–139 | T4 §4.2.3; facts_g2 | Rubik's cube không chia disjoint được |
| 4.2.3 Learning heuristics from experience; `FEATURES`; `c1x1 + c2x2` | 138–139 | T4 §4.2.4 | — |
| 4.3 Local search; path irrelevant; advantages | 139 | T4 §4.3 | — |
| `STATE SPACE LANDSCAPE`; global min/max (Figure 4.10) | 140 | T4 §4.3 | — |
| 4.3.1 Figure 4.11 `HILL-CLIMBING` (steepest ascent) | 141 | T4 §4.3.1 (pseudocode block) | — |
| 8-queens hill climbing: 56 successor, h=17/12, 5 bước | 141–142 | T4 §4.3.1; facts_g2 | Figure 4.12 |
| `GREEDY LOCAL SEARCH`; local maxima, ridges (Fig 4.13), plateaux, shoulder | 142–143 | T4 §4.3.1 | — |
| Thống kê 86%/14%, 4/3 bước, `8^8 ≈ 17 triệu` | 142 | T4 §4.3.1 | — |
| `SIDEWAYS MOVE`; 100 moves ⇒ 94%; 21/64 bước | 142 | T4 §4.3.1 | — |
| `STOCHASTIC HILL CLIMBING`; `FIRST-CHOICE HILL CLIMBING` | 142 | T4 §4.3.1 | — |
| `RANDOM-RESTART HILL CLIMBING`; `1/p`; 22/25 bước; ba triệu hậu | 142–143 | T4 §4.3.1 | — |
| 4.3.2 `SIMULATED-ANNEALING`; Figure 4.14 | 144–145 | T4 §4.3.2 (pseudocode block) | `e^{ΔE/T}` |
| 4.3.3 `LOCAL BEAM SEARCH`; `STOCHASTIC BEAM SEARCH` | 144–146 | T4 §4.3.3 | — |
| 4.3.4 `GENETIC ALGORITHM`; `POPULATION`, `FITNESS FUNCTION` | 145–147 | T4 §4.3.4 | Figure 4.15, 4.16 mô tả |
| Figure 4.17 `GENETIC-ALGORITHM` + `REPRODUCE` | 148 | T4 §4.3.4 (pseudocode block) | Một con mỗi lần lai |
| `CROSSOVER`, `MUTATION`, `SCHEMA`; 24 bit; 2/3 | 147–148 | T4 §4.3.4; facts_g2 | — |
| 4.4 Local search in continuous spaces; 6 chiều; 12 successor | 148–150 | T4 §4.4 | — |
| `GRADIENT`; `x ← x + α∇f(x)`; `EMPIRICAL GRADIENT`; `LINE SEARCH` | 150–151 | T4 §4.4 | Công thức gradient ba sân bay mất trong trích xuất |
| `NEWTON-RAPHSON`; `HESSIAN` `n^2` | 151 | T4 §4.4 | Công thức Newton hiển thị bị mất — đã ghi chú |
| `CONSTRAINED OPTIMIZATION`; `LINEAR PROGRAMMING` (đa thức) | 151 | T4 §4.4 | — |
| 4.5 `OFFLINE` vs `ONLINE SEARCH` | 151–152 | T4 §4.5 | — |
| 4.5.1 Online search problem; `ACTIONS`, `c(s,a,s')`, `GOAL-TEST`, `h(s)` | 152 | T4 §4.5.1 | Figure 4.18 maze |
| `COMPETITIVE RATIO`; `ADVERSARY ARGUMENT` (Fig 4.19) | 152–154 | T4 §4.5.1 | — |
| `SAFELY EXPLORABLE`; no bounded ratio | 154 | T4 §4.5.1 | — |
| 4.5.2 Figure 4.20 `ONLINE-DFS-AGENT` | 155 | T4 §4.5.2 (pseudocode block) | Chỉ dùng cho hành động reversible |
| Mỗi cạnh đi 2 lần; online iterative deepening | 155 | T4 §4.5.2 | — |
| 4.5.3 `RANDOM WALK`; lưới 3-D 0.3405 (Fig 4.21) | 156 | T4 §4.5.3 | — |
| Figure 4.22 LRTA\* năm vòng trên không gian 1-D | 158 | T4 §4.5.3 | — |
| Figure 4.23 `LRTA*-AGENT` + `LRTA*-COST`; `O(n^2)` | 157 | T4 §4.5.3 (pseudocode block) | Optimism under uncertainty |
| 4.5.4 Learning in online search; hội tụ giá trị | 156–158 | T4 §4.5.4 | — |
| 4.6 Summary | 158–159 | T4 §4.6 | 9 điểm |
| Bibliographical and Historical Notes | 159–163 | T4 §Nguồn gốc | A*/Hart-Nilsson-Raphael, consistency/Pohl, IDA*/Korf, RBFS, SMA*, pattern DB, SA/Kirkpatrick, GA/Holland, tabu, STAGE, LRTA*/Korf, parallel search |
| Exercises 4.1–4.18 | 163–165 | T4 §Ngoại lệ (nhắc 4.4, 4.7, 4.9) | Không giải bài tập |

## Chương 5 — Constraint Satisfaction Problems

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| 5 mở chương: black box vs structured representation | 166 | T5 §5.1 | — |
| 5.1 Định nghĩa CSP: variables/domains/constraints/assignment/solution | 166 | T5 §5.1; glossary_g2 | — |
| Ví dụ tô màu Australia; constraint graph (Fig 5.1) | 167 | T5 §5.1 | 7 biến, 6 cặp `WA/NT` |
| Lợi ích của CSP (3 điểm) | 167 | T5 §5.1 | — |
| CSP như bài toán tìm kiếm incremental (4 thành phần) | 168 | T5 §5.1.1 | — |
| `FINITE DOMAINS`; `O(d^n)`; `BOOLEAN CSPS`; 3SAT | 168 | T5 §5.1.1 | — |
| `INFINITE DOMAINS`; `CONSTRAINT LANGUAGE`; `StartJob1 + 5 ≤ StartJob3` | 168 | T5 §5.1.1 | Không có thuật toán cho nonlinear integer |
| `CONTINUOUS DOMAINS`; Hubble; `LINEAR PROGRAMMING` | 168–169 | T5 §5.1.1 | — |
| `UNARY CONSTRAINT`; `BINARY CONSTRAINT`; binary CSP | 169 | T5 §5.1.2 | — |
| `CRYPTARITHMETIC` `TWO + TWO = FOUR`; `AllDiff`; `AUXILIARY VARIABLES`; `CONSTRAINT HYPERGRAPH` | 169–170 | T5 §5.1.2 | Figure 5.2 mô tả |
| `PREFERENCE CONSTRAINT` (timetabling, cost 2 vs 1) | 169–170 | T5 §5.1.2; S2 "Lỗi thường gặp" | — |
| 5.2 `COMMUTATIVITY`; `n! · d^n` vs `d^n` | 170 | T5 §5.2 | — |
| Figure 5.3 `BACKTRACKING-SEARCH` + `RECURSIVE-BACKTRACKING` | 171 | T5 §5.2 (pseudocode block) | — |
| Figure 5.4 một phần cây tìm kiếm Australia | 172 | T5 §5.2 | — |
| 5.2.1 `MRV` / most constrained / fail-first; 3–3,000× | 172–173 | T5 §5.2.1; facts_g2 | — |
| `DEGREE HEURISTIC`; `SA` bậc 5; `T` bậc 0 | 173 | T5 §5.2.1 | — |
| `LEAST-CONSTRAINING-VALUE` | 173 | T5 §5.2.1 | — |
| Figure 5.6 tiến trình forward checking | 174 | T5 §5.2.2.1 | Domain rỗng của `SA` sau `V = blue` |
| `CONSTRAINT PROPAGATION`; `ARC CONSISTENCY` (directed arc) | 174 | T5 §5.2.2.2 | Ví dụ SA→NSW, NSW→SA, SA→NT |
| Figure 5.7 `AC-3` + `REMOVE-INCONSISTENT-VALUES` | 175 | T5 §5.2.2.2 (pseudocode block) | `O(n^2d^3)` |
| `MAC`; AC-4 `O(n^2d^2)` | 175 | T5 §5.2.2.2; S2 | — |
| `K-CONSISTENCY`; node/path consistency; `STRONGLY K-CONSISTENT`; `O(nd)` | 176 | T5 §5.2.2.2 | `n`-consistency exponential |
| 5.2.3 `AllDiff` consistency procedure; ví dụ `{WA=red, NSW=red}` | 176–177 | T5 §5.2.3 | — |
| `RESOURCE CONSTRAINT`/`atmost`; `{3,4,5,6}` và `{2,3,4,5,6}` | 177 | T5 §5.2.3; facts_g2 | — |
| `BOUNDS PROPAGATION`; Flight271/Flight272; `BOUNDS-CONSISTENT` | 177 | T5 §5.2.3; S2 | `[135,165]`, `[255,385]` |
| 5.2.4 `CHRONOLOGICAL BACKTRACKING`; `CONFLICT SET`; `BACKJUMPING` | 177–178 | T5 §5.2.4 | Ví dụ Tasmania |
| Backjumping bị forward checking bao trùm | 178 | T5 §5.2.4; S2 | "redundant" |
| `CONFLICT-DIRECTED BACKJUMPING`; công thức `conf` | 178–179 | T5 §5.2.4 | `conf(Xi) ← conf(Xi) ∪ conf(Xj) − {Xi}` |
| `CONSTRAINT LEARNING` | 179 | T5 §5.2.4 | — |
| 5.3 Local search cho CSP; `MIN-CONFLICTS` (Fig 5.8) | 179–180 | T5 §5.3 (pseudocode block); S2 | `max-steps` |
| Figure 5.9 hai bước min-conflicts trên 8-queens | 180 | T5 §5.3 | — |
| Million-queens 50 bước; Hubble ba tuần → 10 phút | 180 | T5 §5.3; facts_g2 | — |
| Local search khi bài toán thay đổi (sửa lịch) | 180 | T5 §5.3; S2 | Online setting |
| 5.4 Structure; `CONNECTED COMPONENTS`; `O(d^c · n/c)` | 180–181 | T5 §5.4 | `n = 80`, `c = 20` |
| Tree-structured CSP: 3 bước, `O(nd^2)`, directionally arc-consistent | 181–182 | T5 §5.4; S2 | Figure 5.10 |
| `CYCLE CUTSET`; `CUTSET CONDITIONING`; `O(d^c·(n−c)d^2)`; `n−2` | 182–183 | T5 §5.4; S2 | Figure 5.11; NP-hard |
| `TREE DECOMPOSITION`; 3 điều kiện; mega-variable; 6 lời giải | 183–184 | T5 §5.4; S2 | Figure 5.12; `SA` trong 4 bài toán con |
| `TREE WIDTH`; `O(n d^{w+1})`; NP-hard | 184 | T5 §5.4; S2 | — |
| 5.5 Summary | 184 | T5 §5.5 | 7 điểm |
| Bibliographical and Historical Notes | 185–187 | T5 §Nguồn gốc | Diophantine, four-colour 1852/1977, Montanari, AC-3/Mackworth, AC-4, MAC/Sabin-Freuder, backjumping/Gaschnig, CBJ/Prosser, dependency-directed, backmarking, dynamic backtracking, min-conflicts/Gu-Minton, tree width/Robertson-Seymour, hypertree width |
| Exercises 5.1–5.13 | 187–189 | T5 §Ngoại lệ (nhắc 5.10, 5.11) | Zebra puzzle 5.13 |
| Figure 5.5 bảng so sánh 5 thuật toán CSP | 172 | T5 §Số liệu (token table) + facts_g2 | Cột bị OCR xô lệch — ghi rõ `[KHÔNG RÕ]` |

## Kỹ thuật có tên — đối chiếu nhanh (Named-technique checklist)

| Kỹ thuật | Có mã giả trong sách? | Nơi trình bày |
|---|---|---|
| `SIMPLE-PROBLEM-SOLVING-AGENT` | Có (Fig 3.1) | T3 §3.1 |
| `TREE-SEARCH` / `EXPAND` | Có (Fig 3.9) | T3 §3.3 |
| `BREADTH-FIRST-SEARCH` | Không (là `TREE-SEARCH` + FIFO) | T3 §3.4.1 |
| `UNIFORM-COST-SEARCH` | Không (là `TREE-SEARCH` + queue theo `g`) | T3 §3.4.2 |
| `DEPTH-FIRST-SEARCH` | Không (là `TREE-SEARCH` + LIFO) | T3 §3.4.3 |
| `DEPTH-LIMITED-SEARCH` / `RECURSIVE-DLS` | Có (Fig 3.13) | T3 §3.4.4 |
| `ITERATIVE-DEEPENING-SEARCH` | Có (Fig 3.14) | T3 §3.4.5 |
| `ITERATIVE-LENGTHENING SEARCH` | Không (mô tả + Exercise 3.11) | T3 §3.4.5 |
| `BIDIRECTIONAL SEARCH` | Không (mô tả) | T3 §3.4.6 |
| `GRAPH-SEARCH` | Có (Fig 3.19) | T3 §3.5 |
| `BEST-FIRST-SEARCH` | Không (định nghĩa chung) | T4 §4.1 |
| `GREEDY-BEST-FIRST-SEARCH` | Không (là best-first với `f = h`) | T4 §4.1.1 |
| `A*-SEARCH` | Không (là best-first với `f = g + h`) | T4 §4.1.2 |
| `IDA*` | Không (mô tả) | T4 §4.1.3 |
| `RECURSIVE-BEST-FIRST-SEARCH` | Có (Fig 4.5) | T4 §4.1.3 |
| `MA*` / `SMA*` | Không ("too complicated to reproduce here") | T4 §4.1.3 |
| `HILL-CLIMBING` | Có (Fig 4.11) | T4 §4.3.1 |
| `SIMULATED-ANNEALING` | Có (Fig 4.14) | T4 §4.3.2 |
| `LOCAL-BEAM-SEARCH` | Không (mô tả) | T4 §4.3.3 |
| `GENETIC-ALGORITHM` / `REPRODUCE` | Có (Fig 4.17) | T4 §4.3.4 |
| `ONLINE-DFS-AGENT` | Có (Fig 4.20) | T4 §4.5.2 |
| `LRTA*-AGENT` / `LRTA*-COST` | Có (Fig 4.23) | T4 §4.5.3 |
| `BACKTRACKING-SEARCH` / `RECURSIVE-BACKTRACKING` | Có (Fig 5.3) | T5 §5.2 |
| `AC-3` / `REMOVE-INCONSISTENT-VALUES` | Có (Fig 5.7) | T5 §5.2.2.2 |
| `MAC` | Không (mô tả) | T5 §5.2.2.2 |
| `MIN-CONFLICTS` | Có (Fig 5.8) | T5 §5.3 |
| Tree-structured CSP algorithm | Có (3 bước, dạng văn xuôi) | T5 §5.4 |
| `CUTSET CONDITIONING` | Không (2 bước, dạng văn xuôi) | T5 §5.4 |
| `TREE DECOMPOSITION` | Không (3 điều kiện + thủ tục) | T5 §5.4 |
| `WALKSAT` | Không (chỉ được nhắc) | T5 §5.3 |

## Skills phủ gì (Skill coverage)

| Kỹ năng | Phủ nội dung nào | Không phủ |
|---|---|---|
| [choose-search-strategy](../../skill_set/choose-search-strategy/SKILL.md) | Chọn giữa TREE/GRAPH-SEARCH, BFS, UCS, DFS, DLS, IDS, bidirectional, greedy, A\*, IDA\*, RBFS, SMA\*, hill climbing, SA, beam, GA, ONLINE-DFS-AGENT, LRTA\*; heuristic selection (admissible/consistent/domination/relaxed/pattern DB); bảng quyết định + 12 lỗi thường gặp | Không thiết kế heuristic mới từ đầu; không giải bài tập; không đi sâu CSP |
| [implement-csp-solver](../../skill_set/implement-csp-solver/SKILL.md) | Mô hình hoá CSP (biến/miền/ràng buộc, auxiliary variables, preference→cost), MRV/degree/LCV, forward checking, AC-3/MAC, AllDiff/bounds, conflict-directed backjumping, min-conflicts, tree/cutset/tree-decomposition, instrumentation bằng consistency checks | Không xử lý CSP xác suất; không tối ưu đa mục tiêu; không giải SAT cụ thể |

## Ghi chú (Notes)

- Mọi mục của ba chương đều có ít nhất một đích đến trong `topics/` hoặc `skill_set/`; các mục không có mã giả trong sách được ghi rõ là "sách mô tả bằng lời" thay vì tự tạo mã giả.
- Bài tập (Exercises 3.1–3.19, 4.1–4.18, 5.1–5.13) **không được giải**; chỉ những bài được thân chương dẫn chiếu (3.11, 3.12, 3.17, 4.4, 4.7, 4.9, 5.10, 5.11) được ghi nhận nội dung.
- Các figure chỉ được mô tả (không tái tạo được dạng ảnh) đã được liệt kê trong mục "Nguồn gốc" của từng topic kèm số hình.
- Hai bảng bị OCR xô lệch (Figure 4.8, Figure 5.5) được ghi rõ mức độ không chắc chắn thay vì gán cột/hàng bằng phỏng đoán.
