---
source: AIMA 2nd edition (PDF 1112 trang)
topics: [skill set, README, danh sách kỹ năng]
last_processed: 2026-12-09
---

# Skill Set — Artificial Intelligence: A Modern Approach (2nd ed.)

Bộ **21 skill** mà một AI agent có thể thực thi dựa trên tri thức của nguồn 04.

## Danh sách theo nhóm

### Nhóm 1 — Nền tảng & tìm kiếm

| # | Skill | Làm được gì | Khi nào dùng |
|---|---|---|---|
| 1 | [`specify-ai-agent-task-environment`](specify-ai-agent-task-environment/SKILL.md) | Đặc tả PEAS + phân loại môi trường (7 chiều) + chọn kiến trúc agent | Bắt đầu thiết kế hệ AI; kiểm tra thiết kế hiện có |
| 2 | [`choose-search-strategy`](choose-search-strategy/SKILL.md) | Chọn BFS/UCS/DFS/DLS/IDS/bidirectional/Greedy/A\*/IDA\* + phân tích 4 tiêu chí | Có mô hình không gian trạng thái, cần chọn thuật toán |
| 3 | [`implement-csp-solver`](implement-csp-solver/SKILL.md) | Mô hình CSP + backtracking + FC/AC-3/MAC + MRV/degree/LCV | Lập lịch, phân công, Sudoku |
| 4 | [`implement-adversarial-search`](implement-adversarial-search/SKILL.md) | Minimax + alpha-beta + depth limit + expectiminimax | Game hai người đối kháng |

### Nhóm 2 — Logic & tri thức

| # | Skill | Làm được gì | Khi nào dùng |
|---|---|---|---|
| 5 | [`build-propositional-logic-agent`](build-propositional-logic-agent/SKILL.md) | Agent logic mệnh đề: KB, TT-ENTAILS, resolution, FC/BC | Bài toán quyết định được bằng logic mệnh đề |
| 6 | [`write-first-order-knowledge-base`](write-first-order-knowledge-base/SKILL.md) | Chuyển tri thức sang câu FOL đúng cú pháp, kiểm bằng model | Cần biểu diễn đối tượng/quan hệ/lượng từ |
| 7 | [`run-fol-inference`](run-fol-inference/SKILL.md) | Chạy unification + FC/BC/resolution trên KB FOL | Cần chứng minh kết luận từ KB FOL |
| 8 | [`build-ontology-knowledge-base`](build-ontology-knowledge-base/SKILL.md) | Thiết kế ontology: category, event, description logic, default reasoning | Cần mô hình hoá miền tri thức |

### Nhóm 3 — Lập kế hoạch

| # | Skill | Làm được gì | Khi nào dùng |
|---|---|---|---|
| 9 | [`build-classical-planner`](build-classical-planner/SKILL.md) | PDDL/STRIPS, state-space, partial-order (POP), kiểm tra causal link | Bài toán lập kế hoạch tất định |
| 10 | [`plan-under-uncertainty`](plan-under-uncertainty/SKILL.md) | Conditional/AND-OR, HTN, lịch & tài nguyên, multiagent | Hành động không tất định, quan sát một phần |

### Nhóm 4 — Xác suất & quyết định

| # | Skill | Làm được gì | Khi nào dùng |
|---|---|---|---|
| 11 | [`apply-probability-and-bayes`](apply-probability-and-bayes/SKILL.md) | Mô hình xác suất, xác suất có điều kiện, independence, Bayes' rule | Cần suy luận dưới bất định |
| 12 | [`build-bayesian-network`](build-bayesian-network/SKILL.md) | Topology + CPT, kiểm semantics, chọn suy diễn chính xác/xấp xỉ | Nhiều biến phụ thuộc nhau |
| 13 | [`build-utility-based-decision-agent`](build-utility-based-decision-agent/SKILL.md) | Utility, decision network, MEU, VPI, risk aversion | Cần quyết định một bước dưới bất định |
| 14 | [`solve-markov-decision-process`](solve-markov-decision-process/SKILL.md) | MDP tuple, value/policy iteration, POMDP belief state | Quyết định tuần tự |

### Nhóm 5 — Học

| # | Skill | Làm được gì | Khi nào dùng |
|---|---|---|---|
| 15 | [`design-supervised-learning-experiment`](design-supervised-learning-experiment/SKILL.md) | Chọn biểu diễn, độ đo, xử lý noise/overfitting, ensemble, inductive bias | Cần học từ dữ liệu có nhãn |
| 16 | [`train-rl-agent`](train-rl-agent/SKILL.md) | Passive (ADP/TD) vs active (Q-learning), exploration, generalization | Không có dữ liệu có nhãn, có phần thưởng |

### Nhóm 6 — Ngôn ngữ, thị giác, robot, đạo đức

| # | Skill | Làm được gì | Khi nào dùng |
|---|---|---|---|
| 17 | [`build-nlp-pipeline`](build-nlp-pipeline/SKILL.md) | BNF, parsing, semantic interpretation, n-gram/PCFG, IR/MT | Cần hiểu cấu trúc ngôn ngữ |
| 18 | [`build-perception-pipeline`](build-perception-pipeline/SKILL.md) | Tiền xử lý ảnh, stereo/motion/shading, object recognition, 3D | Robot cần "nhìn" |
| 19 | [`design-robot-motion-planner`](design-robot-motion-planner/SKILL.md) | C-space, cell decomposition, skeletonization, MDP/POMDP, kiến trúc | Robot cần di chuyển |
| 20 | [`analyze-ai-ethics`](analyze-ai-ethics/SKILL.md) | Weak/strong AI, 3 lập luận phản đối, ý thức, rủi ro | Đánh giá tuyên bố về AI |

### Nhóm 7 — Ký pháp

| # | Skill | Làm được gì | Khi nào dùng |
|---|---|---|---|
| 21 | [`apply-aima-notation-guidelines`](apply-aima-notation-guidelines/SKILL.md) | Chuyển mã giả AIMA sang code đúng 5 quy ước; viết pseudocode chuẩn sách | Cài đặt thuật toán từ sách |

## Chọn skill nào?

```text
Cần LÀM GÌ?
├── Thiết kế/đánh giá một hệ AI              → 1. specify-ai-agent-task-environment
├── Giải bài toán tìm kiếm                   → 2. choose-search-strategy
├── Gán giá trị có ràng buộc                 → 3. implement-csp-solver
├── AI chơi game                             → 4. implement-adversarial-search
├── Suy luận với logic mệnh đề               → 5. build-propositional-logic-agent
├── Biểu diễn tri thức có đối tượng/quan hệ  → 6. write-first-order-knowledge-base
├── Chứng minh từ KB FOL                     → 7. run-fol-inference
├── Mô hình hoá miền tri thức                → 8. build-ontology-knowledge-base
├── Lập kế hoạch tất định                    → 9. build-classical-planner
├── Lập kế hoạch có bất định/nhiều tác tử    → 10. plan-under-uncertainty
├── Suy luận xác suất cơ bản                 → 11. apply-probability-and-bayes
├── Nhiều biến phụ thuộc                     → 12. build-bayesian-network
├── Quyết định một bước                      → 13. build-utility-based-decision-agent
├── Quyết định tuần tự                       → 14. solve-markov-decision-process
├── Học từ dữ liệu có nhãn                   → 15. design-supervised-learning-experiment
├── Học từ phần thưởng                       → 16. train-rl-agent
├── Xử lý ngôn ngữ                           → 17. build-nlp-pipeline
├── Xử lý ảnh                                → 18. build-perception-pipeline
├── Robot di chuyển                          → 19. design-robot-motion-planner
├── Đánh giá đạo đức/tuyên bố AI             → 20. analyze-ai-ethics
└── Cài đặt thuật toán từ sách               → 21. apply-aima-notation-guidelines
```

## Điều kiện tiên quyết chung

| Điều kiện | Vì sao |
|---|---|
| Hiểu khái niệm **agent** và **môi trường** | mọi skill đều giả định một agent trong một môi trường |
| Biết **trang sách = trang PDF − 29** | để tra ngược nguồn |
| Biết sách xuất bản ~2003 | tránh kỳ vọng về deep learning hiện đại |

## Cảnh báo chung

1. **Sách ~2003**: không có transformer/LLM/deep RL. Các skill 15–17 dựa trên phương pháp **cổ điển** (decision tree, naive Bayes, SVM, n-gram, PCFG).
2. **Không skill nào bảo đảm tối ưu** trừ khi điều kiện của nó được kiểm tra (A\* cần admissible; Minimax cần 5 giả định; MDP cần mô hình đúng).
3. **Một số công thức bị OCR mất thân** — skill dùng dạng chuẩn và đánh dấu `[reconstructed]` / `[KHÔNG RÕ]`.
4. **Bài tập không có đáp án** trong sách.

## Ma trận phủ

Xem [`../knowledge_base/_skill_coverage.md`](../knowledge_base/_skill_coverage.md) — ánh xạ mọi mục của 27 chương + 2 phụ lục → topic và/hoặc skill.
