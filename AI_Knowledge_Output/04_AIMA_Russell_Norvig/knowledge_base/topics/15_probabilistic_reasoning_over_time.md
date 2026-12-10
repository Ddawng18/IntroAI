---
source: AIMA 2nd edition, Ch. 15 "Probabilistic Reasoning over Time" (PDF 566–612; book 537–583; book = PDF − 29)
topics: [time slice, stationary process, Markov assumption, transition model, sensor model, filtering, belief state, prediction, smoothing, most likely explanation, forward-backward algorithm, Viterbi algorithm, hidden Markov model, Kalman filter, Kalman gain, dynamic Bayesian network, particle filtering, persistent failure, speech recognition, bigram, triphone]
last_processed: 2026-12-09
---

# 15 — Probabilistic Reasoning over Time (Suy diễn xác suất theo thời gian)

Source raw: `knowledge_base/raw/book/chapters/15_probabilistic_reasoning_over_time.md`, read in full; **PDF page N = book page N − 29**; chapter = PDF 566–612 (book 537–583), sections 15.1–15.7.

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| **15.1** | Time and Uncertainty | Slices, stationarity, Markov | 566–570 |
| 15.1 sub | States and observations | $X_t$ state, $E_t=e_t$ evidence | 567–568 |
| 15.1 sub | Stationary processes and the Markov assumption | Eqs. (15.1)–(15.2); three models | 568–570 |
| **15.2** | Inference in Temporal Models | Four tasks, recursions | 570–578 |
| 15.2 sub | The four inference tasks | Filter, predict, smooth, explain | 570–571 |
| 15.2 sub | Filtering and prediction | Eqs. (15.3)–(15.5) | 571–573 |
| 15.2 sub | Smoothing | Eqs. (15.6)–(15.7); forward–backward | 573–576 |
| 15.2 sub | Finding the most likely sequence | Eq. (15.9); Viterbi | 576–578 |
| **15.3** | Hidden Markov Models | One discrete state | 578–581 |
| 15.3 sub | Simplified matrix algorithms | Eqs. (15.10)–(15.14) | 578–581 |
| **15.4** | Kalman Filters | Linear Gaussian, continuous | 580–588 |
| 15.4 sub | Updating Gaussian distributions | Gaussian closure | 582–583 |
| 15.4 sub | A simple one-dimensional example | Completing the square | 583–585 |
| 15.4 sub | The general case | Eqs. (15.19)–(15.20); Kalman gain | 585–586 |
| 15.4 sub | Applicability of Kalman filtering | Tracking, EKF, switching | 586–588 |
| **15.5** | Dynamic Bayesian Networks | Sparse; subsumes both | 588–597 |
| 15.5 sub | Constructing DBNs | Slice-1 spec; battery; failures | 589–592 |
| 15.5 sub | Exact inference in DBNs | Unrolling; exponential constant | 592–594 |
| 15.5 sub | Approximate inference in DBNs | Particle filtering | 594–597 |
| **15.6** | Speech Recognition | $P(\text{words}\mid\text{signal})$ | 597–607 |
| 15.6 sub | Speech sounds | Frames, features, mixtures | 599–601 |
| 15.6 sub | Words | Three-state phone; triphone | 601–603 |
| 15.6 sub | Sentences | Bigram; segmentation; A* | 603–605 |
| 15.6 sub | Building a speech recognizer | EM; accuracy | 605–607 |
| **15.7** | Summary | Four linear-time recursions | 607–609 |

## Tóm tắt (Summary)

Chapter 14 reasoned about static worlds; here every changing aspect gets a variable per time point, so change is a series of snapshots (**time slices**) with state $X_t$ and evidence $E_t=e_t$. A **stationary process** plus the **Markov assumption** make the model specifiable: first order gives a **transition model** $P(X_t\mid X_{t-1})$ and a **sensor model** $P(E_t\mid X_t)$, which with $P(X_0)$ define the joint distribution. **Filtering**, **prediction**, **smoothing** and **most likely explanation** each have a recursion linear in $t$, over **hidden Markov models**, **Kalman filters** and **dynamic Bayesian networks**. Exact DBN inference is exponential in state variables, so **particle filtering** approximates; speech recognition (15.6) is the extended application.

## Nội dung chi tiết (Detailed content)

### 15.1 States and observations

Change is "a series of snapshots", each a **time slice**; $X_t$ is the unobservable state set, $E_t=e_t$ the evidence. States start at $t=0$, evidence at $t=1$.

### 15.1 Stationary processes and the Markov assumption

**Stationarity** is "a process of change that is governed by laws that do not themselves change over time". **Markov assumption**: "the current state depends on only a finite history of previous states":

$$P(X_t\mid X_{0:t-1})=P(X_t\mid X_{t-1})\tag{15.1}$$

the **transition model**; evidence obeys $P(E_t\mid X_{0:t},E_{1:t-1})=P(E_t\mid X_t)$ (15.2), the **sensor (observation) model** — arrows run state → sensor, inference backwards. With $P(X_0)$: $P(X_0)\prod_i P(X_i\mid X_{i-1})P(E_i\mid X_i)$.

### 15.2 The four inference tasks

**Filtering/monitoring**: the **belief state** $P(X_t\mid e_{1:t})$, "the posterior distribution over the current state, given all evidence to date". **Prediction**: $P(X_{t+k}\mid e_{1:t})$. **Smoothing/hindsight**: $P(X_k\mid e_{1:t})$, better "because it incorporates more evidence". **Most likely explanation**: $\arg\max_{x_{1:t}}P(x_{1:t}\mid e_{1:t})$. Learning is EM over smoothing, not filtering.

### 15.2 Filtering and prediction

$$P(X_{t+1}\mid e_{1:t+1})=\alpha\,P(e_{t+1}\mid X_{t+1})\sum_{x_t}P(X_{t+1}\mid x_t)P(x_t\mid e_{1:t})\tag{15.3}$$

i.e. $f_{1:t+1}=\mathrm{FORWARD}(f_{1:t},e_{t+1})$; discrete updates cost constant time and space. Prediction adds no evidence:

$$P(X_{t+k+1}\mid e_{1:t})=\sum_{x_{t+k}}P(X_{t+k+1}\mid x_{t+k})P(x_{t+k}\mid e_{1:t})\tag{15.4}$$

converging to $(0.5,0.5)$; **mixing time** is "roughly, the time taken to reach the fixed point". Likelihood: $P(e_{1:t})=\sum_{x_t}l_{1:t}(x_t)$ (15.5).

### 15.2 Smoothing

$$P(X_k\mid e_{1:t})=\alpha\,f_{1:k}b_{k+1:t}\tag{15.6}\qquad b_{k+1:t}=\sum_{x_{k+1}}P(e_{k+1}\mid x_{k+1})P(e_{k+2:t}\mid x_{k+1})P(x_{k+1}\mid x_k)\tag{15.7}$$

```
FORWARD-BACKWARD(ev, prior)
  fv[0]<-prior; for i=1..t: fv[i]<-FORWARD(fv[i-1],ev[i])
  for i=t..1: sv[i]<-NORMALIZE(fv[i] x b); b<-BACKWARD(b,ev[i])
```

With $b_{t+1:t}=\mathbf{1}$, one slice costs $O(t)$. Online use needs **fixed-lag** $P(X_{t-d}\mid e_{1:t})$.

### 15.2 Finding the most likely sequence

Marginal maxima can compose an impossible sequence, so maximise joint paths; with $\max$ replacing $\sum$:

$$m_{1:t+1}=\alpha\,P(e_{t+1}\mid X_{t+1})\max_{x_t}\big(P(X_{t+1}\mid x_t)\,m_{1:t}\big)\tag{15.9}$$

**Viterbi** adds back-pointers: linear time and space; five days give $2^5=32$ candidates.

### 15.3 Simplified matrix algorithms

An **HMM** is "a temporal probabilistic model in which the state of the process is described by a single discrete random variable". With $T_{ij}=P(X_t=j\mid X_{t-1}=i)$ and diagonal $O_t$:

$$f_{1:t+1}=\alpha\,O_{t+1}T^{\top}f_{1:t}\tag{15.10}\qquad b_{k+1:t}=TO_{k+1}b_{k+2:t}\tag{15.11}$$

Reversing (15.10) gives constant-space smoothing if $T$ is invertible and no sensor entry is zero; $B_{t-d+2:t+1}=O_{t-d+1}^{-1}T^{-1}B_{t-d+1:t}TO_{t+1}$ (15.14) makes fixed-lag smoothing constant-time.

### 15.4 Updating Gaussian distributions

Kalman filtering handles continuous state with linear Gaussian models ($x_{t+1}=x_t+\dot{x}_t\Delta$ plus noise), after **Kalman**. The family is closed under both steps of (15.3), so FORWARD maps $(\mu_t,\Sigma_t)$ to $(\mu_{t+1},\Sigma_{t+1})$ forever; else filtering "generates state distributions whose representation grows without bound over time".

### 15.4 A simple one-dimensional example

Random walk $X_t$ observed noisily as $Z_t$. **Completing the square** leaves a prediction with variance $\sigma_0^2+\sigma_x^2$; (15.17)–(15.18) then give a weighted mean of $z_{t+1}$ and $\mu_t$, whose variance update is "independent of the observation" `[KHÔNG RÕ: coefficients garbled]`.

### 15.4 The general case

$$P(X_{t+1}\mid x_t)=N(Fx_t,\Sigma_x),\qquad P(Z_t\mid x_t)=N(Hx_t,\Sigma_z)\tag{15.19}$$

$$\mu_{t+1}=F\mu_t+K_{t+1}(z_{t+1}-HF\mu_t),\qquad\Sigma_{t+1}=(I-K_{t+1})(F\Sigma_tF^{\top}+\Sigma_x)\tag{15.20}$$

$$K_{t+1}=(F\Sigma_tF^{\top}+\Sigma_x)H^{\top}\big(H(F\Sigma_tF^{\top}+\Sigma_x)H^{\top}+\Sigma_z\big)^{-1}$$

$K$ is the **Kalman gain**: $z_{t+1}-HF\mu_t$ is the predicted-observation error. Gain and covariance ignore the data, so they are computed offline.

### 15.4 Applicability of Kalman filtering

Radar, acoustics, tracking, bubble chambers, economies; but assumptions are strong: the **EKF** linearises about $\mu_t$ and fails under sharp nonlinearity (a bird's evasive turn); the **switching Kalman filter** runs filters in parallel and is a DBN with a maneuver variable.

### 15.5 Dynamic Bayesian Networks

A **DBN** is "a Bayesian network that represents a temporal probability model". Every HMM is a DBN and conversely, but sparseness separates them: 20 Boolean variables with three parents need $20\times2^3=160$ probabilities, versus $2^{20}$ states and $2^{40}$ transition probabilities for the HMM.

### 15.5 Constructing DBNs

Specify slice 1, then copy. Failure must be modelled: a **transient failure model** ($P(\text{BMeter}=0\mid\text{Battery}=5)=0.03$) reads a blip as failure, giving beliefs "inertia"; persistent failure adds `BMBroken` with a **persistence arc** (0.001).

### 15.5 Exact inference in DBNs

**Unrolling** plus variable elimination in temporal order mimics (15.3) in constant space and time, but exponentially: factor $O(d^{n+1})$, update $O(d^{n+2})$, against $O(d^{2n})$ for HMMs. The forward message "is generally not factorable".

### 15.5 Approximate inference in DBNs

Likelihood weighting fails: no state variable has evidence among its ancestors. **Particle filtering** keeps a fixed population: propagate, weight by $P(e_{t+1}\mid x_{t+1})$, resample proportionally ($O(N)$ expected). It is consistent, with no efficiency guarantee.

### 15.6 Speech Recognition

$P(\text{words}\mid\text{signal})=\alpha\,P(\text{signal}\mid\text{words})P(\text{words})$: the **acoustic model** describes sounds (homophones "ceiling"/"sealing"), the **language model** gives the prior.

### 15.6 Speech sounds

8–16 kHz sampling with 8–12 bits costs ~0.5 MB/minute, so content changing at ~100 Hz is summarised in ~10 ms overlapping **frames** with **features**, compressed by **vector quantisation** or **Gaussian mixtures** ($O(kn^2)$ per phone). The **three-state phone model** and **triphone** give $3n^3$ states.

### 15.6 Words

"Tomato" has four coarticulation paths, with $P([towmeytow])=P([towmaatow])=0.1$ and $P([tahmeytow])=P([tahmaatow])=0.4$; the phone HMM's self-loop gives $[m]_{Mid}$ 0.9 persistence, an expected 10 frames.

### 15.6 Sentences

Isolated words maximise $\alpha P(e_{1:t}\mid\text{word})P(\text{word})$. Continuous speech needs sequences and **segmentation**; a **bigram** $P(w_i\mid w_{i-1})$ or **trigram** language model, with count smoothing, feeds one HMM that **Viterbi** segments — though the best state sequence is not the best word sequence, hence the **A\* decoder**.

### 15.6 Building a speech recognizer

Topology is hand-built; **EM** learns probabilities from smoothing-derived uncertain labels, monotonically improving fit. Accuracy exceeds 99% for isolated words, 60–80% for continuous speech.

### 15.7 Summary

State is a set of variables per time point; Markov plus stationarity keeps it finite; dynamics split into transition and sensor models; all four tasks run in linear time; HMMs, Kalman filters and DBNs are the families; exact inference is intractable.

## Số liệu & dữ kiện (Data & facts)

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

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- First-order Markov holds only for self-sufficient states; added variables must be predicted.
- Prediction fails beyond a fraction of the **mixing time**; more transition noise shortens it.
- Per-step smoothing maxima can yield a zero-probability sequence (Exercise 15.4).
- Constant-space/fixed-lag tricks need invertible $T$ with no zero sensor entries; Kalman validity needs linear Gaussians (EKF only locally valid).
- A Gaussian error model allows negative charge (beta may fit better) and must include failure as possible.
- DBN inference: likelihood weighting is biased by evidence-free samples; exact inference is exponential (compact representation, non-factorable posterior).
- "Smoothing" is overloaded: count smoothing (page 835) ≠ temporal smoothing.
- `[KHÔNG RÕ: extraction garbles parts of (15.9), coefficients of (15.17)–(15.18), Figure 15.5(b) numbers, and superscripts such as $2^5$; only legible content is asserted.]`

## Nguồn gốc (Provenance)

Tracing: 15.1–15.2 on 566–578, 15.3 on 578–581, 15.4 on 580–588, 15.5 on 588–597, 15.6 on 597–607, 15.7 and notes on 607–609, Exercises on 610–612. Figures 15.1–15.22 and footnotes used where cited. OCR spellings normalised. No external knowledge added.

## Chủ đề liên quan (Related topics)

- `14_probabilistic_reasoning.md` — Bayesian networks, CPTs, variable elimination, likelihood weighting, polytree propagation, replicated per slice here.
- `17_making_complex_decisions.md` — decisions consuming the belief state that filtering maintains.
- `13_uncertainty.md`, `20_learning_probabilistic_models.md` — foundations and EM.
