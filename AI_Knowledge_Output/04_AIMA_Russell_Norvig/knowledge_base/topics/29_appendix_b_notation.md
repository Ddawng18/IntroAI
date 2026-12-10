---
source: AIMA 2nd edition, Appendix B "Notes on Languages and Algorithms" (PDF pages 1013–1112, book pages 984–1083) — gồm BNF, quy ước pseudocode, Bibliography và Index
topics: [BNF, grammar, pseudocode conventions, static variables, bibliography, thư mục tham khảo]
last_processed: 2026-12-09
---

# 29 — Phụ lục B: Ghi chú về ngôn ngữ và thuật toán + Thư mục tham khảo

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề (English) | Tóm tắt 1 dòng | Trang PDF | Trang sách |
|---|---|---|---|---|
| B.1 | Defining Languages with Backus–Naur Form (BNF) | 4 thành phần của văn phạm BNF + ví dụ biểu thức số học | 1013 | 984 |
| B.2 | Describing Algorithms with Pseudocode | 5 quy ước pseudocode của sách | 1014 | 985 |
| — | (trang trống/scan) | `[KHÔNG RÕ: trang 1015 không có lớp văn bản]` | 1015 | 986 |
| — | **Bibliography** | Thư mục tham khảo — chiếm **trang 1016–1082** (67 trang) | 1016–1082 | 987–1053 |
| — | **Index** | Bảng tra — chiếm khoảng **trang 1083–1112** `[KHÔNG RÕ: ranh giới chính xác giữa Bibliography và Index không xác định được từ lớp văn bản]` | 1083–1112 | 1054–1083 |

## Tóm tắt (Summary)

Phụ lục B gồm hai phần nội dung ngắn (**B.1 BNF**, **B.2 quy ước pseudocode**) và hai phần tra cứu rất dài (**Bibliography** 67 trang, **Index** ~30 trang). Phần B.1 định nghĩa **4 thành phần** của văn phạm BNF và cho ví dụ văn phạm biểu thức số học. Phần B.2 nêu **5 quy ước** để đọc pseudocode của sách: **biến static**, **hàm là giá trị**, **mảng bắt đầu từ 1**, **thụt lề có nghĩa**, và địa chỉ kho mã + email liên hệ.

## Nội dung chi tiết (Detailed content)

### B.1 Defining languages with Backus–Naur Form (PDF 1013)

**Bối cảnh:** "In this book, we define several languages, including the languages of **propositional logic** (page 204), **first-order logic** (page 247), and **a subset of English** (page 805)."

**Định nghĩa:** "A **formal language** is defined as a **set of strings** where each string is a **sequence of symbols**." — "All the languages we are interested in consist of an **infinite set of strings**, so we need a **concise way** to characterize the set. We do that with a **grammar**." — "We write our grammars in a formalism called **Backus-Naur form (BNF)**."

**Bốn thành phần của một văn phạm BNF:**

| # | Thành phần | Định nghĩa (nguyên văn, dịch) | Ví dụ |
|---|---|---|---|
| 1 | **Terminal symbols** (ký hiệu kết thúc) | "những ký hiệu hoặc từ **tạo nên các chuỗi** của ngôn ngữ" | chữ cái (A, B, C, …) hoặc từ (a, aardvark, abacus, …) |
| 2 | **Nonterminal symbols** (ký hiệu không kết thúc) | "**phân loại các cụm từ phụ** của ngôn ngữ" | `NounPhrase` trong tiếng Anh biểu thị một tập vô hạn chuỗi gồm "you" và "the big slobbery dog" |
| 3 | **Start symbol** (ký hiệu khởi đầu) | "ký hiệu không kết thúc biểu thị **các chuỗi hoàn chỉnh** của ngôn ngữ" | `Sentence` trong tiếng Anh; `Expr` trong số học |
| 4 | **Rewrite rules** (luật viết lại) | "dạng **LHS → RHS**, trong đó **LHS là một ký hiệu không kết thúc** và **RHS là một dãy 0 hoặc nhiều ký hiệu** (kết thúc hoặc không kết thúc)" | `Sentence → NounPhrase VerbPhrase` |

**Diễn giải luật viết lại (nguyên văn):** "A rewrite rule of the form `Sentence → NounPhrase VerbPhrase` means that whenever we have **two strings categorized as a NounPhrase and a VerbPhrase**, we can **append them together** and **categorize the result as a Sentence**."

**Ký hiệu rút gọn:** "the symbol **|** can be used to **separate alternative right-hand sides**."

**Ví dụ: văn phạm BNF cho biểu thức số học đơn giản** (nguồn in bị OCR làm hỏng một phần — tái tạo dạng chuẩn):

```text
Expr     → Expr Operator Expr | ( Expr ) | Number
Number   → Digit | Number Digit
Digit    → 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9
Operator → + | - | × | ÷
```

> `[KHÔNG RÕ: phần văn phạm số học trong nguồn bị OCR làm hỏng nặng (dòng "Digit -t 0|1|2(3|4(5|6/7|8|9" và "Operator → + | - | + | ×"). Dạng trên là tái tạo theo cấu trúc đọc được, KHÔNG phải nguyên văn]`

**Cảnh báo về ký pháp khác nhau giữa các sách (nguyên văn):** "other books use slightly different notations for BNF; for example, you might see **⟨Digit⟩** instead of `Digit` for a nonterminal, **'word'** instead of `word` for a terminal, or **`::=`** instead of **`→`** in a rule."

### B.2 Describing algorithms with pseudocode (PDF 1014)

**Bối cảnh:** "In this book, we define **over 80 algorithms** in detail. Rather than picking a programming language … we have chosen to describe the algorithms in **pseudocode**." — "Most of the pseudocode should be familiar to users of languages like **Java, C++, or Lisp**." — "In some places we use **mathematical formulas or ordinary English** to describe parts that would otherwise be more cumbersome."

**Năm quy ước (nguyên văn, dịch):**

| # | Quy ước | Nội dung |
|---|---|---|
| 1 | **Static variables** | "We use the keyword **`static`** to say that a variable is **given an initial value the first time a function is called** and **retains that value** (or the value given to it by a subsequent assignment statement) **on all subsequent calls**." → "static variables are like **global variables** in that they **outlive a single call** to their function, but they are **accessible only within the function**." — "The **agent programs** in the book use static variables for **'memory'**." — Cài đặt được bằng **object** (Java, Smalltalk) hoặc **functional closure** (ngôn ngữ hàm). |
| 2 | **Functions as values** | "**Functions and procedures have capitalized names**, and **variables have lowercase italic names**. So most of the time, a function call looks like `FN(x)`." — "we **allow the value of a variable to be a function**; for example, if the value of the variable **`f`** is the **square root function**, then **`f(9)` returns 3**." |
| 3 | **Arrays start at 1** | "Unless stated otherwise, **the first index of an array is 1** as in usual mathematical notation, **not 0**, as in Java and C." |
| 4 | **Indentation is significant** | "**Indentation is used to mark the scope of a loop or conditional**, as in the language **Python**, and **unlike Java and C++** (which use braces) or **Pascal and Visual Basic** (which use `end`)." |
| 5 | **Mã nguồn & liên hệ** | "Most of the algorithms in the book have been **implemented at our online code repository**: **aima.cs.berkeley.edu**" — "send an email message to: **aima@cs.berkeley.edu**" |

> Lưu ý: mục B.2 KHÔNG gọi quy ước 5 là "quy ước" mà là thông tin truy cập; KB tách ra cho đủ.

### Bibliography (PDF 1016–1082)

**Quy mô:** **67 trang** thư mục tham khảo, sắp xếp **theo alphabet** tên tác giả. **Không thể liệt kê toàn bộ** trong một topic — xem ghi chú minh bạch bên dưới.

**Cấu trúc một mục (ví dụ nguyên văn):**

> "Aarup, M., Arentoft, M. M., Parrod, Y., Stader, J., and Stokes, I. (1994). **OPTIMUM-AIV: A knowledge-based planning and scheduling system for spacecraft AIV.** In Fox, M. and Zweben, M. (Eds.), *Knowledge Based Scheduling*. Morgan Kaufmann, San Mateo, California."

**Một số mục đầu tiên (trích nguyên văn, giữ đúng lỗi OCR khi có):**

| # | Trích dẫn |
|---|---|
| 1 | Aarup, M., Arentoft, M. M., Parrod, Y., Stader, J., and Stokes, I. (1994). OPTIMUM-AIV: A knowledge-based planning and scheduling system for spacecraft AIV. In Fox, M. and Zweben, M. (Eds.), *Knowledge Based Scheduling*. Morgan Kaufmann, San Mateo, California. |
| 2 | Abramson, B. and Yung, M. (1989). Divide and conquer under global constraints: A solution to the N-queens problem. *Journal of Parallel and Distributed Computing*, 6(3), 649–662. |
| 3 | Ackley, D. H. and Littman, M. L. (1991). Interactions between learning and evolution. In Langton, C., Taylor, C., Farmer, J. D., and Ramussen, S. (Eds.), *Artificial Life II*, pp. 487–509. Addison-Wesley, Redwood City, California. |
| 4 | Adelson-Velsky, G. M., Arlazarov, V. L., Bitman, A. R., Zhivotovsky, A. A., and Uskov, A. V. (1970). Programming a computer to play chess. *Russian Mathematical Surveys*, 25, 221–262. |
| 5 | Adelson-Velsky, G. M., Arlazarov, V. L., and Donskoy, M. V. (1975). Some methods of controlling the tree search in chess programs. *Artificial Intelligence*, 6(4), 361–371. |
| 6 | Agmon, S. (1954). The relaxation method for linear inequalities. *Canadian J. Math.*, 6(3), 382–392. |
| 7 | Agre, P. E. and Chapman, D. (1987). Pengi: an implementation of a theory of activity. In *Proceedings of the Tenth International Joint Conference on Artificial Intelligence (IJCAI-87)*, pp. 268–272, Milan. Morgan Kaufmann. |
| 8 | Aho, A. V., Hopcroft, J., and Ullman, J. D. (1974). *The Design and Analysis of Computer Algorithms*. Addison-Wesley, Reading, Massachusetts. |
| 9 | Aho, A. V. and Ullman, J. D. (1972). *The Theory of Parsing, Translation and Compiling*. Prentice-Hall, Upper Saddle River, New Jersey. |
| 10 | Ait-Kaci, H. and Podelski, A. (1993). Towards a meaning of LIFE. *Journal of Logic Programming*, 16(3–4), 195–234. |
| 11 | Aizerman, M., Braverman, E., and Rozonoer, L. (1964). Theoretical foundations of the potential function method in pattern recognition learning. *Automation and Remote Control*, 25, 821–837. |
| 12 | Albus, J. S. (1975). A new approach to manipulator control: The cerebellar model articulation controller (CMAC). *Journal of Dynamic Systems, Measurement, and Control*, 97, 270–277. |
| 13 | Aldous, D. and Vazirani, U. (1994). "Go with the winners" algorithms. In *Proceedings of the 35th Annual Symposium on Foundations of Computer Science*, pp. 492–501, Santa Fe, New Mexico. IEEE Computer Society Press. |
| 14 | Allais, M. (1953). Le comportement de l'homme rationnel devant le risque: critique des postulats et axiomes de l'École Américaine. *Econometrica*, 21, 503–546. |
| 15 | Allen, J. F. (1983). Maintaining knowledge about temporal intervals. *Communications of the Association for Computing Machinery*, 26(11), 832–843. |
| 16 | Allen, J. F. (1984). Towards a general theory of action … (tiếp) |

> **Ghi chú minh bạch:** thư mục gốc có **hàng nghìn mục** trên 67 trang. KB này **không chép toàn bộ** (sẽ là 300+ KB văn bản chỉ gồm trích dẫn, không phải tri thức). **Toàn văn thư mục được giữ nguyên trong `raw/`** tại [`raw/book/chapters/29_appendix_b_notation.md`](../raw/book/chapters/29_appendix_b_notation.md) — người dùng có thể tra trực tiếp. Đây là **quyết định có ghi nhận**, không phải bỏ sót im lặng.

### Index (PDF ~1083–1112)

- Bảng tra theo alphabet, khoảng **10.000 mục** (theo lời Preface: "an extensive index of around 10,000 items").
- `[KHÔNG RÕ: ranh giới chính xác giữa Bibliography và Index bị mất do lớp văn bản làm phẳng cột; một số trang cuối có thể là Index]`
- Toàn văn giữ trong `raw/`.

## Số liệu & dữ kiện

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

## Ngoại lệ & cảnh báo

1. **Mảng trong pseudocode bắt đầu từ 1**, không phải 0 — sai quy ước này gây lệch toàn bộ chỉ số khi cài đặt.
2. **`static` không phải biến toàn cục**: nó **sống ngoài một lần gọi hàm** nhưng **chỉ truy cập được trong hàm**.
3. **Tên hàm viết hoa, tên biến viết thường in nghiêng** — dùng để phân biệt hàm với biến.
4. **Thụt lề mang ngữ nghĩa** (như Python); không được làm phẳng khi copy.
5. **Có thể truyền hàm như giá trị** — `f(9)` có thể là gọi hàm, không phải chỉ số mảng.
6. **Ký pháp BNF khác nhau giữa các sách** — khi đọc tài liệu khác phải kiểm tra ký hiệu.
7. **Văn phạm số học trong ví dụ bị OCR hỏng** — dạng trong KB là **tái tạo**, không nguyên văn.
8. **Thư mục tham khảo không được chép toàn bộ** vào KB (quyết định có ghi nhận); toàn văn ở `raw/`.
9. **Index ~10.000 mục** không thể đưa vào KB dạng chủ đề; chỉ có trong `raw/`.
10. **Trang 1015 trống** (scan) — không có nội dung.

## Nguồn gốc (Provenance)

- `29_appendix_b_notation.md` — trích xuất từ PDF trang **1013–1112** (sách tr. 984–1083).
- Raw: [`raw/book/chapters/29_appendix_b_notation.md`](../raw/book/chapters/29_appendix_b_notation.md) (399 KB).
- Bản đầy đủ: [`raw/book/aima2e.md`](../raw/book/aima2e.md).

## Chủ đề liên quan (Related)

- [`22_communication.md`](22_communication.md) — văn phạm cho ngôn ngữ tự nhiên
- [`07_logical_agents.md`](07_logical_agents.md) — văn phạm logic mệnh đề
- [`08_first_order_logic.md`](08_first_order_logic.md) — văn phạm FOL
- [`28_appendix_a_math.md`](28_appendix_a_math.md) — nền tảng toán
- [`00_front_matter.md`](00_front_matter.md) — quy ước biểu tượng (NEW TERM, con trỏ, bàn phím, sách)
