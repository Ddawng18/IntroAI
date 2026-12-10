---
source: DPLL algorithm - Wikipedia.html (mục "The algorithm")
topics: [CNF, splitting rule, unit propagation, pure literal elimination, empty clause]
last_processed: 2026-12-09
---

# 02 — CNF-SAT, splitting rule, unit propagation và pure literal elimination

## Tóm tắt (Summary)

Thuật toán quay lui cơ bản chạy bằng cách **chọn một literal, gán trị chân lý cho nó, đơn giản hoá công thức, rồi đệ quy kiểm tra công thức đã đơn giản hoá có thoả mãn được không**; nếu có thì công thức gốc thoả mãn; nếu không thì lặp lại kiểm tra đệ quy với **giá trị chân lý ngược lại**. Đây là **splitting rule** (quy tắc phân đôi) — nó chia bài toán thành **hai bài toán con đơn giản hơn**.

Bước đơn giản hoá: **loại khỏi công thức mọi mệnh đề trở thành đúng** dưới phép gán, và **loại mọi literal trở thành sai** khỏi các mệnh đề còn lại.

DPLL cải tiến thuật toán quay lui bằng cách dùng **háo hức** (eager) hai quy tắc ở mỗi bước: **unit propagation** và **pure literal elimination**.

## Nội dung chi tiết (Detailed content)

### 2.1 Splitting rule (quy tắc phân đôi)

- Chọn một literal.
- Gán trị chân lý cho literal đó.
- Đơn giản hoá công thức.
- Đệ quy: kiểm tra công thức đã đơn giản hoá.
  - Nếu thoả mãn → công thức gốc thoả mãn.
  - Nếu không → lặp lại kiểm tra đệ quy với **giá trị ngược lại**.
- Vì chia bài toán thành hai bài toán con, quy tắc này được gọi là *splitting rule*.

### 2.2 Unit propagation (lan truyền đơn vị)

**Điều kiện kích hoạt:** có một **mệnh đề đơn vị** (unit clause) trong Φ, nghĩa là mệnh đề **chỉ chứa một literal chưa được gán** duy nhất.

**Lý do:** mệnh đề đó **chỉ có thể được thoả mãn** bằng cách gán giá trị cần thiết để literal đó đúng. Do vậy **không cần lựa chọn** gì cả.

**Hành động của unit propagation:**

1. **Loại bỏ mọi mệnh đề chứa literal của mệnh đề đơn vị** (vì các mệnh đề đó đã đúng).
2. **Loại bỏ phần bù (complement)** của literal đó khỏi **mọi mệnh đề chứa phần bù ấy** (vì literal bù đã sai).

**Hệ quả thực tiễn (nguyên văn):** "In practice, this often leads to deterministic cascades of units, thus avoiding a large part of the naive search space." — Trong thực tế, điều này thường dẫn tới **các thác đơn vị tất định** (deterministic cascades of units), nhờ đó tránh được phần lớn không gian tìm kiếm ngây thơ.

### 2.3 Pure literal elimination (loại bỏ literal thuần)

**Điều kiện kích hoạt:** một **biến mệnh đề** chỉ xuất hiện với **một cực** (one polarity) trong công thức. Khi đó biến được gọi là **thuần** (*pure*).

**Lý do:** một literal thuần **luôn có thể** được gán theo cách khiến mọi mệnh đề chứa nó trở thành đúng.

**Hành động:** gán literal thuần theo cách đó, khi ấy các mệnh đề chứa nó **không còn ràng buộc tìm kiếm nữa** và **có thể bị xoá**.

### 2.4 Phát hiện không thoả mãn / thoả mãn

| Tình huống | Phát hiện khi nào | Kết luận |
|---|---|---|
| **Không thoả mãn với một phép gán bộ phận** | khi **một mệnh đề trở thành rỗng**, nghĩa là mọi biến của nó đã được gán theo cách khiến các literal tương ứng sai | nhánh hiện tại thất bại |
| **Thoả mãn công thức** | khi **mọi biến đã được gán mà không sinh ra mệnh đề rỗng**, hoặc — trong các hiện thực hiện đại — **khi mọi mệnh đề đều đã được thoả mãn** | công thức thoả mãn |
| **Không thoả mãn toàn bộ công thức** | **chỉ phát hiện được sau khi tìm kiếm vét cạn** (exhaustive search) | công thức không thoả mãn |

### 2.5 Vì sao mệnh đề rỗng ⟹ không thoả mãn

Lập luận của nguồn:

- Nếu Φ **rỗng** (không chứa mệnh đề nào) → được thoả mãn bởi **mọi** phép gán, vì mọi mệnh đề của nó **đúng một cách hiển nhiên/rỗng** (vacuously true).
- Nếu Φ chứa **một mệnh đề rỗng** → mệnh đề đó **sai một cách hiển nhiên**, vì một **tuyển** (disjunction) cần **ít nhất một thành viên đúng** để toàn bộ đúng.
- Do đó, sự tồn tại của một mệnh đề rỗng suy ra rằng công thức — được đánh giá như một **hội** (conjunction) của mọi mệnh đề — **không thể** nhận giá trị đúng và **phải** không thoả mãn.

## Ví dụ / số liệu (Examples & data)

Nguồn không đưa ví dụ số cụ thể trong mục "The algorithm". Ví dụ trực quan duy nhất là chuỗi 11 hình trong mục "Visualization", xem [06_visualization-chronological-backtracking.md](06_visualization-chronological-backtracking.md).

Các giá trị hằng số xuất hiện trong mục này: không có.

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Sai lầm thường gặp:** chỉ xoá mệnh đề chứa literal đơn vị mà quên xoá **phần bù** của literal đó khỏi các mệnh đề còn lại → mất tính đầy đủ.
2. **Sai lầm thường gặp:** coi "mọi biến đã gán" là điều kiện thoả mãn duy nhất. Nguồn nêu rõ: hiện thực hiện đại có thể dừng sớm **khi mọi mệnh đề đều đã thoả mãn**, dù còn biến chưa gán. Hai tiêu chí này tương đương về kết luận nhưng khác về hiệu năng.
3. **Không được suy ra "không thoả mãn" từ một nhánh thất bại.** Không thoả mãn toàn cục chỉ được kết luận sau khi vét cạn.
4. Pure literal elimination là **tuỳ chọn về mặt lý thuyết** — nó không làm mất tính đầy đủ nếu bỏ, nhưng nguồn mô tả DPLL cổ điển **có** dùng nó ("eager use ... at each step").

## Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html` — mục *The algorithm*, các đoạn từ "The basic backtracking algorithm runs by..." tới "...must be unsatisfiable." (dòng 30–40 của bản chuyển đổi).
- Bản trích xuất thô: [`raw/wikipedia/dpll_algorithm_wikipedia.md`](../raw/wikipedia/dpll_algorithm_wikipedia.md).

## Chủ đề liên quan (Related)

- [03 — Mã giả DPLL](03_dpll-pseudocode.md)
- [05 — Hình thức hoá bằng 5 quy tắc](05_formalization-sequent-rules.md)
- [06 — Minh hoạ trực quan quá trình chạy](06_visualization-chronological-backtracking.md)
