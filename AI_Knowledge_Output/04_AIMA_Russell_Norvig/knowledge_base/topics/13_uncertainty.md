---
source: AIMA 2nd edition, Chapter 13 "Uncertainty" (PDF pages 491–520; book pages 462–491)
topics: [acting under uncertainty, degree of belief, decision theory, random variable, atomic event, prior probability, conditional probability, product rule, Kolmogorov axioms, de Finetti betting, marginalization, conditioning, normalization constant, full joint distribution, ENUMERATE-JOINT-ASK, independence, Bayes' rule, conditional independence, naive Bayes, wumpus world, pit probabilities]
last_processed: 2026-12-09
---

# 13 — Uncertainty (Bất định)

Nguồn: `knowledge_base/raw/book/chapters/13_uncertainty.md` (bản trích xuất thô từ PDF, các khối `## [trang N]`). Quy ước trang: **trang PDF N ứng với trang sách N − 29**.

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF | Trang sách |
|---|---|---|---|---|
| 13 | Uncertainty | "In which we see what an agent should do when not all is crystal clear" | 491 | 462 |
| **13.1** | Acting under uncertainty | Logical agent không kết luận được gì khi thiếu thông tin; degree of belief; decision theory; MEU | 491–496 | 462–467 |
| 13.1 (sub) | Handling uncertain knowledge | Ví dụ chẩn đoán răng: vì sao FOL thất bại — laziness, theoretical ignorance, practical ignorance | 492–493 | 463–464 |
| 13.1 (sub) | Uncertainty and rational decisions | Preferences trên outcomes, utility theory, $\text{Decision theory} = \text{probability theory} + \text{utility theory}$ | 494–495 | 465–466 |
| 13.1 (sub) | Design for a decision-theoretic agent | `DT-AGENT`: cập nhật belief state → tính xác suất outcome → chọn action có expected utility cao nhất | 495 | 466 |
| 13.1 (sub) | Propositions | Random variable, domain, Boolean/discrete/continuous; quy ước chữ hoa/chữ thường | 496–497 | 467–468 |
| **13.2** | Basic probability notation | Atomic event, prior probability, probability distribution, joint/full joint, conditional probability, product rule | 496–500 | 467–471 |
| 13.2 (sub) | Atomic events | Bốn tính chất (mutually exclusive, exhaustive, quyết định mọi proposition, proposition = tuyển các atomic event) | 497–498 | 468–469 |
| 13.2 (sub) | Prior probability | $P(a)$; vector $P(\text{Weather}) = \langle 0.7, 0.2, 0.08, 0.02\rangle$; bảng 4×2; full joint 2×2×4 = 16 ô; density hàm liên tục | 497–499 | 468–470 |
| 13.2 (sub) | Conditional probability | $P(a \mid b) = P(a \wedge b)/P(b)$ (Eq. 13.1), product rule, cảnh báo không phải logical implication | 499–500 | 470–471 |
| **13.3** | The axioms of probability | Ba axiom Kolmogorov; hệ quả $P(\neg a) = 1 - P(a)$, $\sum P = 1$, Eq. (13.2) | 500–504 | 471–475 |
| 13.3 (sub) | (khung lịch sử xác suất) | Frequentist / objectivist / subjectivist; reference class; principle of indifference (Laplace 1816) | 501–502 | 472–473 |
| 13.3 (sub) | Using the axioms of probability | Dẫn $P(\neg a) = 1 - P(a)$; phân phối một biến và joint đều tổng bằng 1; Eq. (13.2) | 502–503 | 473–474 |
| 13.3 (sub) | Why the axioms of probability are reasonable | Lập luận đặt cược của de Finetti (1931); ví dụ 3 mệnh đề lỗ −1 ở mọi kết cục | 502–504 | 473–475 |
| **13.4** | Inference using full joint distributions | Bảng Toothache/Cavity/Catch; marginalization; conditioning; hằng chuẩn hoá $\alpha$; `ENUMERATE-JOINT-ASK` | 504–506 | 475–477 |
| **13.5** | Independence | $P(a \mid b) = P(a)$… (Eq. 13.8); Weather tách khỏi dental; $n$ lần tung đồng xu; hiếm khi tách sạch | 506–508 | 477–479 |
| **13.6** | Bayes' rule and its use | Eq. (13.9)–(13.11); ví dụ viêm màng não; robustness của tri thức nhân quả; conditional independence; naive Bayes | 508–511 | 479–482 |
| 13.6 (sub) | Applying Bayes' rule: the simple case | $P(m \mid s)$ từ $P(s \mid m)$, $P(m)$, $P(s)$ ⇒ 1/5000; vì sao dùng hướng nhân quả | 509–510 | 480–481 |
| 13.6 (sub) | Using Bayes' rule: combining evidence | $P(\text{Cavity} \mid \text{toothache} \wedge \text{catch})$ cần $2^n$ số ⇒ conditional independence (Eq. 13.13–13.14) ⇒ naive Bayes | 510–511 | 481–482 |
| **13.7** | The wumpus world revisited | $P_{ij}$, $B_{ij}$; prior 0.2/ô; $2^{12} = 4096$ hạng; Fringe/Other; $P(P_{1,3}) = (0.31, 0.69)$, $P(P_{2,2}) \approx 0.86$ | 512–515 | 483–486 |
| **13.8** | Summary | Mười gạch đầu dòng tóm tắt | 515–516 | 486–487 |
| — | Bibliographical and historical notes | Lịch sử xác suất (Cardano, Pascal–Fermat, Huygens, Bayes, Kolmogorov…); Bayesian AI thập niên 1960 | 516–517 | 487–488 |
| — | Exercises | Bài tập 13.1–13.19 | 518–520 | 489–491 |

## Tóm tắt (Summary)

Chương 13 là bước ngoặt của cuốn sách: bỏ cam kết của **logical agent** rằng mọi mệnh đề là **true / false / unknown**, và thay bằng **degree of belief** trong $[0,1]$. Mục 13.1 chỉ ra vì sao logic thuần tuý **không thể** hành động trong thế giới thật (qualification problem; laziness; theoretical & practical ignorance) và đưa ra khung **decision theory = probability theory + utility theory** cùng nguyên lý **MEU**, kèm agent `DT-AGENT`. Mục 13.2 xây **cú pháp**: random variable & domain, atomic event, prior probability, probability distribution, joint và full joint distribution, conditional probability và **product rule**. Mục 13.3 đưa **ba axiom của Kolmogorov** cùng các hệ quả ($P(\neg a) = 1 - P(a)$, tổng phân phối = 1, Eq. 13.2), rồi biện minh cho chúng bằng **lập luận đặt cược của de Finetti** (nội dung này nằm trong khung "lịch sử xác suất" ở trang 472). Mục 13.4 chỉ ra **full joint distribution là "knowledge base" đủ trả lời mọi truy vấn**, với **marginalization**, **conditioning**, **hằng chuẩn hoá** $1/P(e)$ và thuật toán `ENUMERATE-JOINT-ASK` — **hoàn chỉnh nhưng $O(2^n)$**. Mục 13.5–13.6 là hai cách **giảm độ phức tạp**: **independence** (hiếm) và **conditional independence** (phổ biến, cho **naive Bayes**, tăng tuyến tính theo số effect), cùng **Bayes' rule** và lập luận vì sao tri thức **nhân quả** bền hơn tri thức **chẩn đoán**. Mục 13.7 áp dụng tất cả vào **wumpus world**: tính được $P(P_{1,3} \mid \text{known}, b) \approx 0.31$ và $P(P_{2,2}) \approx 0.86$ bằng cách dùng conditional independence để **loại 10 ô "Other"** khỏi tổng, biến $2^{12}$ hạng thành **4** hạng.

## Nội dung chi tiết (Detailed content)

### 13.1 Acting under uncertainty (trang PDF 491–496)

**Vấn đề.** Logical agent ở Part III–IV mang **epistemological commitment** rằng mệnh đề là **true, false hoặc unknown**. Khi agent **biết đủ** sự kiện về môi trường, cách tiếp cận logic cho plan **được bảo đảm** đúng — điều tốt. Nhưng agent **gần như không bao giờ** có **toàn bộ sự thật** ⇒ phải **hành động dưới bất định**. Ví dụ: agent trong **wumpus world** (chương 7) có sensor chỉ báo thông tin **cục bộ**; nó thường **không xác định được** ô nào trong hai ô chứa pit; nếu hai ô đó **trên đường** tới vàng, agent có thể phải **liều** vào một ô. (trang PDF 491)

**Thế giới thật phức tạp hơn nhiều.** Với logical agent, có thể **không thể** xây mô tả **đầy đủ và đúng** về cách action sẽ hoạt động. Ví dụ: agent muốn **chở ai đó ra sân bay** kịp chuyến, xét plan $A_{90}$ — rời nhà **90 phút** trước giờ bay, lái với tốc độ hợp lý; sân bay chỉ cách **15 dặm**. Agent **không thể** kết luận chắc chắn "plan $A_{90}$ sẽ đưa ta tới sân bay kịp"; nó chỉ đạt kết luận **yếu hơn**: "…**miễn là** xe không hỏng, không hết xăng, ta không bị tai nạn, không có tai nạn trên cầu, máy bay không bay sớm, và …". **Không điều kiện nào** trong số đó **suy diễn được**, nên **không suy ra được** plan thành công. Đây là ví dụ của **qualification problem** (chương 10). (trang PDF 491)

**Ba lối thoát và vì sao đều không đủ.**
- **Conditional planning** khắc phục được **phần nào**, nhưng **chỉ khi** sensing action lấy được thông tin cần **và** không có **quá nhiều** contingency khác nhau.
- Trang bị cho agent một **lý thuyết đơn giản nhưng SAI** về thế giới để nó suy ra được plan: plan như vậy sẽ chạy được **phần lớn** thời gian, nhưng **rắc rối** xảy ra khi sự kiện **mâu thuẫn** lý thuyết của agent; hơn nữa, **xử lý đánh đổi** giữa **độ chính xác** và **độ hữu ích** của lý thuyết **bản thân nó** dường như **cần lý luận về bất định**.
- Kết luận của sách: **không** logical agent thuần tuý nào kết luận được rằng plan $A_{90}$ là **điều đúng nên làm**. (trang PDF 491–492)

**"Đúng nên làm" nghĩa là gì.** Giả sử $A_{90}$ **thực sự** là điều đúng nên làm. Nghĩa là: trong **mọi** plan có thể thực thi, $A_{90}$ **kỳ vọng tối đa hoá performance measure** của agent, **với thông tin** agent có về môi trường (định nghĩa ở chương 2). Performance measure gồm: **tới sân bay kịp**, **tránh chờ lâu vô ích**, **tránh vé phạt tốc độ**. Thông tin agent có **không bảo đảm** kết cục nào, nhưng cho **mức độ tin** nào đó rằng chúng sẽ đạt. Plan khác như $A_{120}$ có thể **tăng** độ tin tới sân bay kịp nhưng **cũng tăng** khả năng chờ lâu. Vậy **điều đúng nên làm — quyết định hợp lý — phụ thuộc cả *tầm quan trọng tương đối* của các goal *và* *khả năng* (cùng *mức độ*) chúng sẽ đạt được**. (trang PDF 492)

#### Handling uncertain knowledge (trang PDF 492–493)

Ví dụ **chẩn đoán** (y khoa, sửa ô tô…) — công việc **gần như luôn** liên quan bất định. Thử viết luật chẩn đoán răng bằng FOL:

$$\forall p \quad \text{Symptom}(p, \text{Toothache}) \Rightarrow \text{Disease}(p, \text{Cavity})$$

**Luật này sai**: không phải mọi bệnh nhân đau răng đều có sâu răng; một số bị **bệnh nướu**, **áp-xe**, hoặc vài vấn đề khác:

$$\forall p \quad \text{Symptom}(p, \text{Toothache}) \Rightarrow \text{Disease}(p, \text{Cavity}) \vee \text{Disease}(p, \text{GumDisease}) \vee \text{Disease}(p, \text{Abscess}) \ldots$$

Nhưng để luật **đúng** phải thêm **danh sách gần như vô hạn** các nguyên nhân khả dĩ. Thử **luật nhân quả**: $\forall p\ \text{Disease}(p,\text{Cavity}) \Rightarrow \text{Symptom}(p,\text{Toothache})$ — **cũng sai**, vì không phải mọi sâu răng đều **gây đau**. Cách duy nhất "sửa" là làm luật **logically exhaustive**: thêm vào **vế trái** mọi **qualification** cần thiết để sâu răng gây đau. Ngay cả khi đó, để **chẩn đoán** vẫn phải tính tới khả năng bệnh nhân **vừa** đau răng **vừa** sâu răng **mà hai thứ không liên quan**. (trang PDF 492)

**Ba lý do FOL thất bại** trong miền như chẩn đoán y khoa:
| # | Tên | Nội dung (nguồn) |
|---|---|---|
| 1 | **Laziness** | **Quá nhiều việc** khi phải liệt kê **toàn bộ** antecedents/consequents cần để luật **không ngoại lệ**, và **quá khó** dùng những luật như vậy. |
| 2 | **Theoretical ignorance** | **Khoa học y khoa không có lý thuyết đầy đủ** cho miền. |
| 3 | **Practical ignorance** | **Dù biết mọi luật**, ta vẫn có thể bất định về **một bệnh nhân cụ thể** vì **chưa** làm (hoặc **không thể** làm) đủ xét nghiệm. |

Kết nối giữa đau răng và sâu răng **không phải** hệ quả logic **theo chiều nào**. Đây là điển hình của miền y khoa và **hầu hết miền phán đoán** khác: luật, kinh doanh, thiết kế, sửa ô tô, làm vườn, hẹn hò… Kiến thức của agent **tốt nhất** chỉ cho được **degree of belief** đối với các câu liên quan. Công cụ chính là **probability theory**, gán cho mỗi câu một **degree of belief bằng số từ 0 đến 1** (các phương pháp khác cho lý luận bất định ở **mục 14.7**). (trang PDF 492–493)

**Degree of belief, không phải degree of truth.** Xác suất **tóm tắt** bất định đến từ **laziness và ignorance**. Có thể không biết chắc bệnh nhân bị gì, nhưng tin rằng có **80%** — tức **xác suất 0.8** — bệnh nhân **sâu răng nếu** đau răng. Nghĩa là: trong **mọi tình huống không phân biệt được** với tình huống hiện tại **theo hiểu biết của agent**, bệnh nhân **sâu răng trong 80%**. Niềm tin này có thể từ **dữ liệu thống kê** (80% bệnh nhân đau răng từng khám bị sâu răng), từ **luật tổng quát**, hoặc **kết hợp** nhiều nguồn. Con số **80%** tóm tắt các trường hợp **đủ mọi yếu tố** để sâu răng gây đau **và** các trường hợp bệnh nhân **vừa** đau răng **vừa** sâu răng nhưng **không liên quan**; **20% còn lại** tóm tắt **mọi nguyên nhân đau răng khác** mà ta **lười hoặc không biết** để xác nhận/phủ nhận. (trang PDF 493)

- Xác suất **0** ⇒ tin **dứt khoát** câu **sai**; xác suất **1** ⇒ tin dứt khoát câu **đúng**; giữa 0 và 1 ⇒ **degree of belief trung gian**. **Bản thân câu** thì **hoặc đúng hoặc sai**.
- **Degree of belief ≠ degree of truth.** Xác suất 0.8 **không** nghĩa "80% đúng" mà là **80% mức tin** — một **kỳ vọng khá mạnh**. Vì vậy probability theory mang **cùng ontological commitment** như logic: **sự kiện hoặc đúng hoặc không đúng trong thế giới**. **Degree of truth** (khác degree of belief) là chủ đề của **fuzzy logic** (mục 14.7).

**Evidence.** Trong logic, câu "bệnh nhân sâu răng" **đúng/sai** tuỳ **interpretation** và **thế giới**. Trong probability theory, câu "xác suất bệnh nhân sâu răng là 0.8" nói về **niềm tin của agent**, **không** trực tiếp về thế giới; niềm tin đó **phụ thuộc percept** agent đã nhận. Các percept ấy là **evidence** mà khẳng định xác suất dựa vào. Ví dụ: agent **rút một lá** từ bộ bài đã xáo. **Trước** khi xem, agent gán xác suất $1/52$ cho lá **át bích**; **sau** khi xem, xác suất thích hợp cho **cùng** mệnh đề là **0 hoặc 1**. Vậy gán xác suất cho một mệnh đề **tương tự** việc nói một câu logic (hay phủ định nó) có **được KB entail** hay không, **chứ không phải** nó **đúng** hay không. Như **trạng thái entailment** đổi khi thêm câu vào KB, xác suất **đổi khi có thêm evidence** (footnote 1: điều này **khác** với việc một câu **trở thành đúng/sai** khi thế giới đổi; xử lý thế giới đang đổi bằng xác suất cần **cùng loại cơ chế** — situations, intervals, events — đã dùng ở chương 10 cho biểu diễn logic; các cơ chế đó bàn ở chương 15). (trang PDF 493–494)

**Prior vs posterior.** Mọi phát biểu xác suất phải **chỉ ra evidence** mà xác suất được đánh giá **tương ứng với**. Khi agent nhận percept mới, đánh giá xác suất được **cập nhật** theo evidence mới. **Trước** khi có evidence: **prior / unconditional probability**; **sau** khi có evidence: **posterior / conditional probability**. Phần lớn trường hợp agent có **một ít** evidence từ percept và quan tâm **posterior** của các kết cục nó quan tâm. (trang PDF 494)

#### Uncertainty and rational decisions (trang PDF 494–495)

Bất định **thay đổi tận gốc** cách agent quyết định: logical agent thường có **một goal** và thực thi **mọi** plan bảo đảm đạt goal — action được chọn/loại **chỉ dựa trên** việc nó đạt goal hay không, **bất kể** action khác đạt gì. Có bất định thì **không còn** như vậy: $A_{90}$ có **95%** khả năng thành công **không** có nghĩa nó là lựa chọn hợp lý — có thể có plan như $A_{120}$ với **xác suất cao hơn**; nếu **không được trễ chuyến** thì đáng **liều** chờ lâu hơn ở sân bay. Còn $A_{1440}$ — rời nhà **24 giờ** trước — trong hầu hết hoàn cảnh **không** là lựa chọn tốt: gần như **bảo đảm** tới kịp nhưng **chờ không chịu nổi**. (trang PDF 494)

- **Preferences over outcomes**: mỗi **outcome** là một **trạng thái được chỉ định đầy đủ**, gồm việc agent có tới kịp và **độ dài** chờ ở sân bay.
- **Utility theory** biểu diễn và lý luận với preferences: **mọi state có một degree of usefulness (utility)** với agent, và agent **thích** state có utility **cao hơn**. ("utility" ở đây nghĩa "chất lượng hữu ích", **không** phải công ty điện/nước.)
- Utility của một state là **tương đối với agent** mà utility function định biểu diễn: payoff function của game ở chương 6 **chính là** utility function. Utility của state "White thắng cờ" **cao** với agent cầm quân trắng, **thấp** với agent cầm quân đen. Có người (kể cả **các tác giả**) **hài lòng** với **hòa** trước nhà vô địch thế giới, người khác (kể cả **cựu vô địch thế giới**) thì không. **Không có** chuẩn để phán xét khẩu vị: có thể thấy agent thích **kem bạc hà jalapeño** hơn **chocolate chip** là **lạ** hoặc **lệch lạc**, nhưng **không thể** nói nó **không hợp lý**. Utility function **còn mô tả được** hành vi **vị tha**, chỉ bằng cách đưa **phúc lợi của người khác** vào như một yếu tố đóng góp vào utility **của chính agent**.

> **Decision theory = probability theory + utility theory**

**Principle of Maximum Expected Utility (MEU).** Ý tưởng nền tảng của decision theory: **agent hợp lý khi và chỉ khi** nó chọn action **cho expected utility cao nhất**, **lấy trung bình trên mọi outcome khả dĩ** của action đó. Nguyên lý đã gặp ở chương 6 khi bàn **quyết định tối ưu trong backgammon**; ở đây nó là nguyên lý **hoàn toàn tổng quát**. (trang PDF 495)

#### Design for a decision-theoretic agent (trang PDF 495)

Agent dùng decision theory để chọn action (Figure 13.1) **giống** logical agent ở chương 7 **ở mức trừu tượng**; khác biệt chính: hiểu biết của decision-theoretic agent về state hiện tại **là bất định** — **belief state** của nó là **biểu diễn xác suất của mọi state thực tế khả dĩ**. Thời gian trôi, agent **tích luỹ** evidence và belief state **đổi**. Từ belief state, agent **dự đoán xác suất** kết cục action và chọn action có expected utility cao nhất.

```text
function DT-AGENT(percept) returns an action
    static: belief-state, probabilistic beliefs about the current state of the world
            action, the agent's action
    update belief-state based on action and percept
    calculate outcome probabilities for actions,
        given action descriptions and current belief-state
    select action with highest expected utility
        given probabilities of outcomes and utility information
    return action
```

Figure 13.1. Sách nói rõ: **chương này và chương 14** tập trung vào việc **biểu diễn và tính toán** thông tin xác suất nói chung; **chương 15** lo **biểu diễn và cập nhật belief state** cùng **dự đoán** môi trường; **chương 16** utility theory sâu hơn; **chương 17** thuật toán cho quyết định phức tạp.

#### Propositions (trang PDF 496–498)

Ngôn ngữ nào mô tả degree of belief cũng phải xử lý **hai** vấn đề: **bản chất các câu** được gán degree of belief, và **sự phụ thuộc của degree of belief vào kinh nghiệm** của agent. Phiên bản probability theory trong sách dùng **mở rộng của propositional logic** cho câu; phụ thuộc kinh nghiệm được phản ánh bằng **phân biệt cú pháp** giữa **prior** (áp dụng **trước** mọi evidence) và **conditional** (evidence **hiện tường minh**).

- **Random variable**: phần của thế giới mà "trạng thái" **ban đầu chưa biết**; ví dụ `Cavity` = "răng khôn dưới bên trái của tôi có sâu không". Vai trò **tương tự** biến CSP trong bài toán thoả mãn ràng buộc và **tương tự** proposition symbol trong propositional logic. **Luôn viết hoa** tên random variable. (Vẫn dùng **chữ thường, một ký tự** cho random variable **chưa biết**, ví dụ $P(a) = 1 - P(\neg a)$.)
- **Domain**: tập giá trị mà biến có thể nhận; ví dụ domain của `Cavity` là $\langle \text{true}, \text{false}\rangle$. (footnote 2: có thể tưởng domain viết dạng **tập** $\{\text{true}, \text{false}\}$; sách viết dạng **tuple** vì sau này cần **áp thứ tự** lên các giá trị.) **Giá trị viết chữ thường.** Proposition đơn giản nhất: một biến **có một giá trị cụ thể** trong domain — `Cavity = true`.
- Ba loại biến theo domain:
  - **Boolean random variables**: domain $\langle \text{true}, \text{false}\rangle$; viết tắt `Cavity = true` thành `cavity`, và `Cavity = false` thành `¬cavity`.
  - **Discrete random variables** (gồm Boolean như trường hợp riêng): giá trị từ domain **đếm được**; ví dụ `Weather` có domain $\langle \text{sunny}, \text{rainy}, \text{cloudy}, \text{snow}\rangle$. Các giá trị trong domain phải **mutually exclusive** và **exhaustive**. Khi không gây nhầm, dùng `snow` thay cho `Weather = snow`.
  - **Continuous random variables**: giá trị từ **số thực**; domain có thể là **cả đường thực** hoặc **tập con** như $[0,1]$. `X = 4.02` khẳng định biến `X` có **đúng** giá trị 4.02; mệnh đề về biến liên tục **cũng có thể là bất đẳng thức** như `X ≤ 4.02`.
- Trừ một số ngoại lệ, sách tập trung vào **trường hợp rời rạc**. Các mệnh đề sơ cấp như `Cavity = true`, `Toothache = false` **kết hợp** được bằng **mọi connective logic chuẩn**: `Cavity = true ∧ Toothache = false`, viết gọn `cavity ∧ ¬toothache`.

### 13.2 Basic probability notation (trang PDF 496–500)

#### Atomic events (trang PDF 497–498)

**Atomic event** = **đặc tả đầy đủ** trạng thái thế giới mà agent **bất định** về nó; có thể xem là **gán giá trị cụ thể cho mọi biến** cấu thành thế giới. Ví dụ nếu thế giới chỉ gồm hai biến Boolean `Cavity` và `Toothache` thì có **đúng bốn** atomic event; `Cavity = false ∧ Toothache = true` là một trong số đó. (footnote 3: nhiều cách trình bày chuẩn của probability theory lấy **atomic event** — còn gọi **sample point** — làm **nguyên thuỷ** và **định nghĩa random variable** là **hàm** nhận atomic event, trả về giá trị trong domain thích hợp; cách đó **tổng quát hơn** nhưng **kém trực quan hơn**.)

**Bốn tính chất:**
1. **Mutually exclusive** — **nhiều nhất một** atomic event **thực sự** xảy ra. Ví dụ `cavity ∧ toothache` và `cavity ∧ ¬toothache` **không thể** cùng đúng.
2. Tập **mọi** atomic event là **exhaustive** — **ít nhất một** phải đúng; tức **tuyển của mọi atomic event tương đương logic với `true`**.
3. **Mọi** atomic event **quyết định** tính đúng/sai của **mọi** proposition, đơn giản hay phức hợp (dùng semantics chuẩn của connective logic, chương 7). Ví dụ atomic event `cavity ∧ ¬toothache` quyết định `cavity` **đúng** và `cavity ⇒ toothache` **sai**.
4. **Mọi** proposition **tương đương logic** với **tuyển của mọi atomic event** mà **entail** tính đúng của nó. Ví dụ `cavity` tương đương tuyển của `cavity ∧ toothache` và `cavity ∧ ¬toothache`.

(Exercise 13.4 yêu cầu chứng minh một số tính chất này.)

#### Prior probability (trang PDF 497–499)

**Unconditional / prior probability** của proposition `a` là **degree of belief** dành cho nó **khi không có thông tin nào khác**; viết $P(a)$. Ví dụ prior probability tôi sâu răng là **0.1**:

$$P(\text{Cavity} = \text{true}) = 0.1 \quad\text{hoặc}\quad P(\text{cavity}) = 0.1$$

Quan trọng: $P(a)$ **chỉ dùng được** khi **không** có thông tin nào khác. Ngay khi biết thông tin mới, phải lý luận với **conditional probability** của `a` **cho** thông tin mới đó.

**Probability distribution.** Muốn nói về xác suất của **mọi** giá trị có thể của một random variable: dùng $P(\text{Weather})$ — **vector** giá trị xác suất cho từng trạng thái thời tiết. Thay vì viết bốn phương trình

$$P(\text{Weather}=\text{sunny}) = 0.7,\quad P(\text{Weather}=\text{rain}) = 0.2,\quad P(\text{Weather}=\text{cloudy}) = 0.08,\quad P(\text{Weather}=\text{snow}) = 0.02$$

chỉ cần viết $P(\text{Weather}) = \langle 0.7, 0.2, 0.08, 0.02\rangle$ — đây là **prior probability distribution** cho `Weather`.

**Joint distribution.** $P(\text{Weather}, \text{Cavity})$ = xác suất của **mọi tổ hợp** giá trị của một **tập** random variable, biểu diễn được bằng **bảng 4 × 2**. **Full joint probability distribution**: joint distribution phủ **toàn bộ** tập biến dùng mô tả thế giới — nếu thế giới chỉ gồm `Cavity`, `Toothache`, `Weather` thì full joint là $P(\text{Cavity}, \text{Toothache}, \text{Weather})$, bảng **2 × 2 × 4 = 16 ô**. Full joint **chỉ định xác suất của mọi atomic event**, do đó là **đặc tả đầy đủ** sự bất định của agent về thế giới; **mọi truy vấn xác suất đều trả lời được** từ nó (mục 13.4). (footnote 4: quy tắc ký hiệu chung — **phân phối bao trùm mọi giá trị của các biến viết HOA**; ví dụ $P(\text{Weather}, \text{cavity})$ là **vector bốn phần tử** cho hội của từng kiểu thời tiết với `Cavity = true`.)

**Biến liên tục: probability density function.** Không viết được **cả** phân phối thành bảng vì có **vô hạn** giá trị; thường định nghĩa xác suất biến nhận giá trị `x` như **hàm tham số hoá theo `x`**. Ví dụ `X` = nhiệt độ tối đa ngày mai ở Berkeley:

$$P(X = x) = U_{[18,26]}(x)$$

biểu đạt niềm tin `X` **phân phối đều** giữa **18 và 26** độ C (các phân phối liên tục hữu ích định nghĩa ở Appendix A). Với hàm mật độ: $P(X = 20.5) = U_{[18,26]}(20.5) = 0.125/°C$ — **không** nghĩa "12.5% khả năng nhiệt độ **đúng bằng** 20.5"; xác suất đó **bằng 0**. Ý nghĩa kỹ thuật: xác suất nhiệt độ nằm trong **vùng nhỏ quanh 20.5** bằng, **trong giới hạn**, 0.125 **chia cho bề rộng vùng** (độ C):

$$\lim_{dx \to 0} P(20.5 < X \le 20.5 + dx)/dx = 0.125/°C$$

Một số tác giả dùng **ký hiệu khác** cho phân phối rời rạc và hàm mật độ; sách dùng **`P` cho cả hai** vì ít nhầm và phương trình thường **giống hệt**. Lưu ý: **xác suất là số không đơn vị**, còn **hàm mật độ có đơn vị** — ở đây là **nghịch đảo độ**.

#### Conditional probability (trang PDF 499–500)

Khi agent đã có evidence về các biến trước đó chưa biết, **prior không còn áp dụng được**; dùng **conditional / posterior probability**, ký hiệu $P(a \mid b)$ với `a`, `b` là **mệnh đề bất kỳ**, đọc là "xác suất của `a`, **cho rằng** tất cả những gì ta biết là `b`". Ví dụ $P(\text{cavity} \mid \text{toothache}) = 0.8$: nếu bệnh nhân được quan sát là **đau răng** và **chưa có thông tin nào khác**, xác suất sâu răng là **0.8**. Prior probability như $P(\text{cavity})$ xem được là **trường hợp riêng** $P(\text{cavity} \mid \{\})$ — điều kiện hoá trên **không evidence**. (trang PDF 499)

**Định nghĩa** (Eq. 13.1; **công thức hiển thị bị mất trong text layer** — xem cảnh báo #2; dạng dưới đây khớp với cách sách dùng lại nó ngay sau đó và ở Eq. 13.9/13.11):

$$P(a \mid b) = \frac{P(a \wedge b)}{P(b)} \qquad\text{đúng bất cứ khi nào } P(b) > 0$$

**Product rule** — suy trực tiếp:

$$P(a \wedge b) = P(a \mid b)\,P(b)$$

Sách nói product rule **dễ nhớ hơn**: để `a` **và** `b` cùng đúng, cần `b` đúng, **và** cần `a` đúng **khi biết** `b`. Cũng có thể **ngược lại**: $P(a \wedge b) = P(b \mid a)P(a)$ (nhờ **tính giao hoán của conjunction**).

**Dạng phân phối.** $P(X \mid Y)$ cho giá trị $P(X = x_i \mid Y = y_j)$ với **mọi** `i`, `j`. Áp product rule cho từng cặp giá trị rồi gộp thành **một** phương trình:

$$P(X, Y) = P(X \mid Y)\,P(Y)$$

Nhớ rằng đây là **một tập** phương trình liên hệ **từng ô** trong các bảng, **không phải** phép **nhân ma trận** các bảng. (footnote 5: toán tử `|` có **độ ưu tiên thấp nhất**, nên $P(a \wedge b \mid c \vee d)$ nghĩa $P((a \wedge b) \mid (c \vee d))$.)

**CẢNH BÁO: conditional probability KHÔNG phải logical implication có thêm bất định.** Câu $P(a \mid b) = 0.8$ **không** được hiểu là "**bất cứ khi nào** `b` đúng, kết luận $P(a)$ là 0.8". Sai ở **hai** điểm: (1) $P(a)$ **luôn** là **prior** của `a`, **không phải** posterior cho một evidence nào đó; (2) câu $P(a \mid b) = 0.8$ **chỉ liên quan trực tiếp** khi `b` là **evidence duy nhất** sẵn có. Khi có thêm thông tin `c`, degree of belief về `a` là $P(a \mid b \wedge c)$ — có thể **rất ít liên quan** tới $P(a \mid b)$; ví dụ `c` có thể **nói thẳng** `a` đúng hay sai. Nếu khám bệnh nhân **kêu đau răng** và **phát hiện sâu răng** thì có thêm evidence `cavity` và kết luận (hiển nhiên) $P(\text{cavity} \mid \text{toothache} \wedge \text{cavity}) = 1.0$. (trang PDF 500)

### 13.3 The axioms of probability (trang PDF 500–504)

Ba axiom cơ bản xác định **thang xác suất** và **hai đầu mút** (gọi là **Kolmogorov's axioms**, theo Andrei Kolmogorov — người chứng minh cách dựng toàn bộ phần còn lại của lý thuyết xác suất từ nền tảng đơn giản này):

1. **Mọi xác suất nằm giữa 0 và 1.** Với **mọi** mệnh đề `a`: $0 \le P(a) \le 1$.
2. **Mệnh đề necessarily true (valid) có xác suất 1; necessarily false (unsatisfiable) có xác suất 0**: $P(\text{true}) = 1$ và $P(\text{false}) = 0$.
3. **Xác suất của tuyển**:
$$P(a \vee b) = P(a) + P(b) - P(a \wedge b)$$
Cách nhớ: các trường hợp `a` đúng **cùng** các trường hợp `b` đúng **phủ hết** các trường hợp $a \vee b$ đúng, nhưng **cộng hai tập** thì **đếm giao hai lần**, nên phải **trừ** $P(a \wedge b)$.

Ba axiom chỉ nói về **prior** probability, **không** nói về conditional, vì conditional đã được **định nghĩa** bằng prior qua **Eq. (13.1)**. (trang PDF 500–501)

> **[KHÔNG RÕ: ba công thức hiển thị của axiom 1, 2, 3 bị mất trong text layer; raw chỉ còn câu chữ + mảnh "we need to subtract Y(a ∧ 6)".]** Dạng trên là dạng chuẩn mà chính đoạn văn sau đó dùng lại (phép dẫn $P(\neg a) = 1 - P(a)$ ở trang 502 chỉ đúng với axiom 3 dạng này), nên được trình bày để dùng, **không** phải suy đoán tự do.

#### (Khung) Cuộc tranh luận về nguồn gốc các con số xác suất (trang PDF 501–502)

Sách đặt một khung lớn bàn **nguồn và địa vị** của các con số xác suất:
- **Frequentist**: các con số **chỉ có thể** đến từ **thực nghiệm** — thử **100** người, thấy **10** người sâu răng thì nói xác suất sâu răng **xấp xỉ 0.1**. Theo quan điểm này, khẳng định "xác suất sâu răng là 0.1" nghĩa **0.1 là tỉ lệ sẽ quan sát được trong giới hạn vô số mẫu**; từ mẫu hữu hạn có thể **ước lượng** tỉ lệ thật và **tính độ chính xác** của ước lượng.
- **Objectivist**: xác suất là **thuộc tính thật của vũ trụ** — **propensity** của vật thể hành xử theo cách nào đó — **không** chỉ là mô tả degree of belief của người quan sát. Ví dụ đồng xu công bằng ra mặt ngửa với xác suất 0.5 là **propensity của chính đồng xu**; đo lường frequentist là **cố quan sát** các propensity ấy. Hầu hết nhà vật lý đồng ý **hiện tượng lượng tử** là **khách quan ngẫu nhiên**, nhưng bất định ở **thang vĩ mô** (ví dụ tung xu) thường đến từ **thiếu hiểu biết về điều kiện đầu** và **có vẻ không tương thích** với quan điểm propensity.
- **Subjectivist**: xác suất là **cách mô tả niềm tin của agent**, **không** có ý nghĩa vật lý bên ngoài. Điều này cho phép bác sĩ/nhà phân tích **tự đặt con số**: "theo ý tôi, xác suất sâu răng khoảng 0.1". Nhiều kỹ thuật **đáng tin hơn** — như **hệ thống đặt cược** ở trang 474 — được phát triển để **rút ra** đánh giá xác suất từ con người.
- **Kết luận**: ngay cả quan điểm frequentist **nghiêm ngặt** cũng **hàm chứa phân tích chủ quan**, nên **khác biệt có lẽ ít quan trọng trong thực hành**. **Reference class problem** minh hoạ sự **xâm nhập của chủ quan**: bác sĩ frequentist muốn biết khả năng bệnh nhân mắc bệnh, muốn xét các bệnh nhân **tương tự ở các điểm quan trọng** — tuổi, triệu chứng, có lẽ giới — xem **tỉ lệ nào** trong họ mắc bệnh. Nhưng nếu xét **mọi điều biết về bệnh nhân** — cân nặng **chính xác đến gam**, màu tóc, tên thời con gái của mẹ, v.v. — thì **không còn bệnh nhân nào giống hệt** ⇒ **không có reference class** để thu thập dữ liệu. Đây là vấn đề **nhức đầu** trong triết học khoa học.
- **Laplace's principle of indifference (1816)**: các mệnh đề **đối xứng về cú pháp** với evidence nên được gán **xác suất bằng nhau**. Nhiều tinh chỉnh được đề xuất, **đỉnh điểm** là nỗ lực của **Carnap và những người khác** xây một **inductive logic** chặt chẽ, tính được xác suất **đúng** cho **mọi** mệnh đề từ **mọi** tập quan sát. **Hiện được tin** rằng **không tồn tại** inductive logic **duy nhất**; mọi logic như vậy đều **dựa trên** một **prior probability distribution chủ quan**, tác dụng của nó **giảm dần** khi thu thập thêm quan sát.

#### Using the axioms of probability (trang PDF 502–503)

Dẫn **luật phủ định** quen thuộc bằng cách thay `¬a` cho `b` trong axiom 3:

$$P(a \vee \neg a) = P(a) + P(\neg a) - P(a \wedge \neg a) \quad\text{(axiom 3 với } b = \neg a)$$
$$P(\text{true}) = P(a) + P(\neg a) - P(\text{false}) \quad\text{(tương đương logic)}$$
$$1 = P(a) + P(\neg a) \quad\text{(axiom 2)}$$
$$\boxed{P(\neg a) = 1 - P(a)} \quad\text{(đại số)}$$

Dòng thứ ba **bản thân nó** là một sự kiện hữu ích và **mở rộng được** từ trường hợp Boolean sang **trường hợp rời rạc tổng quát**: cho biến rời rạc `D` có domain $\langle d_1, \ldots, d_n\rangle$ thì dễ chứng minh (Exercise 13.2)

$$\sum_{i=1}^{n} P(D = d_i) = 1 .$$

Tức **mọi phân phối xác suất trên một biến phải tổng bằng 1**. Cũng đúng rằng **mọi joint probability distribution** trên **một tập** biến bất kỳ **phải tổng bằng 1** — thấy được bằng cách tạo **một "megavariable"** có domain là **tích Descartes** domain các biến gốc. (footnote 6: với biến liên tục, **tổng thay bằng tích phân**: $\int_{-\infty}^{\infty} P(X = x)\,dx = 1$.)

**Eq. (13.2).** Mọi proposition `a` **tương đương** tuyển của mọi atomic event mà `a` **đúng**; gọi tập đó là $e(a)$. Atomic event **mutually exclusive**, nên xác suất **hội** của chúng **bằng 0** (axiom 2). Do đó từ axiom 3:

$$P(a) = \sum_{e \in e(a)} P(e) \tag{13.2}$$

Nghĩa là **xác suất một mệnh đề bằng tổng xác suất các atomic event nơi nó đúng**. Đây là **phương pháp đơn giản** tính xác suất của **mọi** mệnh đề khi có **full joint distribution** (dùng ngay ở mục 13.4).

#### Why the axioms of probability are reasonable (trang PDF 502–504)

Axiom xem được là **ràng buộc** lên tập niềm tin xác suất agent **được phép** giữ — **phần nào tương tự** trường hợp logic (logical agent **không thể** đồng thời tin $A$, $B$, và $\neg(A \wedge B)$). Nhưng có **phức tạp thêm**: trong logic, **định nghĩa ngữ nghĩa** của conjunction buộc **ít nhất một** trong ba niềm tin **sai trong thế giới**, nên giữ cả ba là **không hợp lý**. Với xác suất, câu nói **không** trực tiếp về thế giới mà về **trạng thái hiểu biết của chính agent**; vậy **vì sao** agent **không thể** giữ tập niềm tin sau đây, rõ ràng **vi phạm** axiom 3? (tức Eq. 13.3 dưới đây — xem cảnh báo #3)

$$P(a) = 0.4,\quad P(b) = 0.3,\quad P(a \vee b) = 0.8 \tag{13.3}$$

Câu hỏi này là chủ đề **nhiều thập kỷ** tranh luận gay gắt giữa người cho rằng xác suất là **hình thức hợp pháp duy nhất** của degree of belief và người đề xuất **cách tiếp cận khác**. Sách đưa **một** lập luận, công bố **1931** bởi **Bruno de Finetti**:

- **Chìa khoá**: liên hệ giữa **degree of belief** và **hành động**. Nếu agent có degree of belief nào đó về `a`, nó phải **nêu được tỉ lệ cược** mà ở đó nó **thờ ơ** giữa cược **thuận** và cược **nghịch** `a`.
- **Trò chơi**: Agent 1 nói "degree of belief của tôi về sự kiện `a` là **0.4**". Agent 2 **tự do chọn** cược thuận hay nghịch `a`, với **mức cược nhất quán** với degree of belief đã nêu: Agent 2 có thể cược **$4 ăn $6** rằng `a` sẽ xảy ra, **hoặc** cược **$6 ăn $4** rằng `a` **không** xảy ra (footnote 7: có thể lập luận rằng preference của agent giữa các số dư ngân hàng là **mất $1 không được bù** bằng **được $1** với cùng xác suất; một cách đáp là **làm mức cược đủ nhỏ**; phân tích của **Savage (1954)** né hẳn vấn đề).
- Nếu degree of belief **không phản ánh đúng** thế giới thì **dễ dự đoán** rằng agent sẽ **mất tiền dần** trước một agent đối lập có niềm tin **đúng hơn**.
- **de Finetti chứng minh điều mạnh hơn nhiều**: **nếu** Agent 1 nêu một tập degree of belief **vi phạm** axiom của probability theory **thì** tồn tại **một tổ hợp cược** của Agent 2 **bảo đảm** Agent 1 **mất tiền mọi lần**. Vậy nếu chấp nhận ý "agent nên **đặt tiền theo xác suất của mình**" thì phải chấp nhận **giữ niềm tin vi phạm axiom là không hợp lý**.
- **"Nếu không chịu cược thì sao?"** Trò chơi cược là **mô hình trừu tượng** cho **tình huống ra quyết định** mà **mọi agent không tránh được** ở **mọi khoảnh khắc**: **mọi** hành động (kể cả **không hành động**) là một **kiểu cược**, và **mọi** kết cục xem được là **payoff** của cược. **Từ chối cược giống như từ chối cho thời gian trôi.**

**Ví dụ số (Figure 13.2).** Agent 1 có tập niềm tin ở Eq. (13.3): $P(a) = 0.4$, $P(b) = 0.3$, $P(a \vee b) = 0.8$. Nếu Agent 2 chọn cược **$4 vào `a`**, **$3 vào `b`**, **$2 vào $\neg(a \vee b)$** (tỉ lệ **4:6**, **3:7**, **2:8**) thì Agent 1 **luôn mất tiền**, bất kể kết cục của `a` và `b`:

| Cược của Agent 2 | Tỉ lệ | $a \wedge b$ | $a \wedge \neg b$ | $\neg a \wedge b$ | $\neg a \wedge \neg b$ |
|---|---|---|---|---|---|
| `a` | 4 ăn 6 | −6 | −6 | +4 | +4 |
| `b` | 3 ăn 7 | −7 | +3 | −7 | +3 |
| $\neg(a \vee b)$ | 2 ăn 8 | +2 | +2 | +2 | −8 |
| **Tổng cho Agent 1** | | **−11** | **−1** | **−1** | **−1** |

*(Bảng trên dựng lại từ các con số trong raw; raw in các cột giá trị thành "−6 −6 4 4 / −7 3 −7 3 / 2 2 2 −8 / −1 −1 −1 −1". Dòng tổng của cột $a \wedge b$ trong raw không đọc được — xem cảnh báo #4; các cột còn lại đều cho **−1**, tức **luôn lỗ**, đúng như kết luận của sách.)*

*(Các lập luận mạnh khác cho việc dùng xác suất: **Cox (1946)** và **Carnap (1950)**. Sách thừa nhận: "thế giới là như nó là", nên **thực nghiệm** đôi khi **nói to hơn** chứng minh — **thành công của các hệ lý luận dựa trên xác suất** đã **hiệu quả hơn** trong việc **thuyết phục người khác**.)* (trang PDF 504)

### 13.4 Inference using full joint distributions (trang PDF 504–506)

**Probabilistic inference** = tính **posterior** của mệnh đề truy vấn từ **evidence quan sát**. Mục này dùng **full joint distribution** làm **"knowledge base"** để **suy ra đáp án cho mọi câu hỏi**, và giới thiệu vài kỹ thuật thao tác phương trình xác suất.

**Miền ví dụ:** ba biến Boolean `Toothache`, `Cavity`, `Catch` (que thăm thép "nasty" của nha sĩ **mắc** vào răng). Full joint là bảng **2 × 2 × 2** (Figure 13.3):

| | toothache | | ¬toothache | |
|---|---|---|---|---|
| | **catch** | **¬catch** | **catch** | **¬catch** |
| **cavity** | 0.108 | 0.012 | 0.072 | 0.008 |
| **¬cavity** | 0.016 | 0.064 | 0.144 | 0.576 |

Các ô **cộng lại bằng 1** (đúng như axiom đòi hỏi). *[Kiểm chứng số học: hàng `cavity` = 0.108+0.012+0.072+0.008 = **0.2**; hàng `¬cavity` = 0.016+0.064+0.144+0.576 = **0.8** — khớp với $P(\text{cavity}) = 0.2$ mà sách tính ngay dưới. Ô `¬toothache ∧ ¬catch ∧ cavity` in trong raw là "0.0108" do OCR dính chữ `l` của `¬catch`; giá trị đúng là **0.008**.]*

**Tính xác suất bằng Eq. (13.2).** Có **sáu** atomic event mà `cavity ∨ toothache` đúng:

$$P(\text{cavity} \vee \text{toothache}) = 0.108 + 0.012 + 0.072 + 0.008 + 0.016 + 0.064 = 0.28$$

**Marginalization (summing out).** Việc **rất thường** gặp là **trích** phân phối trên **một tập con** biến hoặc **một** biến. Cộng các ô ở **hàng đầu** cho **marginal probability** của `cavity`:

$$P(\text{cavity}) = 0.108 + 0.012 + 0.072 + 0.008 = 0.2$$

Quá trình này gọi là **marginalization** (hay **summing out**) vì các biến **khác** `Cavity` bị **cộng ra**. Luật tổng quát với hai tập biến `Y`, `Z` bất kỳ (Eq. 13.4; footnote 8: tên gọi bắt nguồn từ **thói quen của chuyên viên tính toán bảo hiểm** ghi tổng tần suất quan sát được ở **lề** bảng bảo hiểm):

$$P(Y) = \sum_{z} P(Y, z) \tag{13.4}$$

**Conditioning (Eq. 13.5).** Biến thể của luật trên, dùng **conditional probability** thay vì joint, nhờ product rule:

$$P(Y) = \sum_{z} P(Y \mid z)\,P(z) \tag{13.5}$$

Marginalization và conditioning sẽ là **công cụ hữu ích** cho **mọi loại** dẫn xuất với biểu thức xác suất.

**Conditional probability từ full joint.** Trước hết dùng **Eq. (13.1)** để có biểu thức theo **xác suất vô điều kiện**, rồi **đánh giá** từ full joint:

$$P(\text{cavity} \mid \text{toothache}) = \frac{P(\text{cavity} \wedge \text{toothache})}{P(\text{toothache})}$$

$$= \frac{0.108 + 0.012}{0.108 + 0.012 + 0.016 + 0.064} = \frac{0.12}{0.2} = 0.6$$

Kiểm tra lại, cũng tính được xác suất **không** sâu răng khi đau răng:

$$P(\neg\text{cavity} \mid \text{toothache}) = \frac{P(\neg\text{cavity} \wedge \text{toothache})}{P(\text{toothache})} = \frac{0.016 + 0.064}{0.2} = 0.4$$

**Normalization constant.** Trong hai phép tính trên, số hạng $1/P(\text{toothache})$ **không đổi**, **bất kể** tính cho giá trị nào của `Cavity`. Thực ra nó xem được là **hằng chuẩn hoá** cho phân phối $P(\text{Cavity} \mid \text{toothache})$, **bảo đảm** phân phối **cộng lại bằng 1**. Suốt các chương về xác suất, sách dùng $\alpha$ cho các hằng như vậy:

$$P(\text{Cavity} \mid \text{toothache}) = \alpha\, P(\text{Cavity}, \text{toothache})$$
$$= \alpha\, [P(\text{Cavity}, \text{toothache}, \text{catch}) + P(\text{Cavity}, \text{toothache}, \neg\text{catch})]$$
$$= \alpha\, [(0.108, 0.016) + (0.012, 0.064)] = \alpha\,(0.12, 0.08) = \langle 0.6, 0.4 \rangle .$$

**Thủ tục suy luận tổng quát (Eq. 13.6).** Ký hiệu: `X` = **query variable** (`Cavity`), `E` = tập **evidence variables** (`Toothache`), `e` = giá trị quan sát của chúng, `Y` = các biến **chưa quan sát** còn lại (`Catch`). Truy vấn $P(X \mid e)$:

$$P(X \mid e) = \alpha\, P(X, e) = \alpha \sum_{y} P(X, e, y) \tag{13.6}$$

tổng lấy trên **mọi** `y` (mọi tổ hợp giá trị của các biến chưa quan sát `Y`). Lưu ý: `X`, `E`, `Y` **cùng nhau** tạo thành **tập biến đầy đủ** của miền, nên $P(X, e, y)$ **chỉ là một tập con** các xác suất trong full joint.

Mã giả (Figure 13.4; đã sửa lỗi OCR):

```text
function ENUMERATE-JOINT-ASK(X, e, P) returns a distribution over X
    inputs: X, the query variable
            e, observed values for variables E
            P, a joint distribution on variables {X} ∪ E ∪ Y   // Y = hidden variables
    Q(X) ← a distribution over X, initially empty
    for each value x_i of X do
        Q(x_i) ← ENUMERATE-JOINT(x_i, e, Y, [], P)
    return NORMALIZE(Q(X))

function ENUMERATE-JOINT(X, e, vars, values, P) returns a real number
    if EMPTY?(vars) then return P(x, e, values)
    Y ← FIRST(vars)
    return Σ_y ENUMERATE-JOINT(X, e, REST(vars), [y | values], P)
```

Thuật toán **lặp** trên các giá trị của `X` và các giá trị của `Y` để **liệt kê mọi atomic event** với `e` cố định, **cộng** xác suất của chúng từ bảng joint, rồi **chuẩn hoá** kết quả.

**Độ phức tạp & vì sao không dùng được.** Với full joint trong tay, `ENUMERATE-JOINT-ASK` là thuật toán **hoàn chỉnh** trả lời truy vấn xác suất cho biến rời rạc. Nhưng nó **không scale**: với miền `n` biến Boolean cần **bảng vào cỡ $O(2^n)$** và mất **$O(2^n)$ thời gian** xử lý bảng. Bài toán thực tế có thể có **hàng trăm, hàng nghìn** random variable, không chỉ ba; **định nghĩa** số xác suất khổng lồ như vậy **nhanh chóng hoàn toàn bất khả thi** — **kinh nghiệm cần để ước lượng từng ô riêng biệt đơn giản là không thể có**. Vì vậy full joint dạng bảng **không phải công cụ thực dụng**, mà nên xem là **nền tảng lý thuyết** để xây cách tiếp cận hiệu quả hơn (chương 14). (trang PDF 506)

### 13.5 Independence (trang PDF 506–508)

Mở rộng full joint ở Figure 13.3 thêm biến thứ tư `Weather`: $P(\text{Toothache}, \text{Catch}, \text{Cavity}, \text{Weather})$ có **32 ô** (vì `Weather` có **bốn** giá trị) — tức **bốn "bản"** của bảng Figure 13.3, mỗi bản cho một loại thời tiết. Câu hỏi tự nhiên: các bản này **liên hệ** thế nào với nhau và với bảng ba biến gốc? Ví dụ $P(\text{toothache}, \text{catch}, \text{cavity}, \text{Weather} = \text{cloudy})$ và $P(\text{toothache}, \text{catch}, \text{cavity})$ liên hệ ra sao?

Theo product rule:

$$P(\text{toothache}, \text{catch}, \text{cavity}, \text{Weather}=\text{cloudy}) = P(\text{Weather}=\text{cloudy} \mid \text{toothache}, \text{catch}, \text{cavity})\,P(\text{toothache}, \text{catch}, \text{cavity}).$$

Trừ khi "làm nghề thần linh", **không nên** tưởng tượng rằng vấn đề răng của mình **ảnh hưởng** thời tiết. Do đó khẳng định sau là hợp lý (Eq. 13.7):

$$P(\text{Weather}=\text{cloudy} \mid \text{toothache}, \text{catch}, \text{cavity}) = P(\text{Weather}=\text{cloudy}) \tag{13.7}$$

Từ đó:

$$P(\text{toothache}, \text{catch}, \text{cavity}, \text{weather}=\text{cloudy}) = P(\text{Weather}=\text{cloudy})\,P(\text{toothache}, \text{catch}, \text{cavity})$$

và tổng quát:

$$P(\text{Toothache}, \text{Catch}, \text{Cavity}, \text{Weather}) = P(\text{Toothache}, \text{Catch}, \text{Cavity})\,P(\text{Weather}).$$

Vậy bảng **32 ô** dựng được từ **một** bảng **8 ô** cộng **một** bảng **4 ô** (Figure 13.5a). Tính chất đã dùng gọi là **independence** (còn **marginal independence**, **absolute independence**): thời tiết **độc lập** với vấn đề răng. Independence giữa hai **mệnh đề** `a` và `b` (Eq. 13.8 — **ba dạng tương đương**, Exercise 13.7):

$$P(a \mid b) = P(a) \quad\text{hoặc}\quad P(b \mid a) = P(b) \quad\text{hoặc}\quad P(a \wedge b) = P(a)P(b) \tag{13.8}$$

Independence giữa hai **biến** `X`, `Y` (cũng **tương đương**):

$$P(X \mid Y) = P(X) \quad\text{hoặc}\quad P(Y \mid X) = P(Y) \quad\text{hoặc}\quad P(X, Y) = P(X)P(Y)$$

**Nguồn và giới hạn.** Independence assertion thường **dựa trên hiểu biết miền**; chúng có thể **giảm mạnh** lượng thông tin cần để chỉ định full joint: nếu **toàn bộ** tập biến chia được thành các **tập con độc lập** thì full joint **factor** thành các joint **riêng** trên các tập con đó. Ví dụ joint trên kết cục `n` lần **tung đồng xu độc lập** $P(C_1, \ldots, C_n)$ biểu diễn được bằng **tích** của `n` phân phối một biến $P(C_i)$ (Figure 13.5b). Ở mức thực dụng hơn: sự **độc lập** giữa nha khoa và khí tượng là **điều tốt**, vì nếu không thì **hành nghề nha khoa** có thể **đòi hỏi hiểu biết sâu về khí tượng** và **ngược lại**.

Nhưng: **tách sạch toàn bộ tập biến bằng independence là RẤT HIẾM**. **Bất cứ khi nào** có **mối liên hệ** — dù **gián tiếp** — giữa hai biến, independence **không còn đúng**. Hơn nữa, ngay cả các tập con **độc lập** cũng có thể **khá lớn**: nha khoa có thể liên quan **hàng chục bệnh** và **hàng trăm triệu chứng**, tất cả **liên quan nhau**. Để xử lý những bài toán này cần phương pháp **tinh tế hơn** khái niệm independence thẳng thắn. (trang PDF 508)

### 13.6 Bayes' rule and its use (trang PDF 508–511)

Product rule viết được **hai dạng** (nhờ **tính giao hoán của conjunction**):

$$P(a \wedge b) = P(a \mid b)\,P(b) \qquad\text{và}\qquad P(a \wedge b) = P(b \mid a)\,P(a)$$

**Đồng nhất hai vế phải** rồi **chia cho $P(a)$**, được **Bayes' rule** (hay **Bayes' law**, **Bayes' theorem** — footnote 9: theo quy tắc 1 ở trang 1 của *The Elements of Style* của Strunk and White thì nên viết **Bayes's**; nhưng **Bayes'** thông dụng hơn):

$$P(b \mid a) = \frac{P(a \mid b)\,P(b)}{P(a)} \tag{13.9}$$

"Phương trình đơn giản này **là nền** cho **mọi hệ thống AI hiện đại** về suy luận xác suất." Trường hợp **biến đa giá trị** viết trong ký hiệu `P`:

$$P(Y \mid X) = \frac{P(X \mid Y)\,P(Y)}{P(X)}$$

(lại là **một tập** phương trình, mỗi phương trình cho một giá trị cụ thể của các biến). Và dạng **tổng quát hơn, điều kiện hoá trên background evidence `e`** (Eq. 13.10):

$$P(Y \mid X, e) = \frac{P(X \mid Y, e)\,P(Y \mid e)}{P(X \mid e)} \tag{13.10}$$

#### Applying Bayes' rule: the simple case (trang PDF 509–510)

Bề ngoài, Bayes' rule **có vẻ không hữu ích**: cần **ba** số hạng — **một** xác suất có điều kiện và **hai** xác suất vô điều kiện — chỉ để tính **một** xác suất có điều kiện. Nhưng nó **hữu ích trong thực tế** vì **nhiều trường hợp** ta **đã có** ước lượng tốt cho ba số đó và cần tính **số thứ tư**. Trong **chẩn đoán y khoa**, ta thường có **xác suất có điều kiện theo quan hệ nhân quả** và muốn suy ra **chẩn đoán**.

Bác sĩ biết bệnh **viêm màng não** gây **cứng cổ** ở khoảng **50%** trường hợp. Bác sĩ cũng biết vài sự kiện vô điều kiện: prior probability bệnh nhân viêm màng não là **1/50 000**; prior probability bất kỳ bệnh nhân nào có cứng cổ là **1/20**. Gọi `s` = bệnh nhân cứng cổ, `m` = bệnh nhân viêm màng não:

$$P(s \mid m) = 0.5,\qquad P(m) = 1/50{,}000,\qquad P(s) = 1/20$$

$$P(m \mid s) = \frac{P(s \mid m)\,P(m)}{P(s)} = \frac{0.5 \times \frac{1}{50{,}000}}{\frac{1}{20}} = \frac{0.5 \times 20}{50{,}000} = \frac{10}{50{,}000} = \frac{1}{5{,}000} = 0.0002$$

Tức **chỉ 1 trong 5000** bệnh nhân cứng cổ bị viêm màng não. Lưu ý: dù cứng cổ được viêm màng não **chỉ định khá mạnh** (xác suất **0.5**), xác suất viêm màng não ở bệnh nhân **vẫn nhỏ** — vì **prior của cứng cổ cao hơn nhiều** prior của viêm màng não. *[Kiểm chứng: $0.5 \times 2\times10^{-5} = 10^{-5}$; chia cho $0.05$ được $2\times10^{-4} = 1/5000$ — khớp câu "1 in 5000" của sách. Raw in "1150,000" và "1120" do OCR dấu `/`: đúng là **1/50 000** và **1/20**.]*

**Tránh phải ước lượng $P(s)$.** Mục 13.4 đã chỉ cách **tránh đánh giá xác suất của evidence** bằng cách tính **posterior cho từng giá trị** của query variable (ở đây `m` và `¬m`) rồi **chuẩn hoá**:

$$P(M \mid s) = \alpha\,\langle P(s \mid m)P(m),\ P(s \mid \neg m)P(\neg m)\rangle$$

Vậy để dùng cách này phải ước lượng $P(s \mid \neg m)$ **thay cho** $P(s)$ — **không có bữa trưa miễn phí**: đôi khi cách này **dễ hơn**, đôi khi **khó hơn**. Dạng tổng quát của Bayes' rule **kèm chuẩn hoá** (Eq. 13.11):

$$P(Y \mid X) = \alpha\, P(X \mid Y)\,P(Y) \tag{13.11}$$

với $\alpha$ là **hằng chuẩn hoá** cần để các phần tử của $P(Y \mid X)$ **cộng lại bằng 1**.

**Vì sao có sẵn xác suất theo một chiều mà không có chiều kia?** Trong miền viêm màng não, có thể bác sĩ biết **cứng cổ ngụ ý viêm màng não trong 1/5000 trường hợp** — tức có **thông tin định lượng theo hướng chẩn đoán** (từ triệu chứng tới nguyên nhân); bác sĩ như vậy **không cần** Bayes' rule. Nhưng **tri thức chẩn đoán thường MONG MANH hơn tri thức nhân quả**:
- Nếu có **dịch** viêm màng não đột ngột, xác suất vô điều kiện $P(m)$ **tăng**. Bác sĩ suy **trực tiếp** $P(m \mid s)$ từ quan sát thống kê bệnh nhân **trước dịch** sẽ **không biết** cập nhật thế nào; bác sĩ **tính** $P(m \mid s)$ từ **ba** giá trị kia sẽ thấy $P(m \mid s)$ phải **tăng tỉ lệ** với $P(m)$.
- Quan trọng nhất: thông tin **nhân quả** $P(s \mid m)$ **KHÔNG bị ảnh hưởng** bởi dịch, vì nó **chỉ phản ánh cách viêm màng não hoạt động**. Dùng loại tri thức **nhân quả / dựa trên mô hình** trực tiếp này cho **tính bền vững then chốt** để hệ xác suất **khả thi trong thế giới thật**.

#### Using Bayes' rule: combining evidence (trang PDF 510–511)

Bayes' rule hữu ích cho truy vấn **điều kiện trên MỘT** evidence (cứng cổ). Điều gì xảy ra với **hai hay nhiều** evidence? Nha sĩ kết luận được gì nếu **que thăm mắc** vào răng **đang đau**? Nếu biết full joint (Figure 13.3) thì **đọc thẳng** được đáp án:

$$P(\text{Cavity} \mid \text{toothache} \wedge \text{catch}) = \alpha\,\langle 0.108, 0.016\rangle \approx \langle 0.871, 0.129\rangle .$$

Nhưng cách này **không scale** lên số biến lớn. Thử dùng Bayes' rule để **viết lại**:

$$P(\text{Cavity} \mid \text{toothache} \wedge \text{catch}) = \alpha\, P(\text{toothache} \wedge \text{catch} \mid \text{Cavity})\,P(\text{Cavity}) \tag{13.12}$$

Để dạng này **chạy được**, phải biết xác suất có điều kiện của **conjunction** `toothache ∧ catch` cho **từng** giá trị `Cavity`. Có thể **khả thi** với **hai** evidence variable, nhưng **lại không scale**: nếu có `n` evidence variable khả dĩ (X-quang, chế độ ăn, vệ sinh răng miệng…), có **$2^n$ tổ hợp** giá trị quan sát mà ta cần biết xác suất có điều kiện ⇒ **thà quay lại dùng full joint**. **Chính điều này** khiến các nhà nghiên cứu **đầu tiên rời bỏ** probability theory để tìm phương pháp **xấp xỉ** tổ hợp evidence — **cho đáp án sai** nhưng cần **ít số hơn** để có **đáp án nào đó**.

**Lối ra: conditional independence.** Thay vì đi con đường đó, cần **thêm khẳng định** về miền để **đơn giản hoá** biểu thức; khái niệm independence (mục 13.5) **gợi ý** nhưng cần **tinh chỉnh**. Sẽ **hay** nếu `Toothache` và `Catch` **độc lập**, nhưng **chúng không**: nếu que thăm mắc vào răng thì **có lẽ** có sâu răng, và điều đó **có lẽ gây** đau răng. Tuy nhiên, hai biến này **độc lập khi cho trước** sự **có mặt hay vắng mặt** của sâu răng: mỗi biến **do sâu răng trực tiếp gây ra**, nhưng **không** biến nào có **effect trực tiếp** lên biến kia — đau răng phụ thuộc **trạng thái dây thần kinh trong răng**, còn **độ chính xác của que thăm** phụ thuộc **tay nghề nha sĩ**, mà đau răng **không liên quan** (footnote 10: giả định **bệnh nhân và nha sĩ là hai người khác nhau**). Về toán học:

$$P(\text{toothache} \wedge \text{catch} \mid \text{Cavity}) = P(\text{toothache} \mid \text{Cavity})\,P(\text{catch} \mid \text{Cavity}) \tag{13.13}$$

Phương trình này biểu đạt **conditional independence** của `toothache` và `catch` **cho** `Cavity`. Thay vào Eq. (13.12):

$$P(\text{Cavity} \mid \text{toothache} \wedge \text{catch}) = \alpha\, P(\text{toothache} \mid \text{Cavity})\,P(\text{catch} \mid \text{Cavity})\,P(\text{Cavity})$$

Bây giờ **yêu cầu thông tin GIỐNG HỆT** trường hợp suy luận với **từng** evidence riêng: prior $P(\text{Cavity})$ của query variable và xác suất có điều kiện của **từng** effect **cho** nguyên nhân của nó.

**Định nghĩa tổng quát.** Conditional independence của hai biến `X`, `Y` **cho** biến thứ ba `Z`:

$$P(X, Y \mid Z) = P(X \mid Z)\,P(Y \mid Z)$$

Trong miền nha khoa, hợp lý khi khẳng định conditional independence của `Toothache` và `Catch` cho `Cavity` (Eq. 13.14):

$$P(\text{Toothache}, \text{Catch} \mid \text{Cavity}) = P(\text{Toothache} \mid \text{Cavity})\,P(\text{Catch} \mid \text{Cavity}) \tag{13.14}$$

Lưu ý: khẳng định này **mạnh hơn** Eq. (13.13) — Eq. (13.13) chỉ khẳng định **độc lập cho các giá trị cụ thể** của `Toothache` và `Catch`. Như với absolute independence ở Eq. (13.8), **hai dạng tương đương** cũng dùng được:

$$P(X \mid Y, Z) = P(X \mid Z) \quad\text{và}\quad P(Y \mid X, Z) = P(Y \mid Z)$$

**Vì sao nó cho phép scale.** Cũng như absolute independence, conditional independence **phân rã** full joint thành **các mảnh nhỏ hơn**:

$$P(\text{Toothache}, \text{Catch}, \text{Cavity}) = P(\text{Toothache}, \text{Catch} \mid \text{Cavity})\,P(\text{Cavity})\ \text{(product rule)}$$
$$= P(\text{Toothache} \mid \text{Cavity})\,P(\text{Catch} \mid \text{Cavity})\,P(\text{Cavity})\ \text{[dùng (13.14)]}$$

Vậy bảng **lớn** ban đầu phân rã thành **ba bảng nhỏ**. Bảng gốc có **bảy** con số **độc lập** ($2^3 - 1$, vì các số phải cộng lại bằng 1); các bảng nhỏ chứa **năm** con số độc lập ($2 \times (2^1 - 1)$ cho **mỗi** phân phối xác suất có điều kiện, cộng $2^1 - 1$ cho prior trên `Cavity`). Có thể **không thấy** đây là **thắng lợi lớn**, nhưng điểm là: với `n` triệu chứng **đều conditionally independent** cho `Cavity`, kích thước biểu diễn **tăng theo $O(n)$** thay vì **$O(2^n)$**. Vậy conditional independence assertion **cho phép hệ xác suất scale**; hơn nữa chúng **phổ biến hơn nhiều** so với absolute independence assertion. Về mặt khái niệm, `Cavity` **tách (separates)** `Toothache` và `Catch` vì nó là **nguyên nhân trực tiếp của cả hai**. Việc **phân rã** miền xác suất lớn thành các **tập con liên kết yếu** nhờ conditional independence là **một trong những phát triển quan trọng nhất** trong lịch sử gần đây của AI.

**Naive Bayes model.** Miền nha khoa minh hoạ **mẫu thường gặp**: **một nguyên nhân** ảnh hưởng trực tiếp tới **một số effect**, và **mọi effect conditionally independent** cho nguyên nhân. Full joint:

$$P(\text{Cause}, \text{Effect}_1, \ldots, \text{Effect}_n) = P(\text{Cause}) \prod_{i=1}^{n} P(\text{Effect}_i \mid \text{Cause})$$

Phân phối như vậy gọi là **naive Bayes model** — "naive" vì nó **thường được dùng** (như **giả định đơn giản hoá**) trong những trường hợp các biến "effect" **không** conditionally independent cho biến nguyên nhân. (Naive Bayes model đôi khi được gọi là **Bayesian classifier** — cách dùng **hơi cẩu thả** khiến những người Bayesian **chính hiệu** gọi nó là **idiot Bayes model**.) **Trong thực tế**, hệ naive Bayes có thể **chạy tốt đáng ngạc nhiên**, **kể cả khi** giả định independence **không đúng**. Chương 20 mô tả cách **học** phân phối naive Bayes từ quan sát. (trang PDF 511–512)

### 13.7 The wumpus world revisited (trang PDF 512–515)

Bất định trong wumpus world phát sinh vì sensor cho thông tin **một phần, cục bộ**. Figure 13.6 cho tình huống mỗi ô trong ba ô **tới được** — `[1,3]`, `[2,2]`, `[3,1]` — **có thể** chứa pit. **Suy luận logic thuần** **không kết luận được gì** về ô nào **có khả năng an toàn hơn**, nên logical agent có thể **buộc phải chọn ngẫu nhiên**; probabilistic agent **làm tốt hơn nhiều**. Mục tiêu: tính **xác suất mỗi ô trong ba ô chứa pit** (bỏ qua wumpus và vàng). Hai tính chất liên quan của wumpus world: **(1)** pit gây **breeze** ở **mọi ô lân cận**; **(2)** mỗi ô **khác `[1,1]`** chứa pit với **xác suất 0.2**. (trang PDF 512)

**Biến.** Như trường hợp propositional logic, cần **một** biến Boolean $P_{ij}$ cho mỗi ô, **đúng khi và chỉ khi** ô `[i, j]` **thực sự** chứa pit. Cũng có biến Boolean $B_{ij}$ **đúng khi và chỉ khi** ô `[i, j]` **có breeze**; chỉ **đưa các biến này vào cho các ô ĐÃ QUAN SÁT** — ở đây là `[1,1]`, `[1,2]`, `[2,1]`. (trang PDF 512)

**Full joint.** $P(P_{1,1}, \ldots, P_{4,4}, B_{1,1}, B_{1,2}, B_{2,1})$. Theo product rule:

$$P(P_{1,1}, \ldots, P_{4,4}, B_{1,1}, B_{1,2}, B_{2,1}) = P(B_{1,1}, B_{1,2}, B_{2,1} \mid P_{1,1}, \ldots, P_{4,4})\,P(P_{1,1}, \ldots, P_{4,4})$$

Phân rã này cho thấy **giá trị joint** nên là bao nhiêu: **số hạng thứ nhất** là xác suất có điều kiện của **một cấu hình breeze** cho **một cấu hình pit** — **bằng 1 nếu** các breeze **kề** các pit và **0 nếu không**. **Số hạng thứ hai** là **prior** của cấu hình pit; mỗi ô chứa pit với xác suất **0.2, độc lập** với các ô khác, nên (Eq. 13.15):

$$P(P_{1,1}, \ldots, P_{4,4}) = \prod_{i,j=1,1}^{4,4} P(P_{i,j}) \tag{13.15}$$

Với cấu hình có **`n` pit**, giá trị này là **$0.2^n \times 0.8^{16-n}$**.

**Evidence.** Ở tình huống Figure 13.6(a), evidence gồm **breeze (hoặc không breeze) quan sát được ở mỗi ô đã thăm**, cộng với **sự kiện mỗi ô đó không chứa pit**. Viết tắt: $b = \neg b_{1,1} \wedge b_{1,2} \wedge b_{2,1}$ và $\text{known} = \neg p_{1,1} \wedge \neg p_{1,2} \wedge \neg p_{2,1}$. Truy vấn: $P(P_{1,3} \mid \text{known}, b)$ — **khả năng `[1,3]` chứa pit** với các quan sát tới nay. (trang PDF 513)

**Tổng trực tiếp: 4096 hạng.** Theo Eq. (13.6):

$$P(P_{1,3} \mid \text{known}, b) = \alpha \sum_{\text{unknown}} P(P_{1,3}, \text{unknown}, \text{known}, b)$$

với `Unknown` là **biến tổ hợp** gồm các biến $P_{ij}$ cho các ô **khác** các ô `Known` **và** ô truy vấn `[1,3]`. Full joint **đã được chỉ định** nên **xong** — **trừ khi** ta **quan tâm đến tính toán**. Có **12** ô chưa biết ⇒ tổng có **$2^{12} = 4096$** hạng; nói chung tổng **tăng hàm mũ** theo số ô.

**Trực giác: các ô khác KHÔNG liên quan.** Nội dung `[4,4]` **không ảnh hưởng** việc `[1,3]` có pit. Đặt **`Fringe`** = các biến (**khác** biến truy vấn) **kề các ô đã thăm** — ở đây chỉ `[2,2]` và `[3,1]`; **`Other`** = các biến cho các ô chưa biết **còn lại** — ở đây **10** ô khác (Figure 13.6b). **Insight then chốt**: các breeze quan sát được **conditionally independent** với các biến khác, **cho** các biến `known`, `fringe` và `query`. Phần còn lại là "chuyện nhỏ của đại số":

$$P(p_{1,3} \mid \text{known}, b) = \alpha \sum_{\text{unknown}} P(b \mid p_{1,3}, \text{known}, \text{unknown})\,P(p_{1,3}, \text{known}, \text{unknown}) \quad\text{(product rule)}$$
$$= \alpha \sum_{\text{fringe}} \sum_{\text{other}} P(b \mid \text{known}, \text{fringe}, \text{other})\,P(p_{1,3}, \text{known}, \text{fringe}, \text{other})$$
$$= \alpha \sum_{\text{fringe}} \sum_{\text{other}} P(b \mid \text{known}, \text{fringe})\,P(p_{1,3}, \text{known}, \text{fringe}, \text{other})$$

(bước cuối dùng conditional independence). **Số hạng thứ nhất không phụ thuộc** các biến khác nên **đưa tổng vào trong**:

$$P(P_{1,3} \mid \text{known}, b) = \alpha \sum_{\text{fringe}} P(b \mid \text{known}, P_{1,3}, \text{fringe}) \sum_{\text{other}} P(P_{1,3}, \text{known}, \text{fringe}, \text{other})$$

Theo independence (như Eq. 13.15), **prior factor** được và các số hạng **sắp xếp lại**:

$$= \alpha \sum_{\text{fringe}} P(b \mid \text{known}, P_{1,3}, \text{fringe}) \sum_{\text{other}} P(P_{1,3})P(\text{known})P(\text{fringe})P(\text{other})$$
$$= \alpha\, P(\text{known})P(P_{1,3}) \sum_{\text{fringe}} P(b \mid \text{known}, P_{1,3}, \text{fringe})\,P(\text{fringe}) \sum_{\text{other}} P(\text{other})$$
$$= \alpha' \sum_{\text{fringe}} P(P_{1,3})\,P(b \mid \text{known}, P_{1,3}, \text{fringe})\,P(\text{fringe})$$

(bước cuối **gộp** $P(\text{known})$ vào hằng chuẩn hoá và dùng $\sum_{\text{other}} P(\text{other}) = 1$). Bây giờ tổng trên các biến `fringe` — $P_{2,2}$ và $P_{3,1}$ — **chỉ còn BỐN số hạng**. Dùng independence và conditional independence đã **loại hoàn toàn** các ô khác khỏi xét. Lưu ý: $P(b \mid \text{known}, \text{fringe})$ **bằng 1 khi** fringe **nhất quán** với các quan sát breeze và **0 nếu không**; vậy với mỗi giá trị của $P_{1,3}$, ta **cộng trên các model logic** của biến `fringe` **nhất quán** với các sự kiện `known` (so với việc **liệt kê model** ở Figure 7.5). (trang PDF 514)

**Tính số.** Các model và prior $P(\text{fringe})$ của chúng ở Figure 13.7 (model có $P_{2,2} = \text{true}$: **ba** model với **hai hoặc ba** pit; model có $P_{1,3} = \text{false}$: **hai** model với **một hoặc hai** pit). Ta có:

$$P(P_{1,3} \mid \text{known}, b) = \alpha' \langle\, 0.2(0.04 + 0.16 + 0.16),\ 0.8(0.04 + 0.16) \,\rangle = \alpha' \langle\, 0.072,\ 0.16 \,\rangle = \langle 0.31,\ 0.69\rangle$$

Tức **`[1,3]` (và `[3,1]` do đối xứng) chứa pit với xác suất xấp xỉ 31%**. Một phép tính tương tự (**bạn đọc có thể tự làm**) cho thấy **`[2,2]` chứa pit với xác suất xấp xỉ 86%**. Wumpus agent **NHẤT ĐỊNH phải tránh `[2,2]`!** *[Kiểm chứng chuẩn hoá: $0.072 + 0.16 = 0.232$; $0.072/0.232 = 0.3103$; $0.16/0.232 = 0.6897$ — khớp $\langle 0.31, 0.69\rangle$.]* (trang PDF 514)

**Kết luận của mục.** Ngay cả bài toán **trông có vẻ phức tạp** cũng **phát biểu chính xác** được trong probability theory và **giải** được bằng **thuật toán đơn giản**. Để có nghiệm **hiệu quả**, dùng **independence và conditional independence** để **đơn giản hoá** các tổng cần tính; các quan hệ này **thường tương ứng** với **hiểu biết tự nhiên** của ta về cách phân rã bài toán. Chương tiếp theo phát triển **biểu diễn hình thức** cho các quan hệ đó cùng **thuật toán** thao tác trên biểu diễn để suy luận xác suất **hiệu quả**. (trang PDF 515)

### 13.8 Summary (trang PDF 515–516)

1. Chương lập luận rằng **xác suất là cách đúng** để lý luận về bất định. Bất định phát sinh do **cả laziness và ignorance**; nó **không tránh được** trong thế giới phức tạp, năng động, hoặc **không truy cập được**.
2. Bất định nghĩa là **nhiều đơn giản hoá** khả dĩ với **suy luận diễn dịch** **không còn hợp lệ**.
3. Xác suất biểu đạt **việc agent không thể đi tới quyết định dứt khoát** về tính đúng của một câu; xác suất **tóm tắt niềm tin** của agent.
4. Các phát biểu xác suất cơ bản gồm **prior** và **conditional** trên mệnh đề **đơn giản và phức hợp**.
5. **Full joint probability distribution** chỉ định xác suất của **mỗi phép gán đầy đủ** giá trị cho các random variable; nó **thường quá lớn** để tạo hoặc dùng ở dạng **tường minh**.
6. Các **axiom** của xác suất **ràng buộc** các phép gán xác suất cho mệnh đề; agent **vi phạm** axiom sẽ hành xử **không hợp lý** trong một số hoàn cảnh.
7. Khi có full joint distribution, nó dùng được để trả lời truy vấn **chỉ bằng cách cộng** các ô cho các atomic event tương ứng mệnh đề truy vấn.
8. **Absolute independence** giữa các tập con random variable có thể cho phép **factor** full joint thành các joint **nhỏ hơn**; điều này **giảm mạnh** độ phức tạp nhưng **hiếm khi xảy ra** trong thực tế.
9. **Bayes' rule** cho phép tính **xác suất chưa biết** từ **xác suất có điều kiện đã biết**, **thường theo hướng nhân quả**. Áp Bayes' rule với **nhiều** evidence sẽ **gặp đúng những vấn đề scale** như full joint distribution.
10. **Conditional independence** do **quan hệ nhân quả trực tiếp** trong miền có thể cho phép **factor** full joint thành các phân phối có điều kiện **nhỏ hơn**. **Naive Bayes model** giả định **mọi effect variable conditionally independent** cho **một** biến nguyên nhân, và **tăng tuyến tính** theo số effect.
11. **Wumpus-world agent** tính được xác suất cho các khía cạnh **chưa quan sát** của thế giới và dùng chúng để **ra quyết định tốt hơn** logical agent thuần.

*(Raw trình bày **11** gạch đầu dòng, đúng bằng số mục ở trên; cách đánh số giữ nguyên thứ tự xuất hiện trong raw.)*

## Số liệu & dữ kiện (Examples & data)

| Dữ kiện | Giá trị | Trang PDF |
|---|---|---|
| Degree of belief sâu răng khi đau răng (ví dụ minh hoạ) | **0.8** | 493 |
| Prior $P(\text{cavity})$ trong miền Toothache/Cavity/Catch | **0.2** | 505 |
| $P(\text{cavity} \vee \text{toothache})$ | **0.28** | 504 |
| $P(\text{cavity} \mid \text{toothache})$ | **0.6** | 505 |
| $P(\neg\text{cavity} \mid \text{toothache})$ | **0.4** | 505 |
| $P(\text{Weather})$ | $\langle 0.7, 0.2, 0.08, 0.02\rangle$ | 498 |
| Số ô full joint `Cavity, Toothache, Weather` | **16** ($2 \times 2 \times 4$) | 498 |
| Nhiệt độ ví dụ Berkeley | đều trên **18–26 °C**; mật độ **0.125/°C** tại 20.5 | 499 |
| Xác suất rút được át bích (trước/sau khi xem) | **1/52** → **0 hoặc 1** | 493 |
| $P(a)=0.4$, $P(b)=0.3$, $P(a \vee b)=0.8$ (de Finetti) | tổ hợp cược $4{:}6$, $3{:}7$, $2{:}8$ ⇒ Agent 1 **lỗ ở mọi kết cục** | 503 |
| $P(s \mid m)$ viêm màng não → cứng cổ | **0.5** | 509 |
| $P(m)$ viêm màng não | **1/50 000** | 509 |
| $P(s)$ cứng cổ | **1/20** | 509 |
| $P(m \mid s)$ | **1/5000** = **0.0002** | 509 |
| $P(\text{Cavity} \mid \text{toothache} \wedge \text{catch})$ | $\approx \langle 0.871, 0.129\rangle$ | 510 |
| Bảng gốc 3 biến Boolean: số con số độc lập | **7** ($2^3 - 1$) | 511 |
| Sau khi factor: số con số độc lập | **5** ($2 \times (2^1-1) + (2^1-1)$) | 511 |
| Tăng trưởng biểu diễn naive Bayes | **$O(n)$** thay vì **$O(2^n)$** | 511 |
| Prior pit mỗi ô trong wumpus | **0.2**, độc lập | 512 |
| Prior cấu hình có `n` pit (16 ô) | $0.2^n \times 0.8^{\,16-n}$ | 513 |
| Số ô chưa biết khi truy vấn `[1,3]` | **12** ⇒ **$2^{12} = 4096$** hạng | 513 |
| Kích thước `Fringe` / `Other` | **2** ô / **10** ô | 513 |
| Số số hạng sau khi dùng conditional independence | **4** | 514 |
| Prior $P(\text{fringe})$ dùng trong tính | $0.2(0.04+0.16+0.16)$ và $0.8(0.04+0.16)$ | 514 |
| $P(P_{1,3} \mid \text{known}, b)$ | $\langle 0.31, 0.69\rangle$ | 514 |
| $P(P_{2,2} \mid \text{known}, b)$ | $\approx$ **0.86** | 514 |
| Độ phức tạp `ENUMERATE-JOINT-ASK` | bảng **$O(2^n)$**, thời gian **$O(2^n)$** | 506 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Toàn bộ các công thức hiển thị (display equations) bị mất trong text layer.** Raw chỉ còn câu dẫn như "The defining equation is" rồi **trống**, hoặc "For any proposition a," rồi **trống**. Đây là **lỗi trích xuất** (công thức là **ảnh/equation object**, không phải text), **không** phải sách thiếu công thức. Topic này trình bày công thức ở dạng LaTeX **chuẩn**, và ở mỗi chỗ đều **nêu lý do khôi phục** (dựa vào câu văn ngay sau, vào phương trình được sách **dẫn lại số hiệu**, hoặc vào phép tính mà sách **thực hiện** ngay đó). **Không** có công thức nào được thêm từ nguồn ngoài.
2. **Eq. (13.1) — định nghĩa conditional probability — mất hoàn toàn.** Sách chỉ nói "Conditional probabilities can be defined in terms of unconditional probabilities. The defining equation is ___ which holds whenever $P(b) > 0$." Dạng $P(a \mid b) = P(a \wedge b)/P(b)$ được khôi phục từ **product rule** ở câu **ngay sau** ($P(a \wedge b) = P(a \mid b)P(b)$) và từ việc sách **dẫn lại** Eq. (13.1) khi nói "we have already defined the latter [conditional] in terms of the former [prior] via Equation (13.1)".
3. **Eq. (13.3)** (tập niềm tin $P(a)=0.4$, $P(b)=0.3$, $P(a \vee b)=0.8$) được khôi phục từ **bảng Figure 13.2** — bảng này in **đúng ba giá trị** đó. Chỗ raw ghi "which clearly violates axiom 3" kèm dấu hai chấm rồi **trống** là chỗ công thức bị mất.
4. **Figure 13.2 — dòng tổng cho cột $a \wedge b$ không đọc được.** Raw in bốn dòng: "−6 −6 4 4", "−7 3 −7 3", "2 2 2 −8", "−1 −1 −1 −1". Cộng **theo cột** các dòng đầu: cột 1 = −6−7+2 = **−11**, các cột 2–4 = **−1**. Bảng trong topic ghi **−11** ở cột 1 và **ghi chú rõ** đây là số **tính lại**, không phải số in trong sách (sách có thể in "−1" hoặc để trống ở ô này — **không xác nhận được**).
5. **Figure 13.3 — một ô bị OCR dính chữ**: `¬toothache ∧ ¬catch ∧ cavity` in thành "0.0108" (chữ `l` của `¬catch` dính vào `0.008`). Đã dùng **0.008**, **có kiểm chứng** bằng tổng hàng = 0.2 (khớp $P(\text{cavity}) = 0.2$ mà sách tính).
6. **Số "1150,000" và "1120"** ở ví dụ viêm màng não là OCR của **1/50 000** và **1/20**. Đã kiểm chứng bằng phép tính **cho ra đúng 1/5000** như câu kết luận của sách ("we expect only 1 in 5000 patients with a stiff neck to have meningitis"). **Không** phải sách in sai.
7. **Eq. (13.15) và Eq. (13.2)/(13.4)/(13.5)/(13.6)** được sách **đánh số** nhưng công thức hiển thị bị mất; số hiệu thì **đọc được** (ví dụ "(13.4)", "(13.6)", "(13.11)", "(13.12)", "(13.13)", "(13.14)", "(13.15)"). Topic gắn số hiệu theo **đúng** các chỗ raw còn số.
8. **Khung "cuộc tranh luận về nguồn gốc xác suất"** (trang PDF 501–502) là một **box** không có tiêu đề trong raw; nó **cắt ngang** phần "The axioms of probability" trước mục "Using the axioms". Topic đặt nó thành một mục con **riêng**, ghi rõ đây là khung.
9. **Mục 13.3 thiếu mục con "Using the axioms" trong raw** (tiêu đề in đậm `Using the axioms of probability` có, nhưng không thành heading) — đã dựng lại theo đúng thứ tự văn bản.
10. **Bài tập 13.1–13.19** không được tóm tắt từng bài (ngoài phạm vi lý thuyết). Các bài **được dẫn** trong nội dung: 13.2 (chứng minh phân phối tổng = 1), 13.4 (tính chất atomic event), 13.7 (ba dạng independence tương đương), 13.18 (naive Bayes cho text categorization, dẫn ở phần bibliography).
11. **Không có mục "13.9"**: chương kết ở 13.8 Summary rồi tới Bibliography và Exercises. Đừng nhầm "13.7 The Wumpus World Revisited" là mục cuối về nội dung kỹ thuật.

## Nguồn gốc (Provenance)

- `knowledge_base/raw/book/chapters/13_uncertainty.md` — Chương 13, các khối `## [trang 491]` … `## [trang 520]` (trang sách 462–491). Front-matter raw: `pdf_pages: 491-520`, `book_pages: 462-491`.
- Kiểm chứng số học do người biên soạn thực hiện, **ghi rõ tại chỗ**: bảng Figure 13.3 (tổng hàng 0.2/0.8; $P(\text{cavity}|\text{toothache}) = 0.12/0.2$; $0.108/0.124$), ví dụ viêm màng não ($0.5 \times 20/50000 = 1/5000$), phép chuẩn hoá wumpus ($0.072/0.232 = 0.3103$), bảng cược de Finetti (tổng cột).
- Footnotes của sách được đưa vào đúng vị trí: #1 (xác suất đổi ≠ thế giới đổi; cơ chế situations/intervals/events ở chương 15), #2 (domain viết dạng tuple), #3 (atomic event là nguyên thuỷ trong cách trình bày chuẩn), #4 (quy tắc ký hiệu biến viết hoa), #5 (`|` có độ ưu tiên thấp nhất), #6 (tích phân cho biến liên tục), #7 (mức cược nhỏ; Savage 1954), #8 (nguồn gốc từ "marginal" của actuaries), #9 (Strunk & White: Bayes's vs Bayes'), #10 (bệnh nhân và nha sĩ là hai người).
- Trích dẫn nội bộ của sách được giữ nguyên số hiệu: mục **3.6** (belief state), **4.5** (online search, dead end), **7.7** (knowledge proposition), **10** (qualification problem, common knowledge), **11.3** (POP), **14.6** (degree of belief cho FOL), **14.7** (phương pháp khác cho lý luận bất định; fuzzy logic), **15** (belief state/events), **16** (utility theory, information value), **17** (POMDP, game theory), **19/20/21** (learning).

## Chủ đề liên quan (Related)

- [12 — Planning and acting in the real world](12_planning_real_world.md) — chương trước xử lý bất định **không** dùng xác suất (conditional plan, replanning); chương 13 chỉ ra **vì sao** cách đó không đủ và mở đầu kỷ nguyên xác suất.
- [07 — Logical agents](07_logical_agents.md) — wumpus world gốc, entailment, `K` proposition; đối chiếu epistemological commitment.
- [14 — Probabilistic reasoning](14_probabilistic_reasoning.md) — chương tiếp: Bayesian network, biểu diễn hình thức cho conditional independence.
- [05 — Constraint satisfaction](05_constraint_satisfaction.md) — so sánh random variable với CSP variable (sách nêu rõ sự tương tự).
- [Skill: apply-probability-and-bayes](../../skill_set/apply-probability-and-bayes/SKILL.md) — quy trình viết mô hình xác suất và áp Bayes' rule.
