---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [glossary, terminology, definitions]
last_processed: 2026-12-10
---

# Glossary — Thuật ngữ (Terminology)

Terms needed to read Sinz (2005). Each entry gives the paper's own usage first, then the minimum background needed to follow it. Page references point to the PDF page of the raw extraction.

## A. Logic & CNF (Lôgic & CNF)

**Propositional variable (biến mệnh đề)** — A Boolean variable; in this paper the constraint variables are $x_1,\dots,x_n$ and the encoding variables are $s_1,\dots,s_m$ (trang 1–2). Lower-case $s$ with two indices, e.g. $s_{i,j}$, denotes the $j$-th digit of the $i$-th partial sum (trang 3, Fig. 1).

**Assignment (phép gán)** — A map $\alpha:\{x_1,\dots,x_n\}\to\mathbb{B}$, i.e. one truth value per constraint variable (trang 2). $\alpha$ *models* the constraint when at most $k$ of the $x_i$ are set to 1 (trang 2).

**Extension of an assignment (mở rộng phép gán)** — $\alpha^{*}:V\to\mathbb{B}$ agreeing with $\alpha$ on $\{x_1,\dots,x_n\}$ and assigning the auxiliary variables arbitrarily (trang 2). Definition 1 quantifies over extensions.

**Literal / clause / clause set (literal / mệnh đề tuyển / tập mệnh đề)** — A literal is a variable or its negation; a clause is a disjunction of literals; a clause set is read as a conjunction (trang 2, where $E$ is "a clause set over the variables $V$").

**CNF (conjunctive normal form / dạng chuẩn hội)** — A conjunction of clauses; "the predominant input language of modern SAT solvers" (trang 1). All encodings in the paper are clause sets, hence CNF (trang 1–2).

**Clausal encoding (mã hoá mệnh đề dạng clause)** — A clause set $E$ over $V=\{x_1,\dots,x_n,s_1,\dots,s_m\}$ such that every assignment $\alpha$ of the constraint variables has an extension to a model of $E$ exactly when $\alpha$ satisfies the constraint (trang 2, Definition 1). Also called *encoding*, and, informally, "CNF encoding".

**Existential auxiliary variables (biến phụ trợ)** — The $s_j$ are not part of the problem; they exist to make the clause set short. Definition 1 is an existential statement about them: "there is an extension ... that is a model of $E$" (trang 2).

**Auxiliary / encoding variable (biến mã hoá)** — Same objects, other name: "additional encoding variables $s_1,\dots,s_m$ will be allowed" (trang 1). Counts are reported as "#aux. vars" (trang 5, Table 1).

**Model (mô hình)** — An assignment satisfying a clause set. "there is an extension of $\alpha$ to $\alpha^{*}:V\to\mathbb{B}$ that is a model of $E$" (trang 2).

**Unit propagation (lan truyền đơn vị)** — The SAT-solver simplification rule that fixes a variable when a clause has all but one literal falsified. Used twice as a *complexity* statement, not merely as a technique: violations "can be detected by unit propagation alone, i.e. by a linear time decision procedure" (trang 3). Written "by unit prop." in Table 1 (trang 5).

**Decided by search / decided immediately (quyết định bằng tìm kiếm / tức thì)** — The third comparison criterion, "the time needed to decide the encoding" (trang 4). Values in Table 1: "immediately" (naive), "by unit prop." (sequential, Bailleux–Boufkhad), "by search" (parallel, Warners) (trang 5).

**Tseitin transformation (phép biến đổi Tseitin)** — The standard clause-generation scheme that introduces a variable per subformula/gate and keeps only the needed direction of its defining equation; the paper says "the basic technique was introduced by Tseitin [5], and later re-invented and extended by different authors, e.g. Jackson and Sheridan [6]" (trang 2).

**Polarity-based simplification (đơn giản hoá theo cực tính)** — "one direction of the equations can be dropped due to polarity considerations" (trang 2); later: "only implications, but not full equivalences, have to be encoded ... only ones have to be propagated to the outputs, but not zeroes" (trang 4). This is why the encodings are not definitional (equivalence) encodings.

**Clause distribution (phân phối clause)** — The operator $\otimes$ with $A\otimes B=\{x\cup y \mid x\in A,\ y\in B\}$ for sets of clauses (trang 4). Used to build the comparator.

**Boolean function complexity (độ phức tạp hàm Boolean)** — The field the lower-bound proof "touches" (trang 5, citing Wegener [8]). Mentioned as inspiration, not developed.

## B. Cardinality constraints (Ràng buộc lực lượng)

**Cardinality constraint / Boolean cardinality constraint (ràng buộc lực lượng)** — "formulae expressing that at most (resp. at least) $k$ out of $n$ propositional variables are true" (trang 1); "put numerical restrictions on the number of propositional variables that are allowed to be true at the same time" (trang 1).

**$\le_k(x_1,\dots,x_n)$ (at-most-$k$)** — The paper's notation: "not more than $k$ of the $n$ variables $x_1,\dots,x_n$ are allowed to be true" (trang 1). This is the only form for which the paper builds encodings (trang 2, 3).

**$\ge_k(x_1,\dots,x_n)$ (at-least-$k$)** — Announced in the abstract and in the definition sentence ("at most (resp. at least)", trang 1) but never given its own clause set in the five pages. See `topics/at-least-k-exactly-k-and-duality.md`.

**Exactly-$k$** — Not mentioned in the paper. `[KHÔNG RÕ: bài báo không đề cập ràng buộc đúng k]`.

**Naive encoding (mã hoá ngây thơ)** — Excluding every $(k+1)$-subset explicitly; $\binom{n}{k+1}$ clauses of length $k+1$ (trang 1). Called "the naıve encoding" (trang 2, 5) — the PDF extraction renders "naïve" as "na¨ıve" because of the diaeresis glyph.

**Efficiency condition of Bailleux and Boufkhad (điều kiện hiệu quả)** — The property that a violation is detectable by unit propagation in linear time; $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ "also fulfills the efficiency condition given by Bailleux and Boufkhad [3]" (trang 3).

**Overflow bit (bit tràn)** — $v_i$: "set to true if the partial sum $s_i$ is greater than $k$" (trang 2). Because the constraint forbids exceeding $k$, "all overflow bits have to be zero" (trang 2).

## C. Circuits and counting (Mạch và đếm)

**Sequential counter (bộ đếm tuần tự)** — A circuit computing the partial sums one input at a time; here it "computes partial sums $s_i=\sum_{j=1}^{i} x_j$ for increasing values of $i$ up to the final $i=n$" (trang 2).

**Partial sum (tổng riêng phần)** — $s_i=\sum_{j=1}^{i}x_j$ (trang 2). Its digits $s_{i,j}$ are the unary encoding of $s_i$: "The values of all $s_i$'s are represented as unary numbers" (trang 2).

**Unary representation (biểu diễn đơn phân)** — Representing the value $v$ by the first $v$ of $s_{i,1},s_{i,2},\dots$ being true; hence $j$ ranges over $1\le j\le k$ only (trang 2, 3).

**Parallel counter (bộ đếm song song)** — "recursively splits the input bits $x_i$ into two halves, and counts the number of inputs that are set to true in each half. The results—represented as binary numbers—are then added using a standard $m$-bit binary adder" (trang 3). Attributed to Muller and Preparata [7].

**Half-adder (bộ cộng bán phần)** — Computes $a\oplus b$; encoded by three clauses (trang 3). The paper's set is $\{(a\vee\neg b\vee s_{out}),(\neg a\vee\neg b\vee c_{out}),(\neg a\vee b\vee s_{out})\}$.

**Full-adder (bộ cộng toàn phần)** — Computes $a\oplus b\oplus c$; encoded by seven clauses (trang 3–4).

**Sum bit / carry bit ($s_{out}$, $c_{out}$)** — The outputs of the adders; auxiliary variables are needed for them, "at most $2\cdot(n-1)$" (trang 4).

**Comparator (bộ so sánh)** — "checks whether or not the counter value is less than $k$" (trang 3); its clause set is defined recursively as $L(k_m\dots k_0)$ (trang 4). "The comparator is not shown in Fig. 2" (trang 3).

**$\lfloor\log n\rfloor$** — The paper defines 'log' as "the logarithmus dualis" (trang 3), i.e. base 2; used for the counter width $m=\lfloor\log n\rfloor$ (trang 4).

**$m$-bit binary adder (bộ cộng nhị phân $m$ bit)** — Standard adder used to sum the two half-counts (trang 3).

## D. Applications & evaluation (Ứng dụng & đánh giá)

**Product configuration (cấu hình sản phẩm)** — Application listed for cardinality constraints (trang 1, citing Küchlin and Sinz [1]).

**Radio frequency assignment (ấn định tần số vô tuyến)** — Application listed (trang 1, citing Cabon et al. [2]).

**Reconstructing images from computer tomographs (tái tạo ảnh từ CT)** — Application listed (trang 1, citing [3]); the raw extraction prints "form" for "from".

**SAT solver (bộ giải SAT)** — The consumer of the CNF; progress in SAT solving is the motivation for encoding constraints propositionally (trang 1).

## Nguồn gốc (Provenance)

- All entries are grounded in [raw/pdf/sinz_2005_cnf_cardinality.md](raw/pdf/sinz_2005_cnf_cardinality.md), pages 1–5; citations in parentheses.
- Background notions (literal, clause, CNF, unit propagation, Tseitin) are standard; only the paper-specific usage is attributed.
- Absent terms are marked `[KHÔNG RÕ]` rather than imported from other literature.
