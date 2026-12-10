---
source: 05_Suy_luan_chac_chan.pdf (47 trang PDF), bài giảng CSC14003 · Chương 5 — Logic và suy luận (Suy luận chắc chắn)
topics: [logic mệnh đề, KB, entailment, inference, soundness, validity, CNF, resolution, forward chaining, backward chaining, Horn clause, SAT, DPLL, CDCL, FOL, skolemization, unification]
last_processed: 2026-12-09
---

# 08 — Suy luận chắc chắn (Logic và suy luận)

## Bản đồ tiết mục (Section map)

| Trang PDF | Tiết mục | Tóm tắt 1 dòng |
|---|---|---|
| 1 | Bìa | CHƯƠNG 5 — Logic và suy luận |
| 2 | Logic được dùng để làm gì? | 5 mục đích + 5 ứng dụng |
| 3 | (Phân cách) | Logic mệnh đề |
| 4 | Cơ sở tri thức (KB) | Facts + Rules |
| 5 | Hệ quả logic — Entailment | $KB \models \alpha$ |
| 6 | Suy luận — Inference | $KB \vdash \alpha$ |
| 7 | Các thành phần | Định nghĩa mệnh đề + bảng 6 phép toán |
| 8 | Bảng chân trị của các toán tử | 4 dòng × 7 cột; định nghĩa model |
| 9 | Các luật tương đương cần nhớ | 6 luật |
| 10 | Ví dụ chứng minh hệ quả logic bằng bảng chân trị | $KB=\{P\to Q, P\} \models Q$ |
| 11 | Một số khái niệm (1) | Tautology, Contradiction, Satisfiable, Unsatisfiable |
| 12 | Một số khái niệm (2) | Validity, Argument, Soundness |
| 13 | Ví dụ Sound (1) | Cá voi có xương sống |
| 14 | Ví dụ Valid nhưng Unsound (2) | Hành tinh bằng phô mai |
| 15 | Ví dụ Invalid nên Unsound (3) | Khẳng định hậu thức |
| 16 | Phương pháp kiểm tra hợp lệ 1–2 | Truth table; Natural Deduction |
| 17 | Phương pháp kiểm tra hợp lệ 3 | Phản chứng |
| 18 | Một số khái niệm (3) | Literal, Clause, Unit/Empty/Horn |
| 19 | Một số khái niệm (4) | CNF, DNF |
| 20 | Khử phép kéo theo | $P\to Q \equiv \neg P \vee Q$ + 4 lưu ý |
| 21 | Quy tắc suy diễn thường gặp | 5 quy tắc |
| 22 | Horn Clause và luật sinh (1) | 3 loại Horn |
| 23 | Horn Clause và luật sinh (2) | Production Rule |
| 24 | Suy diễn tiến — giới thiệu | Bottom-up, data-driven |
| 25 | Suy diễn tiến — 3 bước | Khởi tạo, So khớp, Dừng |
| 26 | Suy diễn tiến — VD1 | $A,B,E \to F$ qua 3 vòng |
| 27 | Suy diễn tiến — ưu/nhược | 2 ưu, 1 nhược |
| 28 | Suy diễn lùi — giới thiệu | Top-down, goal-driven |
| 29 | Suy diễn lùi — 3 bước | Kiểm tra trực tiếp, tìm luật, chứng minh mục tiêu con |
| 30 | Suy diễn lùi — VD2 | Truy ngược F → D,E → C → A,B |
| 31 | Suy diễn lùi — ưu/nhược | 2 ưu, 2 nhược |
| 32 | Suy diễn tiến vs Suy diễn lùi | Khi nào chọn cái nào |
| 33 | Chuyển về CNF — 4 bước | Khử kéo theo, đẩy phủ định, phân phối, rút gọn |
| 34 | Chuyển về CNF — ví dụ | $\neg(P\to Q)\vee(R\to P)$ → $P \vee \neg R$ |
| 35 | Resolution (1) | Quy tắc, resolvent |
| 36 | Resolution (2) | Unit, clause dài, empty clause, 3 bước chứng minh |
| 37 | Resolution — VD | $KB=\{P\to Q, Q\to R, P\} \models R$ |
| 38 | Bài toán SAT và SAT Solver (1) | SAT, 3 trạng thái, $2^n$ phép gán |
| 39 | SAT Solver — DPLL | Backtracking + Unit Propagation + Pure Literal |
| 40 | SAT Solver — ví dụ DPLL | $P=F, Q=T, R=T$ |
| 41 | SAT Solver — CDCL | Clause learning, ví dụ $\neg P \vee \neg Q$ |
| 42 | (Phân cách) | Logic vị từ bậc nhất (FOL) |
| 43 | FOL — giới thiệu | 6 thành phần |
| 44 | FOL — term, lượng từ, equality, unification | 6 mục |
| 45 | FOL — Resolution và chuyển Clause Form | 6 bước + Skolemization |
| 46 | Đọc và sử dụng hai lượng từ | $\forall$ vs $\exists$ |
| 47 | Tổng kết chương | 5 điểm |

## Tóm tắt (Summary)

Chương trình bày **logic như ngôn ngữ hình thức để mô tả tri thức và rút ra kết luận**. Nội dung: mục đích của logic; **cơ sở tri thức (KB)** gồm Facts và Rules; phân biệt **entailment** ($KB \models \alpha$, quan hệ ngữ nghĩa) và **inference** ($KB \vdash \alpha$, quá trình suy luận); bảng chân trị, luật tương đương, các khái niệm **tautology / contradiction / satisfiable / validity / soundness**; các phương pháp kiểm tra hợp lệ (bảng chân trị, suy diễn tự nhiên, phản chứng); **literal / clause / Horn clause / CNF / DNF**; **forward chaining** và **backward chaining**; **resolution**; **SAT và SAT solver** (DPLL, CDCL); và **logic vị từ bậc nhất (FOL)** với lượng từ, equality, skolemization, unification.

## Nội dung chi tiết (Detailed content)

### 8.1 Logic được dùng để làm gì? (trang 2)

| # | Mục đích |
|---|---|
| 1 | "**Biểu diễn phát biểu về thế giới** ở dạng **hình thức mà máy có thể xử lý**." |
| 2 | "**Kiểm tra một tập phát biểu có nhất quán hay không**." |
| 3 | "**Chứng minh một kết luận có theo sau những điều đã biết hay không**." |
| 4 | "**Giải thích từng bước** của quá trình suy luận." |

**Ứng dụng (5):** "hệ chuyên gia, lập kế hoạch, kiểm chứng chương trình và SAT".

### 8.2 Cơ sở tri thức — Knowledge Base (KB) (trang 4)

- "KB là **tập hợp các mệnh đề/công thức** biểu diễn những điều mà hệ thống đang **'biết'** hoặc **giả định là đúng** (hay là **tập các sự kiện và luật** mà hệ thống dùng để suy luận)."
- "Trong AI, KB thường gồm **hai loại thông tin chính**:"
  - "**Facts**: các sự kiện (ví dụ: **Trời mưa**)"
  - "**Rules**: các luật (ví dụ: **Trời mưa → đường ẩm ướt**)"

### 8.3 Hệ quả logic — Entailment (trang 5)

- "Ký hiệu: $\mathbf{KB \models \alpha}$ (đọc: **KB suy ra logic $\alpha$** hay **$\alpha$ là hệ quả logic của KB**)."
- "**Ý nghĩa**: nếu trong **mọi mô hình** mà KB đúng thì **$\alpha$ cũng đúng**."
- "**Ví dụ**: $KB = \{P \to Q,\ P\}$ thì $KB \models Q$ vì nếu cả $P \to Q$ và $P$ đều đúng thì $Q$ **bắt buộc phải đúng**."

### 8.4 Suy luận — Inference (trang 6)

- "Là **quá trình sử dụng các facts và rules** trong KB để **rút ra một kết luận mới**."
- "Ký hiệu: $\mathbf{KB \vdash \alpha}$ (đọc: **Từ KB, ta có thể suy luận/chứng minh được $\alpha$**)."
- "**Ý nghĩa**: có một **quy trình** hoặc **tập quy tắc suy luận** để **đi từ KB đến $\alpha$**."

**Tóm lại:**
- "**Entailment**: quan hệ **ngữ nghĩa**"
- "**Inference**: **quá trình suy luận**"

### 8.5 Các thành phần của logic mệnh đề (trang 7)

- "Một **mệnh đề** là một câu khẳng định nhận một trong hai giá trị gọi là **chân trị**: **True** hoặc **False**."
- "Các phép toán: $\neg, \wedge, \vee, \to, \leftrightarrow$."

| Tiếng Anh | Tên tiếng Việt | Ký hiệu |
|---|---|---|
| **Propositional variable / atomic proposition** | Biến mệnh đề | $P, Q$ |
| **Negation / NOT** | Phủ định | $\neg$ |
| **Conjunction / AND** | Hội | $\wedge$ |
| **Disjunction / OR** | Tuyển | $\vee$ |
| **Implication** | Kéo theo | $\to$ |
| **Biconditional / equivalence** | Tương đương | $\leftrightarrow$ |

> Bản trích xuất làm mất ký hiệu của **tương đương** ở cả trang 7 và trang 43 — ký hiệu đúng là $\leftrightarrow$. `[KHÔNG RÕ: ký hiệu bị mất trong lớp văn bản]`

### 8.6 Bảng chân trị của các toán tử (trang 8)

| $P$ | $Q$ | $\neg P$ | $P \wedge Q$ | $P \vee Q$ | $P \to Q$ | $P \leftrightarrow Q$ |
|---|---|---|---|---|---|---|
| T | T | F | T | T | T | **T** |
| T | F | F | F | T | **F** | **F** |
| F | T | T | F | T | T | **F** |
| F | F | T | F | F | T | **T** |

**Định nghĩa:** "Một **model** là một **cách gán giá trị True/False cho các biến mệnh đề**."

> Cột cuối ($P \leftrightarrow Q$) được tái tạo theo định nghĩa chuẩn — bản trích xuất chỉ còn tiêu đề "$P$ Q" và 4 giá trị `T F F T`, khớp với tương đương. `[KHÔNG RÕ: tiêu đề cột cuối bị mất ký hiệu]`

### 8.7 Các luật tương đương cần nhớ (trang 9)

"Những phép biến đổi này là **nền tảng** cho việc **chuyển công thức về dạng CNF** (Conjunctive Normal Form)."

| Tên luật | Biểu thức 1 | Biểu thức tương đương |
|---|---|---|
| **Loại bỏ $\to$** | $P \to Q$ | $\neg P \vee Q$ |
| **De Morgan 1** | $\neg(P \wedge Q)$ | $\neg P \vee \neg Q$ |
| **De Morgan 2** | $\neg(P \vee Q)$ | $\neg P \wedge \neg Q$ |
| **Phân phối** | $P \vee (Q \wedge R)$ | $(P \vee Q) \wedge (P \vee R)$ |
| **Phủ định kép** | $\neg\neg P$ | $P$ |
| **Phản đảo** | $P \to Q$ | $\neg Q \to \neg P$ |

### 8.8 Ví dụ: chứng minh hệ quả logic bằng bảng chân trị (trang 10)

**Yêu cầu:** "$KB = \{P \to Q, P\}$. Có đúng là $KB \models Q$ không?"
**Ý nghĩa:** "Trong **mọi mô hình** làm cho **toàn bộ KB đúng** thì **$Q$ cũng phải đúng**."

| $P$ | $Q$ | $P \to Q$ | KB đúng? | $Q$ |
|---|---|---|---|---|
| T | T | T | **T** | **T** |
| T | F | F | F | F |
| F | T | T | F | T |
| F | F | T | F | F |

**Ba bước:**
- "**Bước 1**: Lập bảng chân trị."
- "**Bước 2**: **Lọc những dòng (mô hình) mà toàn bộ KB đúng**. Chỉ còn mô hình $P=T, Q=T$."
- "**Bước 3**: **Xét $Q$ trên các mô hình được giữ lại**. Ta có $Q$ **đều đúng** nên $KB \models Q$."

> Lưu ý: bảng ở slide có thêm dòng `P=F, Q=F` với $P\to Q = T$ nhưng **KB không đúng** vì thiếu $P$. Chỉ dòng $P=T,Q=T$ giữ lại. ✔

### 8.9 Các khái niệm cơ bản (1) (trang 11)

| Khái niệm | Định nghĩa | Ví dụ |
|---|---|---|
| **Hằng đúng — Tautology** | "một mệnh đề phức hợp mà giá trị của nó **luôn luôn đúng trong mọi trường hợp**" | $P \vee \neg P$ |
| **Hằng sai — Contradiction** (mâu thuẫn logic) | "một mệnh đề phức hợp **luôn luôn nhận giá trị sai trong mọi trường hợp**" | $P \wedge \neg P$ |
| **Khả thoả — Satisfiable** | "có **ít nhất một** cách gán giá trị cho các biến để toàn bộ biểu thức **nhận giá trị đúng**" | $P \wedge Q$ (khi $P=T, Q=T$) |
| **Bất khả thoả — Unsatisfiable** | "**không tồn tại bất kỳ** cách gán giá trị nào cho các biến để toàn bộ biểu thức **nhận giá trị đúng**" | $P \wedge \neg P$ |

### 8.10 Các khái niệm cơ bản (2) (trang 12)

**Tính hợp lệ — Validity:** "là thuộc tính của một **lập luận** (argument) mà ở đó **kết luận chắc chắn đúng nếu tất cả các tiền đề đều đúng**. Một lập luận có tính chất này được gọi là **lập luận hợp lệ** (Valid argument)."

**Cấu trúc lập luận:** "Một lập luận bao gồm các **tiền đề** $P_1, P_2, \dots, P_n$ và một **kết luận** $C$. Lập luận đạt chuẩn validity khi phép kéo theo sau đây là **một hằng đúng**:"

$$P_1 \wedge P_2 \wedge \dots \wedge P_n \longrightarrow C$$

**Tính đúng đắn — Soundness:** "là **tiêu chuẩn đánh giá cao nhất và toàn diện nhất** đối với một **lập luận suy diễn** (deductive argument) trong logic. Một lập luận được gọi là **đúng đắn (sound)** khi và chỉ khi nó thoả mãn **đồng thời hai điều kiện**:"

1. "**Lập luận đó phải hợp lệ (Valid)**: Cấu trúc logic chuẩn xác, **không thể có việc tất cả tiền đề đều đúng mà kết luận lại sai**."
2. "**Tất cả các tiền đề đều phải đúng trong thực tế**: Mọi thông tin đưa ra làm cơ sở lập luận đều **phù hợp với sự thật khách quan**."

### 8.11 Ba ví dụ phân biệt Sound / Unsound (trang 13–15)

**Trường hợp 1 — Sound (hợp lệ + tiền đề đúng):**

| Thành phần | Nội dung |
|---|---|
| Tiền đề 1 | "Tất cả các loài động vật có vú đều là động vật có xương sống." (**Đúng thực tế**) |
| Tiền đề 2 | "Cá voi là một loài động vật có vú." (**Đúng thực tế**) |
| Kết luận | "Vậy cá voi là động vật có xương sống." |
| Đánh giá | "Cấu trúc suy luận **hoàn toàn chặt chẽ** (Valid) và **cả hai tiền đề đều đúng sự thật** (True). Do đó **Sound** và kết luận **chắc chắn đúng**." |

**Trường hợp 2 — Valid nhưng Unsound (hợp lệ + tiền đề sai):**

| Thành phần | Nội dung |
|---|---|
| Tiền đề 1 | "Tất cả các hành tinh trong Hệ Mặt Trời đều làm bằng phô mai." (**Sai thực tế**) |
| Tiền đề 2 | "Sao Hoả là một hành tinh trong Hệ Mặt Trời." (**Đúng thực tế**) |
| Kết luận | "Vậy Sao Hoả được làm bằng phô mai." |
| Đánh giá | "Cấu trúc suy luận **chuẩn** (Valid) nhưng **vi phạm điều kiện thứ hai** vì **Tiền đề 1 sai**. Do đó **Unsound**." |

**Trường hợp 3 — Invalid nên Unsound (tiền đề đúng, kết luận đúng, nhưng cấu trúc sai):**

| Thành phần | Nội dung |
|---|---|
| Tiền đề 1 | "Nếu trời mưa thì đường ướt." (**Đúng thực tế**) |
| Tiền đề 2 | "Đường đang ướt." (**Giả sử** đúng thực tế) |
| Kết luận | "Vậy trời đang mưa." (**Giả sử** đúng thực tế) |
| Đánh giá | "Dù cả tiền đề và kết luận đều **vô tình đúng** nhưng **cấu trúc suy luận bị lỗi nguỵ biện khẳng định hậu thức** (vì đường ướt có thể do **xe rửa đường**). Vì **không hợp lệ** nên **Unsound**." |

### 8.12 Phương pháp kiểm tra mệnh đề hợp lệ (trang 16–17)

**Phương pháp 1 — Bảng chân lý (Truth Table):**

1. "**Lập bảng liệt kê mọi trường hợp** Đúng/Sai của các biến mệnh đề."
2. "Tìm các dòng mà tại đó **tất cả các cột tiền đề đều Đúng**."
3. "Kiểm tra **cột kết luận** ở các dòng đó: **Nếu tất cả đều Đúng** thì lập luận **hợp lệ**. **Nếu có ít nhất một dòng kết luận Sai** thì lập luận **không hợp lệ**."

**Phương pháp 2 — Suy diễn tự nhiên (Natural Deduction):**

- "Sử dụng các **quy tắc suy luận hợp lệ cơ bản đã được chứng minh sẵn** (như **Modus Ponens, Modus Tollens, Tam đoạn luận giả định, Luật De Morgan**...) để **biến đổi từng bước** từ các tiền đề cho đến khi **thu được kết luận**."

**Phương pháp 3 — Phản chứng (Indirect Truth Table / Reductio ad Absurdum):**

1. "**Giả sử lập luận không hợp lệ**, **ép cho tất cả tiền đề đều Đúng** và **kết luận là Sai**."
2. "Từ giả định đó, **suy ngược lại giá trị Đúng/Sai** của từng biến mệnh đề thành phần."
3. "Nếu việc gán giá trị này **dẫn đến mâu thuẫn** thì lập luận **hợp lệ**."
4. "Nếu tìm được **một bộ giá trị nhất quán không mâu thuẫn** → **Tìm thấy phản ví dụ** thì lập luận **không hợp lệ**."

### 8.13 Literal, Clause và các loại Clause đặc biệt (trang 18)

| Khái niệm | Định nghĩa |
|---|---|
| **Literal** | "là một **biến mệnh đề** hoặc **phủ định của biến đó**. VD: $P, \neg Q, R$" |
| **Mệnh đề tuyển — Clause** | "là một **công thức logic cơ bản** được tạo thành từ **phép tuyển** (hoặc) của **một hoặc nhiều literal**" |
| **Unit Clause** (mệnh đề đơn vị) | "Là clause **chỉ chứa duy nhất một literal**" |
| **Empty Clause** (mệnh đề rỗng) | "Là clause **không chứa bất kỳ literal nào**, thường ký hiệu là $\bot$ hoặc $\square$. Mệnh đề rỗng **luôn có giá trị chân lý là Sai** → đóng vai trò **cốt lõi để phát hiện mâu thuẫn** trong các thuật toán chứng minh tự động" |
| **Horn Clause** (mệnh đề Horn) | "Là clause chứa **tối đa một literal khẳng định** (không có dấu phủ định). Loại clause này **rất quan trọng trong lập trình logic** (như **Prolog**) và **cơ sở dữ liệu**" |

### 8.14 CNF và DNF (trang 19)

**Dạng chuẩn hội — Conjunctive Normal Form (CNF):**

- "là một **dạng biểu diễn tiêu chuẩn** của một công thức logic mệnh đề, trong đó **toàn bộ công thức** được viết dưới dạng **phép hội (and)** của **một hoặc nhiều mệnh đề tuyển (clause)**."
- Dạng tổng quát: $\mathbf{C_1 \wedge C_2 \wedge \dots \wedge C_n}$ ($C_i$ là một clause).
- Ví dụ: $(P \vee Q) \wedge (\neg P \vee R) \wedge (Q \vee \neg R)$.
- "**Mọi công thức logic mệnh đề bất kỳ đều có thể biến đổi về dạng CNF tương đương về mặt logic**."

**Dạng chuẩn tuyển — Disjunctive Normal Form (DNF):**

- "là dạng biểu diễn tiêu chuẩn ... trong đó toàn bộ công thức được viết dưới dạng **phép tuyển (or)** của một hoặc nhiều **mệnh đề hội**."
- Dạng tổng quát: $\mathbf{T_1 \vee T_2 \vee \dots \vee T_n}$ ($T_i$ là các literal nối nhau bởi phép hội).
- Ví dụ: $(P \wedge Q) \vee (\neg P \wedge R)$.

> Bản trích xuất làm mất ngoặc: ví dụ CNF in thành "$P \vee Q \wedge \neg P \vee R \wedge Q \vee \neg R$" — ngoặc được phục hồi theo định nghĩa CNF. `[KHÔNG RÕ: ngoặc bị mất khi trích xuất]`

### 8.15 Khử phép kéo theo — Implication Elimination (trang 20)

- "Là một **quy tắc tương đương logic** dùng để biến đổi một mệnh đề chứa dấu suy ra ($\to$) thành một biểu thức chỉ sử dụng **phép phủ định và phép tuyển**."
- "Cho hai mệnh đề $P$ và $Q$ bất kỳ, ta luôn có tương đương logic: $\mathbf{P \to Q \equiv \neg P \vee Q}$."

**Bốn lưu ý:**

1. "**$P$ đúng, $Q$ sai** là **tình huống duy nhất** làm $P \to Q$ **sai**."
2. "**$P$ sai** thì $P \to Q$ **được xem là đúng** theo ngữ nghĩa chân trị."
3. "**Không được suy ngược từ $Q$ để kết luận $P$** (**affirming the consequent**)."
4. "**Không được từ $\neg P$ để kết luận $\neg Q$** (**denying the antecedent**)."

### 8.16 Quy tắc suy diễn thường gặp (trang 21)

| # | Tên | Dạng |
|---|---|---|
| 1 | **Modus Ponens** | "$P$, $P \to Q$ **suy ra** $Q$" |
| 2 | **Modus Tollens** | "$\neg Q$, $P \to Q$ **suy ra** $\neg P$" |
| 3 | **AND Introduction** | "$P$, $Q$ **suy ra** $P \wedge Q$" |
| 4 | **AND Elimination** | "$P \wedge Q$ **suy ra** $P$ (hoặc $Q$)" |
| 5 | **Resolution** | "$(A \vee B)$ và $(\neg B \vee C)$ **suy ra** $(A \vee C)$" |

### 8.17 Horn Clause và luật sinh (trang 22–23)

**Chuyển đổi (nguyên văn):** "$\neg P \vee \neg Q \vee R \equiv P \wedge Q \to R$."

"Do đó **Horn Clause thường được viết dưới dạng**: $\mathbf{P_1 \wedge P_2 \wedge \dots \wedge P_n \to Q}$."

→ "Nếu $P_1, P_2, \dots, P_n$ **đều đúng** thì **$Q$ đúng**."

**Ba loại Horn Clause quan trọng:**

| Loại | Định nghĩa |
|---|---|
| **Fact** | "Chỉ có **một literal dương** (khẳng định)" |
| **Rule / Definite Clause** | "Có **đúng một literal dương** và **một hoặc nhiều literal âm**" |
| **Goal Clause** | "**Không có literal dương**" |

**Luật sinh — Production Rule:** "là cách biểu diễn tri thức dưới dạng: **IF condition THEN action/conclusion** hay **condition (Antecedent) $\longrightarrow$ conclusion (Consequent)**."

- "**Mối liên hệ**: Horn Clause **có thể chuyển thành luật sinh**."
- "VD: $\neg P \vee \neg Q \vee R$ chuyển thành $P \wedge Q \to R$ (luật sinh '**IF P AND Q THEN R**')."

### 8.18 Suy diễn tiến — Forward Chaining (trang 24–27)

**Định nghĩa:** "Là một thuật toán suy luận logic hoạt động theo hướng **từ dưới lên (bottom-up)** hay **hướng dữ liệu (data-driven)**."

- "Bắt đầu từ **tập hợp các sự kiện (facts) đã biết**, sau đó **áp dụng liên tục các luật suy diễn (rules)** để rút ra các **sự kiện mới** cho đến khi **đạt được mục tiêu (goal)** cần chứng minh **hoặc không thể suy ra thêm điều gì mới**."
- "Là một trong **hai phương pháp suy diễn kinh điển** của AI và **Hệ chuyên gia** (Expert Systems), hoạt động trên **các mệnh đề Horn** (Horn Clauses)."

**Ba bước:**

| Bước | Tên | Nội dung |
|---|---|---|
| 1 | **Khởi tạo** | "Nạp **tất cả các sự kiện ban đầu** đã biết vào KB." |
| 2 | **So khớp và Kích hoạt** | "Quét qua các luật có dạng $A_1 \wedge A_2 \wedge \dots \wedge A_n \to B$. Nếu **tất cả các vế trái đều đã có mặt trong KB** thì luật đó **được kích hoạt** và **vế phải được thêm vào KB** như một sự kiện mới." |
| 3 | **Dừng** | "Lặp lại Bước 2 cho đến khi **sự kiện mục tiêu (Query) xuất hiện trong KB** (thành công) **hoặc không còn luật nào có thể kích hoạt thêm nữa** (thất bại)." |

**Ví dụ VD1:**

| Thành phần | Nội dung |
|---|---|
| **Tập luật** | "Luật 1: $A \wedge B \to C$; Luật 2: $C \to D$; Luật 3: $D \wedge E \to F$" |
| **Tập sự kiện (Facts)** | "$A, B, E$" |
| **Mục tiêu (Goal)** | "$F$" |

**Chạy:**

| Vòng | KB trước | Luật kích hoạt | KB sau |
|---|---|---|---|
| 1 | $\{A, B, E\}$ | Luật 1 ("$A$ và $B$ đều xuất hiện trong KB") | $\{A, B, E, \mathbf{C}\}$ |
| 2 | $\{A, B, E, C\}$ | Luật 2 ("$C$ xuất hiện trong KB") | $\{A, B, E, C, \mathbf{D}\}$ |
| 3 | $\{A, B, E, C, D\}$ | Luật 3 ("$D$ và $E$ đều xuất hiện trong KB") | $\{A, B, E, C, D, \mathbf{F}\}$ |

**Kết thúc:** "Mục tiêu $F$ đã xuất hiện → **Kết luận $F$ là đúng**."

**Ưu điểm (2):**
1. "**Tự nhiên và toàn diện**: Rất phù hợp khi có sẵn **nhiều dữ liệu đầu vào** và muốn **khám phá tất cả các hệ quả** có thể xảy ra từ dữ liệu đó."
2. "**Hoạt động tốt trong môi trường thời gian thực**: Khi có một **cảm biến hoặc sự kiện mới** xuất hiện, hệ thống **tự động đẩy suy luận đi tiếp**."

**Nhược điểm (1):** "**Dễ bị lan man (Tốn tài nguyên)**: Thuật toán có xu hướng **suy ra rất nhiều sự kiện trung gian không hề liên quan** đến mục tiêu cuối cùng cần chứng minh, gây **tốn bộ nhớ và thời gian tính toán**."

### 8.19 Suy diễn lùi — Backward Chaining (trang 28–31)

**Định nghĩa:** "Là một thuật toán suy luận logic hoạt động theo hướng **từ trên xuống (top-down)** hay **hướng mục tiêu (goal-driven)**."

- "Bắt đầu từ **mục tiêu (goal) cần chứng minh**, sau đó **truy ngược lại các luật suy diễn (rules)** để tìm ra những **tiền đề (sub-goals)** cần thiết và **tiếp tục lặp lại** cho đến khi **tất cả các tiền đề đó đều khớp với tập hợp sự kiện (facts) đã biết**."
- "Đây là **cơ chế suy luận cốt lõi** của ngôn ngữ lập trình logic **Prolog** và các **hệ thống chẩn đoán**."

**Ba bước:**

| Bước | Tên | Nội dung |
|---|---|---|
| 1 | **Kiểm tra trực tiếp** | "Xem **mục tiêu (Query)** cần chứng minh **đã có sẵn trong tập sự kiện** chưa. Nếu có rồi thì **kết luận đúng ngay lập tức**." |
| 2 | **Tìm luật kết luận ra mục tiêu** | "Nếu chưa có, **tìm tất cả các luật trong KB có vế phải trùng với mục tiêu** đang xét." |
| 3 | **Chứng minh các mục tiêu con** | "Lấy **toàn bộ các tiền đề ở vế trái** của luật vừa tìm được làm **các mục tiêu con (sub-goals)** mới và **gọi đệ quy** lại từ Bước 1 cho từng mục tiêu con đó. Nếu **chứng minh được tất cả mục tiêu con** của một luật thì **mục tiêu ban đầu là đúng**. Nếu **thử mọi nhánh đều thất bại** thì **mục tiêu là sai**." |

**Ví dụ VD2 (cùng KB như VD1):**

| Bước | Xét | Kết quả |
|---|---|---|
| 1 | Mục tiêu $F$ | "Kiểm tra tập sự kiện $\{A, B, E\}$: **chưa có $F$** → Tìm luật có kết luận là $F$: **Luật 3** → Chọn 2 mục tiêu con mới là $D$ và $E$" |
| 2 | Mục tiêu con $E$ | "$E$ **đã có sẵn** trong tập sự kiện nên **$E$ đúng**" |
| 3 | Mục tiêu con $D$ | "Chưa có trong tập sự kiện → Tìm luật kết luận ra $D$: **Luật 2** → Chọn mục tiêu con mới là $C$" |
| 4 | Mục tiêu con $C$ | "Chưa có → Tìm luật kết luận ra $C$: **Luật 1** → Chọn 2 mục tiêu con mới là $A$ và $B$" |
| 5 | $A$ và $B$ | "Cả 2 đều **đã có sẵn** trong tập sự kiện nên **$A, B$ đều đúng**" |
| 6 | Tổng hợp ngược | "Vì $A, B$ đúng → $C$ đúng → $D$ đúng. Kết hợp với $E$ đã đúng → **$F$ đúng**" |

**Ưu điểm (2):**
1. "**Tập trung cao độ (Tránh lan man)**: Chỉ kiểm tra và suy diễn **đúng những luật liên quan trực tiếp đến mục tiêu** đang hỏi, **bỏ qua hoàn toàn hàng ngàn luật thừa thãi** khác trong hệ thống."
2. "**Tiết kiệm tài nguyên**: Rất **nhanh khi KB cực kỳ lớn** nhưng **câu hỏi chỉ nhắm vào một vấn đề cụ thể**."

**Nhược điểm (2):**
1. "**Có thể lặp vô hạn**: Nếu **tập luật chứa vòng** thì thuật toán tìm kiếm theo chiều sâu (DFS) có thể **bị kẹt nếu không có cơ chế đánh dấu các mục tiêu đã viếng**."
2. "**Không phù hợp khi chưa rõ mục tiêu**: **Không thể dùng để 'khám phá'** xem từ dữ liệu hiện tại có thể rút ra những thông tin mới mẻ nào."

### 8.20 Suy diễn tiến vs Suy diễn lùi (trang 32)

| Chọn | Khi nào |
|---|---|
| **Forward Chaining** | "**thu thập dữ liệu từ môi trường** (như cảm biến, giao dịch ngân hàng) và muốn hệ thống **tự động phát hiện mọi tình huống bất thường** hoặc **đưa ra cảnh báo mới**" |
| **Backward Chaining** | "**đã có sẵn một giả thuyết cần kiểm chứng** (VD: '**Bệnh nhân này có bị cúm không?**' hoặc '**Khách hàng này có đủ điều kiện vay vốn không?**')" |

### 8.21 Chuyển đổi mệnh đề về dạng CNF (trang 33)

**Bước 1 — Khử các phép kéo theo $\to$ và tương đương:**

- "Thay $A \leftrightarrow B$ bằng $(A \to B) \wedge (B \to A)$."
- "Thay $A \to B$ bằng $\neg A \vee B$."

**Bước 2 — Đẩy dấu phủ định vào sát các biến mệnh đề:**

- "Sử dụng **Luật De Morgan**: $\neg(P \wedge Q) \equiv \neg P \vee \neg Q$; $\neg(P \vee Q) \equiv \neg P \wedge \neg Q$."
- "Khử phủ định kép: $\neg\neg P \equiv P$."
- "→ Kết quả bước này được gọi là **Dạng chuẩn phủ định (NNF)**."

**Bước 3 — Áp dụng luật phân phối để đưa $\wedge$ ra ngoài, $\vee$ vào trong:**

- "$P \vee (Q \wedge R) \equiv (P \vee Q) \wedge (P \vee R)$"
- "$(P \wedge Q) \vee R \equiv (P \vee R) \wedge (Q \vee R)$"
- "→ **Lặp lại** cho đến khi **không còn phép $\wedge$ nào nằm bên trong phép $\vee$**."

**Bước 4 — Rút gọn (tuỳ chọn nhưng nên làm):**

- "**Loại bỏ các literal trùng lặp** trong cùng một clause ($P \vee P \equiv P$)."
- "**Loại bỏ các clause hằng đúng** chứa cả biến và phủ định của nó ($P \vee \neg P \vee Q \equiv True$)."

### 8.22 Ví dụ chuyển CNF (trang 34)

**Đề bài:** "Biến đổi công thức sau sang CNF: $\neg(P \to Q) \vee (R \to P)$ (1)."

| Bước | Nội dung | Kết quả |
|---|---|---|
| **B1 — Khử kéo theo** | "$P \to Q \equiv \neg P \vee Q$ và $R \to P \equiv \neg R \vee P$, thay vào (1)" | (2): $\neg(\neg P \vee Q) \vee (\neg R \vee P)$ |
| **B2 — Đẩy phủ định vào trong** | "Dùng De Morgan cho $\neg(\neg P \vee Q)$ được $\neg\neg P \wedge \neg Q$, theo phủ định kép $\neg\neg P \equiv P$ nên $\neg(\neg P \vee Q) \equiv P \wedge \neg Q$" | (3): $(P \wedge \neg Q) \vee (\neg R \vee P)$ |
| **B3 — Phân phối** | "Đưa $\wedge$ ra ngoài, $\vee$ vào trong" | (5): $(P \vee \neg R \vee P) \wedge (\neg Q \vee \neg R \vee P)$ |
| **B4 — Rút gọn** | "Với $(P \vee \neg R \vee P)$, do $P \vee P \equiv P$ nên thành $P \vee \neg R$" | (6): $(P \vee \neg R) \wedge (\neg Q \vee \neg R \vee P)$ |
| **Rút gọn tiếp** | "clause $P \vee \neg R$ **bao hàm** clause $\neg Q \vee \neg R \vee P$" | **$P \vee \neg R$** |

**Kết luận:** "CNF sau khi rút gọn là: $\mathbf{P \vee \neg R}$."

> **Kiểm tra độc lập** (người biên soạn): $\neg(P\to Q)$ = $P \wedge \neg Q$; $R \to P$ = $\neg R \vee P$. Vậy công thức = $(P \wedge \neg Q) \vee (\neg R \vee P)$ = $(P \vee \neg R \vee P) \wedge (\neg Q \vee \neg R \vee P)$ = $(P \vee \neg R) \wedge (P \vee \neg Q \vee \neg R)$. Clause đầu **bao hàm** clause sau (vì $P \vee \neg R$ đúng thì clause sau đúng) → CNF tối giản = $P \vee \neg R$ ✔.

### 8.23 Resolution (trang 35–37)

**Định nghĩa:** "Là một **quy tắc suy luận rất quan trọng** trong logic mệnh đề, đặc biệt khi làm việc với **CNF** và **chứng minh bằng phản chứng**."

**Ý tưởng:** "Nếu **hai clause chứa một cặp literal đối ngẫu $P$ và $\neg P$**, ta có thể **loại cặp đó** và **hợp nhất phần còn lại** để tạo ra một **clause mới**."

**Dạng tổng quát:** "Cho hai clause $P \vee A$ và $\neg P \vee B$ thì suy ra $\mathbf{A \vee B}$."

$$\frac{P \vee A, \quad \neg P \vee B}{A \vee B}$$

"$A \vee B$ được gọi là **resolvent**."

**Ba trường hợp đặc biệt:**

| Trường hợp | Clause 1 | Clause 2 | Kết quả |
|---|---|---|---|
| **Với unit clause** | $P$ | $\neg P \vee Q$ | $\mathbf{Q}$ |
| **Với clause dài hơn** | $P \vee Q \vee R$ | $\neg P \vee S \vee T$ | $Q \vee R \vee S \vee T$ |
| **Empty clause** | $P$ | $\neg P$ | "$\square$ hoặc $\bot$, nghĩa là **Sai**" |

**Ba bước chứng minh bằng Resolution:**
1. "**Chuyển KB sang CNF**"
2. "**Phủ định kết luận**"
3. "**Resolution**"

**Ví dụ:** "Cho $KB = \{P \to Q,\ Q \to R,\ P\}$. Cần chứng minh $R$."

| # | Clause | Nguồn |
|---|---|---|
| (1) | $\neg P \vee Q$ | $P \to Q$ |
| (2) | $\neg Q \vee R$ | $Q \to R$ |
| (3) | $P$ | $P$ |
| (4) | $\neg R$ | **Phủ định kết luận** |

**Proof:**

| Bước | Resolution | Kết quả |
|---|---|---|
| 1 | "Từ (1) và (3)" | $Q$ (5) |
| 2 | "Từ (2) và (5)" | $R$ (6) |
| 3 | "Từ (4) và (6)" | $\square$ (**mâu thuẫn**) |

**Kết luận:** "Vậy $KB \models R$."

### 8.24 Bài toán SAT và SAT Solver (trang 38–41)

**SAT:** "là bài toán **xác định xem một công thức logic mệnh đề có tồn tại ít nhất một phép gán True/False** cho các biến sao cho **toàn bộ công thức đúng** hay không."

- "SAT thường được biểu diễn dưới dạng **CNF**. VD: $(P \vee Q) \wedge (\neg P \vee R) \wedge (\neg Q \vee R)$."
- "SAT cần **tìm một phép gán $P, Q, R$** sao cho **tất cả các clause đều đúng**."

**Ba trạng thái:**

| Trạng thái | Định nghĩa |
|---|---|
| **Satisfiable** | "**tồn tại ít nhất một model** làm công thức đúng" |
| **Unsatisfiable** | "**không có model nào** làm công thức đúng" |
| **Valid/Tautology** | "**mọi model** đều làm công thức đúng" |

**SAT Solver:** "là **chương trình hoặc thuật toán tự động** tìm câu trả lời cho bài toán SAT."

**Độ lớn:** "Nếu có $n$ biến mệnh đề thì có $\mathbf{2^n}$ **phép gán**."

**DPLL:** "là thuật toán **kết hợp: Backtracking, Unit Propagation và Pure Literal Elimination**."

| Thành phần | Nội dung |
|---|---|
| **Unit Propagation** | "Nếu có clause $P$ thì **bắt buộc $P = True$**." |
| **Pure Literal** | "Nếu một biến **chỉ xuất hiện với một cực tính** thì **có thể chọn $P = True$**." |
| **Branching** | "Nếu **không còn suy luận trực tiếp được**, DPLL **chọn một biến $P$** và **thử gán $P = True$**. Nếu **dẫn tới mâu thuẫn** thì **backtrack** và **thử $P = False$**." |

**Ví dụ DPLL:** Xét $(P \vee Q) \wedge (\neg P) \wedge (\neg Q \vee R)$.

| Gán | Clause |
|---|---|
| $P = False$ | $\neg P$ ✔ |
| $Q = True$ | $(P \vee Q) \to Q$ ✔ |
| $R = True$ | $(\neg Q \vee R) \to R$ ✔ |

**Kết luận:** "$P = False$, $Q = True$, $R = True$ là **một nghiệm**."

> Kiểm tra: $P=F, Q=T$ → $(P \vee Q) = T$ ✔; $\neg P = T$ ✔; $\neg Q \vee R = F \vee T = T$ ✔.

**CDCL:** "**Conflict-Driven Clause Learning** — phát triển từ DPLL nhưng thêm các kỹ thuật rất mạnh như **conflict analysis, clause learning, non-chronological backtracking, variable selection heuristics, restart strategies**…"

**Ý tưởng:** "Khi gặp mâu thuẫn, solver **không chỉ backtrack** mà còn **'học' một clause mới** để **tránh lặp lại cùng sai lầm**."

**Ví dụ Clause Learning:** "Giả sử solver phát hiện $P = True, Q = True$ **luôn dẫn tới mâu thuẫn**. Nó có thể **học clause $\neg P \vee \neg Q$** ($P$ và $Q$ **không thể đồng thời True**) → **giảm kích thước không gian tìm kiếm**."

### 8.25 Logic vị từ bậc nhất — FOL (trang 43)

- "Là một **hệ logic mạnh hơn logic mệnh đề** vì nó **không chỉ biểu diễn một mệnh đề đúng/sai**, mà còn biểu diễn được **đối tượng, thuộc tính của đối tượng, quan hệ giữa các đối tượng và lượng từ**."

**Sáu thành phần:**

| # | Thành phần | Định nghĩa |
|---|---|---|
| 1 | **Hằng — Constant** | "Đại diện cho một **đối tượng cụ thể**." |
| 2 | **Biến — Variable** | "Đại diện cho một **đối tượng chưa xác định**." |
| 3 | **Vị từ — Predicate** | "biểu diễn **thuộc tính của một đối tượng** hoặc **quan hệ giữa nhiều đối tượng**. Số lượng đối số của vị từ gọi là **arity** (số ngôi). **Predicate trả về True/False**." |
| 4 | **Hàm — Function** | "ánh xạ **một hoặc nhiều đối tượng** thành **một đối tượng khác**. **Function trả về một object**." |
| 5 | **Lượng từ — Quantifier** | "$\forall, \exists$. **Thứ tự của lượng từ quyết định ý nghĩa của câu**." |
| 6 | **Các liên kết logic** | "$\neg, \wedge, \vee, \to, \leftrightarrow$" |

### 8.26 FOL — term, lượng từ, equality, unification (trang 44)

| Khái niệm | Nội dung |
|---|---|
| **Term** | "là biểu thức dùng để **chỉ một đối tượng** (**biến, hằng, hàm**)" |
| **Phủ định lượng từ** | "$\neg\forall x\, P(x) \equiv \exists x\, \neg P(x)$" — "Không phải mọi $x$ đều có tính chất $P$ ↔ Tồn tại ít nhất một $x$ không có tính chất $P$" |
| | "$\neg\exists x\, P(x) \equiv \forall x\, \neg P(x)$" — "Không tồn tại $x$ nào có tính chất $P$ ↔ Mọi $x$ đều không có tính chất $P$" |
| **Phép bằng — Equality** | "$\exists x\,(King(x) \wedge \forall y\,(King(y) \to y = x))$" → "**Có đúng 1 một vua**" |
| **Existential Instantiation** | "Nếu $\exists x\, P(x)$ (1) và $a$ là một đối tượng thoả (1) thì $Student(a)$" |
| **Substitution** | "là việc **thay biến bằng term**" |
| **Unification** | "là quá trình **tìm substitution** làm cho **hai biểu thức trở nên giống nhau**" |

### 8.27 FOL — Resolution và chuyển Clause Form (trang 45)

"**Resolution trong FOL tương tự logic mệnh đề nhưng cần thêm unification**."

**Sáu bước chuyển FOL sang Clause Form:**

| # | Bước |
|---|---|
| 1 | "**Loại** $\leftrightarrow$" `[KHÔNG RÕ: bản trích xuất mất ký hiệu, đọc là "Loại" trống]` |
| 2 | "**Loại** $\to$" |
| 3 | "**Đẩy $\neg$ vào trong**" |
| 4 | "**Chuẩn hoá tên biến**" |
| 5 | "**Loại lượng từ tồn tại bằng Skolemization**" |
| 6 | "**Bỏ lượng từ toàn** ($\forall$)" `[KHÔNG RÕ: bản trích xuất ghi "Bỏ lượng từ toàn" thiếu chữ "cục bộ"]` |
| 7 | "**Chuyển sang CNF**" |

> Slide ghi "gồm các bước" nhưng liệt kê **7 gạch đầu dòng** (không phải 6). Bản trích xuất còn làm mất ký hiệu ở bước 1 và 6.

**Skolemization:** "là kỹ thuật dùng để **loại bỏ lượng từ tồn tại $\exists$** bằng cách **thay biến tồn tại bằng một Skolem constant hoặc Skolem function mới**."

### 8.28 Đọc và sử dụng hai lượng từ (trang 46)

| Lượng từ | Ví dụ | Nghĩa | Quy tắc |
|---|---|---|---|
| **$\forall$ (mọi)** | "$\forall x\, (Human(x) \to Mortal(x))$" — "Mọi người đều phải chết" | — | "Thường kết hợp với $\to$ để **giới hạn đối tượng**. **Phải chỉ rõ miền lượng hoá (domain)**." |
| **$\exists$ (tồn tại)** | "$\exists x\, (Student(x) \wedge LikesAI(x))$" — "Có ít nhất một sinh viên thích AI" | — | "Thường kết hợp với $\wedge$ để **gom điều kiện**. **Không được hoán đổi tuỳ ý $\forall$ và $\exists$**." |

### 8.29 Tổng kết chương (trang 47)

1. "**Logic** cung cấp **ngôn ngữ hình thức** để **mô tả tri thức và kết luận**."
2. "**Entailment** là **hệ quả ngữ nghĩa**; **inference** là **thao tác chứng minh**."
3. "**Forward và Backward Chaining** phù hợp với **Horn rules**."
4. "**CNF + Resolution** hỗ trợ **chứng minh qua mâu thuẫn**."
5. "**FOL** mở rộng logic mệnh đề bằng **đối tượng, quan hệ và lượng từ**."

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Số mục đích của logic | 4 (+5 ứng dụng) | 2 |
| Số loại thông tin trong KB | 2 (Facts, Rules) | 4 |
| Số phép toán logic cơ bản | 6 ($\neg,\wedge,\vee,\to,\leftrightarrow$) | 7 |
| Số dòng bảng chân trị | 4 | 8 |
| Số luật tương đương | 6 | 9 |
| Số phương pháp kiểm tra hợp lệ | 3 | 16–17 |
| Số ví dụ Sound/Unsound | 3 | 13–15 |
| Số quy tắc suy diễn thường gặp | 5 | 21 |
| Số loại Horn Clause | 3 (Fact, Rule, Goal) | 22 |
| Số bước Forward Chaining | 3 | 25 |
| Số vòng lặp trong VD1 | 3 | 26 |
| Số bước Backward Chaining | 3 | 29 |
| Số bước chuyển CNF | 4 | 33 |
| Số bước chứng minh Resolution | 3 | 36 |
| Số phép gán với $n$ biến | $2^n$ | 38 |
| Số thành phần FOL | 6 | 43 |
| Số bước chuyển FOL sang Clause Form | 7 gạch đầu dòng | 45 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Entailment ($\models$) ≠ Inference ($\vdash$).** Một quan hệ **ngữ nghĩa**, một **quá trình**. Không được dùng lẫn.
2. **Soundness yêu cầu CẢ HAI** điều kiện: hợp lệ **và** mọi tiền đề đúng thực tế.
3. **Hợp lệ không có nghĩa sound** — Trường hợp 2 (hành tinh phô mai) là ví dụ.
4. **Tiền đề và kết luận đều đúng không có nghĩa hợp lệ** — Trường hợp 3 (khẳng định hậu thức).
5. **Không được suy ngược từ $Q$ ra $P$** (affirming the consequent).
6. **Không được từ $\neg P$ suy ra $\neg Q$** (denying the antecedent).
7. **Forward chaining dễ lan man** (sinh quá nhiều sự kiện trung gian).
8. **Backward chaining có thể lặp vô hạn** trên tập luật có vòng nếu không đánh dấu mục tiêu đã viếng.
9. **Backward chaining không dùng để khám phá** — cần biết mục tiêu trước.
10. **Không được hoán đổi tuỳ ý $\forall$ và $\exists$** — thứ tự quyết định nghĩa.
11. **Bản trích xuất làm mất nhiều ký hiệu** ($\leftrightarrow$, $\square$, $\bot$); đã phục hồi theo định nghĩa chuẩn và đánh dấu.
12. **Trang 33 nêu "4 bước"** nhưng Bước 1 gộp hai phép biến đổi; trang 45 nêu "các bước" nhưng liệt kê 7.
13. **Ví dụ CNF trang 19 mất ngoặc** — đã phục hồi theo định nghĩa CNF.
14. **Bảng chân trị trang 10** trong bản trích xuất bị xô lệch thứ tự cột; bảng trong KB đã sắp lại theo $P, Q, P\to Q$, KB đúng?, $Q$.

## Nguồn gốc (Provenance)

- `05_Suy_luan_chac_chan.pdf` — 47 trang PDF; nội dung trang 1–47. Trích xuất tại [`raw/pdf/05_suy_luan_chac_chan.md`](../raw/pdf/05_suy_luan_chac_chan.md).
- Dòng nhận dạng: `CHƯƠNG 5 — Logic và suy luận`, tên tệp `05_Suy_luan_chac_chan`.

## Chủ đề liên quan (Related)

- [01 — Tổng quan AI](01_tong-quan-ai.md)
- [02 — Biểu diễn bài toán tìm kiếm](02_bieu-dien-bai-toan-tim-kiem.md)
- [07 — Minimax và Alpha-Beta](07_minimax-alpha-beta.md)
