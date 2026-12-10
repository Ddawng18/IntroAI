---
source: AIMA 2nd edition (PDF 1112 trang) — toàn bộ 27 chương + 2 phụ lục
topics: [analysis, phân tích, mâu thuẫn, OCR, điểm mờ, năng lực rút ra]
last_processed: 2026-12-09
---

# Analysis Notes — AIMA 2nd edition

## 1. Cấu trúc tri thức của nguồn

Nguồn là **một chương trình học hoàn chỉnh** tổ chức quanh **một luận điểm thống nhất**: *"The main unifying theme is the idea of an **intelligent agent**"* (Preface). Mọi chương đều quy về agent:

```text
Agent (Ch.2)
  ├── nhận thức → Ch.24 (Perception), Ch.22 (Communication)
  ├── biểu diễn tri thức → Ch.7–10 (Logic, KR)
  ├── suy luận bất định → Ch.13–15 (Probability, BN, HMM)
  ├── quyết định → Ch.3–6 (Search), Ch.11–12 (Planning), Ch.16–17 (Decision)
  ├── học → Ch.18–21 (Learning, RL)
  └── hành động → Ch.25 (Robotics)
```

**Phụ thuộc giữa các chương (đọc theo thứ tự này là tối ưu):**

| Cụm | Chương | Phụ thuộc |
|---|---|---|
| Nền | 1, 2 | — |
| Tìm kiếm | 3 → 4 → 5, 6 | 2 |
| Logic | 7 → 8 → 9 → 10 | 2, 3 |
| Lập kế hoạch | 11 → 12 | 7–10 |
| Xác suất | 13 → 14 → 15 | 3, 7 |
| Quyết định | 16 → 17 | 13–15 |
| Học | 18 → 19 → 20 → 21 | 13–17 |
| Ngôn ngữ/thị giác | 22 → 23 → 24 | 7–10, 13–15 |
| Robot | 25 | 11–12, 17, 24 |
| Kết luận | 26, 27 | tất cả |
| Phụ lục | 28, 29 | dùng xuyên suốt |

## 2. Quy trình / quy tắc được nêu (đếm theo chương)

| Chương | Số thuật toán/quy trình có tên | Ví dụ |
|---|---|---|
| 3 | ~8 | `TREE-SEARCH`, `GRAPH-SEARCH`, `BREADTH-FIRST-SEARCH`, `UNIFORM-COST-SEARCH`, `DEPTH-FIRST-SEARCH`, `DEPTH-LIMITED-SEARCH`, `ITERATIVE-DEEPENING-SEARCH` |
| 4 | ~6 | `BEST-FIRST-SEARCH`, `A*-SEARCH`, `RECURSIVE-BEST-FIRST-SEARCH`, `IDA*` |
| 5 | ~5 | `BACKTRACKING-SEARCH`, `AC-3`, `MAC`, `MIN-CONFLICTS` |
| 6 | ~4 | `MINIMAX-DECISION`, `ALPHA-BETA-SEARCH`, `EXPECTIMINIMAX` |
| 7 | ~6 | `TT-ENTAILS?`, `PL-RESOLUTION`, `PL-FC-ENTAILS?` |
| 9 | ~4 | `UNIFY`, `FOL-FC-ASK`, `FOL-BC-ASK` |
| 11 | ~5 | `POP`, `GRAPHPLAN`, `PARTIAL-ORDER-PLANNER` |
| 12 | ~4 | `HIERARCHICAL-SEARCH`, `AND-OR-GRAPH-SEARCH` |
| 14 | ~5 | `ENUMERATION-ASK`, `ELIMINATION-ASK`, `LIKELIHOOD-WEIGHTING`, `GIBBS-ASK` |
| 15 | ~4 | `FORWARD-BACKWARD`, `VITERBI`, `PARTICLE-FILTERING` |
| 16 | ~2 | `EXPECTED-UTILITY`, `DECISION-NETWORK-AGENT` |
| 17 | ~3 | `VALUE-ITERATION`, `POLICY-ITERATION`, `POMDP-VALUE-ITERATION` |
| 18 | ~2 | `DECISION-TREE-LEARNING`, `INFORMATION-GAIN` |
| 20 | ~4 | `EM`, `BACK-PROP-LEARNING`, `ADABOOST` |
| 21 | ~4 | `Q-LEARNING`, `TD-LEARNING`, `ADP-AGENT` |
| 22 | ~3 | `CYK-PARSE`, `EARLEY` `[KHÔNG RÕ: tên chính xác theo sách cần đối chiếu topic 22]` |
| 25 | ~3 | `VACUUM-ROBOT`, path planning, `POLICY-ITERATION` (robot) |

Tổng: sách ghi **"over 80 algorithms"** (App. B.2, tr.1014).

## 3. Mâu thuẫn / lỗi phát hiện trong nguồn

### M1. Niên đại Frege: 1789 vs 1879

| Vị trí | Nội dung |
|---|---|
| About the Cover (front matter) | "Gottlob Frege's notation for first-order logic (**1789**)" |
| Chương 1 (§1.3.1, lịch sử logic) | Frege công bố *Begriffsschrift* năm **1879** |

**Đánh giá:** **1879** là niên đại đúng; "1789" ở bìa là lỗi.

**Xử lý:** KB giữ cả hai, ghi chú mâu thuẫn.

### M2. Babbage: 1848 vs "mid-19th century"

| Vị trí | Nội dung |
|---|---|
| About the Cover | "Charles Babbage's Difference Engine … (**1848**)" |
| Chương 1 | Babbage làm việc "in the **mid-19th century**" |

**Đánh giá:** không xung đột nghiêm trọng (1848 nằm trong mid-19th century), nhưng độ chính xác khác nhau.

### M3. Tên tác giả trong hình/bảng

Một số hình bị OCR làm hỏng tên riêng (ví dụ "Barbaxa Grosz" cho Barbara Grosz trong danh sách cảm ơn). Đây là **lỗi OCR**, không phải lỗi sách.

**Xử lý:** ghi `[nguồn OCR lỗi: ...]` tại chỗ.

### M4. Ký hiệu bị OCR làm phẳng

Rất nhiều: `lo8` cho $10^8$, `101°` cho $10^{10}$, `T.,,,,,,t(n)` cho $T_{worst}(n)$, `~(n~+1)` cho $\frac{1}{2}(n^2+n)$, `#P` vs `1VP`.

**Xử lý:** phục hồi khi khớp với prose; nếu không → `[KHÔNG RÕ]`.

### M5. Trang trống

9 trang không có lớp văn bản (7, 13, 15, 462, 564, 1005, 1015, 1073, 1111) — đã xác định là **bìa/phân cách**, không phải thiếu nội dung.

## 4. Thông tin trùng lặp (đã condense)

| Nội dung lặp | Xuất hiện | Xử lý |
|---|---|---|
| A\* + admissible/consistent | Ch.4 **và** Ch.6 (dùng lại), Ch.11 (heuristic planning) | Ch.4 là nơi định nghĩa; các chương khác tham chiếu |
| CSP | Ch.5 **và** Ch.12 (scheduling dùng CSP) | Ch.5 định nghĩa; Ch.12 áp dụng |
| Minimax/alpha-beta | Ch.6 **và** Ch.17 (game theory) | Ch.6 là thuật toán; Ch.17 là lý thuyết trò chơi |
| Bayesian network | Ch.14 **và** Ch.15 (DBN), Ch.23 (PCFG) | Ch.14 định nghĩa |
| Utility theory | Ch.16 **và** Ch.17 | Ch.16 đơn giản; Ch.17 tuần tự |
| O() notation | Ch.3, 4, 6, 7, 14, 20 **và** Phụ lục A | Phụ lục A là nơi định nghĩa hình thức |
| BNF | Ch.7 (logic), Ch.8 (FOL), Ch.22 (English) **và** Phụ lục B | Phụ lục B là nơi định nghĩa hình thức |
| Inductive bias | Ch.18 **và** Ch.19 | hai góc nhìn (thống kê vs logic) |

## 5. Điểm `[KHÔNG RÕ]` (cần người dùng đối chiếu bản giấy)

| # | Nội dung | Vị trí |
|---|---|---|
| 1 | Năm xuất bản chính xác (2nd edition) | trang bản quyền không đọc được |
| 2 | Số mũ bị làm phẳng trong Hình 1.3 và bảng tra chess | Ch.1 |
| 3 | Nội dung các hình **không có lớp chữ** | nhiều chương |
| 4 | Công thức Gaussian / Bellman / EM / Kalman bị mất thân | Ch.14–20, App. A |
| 5 | Số "~… combinations for five objects" | Ch.9 |
| 6 | Ranh giới chính xác giữa Bibliography (tr.1016–1082) và Index (~1083–1112) | App. B |
| 7 | Văn phạm số học BNF bị OCR hỏng | App. B.1 |
| 8 | Các ma trận trung gian trong ví dụ Gauss–Jordan | App. A.2 |
| 9 | Tên chính xác của một số thuật toán parsing | Ch.22 |
| 10 | Toạ độ/kích thước trong các hình minh hoạ | nhiều chương |

## 6. Năng lực mà AI agent có thể rút ra (20 skill)

| # | Năng lực | Chương | Skill |
|---|---|---|---|
| 1 | Đặc tả PEAS + phân loại môi trường | 2 | `specify-ai-agent-task-environment` |
| 2 | Chọn chiến lược tìm kiếm | 3, 4 | `choose-search-strategy` |
| 3 | Giải CSP | 5 | `implement-csp-solver` |
| 4 | Cài Minimax/alpha-beta | 6 | `implement-adversarial-search` |
| 5 | Agent logic mệnh đề | 7 | `build-propositional-logic-agent` |
| 6 | Viết KB FOL | 8 | `write-first-order-knowledge-base` |
| 7 | Suy diễn FOL | 9 | `run-fol-inference` |
| 8 | Thiết kế ontology | 10 | `build-ontology-knowledge-base` |
| 9 | Planner cổ điển | 11 | `build-classical-planner` |
| 10 | Lập kế hoạch dưới bất định | 12 | `plan-under-uncertainty` |
| 11 | Viết mô hình xác suất + Bayes | 13 | `apply-probability-and-bayes` |
| 12 | Xây Bayesian network | 14, 15 | `build-bayesian-network` |
| 13 | Agent quyết định theo utility | 16 | `build-utility-based-decision-agent` |
| 14 | Giải MDP/POMDP | 17 | `solve-markov-decision-process` |
| 15 | Thiết kế thí nghiệm học có giám sát | 18, 19, 20 | `design-supervised-learning-experiment` |
| 16 | Huấn luyện agent RL | 21 | `train-rl-agent` |
| 17 | Pipeline NLP | 22, 23 | `build-nlp-pipeline` |
| 18 | Pipeline thị giác | 24 | `build-perception-pipeline` |
| 19 | Lập kế hoạch chuyển động robot | 25 | `design-robot-motion-planner` |
| 20 | Phân tích đạo đức / tuyên bố AI | 26, 27 | `analyze-ai-ethics` |
| — | Viết mã giả đúng chuẩn sách | App. B | `apply-aima-notation-guidelines` |

## 7. Quan sát về chất lượng nguồn

| Tiêu chí | Đánh giá |
|---|---|
| Tính đầy đủ kỹ thuật | **Rất cao** — kinh điển, phủ toàn bộ AI cổ điển |
| Tính chính xác | **Cao**; 2 mâu thuẫn niên đại nhỏ (M1, M2) |
| Trích dẫn | **Rất tốt**: 67 trang bibliography, mỗi chương có "Bibliographical and Historical Notes" |
| Tính cập nhật | **Cũ** (~2003): chưa có transformer, deep RL, LLM |
| Định dạng | PDF scan-có-text; nhiều hình ảnh; OCR lỗi đáng kể ở công thức và tên riêng |

## 8. Ghi chú về quy trình biên soạn

Nguồn này được xử lý **theo hai đợt** vì kích thước:

| Đợt | Chương | Cách làm | Kết quả |
|---|---|---|---|
| 1 | 0–13 | Nhóm 6 subagent, mỗi nhóm 2–4 chương | topic **44–104 KB/tệp** (rất chi tiết) |
| 2 | 14–29 | Mỗi chương một subagent, **giới hạn 1.200–1.800 từ** | topic **12–26 KB/tệp** (cô đọng) |
| 3 | skills 14–29 | Subagent chuyên skill | 20 skill |

**Hệ quả:** độ chi tiết **không đồng đều** giữa hai đợt — đã ghi rõ trong `index.md` §6. Đây là **đánh đổi có ý thức** để hoàn thành trong ngân sách, không phải bỏ sót mục (mọi Section map đều đủ).
