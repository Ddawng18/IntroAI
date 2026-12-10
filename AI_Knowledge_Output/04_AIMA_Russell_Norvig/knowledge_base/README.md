---
source: Stuart Russell, Peter Norvig — Artificial Intelligence: A Modern Approach, 2nd edition (PDF 1112 trang)
topics: [README, phạm vi, cách dùng, cấu trúc]
last_processed: 2026-12-09
---

# Knowledge Base — Artificial Intelligence: A Modern Approach (2nd edition)

## Mục tiêu (Goal)

Chuyển **1.112 trang** của *Artificial Intelligence: A Modern Approach* (Russell & Norvig, 2nd ed.) thành một knowledge base **tự đủ** bằng tiếng Anh (ngôn ngữ gốc): người đọc hoặc AI agent **không cần mở PDF** vẫn tra được khái niệm, thuật toán, công thức, độ phức tạp, số liệu của cả **27 chương + 2 phụ lục**.

## Phạm vi (Scope)

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Toàn bộ 27 chương + Phụ lục A + B.1–B.2 | **Bibliography** (67 trang) và **Index** (~10.000 mục) — toàn văn ở `raw/`, không chép vào topic |
| Mọi thuật toán có tên + mã giả + độ phức tạp | Nội dung **hình ảnh** không có lớp chữ (chỉ giữ caption + prose mô tả) |
| Mọi công thức, bảng so sánh, số liệu | Bài tập (chỉ liệt kê trong Section map, **không giải**) |
| Glossary (NEW TERM), facts, FAQ | Kiến thức **sau 2003** (sách xuất bản đầu thập niên 2000) |

## Cách dùng (How to use)

| Bạn cần | Đọc file |
|---|---|
| Agent, PEAS, môi trường | [`topics/02_intelligent_agents.md`](topics/02_intelligent_agents.md) |
| Chọn thuật toán tìm kiếm | [`topics/03`](topics/03_solving_problems_by_searching.md) + [`topics/04`](topics/04_informed_search.md) → skill `choose-search-strategy` |
| CSP | [`topics/05_constraint_satisfaction.md`](topics/05_constraint_satisfaction.md) → skill `implement-csp-solver` |
| Trò chơi đối kháng | [`topics/06_adversarial_search.md`](topics/06_adversarial_search.md) → skill `implement-adversarial-search` |
| Logic (mệnh đề → vị từ) | [`topics/07`](topics/07_logical_agents.md), [`08`](topics/08_first_order_logic.md), [`09`](topics/09_inference_fol.md) |
| Biểu diễn tri thức / ontology | [`topics/10_knowledge_representation.md`](topics/10_knowledge_representation.md) |
| Lập kế hoạch | [`topics/11`](topics/11_planning.md), [`12`](topics/12_planning_real_world.md) |
| Xác suất → Bayesian network → HMM | [`topics/13`](topics/13_uncertainty.md), [`14`](topics/14_probabilistic_reasoning.md), [`15`](topics/15_probabilistic_reasoning_over_time.md) |
| Quyết định (utility, MDP, POMDP) | [`topics/16`](topics/16_making_simple_decisions.md), [`17`](topics/17_making_complex_decisions.md) |
| Học (supervised, statistical, RL) | [`topics/18`](topics/18_learning_from_observations.md), [`20`](topics/20_statistical_learning.md), [`21`](topics/21_reinforcement_learning.md) |
| Ngôn ngữ & thị giác | [`topics/22`](topics/22_communication.md), [`23`](topics/23_probabilistic_language_processing.md), [`24`](topics/24_perception.md) |
| Robot | [`topics/25_robotics.md`](topics/25_robotics.md) |
| Đạo đức / tương lai AI | [`topics/26`](topics/26_philosophical_foundations.md), [`27`](topics/27_ai_present_and_future.md) |
| Ký pháp, O(), BNF | [`topics/28`](topics/28_appendix_a_math.md), [`29`](topics/29_appendix_b_notation.md) |
| Tra thuật ngữ / số liệu / Q&A | [`glossary.md`](glossary.md) · [`facts_and_data.md`](facts_and_data.md) · [`faq.md`](faq.md) |

## Cấu trúc (Structure)

```
knowledge_base/
├── README.md                    ← file này
├── _inventory.md                ← kiểm kê 1112 trang, 9 trang trắng, ánh xạ chunk→topic
├── _analysis_notes.md           ← phân tích, mâu thuẫn OCR, điểm mờ, năng lực rút ra
├── _verification_report.md      ← báo cáo kiểm tra độ đầy đủ
├── _skill_coverage.md           ← ánh xạ mọi mục sách → topic/skill
├── index.md                     ← mục lục 27 chương + phụ lục
├── glossary.md                  ← NEW TERM toàn sách (hợp nhất 6 nhóm + bổ sung)
├── facts_and_data.md            ← số liệu, năm, độ phức tạp (hợp nhất)
├── faq.md                       ← 60+ câu hỏi đáp suy ra từ sách
├── topics/                      ← 28 tệp (00–29, thiếu 27 nếu chưa xong)
├── _contrib/                    ← file đóng góp thô của từng nhóm biên soạn
└── raw/
    ├── book/aima2e.md           ← toàn văn 1112 trang (3,27 MB)
    ├── book/aima2e_p*-*.md      ← 19 chunk 60 trang
    └── book/chapters/*.md       ← 30 tệp theo ranh giới chương
```

## Quy ước (Conventions)

1. **Ngôn ngữ:** nội dung **tiếng Anh** (ngôn ngữ gốc); khung/ghi chú biên soạn bằng tiếng Việt.
2. **Trang:** mọi trích dẫn dùng **trang PDF**; **trang sách = trang PDF − 29** (offset kiểm chứng trên 437 trang).
3. **Truy vết:** mỗi topic có `## Bản đồ tiết mục (Section map)` liệt kê **mọi** mục con + trang.
4. **Không bịa:** chỗ sách không nói → `[KHÔNG RÕ: ...]`; công thức bị OCR mất → đánh dấu `[reconstructed]`.
5. **OCR:** lỗi ký tự được sửa theo ngữ cảnh và ghi chú khi ảnh hưởng nghĩa.

## Thống kê nguồn

| Đại lượng | Giá trị |
|---|---|
| Số tệp nguồn | **1** (PDF) |
| Số trang | **1.112** |
| Dung lượng PDF | 38.362.011 byte |
| Ký tự trích xuất | **3.265.249** |
| Trang gần như trống | **9** (bìa/phân cách) |
| Số chương | **27** + 2 phụ lục |
| Số bài tập (theo Preface) | **385** |
| Số mục Index (theo Preface) | **~10.000** |
| Số topic | **28** (00–29) |
| Số skill | **20** |
| Số trang Bibliography | **67** |

## Giới hạn đã biết (Known limits)

1. **Hình ảnh không có lớp chữ** → chỉ caption + prose được giữ; không suy diễn nội dung hình.
2. **Công thức bị OCR làm mất thân** ở một số chỗ (Gaussian, Bellman, EM, Kalman) → đánh dấu `[reconstructed]`, **không phải nguyên văn**.
3. **Bibliography + Index không chép toàn bộ** — quyết định có ghi nhận, toàn văn ở `raw/`.
4. **Bài tập không được giải** — chỉ liệt kê trong Section map.
5. **Chương 14–29 cô đọng hơn chương 1–13** (12–26 KB so với 44–104 KB/tệp) — đã ghi nhận trong `index.md` §6.
6. **Sách xuất bản ~2003**: không có transformer, deep RL hiện đại, LLM. Đây là **phạm vi nguồn**, không phải thiếu sót.
