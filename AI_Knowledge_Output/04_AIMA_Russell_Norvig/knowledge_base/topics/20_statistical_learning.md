---
source: AIMA 2nd edition PDF, Chapter 20 "Statistical Learning Methods", PDF pages 741-791 (book pages 712-762)
topics: [statistical learning, Bayesian learning, maximum likelihood, MAP, naive Bayes, EM algorithm, hidden variables, instance-based learning, nearest neighbour, kernel methods, neural networks, perceptron, back-propagation, support vector machines, boosting]
last_processed: 2026-12-09
---

# Chapter 20 — Statistical Learning Methods (Học thống kê)

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| 20.1 | Statistical Learning | Bayesian, MAP, MDL, ML | 741–744 |
| 20.2 | Learning with Complete Data | Fixed structure, all observed | 745 |
| 20.2.1 | Maximum-likelihood parameter learning: Discrete models | $\theta$ = observed frequency | 745–747 |
| 20.2.2 | Naive Bayes models | Independent attributes, $2n+1$ parameters | 747–748 |
| 20.2.3 | Maximum-likelihood parameter learning: Continuous models | Gaussian fit; regression as ML | 748–749 |
| 20.2.4 | Bayesian parameter learning | Beta priors, virtual counts | 749–751 |
| 20.2.5 | Learning Bayes net structures | Structure search plus penalty | 751–753 |
| 20.3 | Learning with Hidden Variables: The EM Algorithm | Latent variables complicate learning | 753–754 |
| 20.3.1 | Unsupervised clustering: Learning mixtures of Gaussians | Responsibilities, then weighted refit | 754–756 |
| 20.3.2 | Learning Bayesian networks with hidden variables | Expected counts from inference | 756–759 |
| 20.3.3 | Learning hidden Markov models | Transitions from smoothed posteriors | 759–760 |
| 20.3.4 | The general form of the EM algorithm | Expected completed-data log likelihood | 760–761 |
| 20.3.5 | Learning Bayes net structures with hidden variables | Invent nodes; structural EM | 761–762 |
| 20.4 | Instance-Based Learning | Nonparametric, memory-based | 762–763 |
| 20.4.1 | Nearest-neighbor models | k-NN density, dimensionality curse | 762–764 |
| 20.4.2 | Kernel models | Kernel density, weighted prediction | 764–765 |
| 20.5 | Neural Networks | McCulloch–Pitts units | 765–766 |
| 20.5.1 | Units in neural networks | Weighted sum, bias, sigmoid | 766–767 |
| 20.5.2 | Network structures | Feed-forward vs recurrent | 767–768 |
| 20.5.3 | Single layer feed-forward neural networks (perceptrons) | Linear separators, gradient descent | 769–772 |
| 20.5.4 | Multilayer feed-forward neural networks | Hidden layers, back-propagation | 773–776 |
| 20.5.5 | Learning neural network structures | Cross-validation, pruning, tiling | 777 |
| 20.6 | Kernel Machines | Maximum margin, support vectors | 778–780 |
| 20.7 | Case Study: Handwritten Digit Recognition | Seven recognisers on NIST digits | 780–783 |
| 20.8 | Summary | Main points, notes, exercises | 783–791 |

## Tóm tắt (Summary)

Learning is uncertain reasoning: data are evidence, hypotheses are probabilistic theories, so learning reduces to probabilistic inference. Bayesian learning weights all hypotheses by their posterior, yielding optimal predictions and Ockham's razor; MAP and maximum-likelihood (ML) learning are tractable approximations. With complete data, ML for tabular Bayesian networks decomposes into per-parameter frequency counts (naive Bayes), while the Bayesian analogue uses conjugate priors. With hidden variables, EM alternates expected counts with refitted parameters and monotonically raises the likelihood. It then covers instance-based learning, neural nets and kernel machines/SVMs.

## Nội dung chi tiết (Detailed content)

### 20.1 Statistical learning (trang 741–744)

$P(h_i|d)=\alpha P(d|h_i)P(h_i)$ and $P(x|d)=\sum_iP(x|h_i)P(h_i|d)$ (20.1–20.2), i.i.d. likelihoods (20.3). Bags hold 100/75/50/25/0% cherry, prior $(0.1,0.2,0.4,0.2,0.1)$; after three limes $h_{MAP}=h_5$ predicts lime with 1.0 versus the Bayesian 0.8. False posteriors vanish; MAP is Ockham's razor, minimising $-\log_2P(d|h_i)-\log_2P(h_i)$ bits (MDL); ML is MAP with a uniform prior.

### 20.2 Learning with complete data (trang 745)

Structure is fixed and only numerical parameters are learned; with complete data every model variable is observed, so tabular conditional distributions decompose into separate per-parameter problems.

### 20.2.1 Maximum-likelihood parameter learning: discrete models (trang 745–747)

Maximising $\theta^{c}(1-\theta)^{\ell}$ via $L=c\log\theta+\ell\log(1-\theta)$, $dL/d\theta=0$, gives $\theta=c/N$, the observed frequency. Recipe: write the likelihood, differentiate the log likelihood, solve. Wrapper adds $\theta_1,\theta_2$ as separate terms; unseen events need counts initialised at 1.

### 20.2.2 Naive Bayes models (trang 747–748)

Class root, attributes leaves, independent given the class: $P(C|x)=\alpha P(C)\prod_iP(x_i|C)$. Boolean case: $2n+1$ parameters, no search, noise-tolerant, probabilistic. Its restaurant curve sits slightly below decision trees; the boosted version is among the most effective general learners.

### 20.2.3 Maximum-likelihood parameter learning: continuous models (trang 748–749)

ML mean = sample average, ML standard deviation = square root of the sample variance (the normaliser depends on $\sigma$). For $y=\theta_1x+\theta_2+$ fixed-variance Gaussian noise, ML minimises $E=\sum_j(y_j-\theta_1x_j-\theta_2)^2$, so linear regression is ML.

### 20.2.4 Bayesian parameter learning (trang 749–751)

$beta[a,b](\theta)=\alpha\theta^{a-1}(1-\theta)^{b-1}$ (20.6), mean $a/(a+b)$, sharper as $a+b$ grows. Conjugate: cherry gives $beta[a+1,b]$, lime $beta[a,b+1]$, so $a,b$ are virtual counts; $beta[3,1],beta[6,2],beta[30,10]$ narrow at 0.75. With parameter independence, learning becomes inference over parameter and instance variables.

### 20.2.5 Learning Bayes net structures (trang 751–753)

Search structures (add, reverse, delete arcs; an ordering avoids cycles), refit, then accept by independence tests (threshold trades links against overfitting) or by score. Pure ML gives a fully connected net, so MAP/MDL penalties, a structure prior and MCMC are needed. Tabular cost grows exponentially in parents, noisy-OR linearly.

### 20.3 Learning with hidden variables: the EM algorithm (trang 753–754)

Latent variables are unobserved. A heart-disease network with three factors and three symptoms (three values each) needs 78 parameters with the hidden disease node but 708 without.

### 20.3.1 Unsupervised clustering: mixtures of Gaussians (trang 754–756)

$P(x)=\sum_iw_iP(x|C=i)$; E-step $p_{ij}=\alpha P(x_j|C=i)P(C=i)$; M-step $w_i\leftarrow p_i$, $\mu_i\leftarrow\sum_jp_{ij}x_j/p_i$, $\Sigma_i\leftarrow\sum_jp_{ij}(x_j-\mu_i)(x_j-\mu_i)^\top/p_i$. Likelihood rises every iteration with no step size, but components may collapse onto one point or merge; use MAP priors, restarts, good initialisation.

### 20.3.2 Learning Bayesian networks with hidden variables (trang 756–759)

Two mixed bags, each naive Bayes over Flavor, Wrapper, Hole, with $\theta$ (bag prior) and six feature parameters; 1000 samples over eight candy kinds. Expected counts replace observed: $\theta=0.6124$ after iteration 1, $L$ from about $-2044$ to $-2021$, $-1982.214$ at iteration 10; generally $\theta_{ijk}$ is a normalised expected count from inference.

### 20.3.3 Learning hidden Markov models (trang 759–760)

Transitions repeat over time ($\theta_{ijt}=\theta_{ij}$), so $\theta_{ij}$ is the expected proportion of departures from $i$ going to $j$; counts come from forward–backward with smoothed rather than filtered posteriors.

### 20.3.4 The general form of the EM algorithm (trang 760–761)

$\theta\leftarrow\arg\max_\theta\sum_zP(z|x,\theta)\log P(x,z|\theta)$: the E-step computes the expected completed-data log likelihood, the M-step maximises it. Intractable E-steps can be approximated by MCMC, variational or loopy inference.

```text
EM(x, θ): repeat
  E-step: for each example, infer P(z | x, θ) over hidden variables
  M-step: θ ← argmax_θ Σ_z P(z|x,θ) log P(x,z|θ)
until convergence in likelihood
```


### 20.3.5 Learning Bayes net structures with hidden variables (trang 761–762)

Hidden nodes may be declared, ignored (forcing the parameter-heavy complete model) or invented, by adding latent add/delete/arity moves to structure search. Structural EM computes expected counts once and scores candidates in the M-step.

### 20.4 Instance-based learning (trang 762–763)

Parametric learning fixes a restricted family; nonparametric learning lets hypothesis complexity grow with data, and instance-based (memory-based) methods build hypotheses from stored instances.

### 20.4.1 Nearest-neighbor models (trang 762–764)

Density comes from the scatter in a neighbourhood holding $k$ points: $k=3$ noisy, $k=10$ good, $k=40$ oversmoothed; 5–10 or cross-validation. Metrics: Euclidean, standardised/Mahalanobis, Hamming. Prediction: majority vote, mean, local linear regression. With $b=(k/N)^{1/d}$, $b=0.89$ at $d=100,k=10,N=10^6$ versus $0.003$ at $d=2$.

### 20.4.2 Kernel models (trang 764–765)

$p(x)=\frac{1}{N}\sum_iK(x,x_i)$ with a Gaussian kernel of width $w$ ($0.02$ spiky, $0.07$ good, $0.20$ oversmoothed, cross-validated); prediction is a kernel-weighted vote, average or regression over all instances. No hidden variables, hence no unsupervised clustering.

### 20.5 Neural networks (trang 765–766)

From McCulloch and Pitts (1943): a unit fires when a linear combination of inputs exceeds a threshold; the field is also called connectionism.

### 20.5.1 Units in neural networks (trang 766–767)

$a_i=g(\sum_jw_{j,i}a_j)$ with bias weight $w_{0,i}$ on $a_0=-1$. $g$ must be nonlinear or the net collapses to a linear function; the sigmoid $1/(1+e^{-x})$ is differentiable with $g'=g(1-g)$, and the bias sets the threshold.

### 20.5.2 Network structures (trang 767–768)

Feed-forward nets compute a function of the current input; recurrent nets feed outputs back, giving dynamics and short-term memory. In the two-input example $a_5=g(w_{3,5}g(w_{1,3}a_1+w_{2,3}a_2)+w_{4,5}g(w_{1,4}a_1+w_{2,4}a_2))$ (20.11); weights are the parameters of $h_w(x)$. $k$-way classification uses $k$ outputs.

### 20.5.3 Single-layer feed-forward networks (perceptrons) (trang 769–772)

A threshold perceptron returns 1 iff $W\cdot x>0$: a linear separator. It represents AND, OR, NOT and majority ($w_j=1$, threshold $n/2$; a decision tree needs $O(2^n)$ nodes) but not XOR. Gradient descent on $Err=\frac{1}{2}(y-h_w(x))^2$ gives $w_j\leftarrow w_j+\alpha\,Err\,g'(in)\,x_j$ (20.12); one pass is an epoch, stochastic gradient samples randomly. Best plane on restaurant data: 65%.

### 20.5.4 Multilayer feed-forward neural networks (trang 773–776)

Hidden units form ridges and bumps; one large hidden layer represents any continuous function, two any function, but units grow exponentially ($2^n/n$ for all Boolean functions). Back-propagation: $\Delta_i=g'(in_i)(y_i-a_i)$, $\Delta_j=g'(in_j)\sum_iw_{j,i}\Delta_i$ (20.15), $w_{j,i}\leftarrow w_{j,i}+\alpha a_j\Delta_i$, fitting 100 restaurant examples perfectly.

### 20.5.5 Learning neural network structures (trang 777)

Oversized nets memorise and overfit; large weights are the danger, since small weights keep sigmoids linear and shrink the effective parameter count. Pick layers by cross-validation; optimal brain damage prunes connections and units; tiling grows the net unit by unit.

### 20.6 Kernel machines (trang 778–780)

$F(x)=(x_1^2,x_2^2,\sqrt{2}x_1x_2)$ linearises a circular boundary; $d=N$ overfits, so the maximum-margin separator is found by quadratic programming: maximise $\sum_ia_i-\frac{1}{2}\sum_{i,j}a_ia_jy_iy_j(x_i\cdot x_j)$ subject to $a_i\ge0,\sum_ia_iy_i=0$, giving $h(x)=\mathrm{sign}(\sum_ia_iy_i(x\cdot x_i))$; only support vectors have $a_i>0$. Since $F(x_i)\cdot F(x_j)=(x_i\cdot x_j)^2$, kernels compute dot products implicitly; by Mercer's theorem each kernel has a feature space, and $(1+x_i\cdot x_j)^d$ has exponential dimension, yielding wiggly boundaries. Dot-product algorithms can be kernelised.

### 20.7 Case study: handwritten digit recognition (trang 780–783)

NIST: 60,000 labelled $20\times20=400$-pixel, 8-bit digits. Errors: 3-NN 2.4% (no training, stores all), 400–300–10 net with 123,300 weights 1.6%, LeNet (32×32 input, planes 768/192/30, shared weights, augmented data) 0.9%, boosted LeNet 0.7%, SVM with 25,000 support vectors 1.1%, virtual SVM 0.56%, shape matching 0.63%; humans 0.2%.

| Method | Error (%) | Runtime (ms) | Memory (MB) | Training (days) | % rejected for 0.5% |
|---|---|---|---|---|---|
| 3-NN | 2.4 | 1000 | 12 | 0 | 8.1 |
| NN, 300 hidden | 1.6 | 10 | 0.49 | 7 | 3.2 |
| LeNet | 0.9 | — | — | 3 | — |
| Boosted LeNet | 0.7 | 50 | — | 30 | 0.5 |
| SVM | 1.1 | 2000 | 11 | 10 | 1.8 |
| Virtual SVM | 0.56 | 200 | — | — | — |
| Shape match | 0.63 | — | — | — | — |

### 20.8 Summary (trang 783–791)

Main points: Bayesian inference implements Ockham's razor but is intractable for complex spaces; MAP keeps the prior; ML is closed-form for linear regression and fully observable nets; EM gives local ML solutions with hidden variables; perceptrons are linear; multilayer nets with back-propagation are universal. Notes: EM from Dempster et al. (1977); SVMs from Cortes and Vapnik (1995); Hopfield nets store $0.138N$ examples.

### Boosting — chỉ được nhắc trong chương (trang 747, 782–784)

Chapter 20 does not derive boosting; it applies "the boosting method of Chapter 18" (Exercise 20.5). Uses: boosted naive Bayes, one of the most effective general learners and winner of the first KDD Cup; boosted LeNet, whose second net trains on patterns the first got 50% wrong and third on disputed patterns, voting with weights for 0.7% error.

## Số liệu & dữ kiện (Data & facts)

- Candy prior $(0.1,0.2,0.4,0.2,0.1)$; after three limes $h_{MAP}=h_5$, lime 1.0 vs Bayesian 0.8 (742–743).
- EM candy run: $\theta=0.6124$ after iteration 1; $L=-2044\to-2021\to-1982.214$ at iteration 10 (758–759).
- k-NN $k=3,10,40$; kernel widths $w=0.02,0.07,0.20$; $b=0.89$ at $d=100$ vs $0.003$ at $d=2$ (763–765).

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- Raw claims $0.5^{10}$ for ten limes under the all-lime $h_5$ and that $h_5$ leads after one lime; both contradict the 100% lime composition and prior ($h_3=0.4$) — `[KHÔNG RÕ: lỗi trích xuất trang 742–743]`.
- Corrupted display equations (wrapper likelihood, EM M-step, SVM objective, count table) leave the true $\theta$ of (20.7) `[KHÔNG RÕ]`.
- Error rates in the digit table are legible; runtime/memory/training cells marked — are not.
- The "Section 20.7" heading is missing from the raw (material starts on PDF 780 inside 20.6); 20.7/20.8 page ranges are approximate.
- EM reaches only local maxima; a component may collapse (variance → 0, likelihood → ∞) or merge, especially in high dimensions.
- ML assigns zero probability to unobserved events (100% cherry after one candy), and plain ML structure learning yields a fully connected net; smoothing or penalties are mandatory.
- Naive Bayes' independence assumption is false for the restaurant domain.

## Nguồn gốc (Provenance)

- Raw: `knowledge_base/raw/book/chapters/20_statistical_learning.md`, read in full (2,253 lines; PDF 741–791). Page numbers are PDF pages; book page = PDF page − 29. OCR noise affects running heads and display equations.
- Composed 2026-12-09; no external material added.

## Chủ đề liên quan (Related)

- [18_learning_from_observations.md](18_learning_from_observations.md) — decision trees, boosting, PAC learning, overfitting.
- [21_reinforcement_learning.md](21_reinforcement_learning.md) — learning from delayed reward, reusing this probabilistic machinery.
