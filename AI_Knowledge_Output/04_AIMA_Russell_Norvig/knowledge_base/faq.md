---
source: AIMA 2nd edition (PDF 1112 trang) — toàn bộ 27 chương + 2 phụ lục
topics: [FAQ, câu hỏi đáp]
last_processed: 2026-12-09
---

# FAQ — Artificial Intelligence: A Modern Approach (2nd ed.)

> Câu trả lời **chỉ dựa trên sách**. Câu sách không trả lời → `[KHÔNG RÕ]`.
> Trang ghi theo **PDF**; trang sách = PDF − 29.

## A. Nền tảng về agent

**A1. Agent là gì?**
"anything that can be viewed as **perceiving its environment through sensors** and **acting upon that environment through actuators**" (Ch.2, tr.61).

**A2. Agent function khác agent program thế nào?**
"**The agent function is an abstract mathematical description; the agent program is a concrete implementation, running on the agent architecture.**" (Ch.2, tr.62)

**A3. PEAS là gì?**
Performance measure, Environment, Actuators, Sensors — dùng để **đặc tả bài toán** của agent (Ch.2, tr.67).

**A4. Bảy chiều phân loại môi trường?**
fully/partially observable, deterministic/stochastic, episodic/sequential, static/dynamic, discrete/continuous, single-agent/multiagent (+ **strategic** và **semidynamic** như trường hợp đặc biệt) (Ch.2, tr.69–70).

**A5. Môi trường khó nhất là gì?**
"partially observable, stochastic, sequential, dynamic, continuous, and multiagent" — ví dụ **taxi driving** (Ch.2, tr.70).

**A6. Năm kiến trúc agent?**
simple reflex, model-based reflex, goal-based, utility-based, learning agent (Ch.2, §2.4).

## B. Tìm kiếm

**B1. Tìm kiếm không thông tin gồm những gì?**
BFS, uniform-cost, DFS, depth-limited, iterative deepening, bidirectional (Ch.3).

**B2. BFS có tối ưu không?**
**Có, nếu chi phí mọi bước bằng nhau**; đầy đủ nếu branching factor hữu hạn; độ phức tạp $O(b^d)$ cả thời gian và bộ nhớ (Ch.3, §3.4).

**B3. UCS kiểm tra goal khi nào?**
Khi **lấy node ra khỏi frontier** (pop), không phải khi sinh — để bảo đảm tối ưu (Ch.3, §3.4.2).

**B4. A\* dùng hàm gì?**
$f(n) = g(n) + h(n)$ (Ch.4, §4.1).

**B5. A\* tối ưu khi nào?**
Khi $h$ **admissible** (tree search) hoặc **consistent** (graph search) và chi phí bước dương (Ch.4, §4.1–4.2).

**B6. Admissible là gì?**
"$h(n) \le h^*(n)$" — không bao giờ **đánh giá cao hơn** chi phí thật (Ch.4, §4.1).

**B7. Consistent là gì?**
"$h(n) \le c(n,a,n') + h(n')$" với mọi cạnh — còn gọi **monotonicity** (Ch.4, §4.2).

**B8. IDA\* dùng khi nào?**
Khi **bộ nhớ là ràng buộc** — A\* giữ toàn bộ frontier (Ch.4, §4.3).

## C. CSP và trò chơi

**C1. CSP là gì?**
Bộ ba $\langle X, D, C\rangle$; nghiệm là **phép gán đầy đủ và nhất quán** (Ch.5, §5.1).

**C2. AC-3 làm gì?**
Lan truyền **arc consistency**: xoá giá trị không có support; lặp tới khi hội tụ hoặc domain rỗng (Ch.5, §5.2).

**C3. MRV và LCV khác nhau thế nào?**
**MRV chọn biến** (miền nhỏ nhất); **LCV chọn giá trị** (ít hạn chế hàng xóm nhất) (Ch.5, §5.3).

**C4. Backjumping khác backtracking thế nào?**
Backjumping nhảy về **nguyên nhân** của mâu thuẫn thay vì mức gần nhất (Ch.5, §5.4).

**C5. Minimax cần điều kiện gì?**
Hai người, luân phiên, deterministic, perfect information, cả hai chơi tối ưu (Ch.6, §6.1).

**C6. Alpha–beta có đổi kết quả không?**
**Không** — cho cùng giá trị minimax, nhưng cắt bỏ nhánh không ảnh hưởng (Ch.6, §6.3).

**C7. Độ phức tạp alpha–beta?**
Xấu $O(b^d)$; thứ tự lý tưởng $O(b^{d/2})$ (Ch.6, §6.3).

## D. Logic

**D1. Entailment khác inference thế nào?**
$KB \models \alpha$ là **quan hệ ngữ nghĩa** (mọi model của KB là model của $\alpha$); $KB \vdash \alpha$ là **quá trình suy ra** bằng quy tắc (Ch.7, §7.3).

**D2. Soundness và completeness của một quy tắc suy diễn?**
**Sound**: nếu $KB \vdash \alpha$ thì $KB \models \alpha$; **complete**: nếu $KB \models \alpha$ thì $KB \vdash \alpha$ (Ch.7, §7.3).

**D3. Horn clause là gì?**
Clause có **nhiều nhất một literal dương**; dạng $P_1 \wedge \dots \wedge P_n \to Q$ (Ch.7, §7.5).

**D4. Forward và backward chaining khác nhau?**
Forward: từ facts đi ra (data-driven); Backward: từ goal đi ngược (goal-driven) (Ch.7, §7.5).

**D5. Unification là gì?**
Tìm **substitution** làm hai biểu thức giống nhau; kết quả là **MGU** (most general unifier) (Ch.9, §9.2).

**D6. Skolemization là gì?**
Thay biến lượng từ $\exists$ bằng **hằng/hàm Skolem mới** để loại $\exists$ (Ch.9, §9.5).

**D7. Resolution có đầy đủ không?**
**Có** (refutation-complete): nếu $KB \models \alpha$ thì $KB \cup \{\neg\alpha\}$ dẫn tới **empty clause** (Ch.9, §9.5).

## E. Lập kế hoạch

**E1. STRIPS là gì?**
Biểu diễn hành động bằng **precondition + add list + delete list** (Ch.11, §11.1).

**E2. Partial-order planning khác state-space planning?**
POP tìm **thứ tự bộ phận** của hành động, không cam kết tổng thứ tự (Ch.11, §11.4).

**E3. GRAPHPLAN làm gì?**
Xây **planning graph** rồi trích plan; dùng cho planning như bài SAT (Ch.11, §11.4).

**E4. Conditional planning dùng khi nào?**
Khi hành động **không tất định** hoặc quan sát **một phần** → AND-OR tree (Ch.12, §12.3).

## F. Xác suất & quyết định

**F1. Ba tiên đề xác suất?**
$0 \le P(E=e_i) \le 1$; $\sum_i P(E=e_i) = 1$; $P(E=e_1 \vee E=e_2) = P(e_1)+P(e_2)$ khi rời nhau (Ch.13, §13.2; App. A.3).

**F2. Bayes' rule?**
$P(b \mid a) = \frac{P(a \mid b) P(b)}{P(a)}$ (Ch.13, §13.6).

**F3. Independence và conditional independence?**
$P(a \mid b) = P(a)$ (independence); $P(a \mid b, e) = P(a \mid e)$ (conditional) (Ch.13, §13.4–13.5).

**F4. Bayesian network mã hoá gì?**
$P(x_1,\dots,x_n) = \prod_{i=1}^{n} P(x_i \mid parents(X_i))$ (Ch.14, §14.2).

**F5. Suy diễn chính xác trong BN có đa thức không?**
**Không** — suy diễn trong BN tổng quát là **NP-hard** (Ch.14, §14.4).

**F6. Variable elimination cải thiện gì?**
Tránh tính lặp lại bằng cách **nhân và marginalize có thứ tự** (Ch.14, §14.4).

**F7. Filtering vs prediction vs smoothing?**
Filtering: $P(X_t \mid e_{1:t})$; prediction: $P(X_{t+k} \mid e_{1:t})$; smoothing: $P(X_k \mid e_{1:t})$ với $k<t$ (Ch.15, §15.2).

**F8. Viterbi tìm gì?**
**Most likely explanation** — chuỗi trạng thái có xác suất cao nhất (Ch.15, §15.2).

**F9. MEU là gì?**
**Maximum Expected Utility** — chọn hành động tối đa hoá utility kỳ vọng (Ch.16, §16.1).

**F10. VPI là gì?**
**Value of Perfect Information** — giá trị kỳ vọng của việc biết thêm thông tin (Ch.16, §16.6).

**F11. MDP là gì?**
Tuple $(S, A, P, R)$ với $P(s' \mid s,a)$ và $R(s,a)$; tối ưu **policy** $\pi^*$ (Ch.17, §17.1).

**F12. Value iteration dừng khi nào?**
Khi $\max_s |V_{k+1}(s) - V_k(s)| < \epsilon$ (Ch.17, §17.2).

## G. Học

**G1. Học có giám sát cần gì?**
Tập **(input, output)** và một **không gian giả thuyết** (Ch.18, §18.1).

**G2. Decision tree học bằng gì?**
Chọn thuộc tính có **information gain** cao nhất (dùng entropy) (Ch.18, §18.3).

**G3. Overfitting là gì?**
Giả thuyết khớp dữ liệu huấn luyện nhưng **không tổng quát hoá** (Ch.18, §18.4).

**G4. Inductive bias là gì?**
**Thiên kiến** quyết định giả thuyết nào được ưu tiên khi nhiều giả thuyết khớp dữ liệu (Ch.18, §18.6; Ch.19, §19.4).

**G5. EM dùng khi nào?**
Khi có **biến ẩn**; lặp E-step (kỳ vọng) và M-step (cực đại likelihood) (Ch.20, §20.3).

**G6. Naive Bayes giả định gì?**
Các thuộc tính **độc lập có điều kiện** khi biết lớp (Ch.20, §20.2).

**G7. Q-learning là gì?**
Học **action-value** $Q(s,a)$ không cần mô hình; cập nhật theo phần thưởng và $\max_{a'} Q(s',a')$ (Ch.21, §21.3).

**G8. TD learning khác ADP?**
TD học **không cần mô hình chuyển trạng thái**; ADP cần mô hình (Ch.21, §21.2–21.3).

## H. Ngôn ngữ, thị giác, robot

**H1. BNF có mấy thành phần?**
**4**: terminal symbols, nonterminal symbols, start symbol, rewrite rules (App. B.1, tr.1013).

**H2. Thụt lề trong pseudocode có nghĩa không?**
**Có** — dùng để **đánh dấu phạm vi** vòng lặp/điều kiện, như Python (App. B.2, tr.1014).

**H3. Mảng trong pseudocode bắt đầu từ đâu?**
Từ **1**, trừ khi nói khác (App. B.2, tr.1014).

**H4. Lấy độ sâu từ ảnh bằng cách nào?**
**Stereo** (hai ảnh), **motion** (nhiều khung), **shape from shading/texture** (Ch.24, §24.3).

**H5. Để robot lập kế hoạch chuyển động cần gì?**
**Không gian cấu hình** + phương pháp phân rã (**cell decomposition**, **skeletonization**) (Ch.25, §25.3).

**H6. Khi robot có cảm biến nhiễu và quan sát một phần?**
Dùng **POMDP** với **belief state** (Ch.25, §25.4).

## I. Kết luận & phụ lục

**I1. Weak AI vs strong AI?**
**Weak AI**: máy **hành động như** thể thông minh; **Strong AI**: máy **thực sự suy nghĩ** (Ch.26, §26.1).

**I2. Ba lập luận chống strong AI?**
**Argument from disability**, **mathematical objection**, **informality argument** (Ch.26, §26.2).

**I3. O() notation nghĩa là gì?**
$T(n)$ là $O(f(n))$ nếu $T(n) < k f(n)$ với một $k$ và mọi $n > n_0$ (App. A.1).

**I4. P, NP, NP-complete?**
P: giải được trong $O(n^k)$; NP: đoán + kiểm chứng đa thức; NP-complete: khó nhất trong NP — "either all in P or none" (App. A.1).

**I5. Định lý giới hạn trung tâm?**
"mean of $n$ random variables tends to a normal distribution as $n \to \infty$" (App. A.3).

## J. Câu hỏi sách KHÔNG trả lời

| Câu hỏi | Lý do |
|---|---|
| Năm xuất bản chính xác của 2nd edition | `[KHÔNG RÕ: trang bản quyền không đọc được]` |
| Nội dung các hình không có lớp chữ | `[KHÔNG RÕ: chỉ có caption]` |
| Công thức Gaussian/Bellman/EM/Kalman đầy đủ | `[KHÔNG RÕ: OCR mất thân công thức]` |
| Đáp án bài tập | `[KHÔNG RÕ: sách không có đáp án]` |
| Kiến thức AI sau 2003 (transformer, LLM, deep RL) | `[KHÔNG RÕ: ngoài phạm vi sách]` |
| Ranh giới chính xác Bibliography vs Index | `[KHÔNG RÕ: lớp văn bản làm phẳng cột]` |
| Số "combinations for five objects" | `[KHÔNG RÕ: OCR]` |
