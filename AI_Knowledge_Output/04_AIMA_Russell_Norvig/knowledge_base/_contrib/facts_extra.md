---
source: AIMA 2nd ed., chương 14–29 (sinh tự động từ mục "Số liệu & dữ kiện" của từng topic)
topics: [số liệu, dữ kiện, chương 14-29]
last_processed: 2026-12-09
---

# Facts & Data — bổ sung cho chương 14–29

> Phần này **sinh tự động** bằng cách trích nguyên mục `## Số liệu & dữ kiện` từ từng topic chương 14–29, để bảo đảm không bỏ sót số liệu ở các chương do nhóm sau biên soạn.

## 14_probabilistic_reasoning

*Nguồn: [`topics/14_probabilistic_reasoning.md`](../topics/14_probabilistic_reasoning.md)*

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Free CPT values, $k$ Boolean parents | $2^k$ | 495 |
| Joint entry $P(j,m,a,\neg b,\neg e)$ | $0.000628$ | 495 |
| Burglary posterior after both calls | $(0.284,0.716)$ | 505 |
| Enumeration weights | $0.00059224$, $0.0014919$ | 505 |
| Size at $n=30$, $k=5$ | 960 vs. over a billion | 497 |
| Noisy-OR inhibitions | 0.6, 0.2, 0.1 | 500 |
| CPCS | 448 nodes, 906 links, 8,254 vs. 133,931,430 | 501 |
| Rejection, 100 samples | (0.296,0.704) vs. (0.3,0.7) | 513 |
| Likelihood weight | 0.099 | 514 |
| MCMC visits | 20/60 → (0.25,0.75) | 517 |
| Dempster-Shafer belief | 0.45, 0.45; $[0.45,0.55]$ | 525-526 |
| Fuzzy contradiction | 0.4 given $T=0.6$ | 527 |

## 15_probabilistic_reasoning_over_time

*Nguồn: [`topics/15_probabilistic_reasoning_over_time.md`](../topics/15_probabilistic_reasoning_over_time.md)*

| Item | Value | PDF |
|---|---|---|
| Umbrella prior/transition/sensor | $(0.5,0.5)$; $(0.7,0.3)$/$(0.3,0.7)$; $(0.9,0.2)$ | 572, 578 |
| Filtering run | $(0.818,0.182)\to(0.627,0.373)\to(0.883,0.117)$ | 572–573 |
| HMM / Viterbi cost | $O(S^2t)$ time, $O(St)$ space; Viterbi $O(t)$ time and space | 578–579 |
| DBN vs HMM parameters | $160$ vs $2^{40}\approx10^{12}$ | 589 |
| DBN exact inference | factor $O(d^{n+1})$, update $O(d^{n+2})$, HMM $O(d^{2n})$ | 593 |
| Kalman demo | $\mu_0=0$, $\sigma_0=1$, $\sigma_x=2$, $\sigma_z=1$, $z_1=2.5$ | 584 |
| Sensor failure | 0.03 false zero; 0.001 break per step; empty by $t=25$ | 590–592 |
| Speech | 8–16 kHz, 8–12 bits, 10 ms frames, $3n^3$ states | 597–601 |

## 16_making_simple_decisions

*Nguồn: [`topics/16_making_simple_decisions.md`](../topics/16_making_simple_decisions.md)*

| Dữ kiện | Giá trị | Trang PDF |
|---|---|---|
| Certainty equivalent | $\$400$ (50–50 $\$1000$/$\$0$) | 620 |
| Micromort / QALY | $\$20$ (1980); năm sống khoẻ | 622 |
| Value of life | $\$750$k–$\$2.6$M (1994) | 637 |

## 17_making_complex_decisions

*Nguồn: [`topics/17_making_complex_decisions.md`](../topics/17_making_complex_decisions.md)*

| Dữ kiện | Giá trị |
|---|---|
| 4×3 world, motion | start (1,1); +1 (4,3); −1 (4,2); −0.04 elsewhere; 0.8/0.2, wall ⇒ stay |
| `[Up,Up,Right,Right,Right]` | 0.32768 + 0.00008 ⇒ **0.32776** |
| $R(s)$ thresholds | < −1.6284 nearest exit; −0.4278…−0.0850 shortest route; −0.0221…0 no risk; > 0 avoid exits |
| Morra / PD / DVD-CD | pure bounds −3, +2; maximin $[7/12;5/12]$, $U=-1/12$; 5/1/0/10 years, 100 rounds ⇒ **500**; 9,9 / −3,−1 / −4,−1 / 5,5 |
| γ, bounds | $(1/\gamma)-1$; $|U|\le R_{max}/(1-\gamma)$; γ=0.9 ⇒ optimal at $i=4$, error **0.46** |

## 18_learning_from_observations

*Nguồn: [`topics/18_learning_from_observations.md`](../topics/18_learning_from_observations.md)*

| Item | Value | Page (PDF) |
|---|---|---|
| Restaurant examples | 12, with $p=n=6$ (1 bit) | 685, 688 |
| Gain of Patrons | 0.541 bits, highest | 689 |
| Boolean functions, 6 attributes | $2^{2^6}=18{,}446{,}744{,}073{,}709{,}551{,}616$ | 684 |
| Learning curve | 100 examples, 20 trials | 690 |
| Cross-validation | $k$ = 5 or 10; $k=n$ leave-one-out | 692 |
| Stumps unboosted / $M=5$ | 81% / 93% | 694 |
| Test peak | 0.98 at $M=137$, then 0.95 | 696 |

## 19_knowledge_in_learning

*Nguồn: [`topics/19_knowledge_in_learning.md`](../topics/19_knowledge_in_learning.md)*

|Dữ kiện|Giá trị|
|---|---|
|Extent|PDF 707-740 = book 678-711|
|Differentiation proof|136 steps, 99 dead ends|
|Grandfather data|12 positive, 388 negative|
|Grandparent classifications|400 conjuncts ($20\times20$)|
|Key dates|Mill 1843; FOIL 1990; PROGOL 1995|

## 20_statistical_learning

*Nguồn: [`topics/20_statistical_learning.md`](../topics/20_statistical_learning.md)*

- Candy prior $(0.1,0.2,0.4,0.2,0.1)$; after three limes $h_{MAP}=h_5$, lime 1.0 vs Bayesian 0.8 (742–743).
- EM candy run: $\theta=0.6124$ after iteration 1; $L=-2044\to-2021\to-1982.214$ at iteration 10 (758–759).
- k-NN $k=3,10,40$; kernel widths $w=0.02,0.07,0.20$; $b=0.89$ at $d=100$ vs $0.003$ at $d=2$ (763–765).

## 21_reinforcement_learning

*Nguồn: [`topics/21_reinforcement_learning.md`](../topics/21_reinforcement_learning.md)*

- **4×3 world**: $R(s)=-0.04$, $+1$ at (4,3), $-1$ at (4,2), $\gamma=1$; first-trial reward-to-go $0.72$ (1,1), $0.76$/$0.84$ (1,2), $0.80$/$0.88$ (1,3); $T((1,3),\text{Right},(2,3))=2/3$.
- ADP change at trial **78** (first fall into the $-1$ terminal), 20 runs × 100 trials; TD 20 runs × 500 trials, first 100 shown.
- Greedy lower route (2,1),(3,1),(3,2),(3,3) at trial **39**, fixed from **276**; exploratory ADP ($R^+=2$, $N_e=5$) near-optimal after **18**.
- ~10,000 states; chess/backgammon $10^{50}$–$10^{55}$, "roughly $10^{55}$ equations in $10^{55}$ unknowns" [KHÔNG RÕ: chỉ số mũ bị trích xuất thành `lo5'`]; $n=20$; TD-Gammon 40 nodes / ~200,000 games / 2 weeks, then 80 units / 300,000 games; BOXES >1 hour / 30 trials; 16 terms.

## 22_communication

*Nguồn: [`topics/22_communication.md`](../topics/22_communication.md)*

- PDF **819–862** = book **790–833** ($N-29$); **9** sections; **7** processes (3 speaker, 4 hearer); **4** Chomsky classes.
- $\mathcal{E}_0$: **5** nonterminals, **10** lexical categories; a chart over $n$ words has **$n+1$** vertices; *I feel it* needs **13** edges (**5** complete, **8** incomplete).
- Space $O(kn^2)$, time $O(n^3)$; **4** parses for *Fall leaves fall and spring leaves spring*; $2^n$ conjoined ambiguities; **6** $NP$ forms from 3 agreement × 2 case.
- Hobbs (1978): **92%** over **3** genres. CHILL: **~20%** → **70%–85%**. Vervet calls: **3**. WordNet: ~**100,000** entries.

## 23_probabilistic_language_processing

*Nguồn: [`topics/23_probabilistic_language_processing.md`](../topics/23_probabilistic_language_processing.md)*

| Fact | Value | Page (PDF) |
|---|---|---|
| Book lexicon/bigrams | 15,000 words; $\approx225$M pairs; ≥99.8% zero | 864 |
| PCFG parse | $1.0\cdot0.5\cdot0.05\cdot0.15\cdot0.60\cdot0.10=0.000225$ | 867 |
| TREC | 750,000 docs, 2 GB; 500,000-word lexicon, 7–10 MB; 324→83 MB; phrases 1,200→600 MB | 876 |
| IR Fig. 23.4 | Ch23 $N=12{,}574$, $1.2\times10^{-11}$; Ch22 $0$/$1.7\times10^{-15}$ | 871–872 |
| Query cost | $O(H+R\log R)$; $O(nH+R\log R)$; 26% single-word | 876 |

## 24_perception

*Nguồn: [`topics/24_perception.md`](../topics/24_perception.md)*

| Item | Value | Trang PDF |
|---|---|---|
| Retina | >100 million elements; ~100M rods, 5M cones | 892, 894 |
| Fly | 30 ms reaction; ~600 receptors; 10× human temporal acuity | 892, 905, 925 |
| Spectrum | 400–700 nm; primaries 700/546/436; cone peaks 650/530/430 | 897–898 |
| Human stereo | $b\approx6$ cm; 0.4 mm at 1 m; 0.036 mm at 30 cm | 907 |

## 25_robotics

*Nguồn: [`topics/25_robotics.md`](../topics/25_robotics.md)*

| Item | Value | Trang PDF |
|---|---|---|
| Industrial manipulators | over 1 million worldwide | 930 |
| GPS | two dozen satellites; differential gives mm | 933 |
| DOF | AUV 6; Stanford arm 5R+1P; car 3/2 | 933–934 |
| Hexapod | 12 leg DOF; 18 with pose | 960, 962 |
| EKF-SLAM | mean $2n+3$, covariance $(2n+3)^2$ | 942–943 |
| Roadmap | 400 random points | 951 |
| Gains | $K_p=1$; $K_p=0.1$; $K_p=0.3$, $K_D=0.8$ | 956–958 |
| Layer cycles | milliseconds; ~1 s; ~minutes | 962–963 |
| RoboCup | 1995; 2050 humanoid goal | 969–970 |

## 26_philosophical_foundations

*Nguồn: [`topics/26_philosophical_foundations.md`](../topics/26_philosophical_foundations.md)*

- Turing Test: 5 minutes, 30% threshold; forecast pass by 2000 (977).
- Meehl (1955): learners beat experts in 19 of 20 studies; GMAT essays since 1999, 97% agreement (978).
- Vinge (1993): thirty years; Moravec (2000): 50 years (992).

## 27_ai_present_and_future

*Nguồn: [`topics/27_ai_present_and_future.md`](../topics/27_ai_present_and_future.md)*

- Components audited: five (997–999).
- Rationality specifications: four (1001–1002).
- ABO: beaten only on a machine $k$ times faster or larger (1003).
- Success levels: three (1003–1004).
- Figures cited: 27.1, 27.2, 2.14, 2.15, 25.4(b).

## 28_appendix_a_math

*Nguồn: [`topics/28_appendix_a_math.md`](../topics/28_appendix_a_math.md)*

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

## 29_appendix_b_notation

*Nguồn: [`topics/29_appendix_b_notation.md`](../topics/29_appendix_b_notation.md)*

| Đại lượng | Giá trị | Trang PDF |
|---|---|---|
| Số thành phần của BNF | **4** | 1013 |
| Số quy ước pseudocode | **5** (4 quy ước + 1 thông tin kho mã) | 1014 |
| Số thuật toán được mô tả trong sách | "**over 80**" | 1014 |
| Trang thư mục tham khảo | **67** (1016–1082) | 1016–1082 |
| Trang Index (ước lượng) | ~**30** | 1083–1112 |
| Số mục Index (theo Preface) | "**around 10,000 items**" | (Preface) |
| Trang trống/scan | **1** (trang 1015) | 1015 |
| Địa chỉ kho mã | **aima.cs.berkeley.edu** | 1014 |
| Email liên hệ | **aima@cs.berkeley.edu** | 1014 |
| Ngôn ngữ được định nghĩa trong sách | 3 (propositional logic tr.204, FOL tr.247, subset of English tr.805) | 1013 |
| Ký hiệu thay thế cho BNF | 3 (⟨⟩, 'word', `::=`) | 1014 |
| Ngôn ngữ mảng bắt đầu từ 0 | Java, C | 1014 |
| Ngôn ngữ thụt lề có nghĩa | Python | 1014 |
