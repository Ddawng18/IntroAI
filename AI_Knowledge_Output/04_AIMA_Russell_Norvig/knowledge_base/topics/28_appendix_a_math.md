---
source: AIMA 2nd edition, Appendix A "Mathematical background" (PDF pages 1006–1012, book pages 977–983)
topics: [complexity analysis, O() notation, P, NP, NP-complete, co-NP, #P, PSPACE, vectors, matrices, Gauss-Jordan, probability, Gaussian, central limit theorem]
last_processed: 2026-12-09
---

# 28 — Phụ lục A: Nền tảng toán học (Mathematical background)

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề (English) | Tóm tắt 1 dòng | Trang PDF | Trang sách |
|---|---|---|---|---|
| A.1 | Complexity Analysis and O() Notation | Hai cách đánh giá thuật toán (benchmarking vs phân tích tiệm cận); định nghĩa $O()$; các lớp P/NP/NP-complete/co-NP/#P/PSPACE | 1006–1008 | 977–979 |
| A.1.1 | (nội dung: NP and inherently hard problems) | P, NP, câu hỏi P=NP, NP-complete, co-NP, #P, PSPACE | 1007–1008 | 978–979 |
| A.2 | Vectors, Matrices, and Linear Algebra | Vector là dãy có thứ tự; cộng vector, nhân vô hướng, độ dài, dot product; ma trận, nhân ma trận, ma trận đơn vị, chuyển vị; Gauss–Jordan | 1008–1010 | 979–981 |
| A.3 | Probability Distributions | Ba tiên đề xác suất; mô hình xác suất; xác suất có điều kiện; independence; hàm mật độ; phân phối Gaussian; phân phối chuẩn tắc; Gaussian đa biến; hàm phân phối tích luỹ; định lý giới hạn trung tâm | 1010–1011 | 981–982 |
| — | Bibliographical and Historical Notes | Nguồn gốc ký hiệu $O()$ (Bachmann 1894); NP-completeness (Cook 1971); reduction (Karp 1972); sách kinh điển | 1012 | 983 |

## Tóm tắt (Summary)

Phụ lục A cung cấp **ba nhóm nền tảng toán** cần cho sách: (1) **phân tích độ phức tạp** — hai cách đánh giá thuật toán là **benchmarking** và **phân tích tiệm cận**; định nghĩa hình thức $O(f(n))$; phân biệt **phân tích thuật toán** với **phân tích độ phức tạp của bài toán**; các lớp **P, NP, NP-complete, co-NP, co-NP-complete, #P, PSPACE** và câu hỏi mở **P = NP**; (2) **vector và ma trận** — phép toán, dot product, nhân ma trận, ma trận đơn vị, chuyển vị, và **khử Gauss–Jordan** $O(n^3)$; (3) **phân phối xác suất** — ba tiên đề, xác suất có điều kiện, independence có điều kiện, hàm mật độ liên tục, **Gaussian/normal**, **phân phối chuẩn tắc**, **Gaussian đa biến**, hàm phân phối tích luỹ, **định lý giới hạn trung tâm**.

## Nội dung chi tiết (Detailed content)

### A.1 Complexity Analysis and O() Notation (PDF 1006–1008)

#### Hai cách đánh giá thuật toán

| Cách | Mô tả (nguyên văn, dịch) | Ưu / nhược |
|---|---|---|
| **Benchmarking** | "chạy thuật toán trên máy tính và **đo tốc độ bằng giây** và **mức tiêu thụ bộ nhớ bằng byte**" | "Ultimately, this is what really matters" nhưng **quá đặc thù**: đo một chương trình cụ thể, viết bằng một ngôn ngữ cụ thể, chạy trên một máy cụ thể, với một trình biên dịch cụ thể và một bộ dữ liệu cụ thể → **khó dự đoán** hành vi trên môi trường khác |
| **Phân tích tiệm cận (asymptotic analysis)** | "phân tích toán học của thuật toán, **độc lập với cài đặt và dữ liệu cụ thể**" | "the most widely used tool for analyzing algorithms" |

#### Ví dụ dẫn dắt: hàm `SUMMATION`

Mã giả (nguồn in bị OCR lỗi):

```text
function SUMMATION(sequence) returns a number
    sum ← 0
    for i ← 1 to LENGTH(sequence)
        sum ← sum + sequence[i]
    return sum
```

**Hai bước trừu tượng hoá:**
1. **Trừu tượng hoá đầu vào** → tìm tham số đặc trưng cho **kích thước đầu vào**. Ở đây là độ dài dãy, gọi là $n$.
2. **Trừu tượng hoá cài đặt** → tìm độ đo phản ánh thời gian chạy **không gắn với trình biên dịch/máy cụ thể**. Có thể là **số dòng mã được thực thi**, hoặc chi tiết hơn: số phép cộng, phép gán, tham chiếu mảng, nhánh.

**Kết quả:** "$T(n) = 2n + 2$" nếu đếm số dòng mã.

#### Hai khó khăn của phân tích

1. "**Hiếm khi tìm được một tham số như $n$** đặc trưng hoàn toàn cho số bước" → thường chỉ tính được **worst case** $T_{worst}(n)$ hoặc **average case** $T_{avg}(n)$; tính trung bình đòi hỏi **giả định một phân phối đầu vào**.
2. "**Thuật toán có xu hướng chống lại phân tích chính xác**" → phải dùng **xấp xỉ**.

#### Định nghĩa $O()$ (nguyên văn)

"$T(n)$ **is $O(f(n))$** nếu $T(n) < k\,f(n)$ với **một hằng số $k$** nào đó, với **mọi $n > n_0$**."

→ "The $O()$ notation gives us what is called an **asymptotic analysis**."

**Khẳng định mạnh:** "as $n$ asymptotically approaches infinity, an $O(n)$ algorithm is **better than** an $O(n^2)$ algorithm" — điều mà **một con số benchmark không thể chứng minh**.

**Hạn chế của $O()$:** trừu tượng hoá **hệ số hằng**, nên **kém chính xác hơn $T()$**. Ví dụ của nguồn:

| Thuật toán | $T(n)$ | Tốt hơn khi |
|---|---|---|
| $O(n^2)$ | $\frac{1}{2}(n^2 + n)$ | — |
| $O(n)$ | $100n + 1000$ | — |

→ "the $O(n^2)$ algorithm is actually **better for $n \le 110$**."

**Kết luận:** "$O()$ notation is a good **compromise** between **precision** and **ease of analysis**."

#### NP and inherently hard problems (PDF 1007–1008)

**Phân biệt then chốt:** "The analysis of algorithms and the $O()$ notation allow us to talk about the **efficiency of a particular algorithm**. However, they have **nothing to say** about whether there could be a **better algorithm for the problem** at hand. The field of **complexity analysis** analyzes **problems** rather than **algorithms**."

| Lớp | Định nghĩa (nguyên văn, dịch) | Ghi chú |
|---|---|---|
| **P** | "lớp các bài toán **đa thức** — những bài giải được trong thời gian $O(n^k)$ với $k$ nào đó" | "sometimes called **'easy'** problems" vì chứa $O(\log n)$, $O(n)$ — **nhưng** cũng chứa $T(n^{1000000})$ nên "**'easy' should not be taken too literally**" |
| **NP** | "lớp các bài toán **đa thức không tất định** (nondeterministic polynomial)"; "có **một thuật toán có thể đoán** một lời giải rồi **kiểm chứng** xem đoán đúng không **trong thời gian đa thức**" | Trực giác: nếu có **vô số bộ xử lý** để thử mọi phỏng đoán cùng lúc, hoặc **luôn đoán đúng ngay lần đầu**, thì NP ⊂ P |
| **NP-complete** | "lớp con của NP"; "**'complete'** dùng theo nghĩa **'cực đoan nhất'** → những bài **khó nhất** trong NP" | "**either all the NP-complete problems are in P or none of them is**" |
| **co-NP** | "**phần bù của NP**": với mọi bài quyết định trong NP có một bài tương ứng trong co-NP với câu trả lời **"yes"/"no" đảo ngược** | "We know that **P is a subset of both NP and co-NP**" |
| **co-NP-complete** | "những bài **khó nhất** trong co-NP" | "it is believed that there are problems in co-NP that are not in P" |
| **#P** (sharp P) | "tập các bài toán **đếm** tương ứng với các bài quyết định trong NP" | "In some cases, the **counting problem is much harder** than the decision problem" |
| **PSPACE** | "những bài **cần một lượng bộ nhớ đa thức**, kể cả trên máy không tất định" | "It is believed that **PSPACE-hard problems are worse than NP-complete** problems, although it could turn out that NP = PSPACE" |

**Câu hỏi mở lớn nhất:** "One of the **biggest open questions** in computer science is whether the class NP is equivalent to the class P". "Most computer scientists are **convinced that P ≠ NP** — that NP problems are inherently hard and have no polynomial time algorithms. **But this has never been proven.**"

**Ví dụ NP-complete:** "the **satisfiability problem**: given a sentence of propositional logic, is there an assignment of truth values to the proposition symbols that make it true?" → "Unless a miracle occurs and P = NP, there can be **no algorithm that solves all satisfiability problems in polynomial time**."

**Điểm nối sang AI:** "AI is more interested in whether there are algorithms that **perform efficiently on typical problems drawn from a predetermined distribution**; as we saw in Chapter 7, there are algorithms such as **WALKSAT** that do quite well on many problems."

**Ví dụ đếm khó hơn quyết định:** "deciding whether a **bipartite graph** has a **perfect matching** can be done in time $O(VE)$ (where the graph has $V$ vertices and $E$ edges), but the counting problem '**how many perfect matches** does this bipartite graph have' is **#P-complete**".

### A.2 Vectors, Matrices, and Linear Algebra (PDF 1008–1010)

#### Vector

- "Mathematicians define a vector as a member of a **vector space**, but we will use a more concrete definition: a vector is an **ordered sequence of values**."
- Ký hiệu: **chữ đậm** cho tên vector (một số tác giả dùng mũi tên hoặc gạch ngang).
- Truy cập phần tử: $\mathbf{z} = (z_1, z_2, \dots, z_n)$.

**Hai phép toán cơ bản:**

| Phép | Định nghĩa | Ví dụ của nguồn |
|---|---|---|
| **Cộng vector** | cộng từng phần tử | $\mathbf{x} + \mathbf{y} = (3+0, 4+2) = (3,6)$ với $\mathbf{x}=(3,4)$, $\mathbf{y}=(0,2)$ `[KHÔNG RÕ: nguồn in kết quả "(3,6)" nhưng phép cộng đúng phải là (3,6) — đúng; tuy nhiên 4+2=6 ✔]` |
| **Nhân vô hướng** | nhân mỗi phần tử với hằng số | $5\mathbf{x} = (5\times3, 5\times4) = (15,20)$ |

**Độ dài:** $|\mathbf{x}| = \sqrt{\sum_i x_i^2}$; ví dụ $|\mathbf{x}| = 5$ với $\mathbf{x} = (3,4)$.

**Dot product (scalar product):** $\mathbf{x}\cdot\mathbf{y} = \sum_i x_i y_i$; ví dụ $\mathbf{x}\cdot\mathbf{y} = 3\times0 + 4\times2 = 8$.

**Diễn giải hình học:** vector là **đoạn thẳng có hướng** trong không gian Euclid $n$ chiều; cộng vector = đặt đuôi vector này vào đầu vector kia; $\mathbf{x}\cdot\mathbf{y} = |\mathbf{x}||\mathbf{y}|\cos\theta$.

#### Ma trận

- "a matrix is a **rectangular array** of values arranged into **rows and columns**."
- Ma trận $m$ kích thước $3\times4$; chỉ số $m_{i,j}$ = hàng $i$, cột $j$; trong ngôn ngữ lập trình thường viết `m[i,j]` hoặc `m[i][j]`.
- **Cộng ma trận:** $(m+n)_{i,j} = m_{i,j} + n_{i,j}$ — **không xác định nếu khác kích thước**.
- **Nhân vô hướng:** $(cm)_{i,j} = c\,m_{i,j}$.
- **Nhân ma trận:** $mn$ chỉ xác định nếu $m$ kích thước $a\times b$ và $n$ kích thước $b\times c$; kết quả $a\times c$. → "**matrix multiplication is not commutative**: $mn \ne nm$ in general."
- **Công thức:** $(mn)_{i,k} = \sum_j m_{i,j} n_{j,k}$.
- **Ma trận đơn vị $I$:** $I_{i,j} = 1$ khi $i = j$, $0$ nếu khác; có tính chất $mI = m$ với mọi $m$.
- **Chuyển vị $m^T$:** đổi hàng thành cột; $(m^T)_{i,j} = m_{j,i}$.

#### Khử Gauss–Jordan

- "Matrices are used to solve systems of **linear equations** via a process called **Gauss-Jordan elimination**, an $O(n^3)$ algorithm."
- **Cơ chế:** nhân hai vế một phương trình với hằng số, hoặc cộng hai phương trình, cho một phương trình **tương đương**.
- **Thủ tục:** "**eliminating the first variable ($x$) from all but the first equation** and then continue, eliminating the $i$-th variable from all but the $i$-th equation".
- **Ví dụ:** khử $x$ khỏi phương trình thứ hai bằng cách **nhân phương trình đầu với $3/2$** rồi cộng vào phương trình thứ hai.
- **Kết quả ví dụ:** ma trận cuối cho $x = 2$, $y = 3$, $z = -1$ — "(Try it!)".

> `[KHÔNG RÕ: các ma trận trung gian trong ví dụ bị OCR làm hỏng hoàn toàn (chỉ còn dấu ngoặc và vài chữ số), nên không thể tái tạo hệ phương trình gốc]`

### A.3 Probability Distributions (PDF 1010–1011)

#### Ba tiên đề xác suất (nguyên văn)

| # | Tiên đề |
|---|---|
| 1 | "The measure of each event is **between 0 and 1**": $0 \le P(E = e_i) \le 1$, với $E$ là **biến ngẫu nhiên** biểu diễn sự kiện và $e_i$ là các giá trị có thể. "random variables are denoted by **uppercase letters** and their values by **lowercase letters**." |
| 2 | "The measure of the **whole set is 1**": $\sum_{i=1}^{n} P(E = e_i) = 1$. |
| 3 | "The probability of a **union of disjoint events** is the **sum** of the probabilities of the individual events": $P(E = e_1 \vee E = e_2) = P(E = e_1) + P(E = e_2)$, với $e_1, e_2$ **rời nhau**. |

#### Mô hình xác suất

- "A **probabilistic model** consists of a **sample space** of **mutually exclusive** possible outcomes, together with a **probability measure** for each outcome."
- **Ví dụ:** mô hình thời tiết ngày mai với các kết cục `sunny`, `cloudy`, `rainy`, `snowy`; **sự kiện** "có mưa" = tập con `{rainy, snowy}`.
- **Ký hiệu:** $P(E)$ là **vector** $(P(E=e_1),\dots,P(E=e_n))$; $P(e_i)$ viết tắt cho $P(E = e_i)$; $\sum_e P(e)$ viết tắt cho $\sum_{i=1}^{n} P(E=e_i)$.

#### Xác suất có điều kiện và independence

- "**Conditional probability** $P(B \mid A)$ is defined as $P(B \cap A) / P(A)$."
- "A and B are **conditionally independent** if $P(B \mid A) = P(B)$ (or equivalently, $P(A \mid B) = P(A)$)."

#### Biến liên tục và hàm mật độ

- "For continuous variables, there are an **infinite number of values**, and unless there are **point spikes**, the probability of any one value is **0**."
- → định nghĩa **hàm mật độ xác suất (pdf)**:

$$P(X = c) = \lim_{dx \to 0} \frac{P(c \le X \le c + dx)}{dx}$$

- "The density function must be **nonnegative for all $x$**" và tích phân bằng 1.
- **Hàm phân phối tích luỹ (cdf)** $F(x)$ = xác suất biến ngẫu nhiên **nhỏ hơn** $x$.
- **Lưu ý đơn vị:** "the probability **density** function **has units**, whereas the discrete probability function is **unitless**". Ví dụ: $X$ đo bằng **giây** → mật độ đo bằng **Hz** (1/s); $X$ là điểm trong không gian 3 chiều đo bằng **mét** → mật độ đo bằng **1/m³**.

#### Phân phối Gaussian

- "One of the **most important probability distributions** is the **Gaussian distribution**, also known as the **normal distribution**."
- Tham số: **mean** $\mu$, **standard deviation** $\sigma$ (và **variance** $\sigma^2$); $x$ biến liên tục từ $-\infty$ đến $+\infty$.
- **Phân phối chuẩn tắc (standard normal):** trường hợp đặc biệt với $\mu = 0$ và $\sigma^2 = 1$.
- **Gaussian đa biến:** phân phối trên vector $\mathbf{x}$ trong $n$ chiều, với **mean vector** $\boldsymbol{\mu}$ và **covariance matrix** $\Sigma$.

**Công thức (nguồn in nhưng OCR mất thân công thức — tái tạo theo định nghĩa chuẩn, đánh dấu):**

$$P(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x-\mu)^2}{2\sigma^2}} \quad \text{[reconstructed]}$$

> `[KHÔNG RÕ: thân các công thức Gaussian 1 chiều, Gaussian đa biến và cdf bị mất khi trích xuất; dạng trên là dạng chuẩn được tái tạo, không phải nguyên văn]`

#### Hàm phân phối tích luỹ và error function

- Với **phân phối chuẩn tắc**: $F(x) = \frac{1}{2}\left[1 + \mathrm{erf}\left(\frac{x}{\sqrt{2}}\right)\right]$ `[reconstructed]`.
- "**erf(x)** is the so-called **error function**, which has **no closed form representation**."

#### Định lý giới hạn trung tâm

- "The **central limit theorem** states that the **mean of $n$ random variables tends to a normal distribution as $n$ tends to infinity**."
- "This holds for **almost any** collection of random variables, **unless the variance of any finite subset of variables dominates the others**."

### Bibliographical and Historical Notes (PDF 1012)

| Dữ kiện | Nội dung |
|---|---|
| Ký hiệu $O()$ | "first introduced in the context of **number theory** by the German mathematician **P. G. H. Bachmann (1894)**" |
| NP-completeness | "invented by **Cook (1971)**" |
| Reduction hiện đại | "due to **Karp (1972)**" |
| Giải thưởng | "**Cook and Karp** have both won the **Turing award**, the highest honor in computer science" |
| Sách kinh điển về phân tích & thiết kế thuật toán | **Knuth (1973)**; **Aho, Hopcroft, Ullman (1974)**; **Tarjan (1983)**; **Cormen, Leiserson, Rivest (1990)** |
| Lý thuyết NP-completeness | **Garey & Johnson (1979)**; **Papadimitriou (1994)** |
| Nhận xét về Garey & Johnson | "provide examples that convey very forcefully **why computer scientists are unanimous in drawing the line between tractable and intractable problems at the border between polynomial and exponential time complexity**"; cũng cung cấp "a **voluminous catalog** of problems known to be NP-complete or otherwise intractable" |
| Sách xác suất | **Chung (1979)**, **Ross (1988)**, **Bertsekas & Tsitsiklis (2002)**, **Feller (1971)** |

## Số liệu & dữ kiện

| Đại lượng | Giá trị | Trang PDF |
|---|---|---|
| $T(n)$ của `SUMMATION` | $2n + 2$ | 1007 |
| Ngưỡng $n$ mà $O(n^2)$ tốt hơn $O(n)$ trong ví dụ | $n \le 110$ | 1007 |
| Độ phức tạp Gauss–Jordan | $O(n^3)$ | 1009 |
| Nghiệm ví dụ Gauss–Jordan | $x=2, y=3, z=-1$ | 1010 |
| Số tiên đề xác suất | 3 | 1010 |
| Số chiều ví dụ vector | 2 | 1008 |
| $|\mathbf{x}|$ với $\mathbf{x}=(3,4)$ | 5 | 1009 |
| $\mathbf{x}\cdot\mathbf{y}$ với $\mathbf{x}=(3,4),\mathbf{y}=(0,2)$ | 8 | 1009 |
| Tham số phân phối chuẩn tắc | $\mu=0$, $\sigma^2=1$ | 1011 |
| Năm ký hiệu $O()$ ra đời | 1894 (Bachmann) | 1012 |
| Năm NP-completeness | 1971 (Cook) | 1012 |
| Năm reduction hiện đại | 1972 (Karp) | 1012 |
| Độ phức tạp quyết định perfect matching | $O(VE)$ | 1008 |

## Ngoại lệ & cảnh báo

1. **$O()$ trừu tượng hoá hệ số hằng** → với $n$ nhỏ, thuật toán $O(n^2)$ có thể **nhanh hơn** $O(n)$ (ví dụ $n \le 110$). Đừng dùng $O()$ để kết luận cho dữ liệu nhỏ.
2. **"P" gọi là "easy" là cách nói lỏng** — lớp này chứa cả $O(n^{1000000})$.
3. **P = NP chưa được chứng minh.** Không được phát biểu "P ≠ NP" như định lý.
4. **NP-complete: hoặc tất cả thuộc P, hoặc không cái nào** — không có trường hợp lẻ.
5. **co-NP là phần bù của NP**, không phải "NP khó hơn".
6. **#P là lớp bài toán ĐẾM**, không phải lớp quyết định.
7. **Hàm mật độ có đơn vị**, hàm xác suất rời rạc không có đơn vị — nhầm lẫn này gây sai hệ số.
8. **Định lý giới hạn trung tâm có điều kiện**: "unless the variance of any finite subset dominates the others".
9. **Ba công thức Gaussian bị OCR mất thân** → đã tái tạo và đánh dấu `[reconstructed]`, **không phải nguyên văn**.
10. **Ma trận trong ví dụ Gauss–Jordan bị OCR hỏng hoàn toàn** → không tái tạo được hệ phương trình gốc.

## Nguồn gốc (Provenance)

- `28_appendix_a_math.md` — trích xuất từ PDF trang **1006–1012** (sách tr. 977–983).
- Raw: [`raw/book/chapters/28_appendix_a_math.md`](../raw/book/chapters/28_appendix_a_math.md).
- Bản đầy đủ: [`raw/book/aima2e.md`](../raw/book/aima2e.md) (mục `## [trang 1006]` … `## [trang 1012]`).

## Chủ đề liên quan (Related)

- [`08_first_order_logic.md`](08_first_order_logic.md) — SAT là bài NP-complete điển hình
- [`07_logical_agents.md`](07_logical_agents.md) — WALKSAT
- [`13_uncertainty.md`](13_uncertainty.md) — nền xác suất
- [`14_probabilistic_reasoning.md`](14_probabilistic_reasoning.md) — dùng phân phối xác suất
- [`29_appendix_b_notation.md`](29_appendix_b_notation.md) — ký pháp pseudocode
