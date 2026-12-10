---
source: 05_Suy_luan_chac_chan.pdf
pages: 47
---

# Trích xuất văn bản: 05_Suy_luan_chac_chan.pdf

> Trích xuất tự động bằng pypdf, giữ nguyên thứ tự trang. Mỗi khối `## [trang N]` tương ứng một trang PDF.

## [trang 1]

CHƯƠNG 5
Logic và suy luận


## [trang 2]

Logic được dùng để làm gì?
• Biểu diễn phát biểu về thế giới ở dạng hình thức mà máy có thể xử lý.
• Kiểm tra một tập phát biểu có nhất quán hay không.
• Chứng minh một kết luận có theo sau những điều đã biết hay không.
• Giải thích từng bước của quá trình suy luận.
• Ứng dụng: hệ chuyên gia, lập kế hoạch, kiểm chứng chương trình và SAT.
2


## [trang 3]

Logic mệnh đề


## [trang 4]

Cơ sở tri thức – Knowledge Base (KB)
• KB là tập hợp các mệnh đề/công thức biểu diễn những điều mà hệ thống đang “biết” 
hoặc giả định là đúng (hay là tập các sự kiện và luật mà hệ thống dùng để suy luận).
• Trong AI, KB thường gồm hai loại thông tin chính:
o Facts: các sự kiện (ví dụ: Trời mưa)
o Rules: các luật (ví dụ: Trời mưa → đường ẩm ướt)
4


## [trang 5]

Hệ quả logic - Entailment
• Ký hiệu: 𝐾𝐵 ⊨ 𝛼 (đọc: KB suy ra logic 𝛼 hay 𝛼 là hệ quả logic của KB)
• Ý nghĩa: nếu trong mọi mô hình mà KB đúng thì 𝛼 cũng đúng. 
• Ví dụ: 𝐾𝐵 = 𝑃 → 𝑄, 𝑃 thì 𝐾𝐵 ⊨ 𝑄 vì nếu cả 𝑃 → 𝑄 và 𝑃 đều đúng thì 𝑄 bắt 
buộc phải đúng.
5


## [trang 6]

Suy luận - Inference
• Là quá trình sử dụng các facts và rules trong cơ sở tri thức (KB) để rút ra một 
kết luận mới.
• Ký hiệu: 𝐾𝐵 ⊢ 𝛼 (đọc: Từ KB, ta có thể suy luận/chứng minh được 𝛼)
• Ý nghĩa: có một quy trình hoặc tập quy tắc suy luận để đi từ KB đến 𝛼. 
6
Tóm lại: 
• Entailment: quan hệ ngữ nghĩa
• Inference: quá trình suy luận


## [trang 7]

Các thành phần
• Một mệnh đề là một câu khẳng định nhận một trong hai giá trị gọi là chân trị: True hoặc False.
• Các phép toán: ¬, ∧, ∨, →, 
7
Tiếng AnhTên Tiếng ViệtKý hiệu
Propositional variable / atomic propositionBiến mệnh đề𝑃, 𝑄
Negation / NOTPhủ định¬
Conjunction / ANDHội∧
Disjunction / ORTuyển∨
ImplicationKéo theo→
Biconditional / equivalenceTương đương


## [trang 8]

Bảng chân trị của các toán tử
P Q ¬P P∧Q P∨Q P→Q P
 Q
T T F T T T T
T F F F T F F
F T T F T T F
F F T F F T T
8
→ Một model là một cách gán giá trị True/False cho các biến mệnh đề.


## [trang 9]

Các luật tương đương cần nhớ
Các phép biến đổi này là nền tảng cho việc chuyển công thức về dạng CNF (Conjunctive Normal Form).
Tên luật Biểu thức 1 Biểu thức tương đương
Loại bỏ → P → Q ¬P ∨ Q
De Morgan 1 ¬(P ∧ Q) ¬P ∨ ¬Q
De Morgan 2 ¬(P ∨ Q) ¬P ∧ ¬Q
Phân phối P ∨ (Q ∧ R) (P ∨ Q) ∧ (P ∨ R)
Phủ định kép ¬¬P P
Phản đảo P → Q ¬Q → ¬P
9


## [trang 10]

Ví dụ: chứng minh hệ quả logic bằng bảng chân trị
Bước 2: Lọc những dòng (mô hình) mà toàn bộ KB đúng.
Chỉ còn mô hình 𝑃 = 𝑇, 𝑄 = 𝑇
Bước 3: Xét Q trên các mô hình được giữ lại
Ta có, Q đều đúng nên KB ⊨ Q.
10
QKB đúng?PP → QQP
TTTTTT
FFTFFT
TFFTTF
FFFTFF
Yêu cầu: KB = {P → Q, P}. Có đúng là KB ⊨ Q không?
Ý nghĩa: Trong mọi mô hình làm cho toàn bộ KB đúng thì Q cũng phải đúng.
Bước 1: Lập bảng chân trị


## [trang 11]

Một số khái niệm
11
Hằng đúng - Tautology: là một mệnh đề phức hợp mà giá trị của nó luôn luôn đúng trong mọi trường 
hợp. VD: 𝑃 ∨ ¬𝑃. 
Hằng sai - Contradiction (hoặc mâu thuẫn logic): là một mệnh đề phức hợp luôn luôn nhận giá trị sai 
trong mọi trường hợp. VD: 𝑃 ∧ ¬𝑃
Khả thỏa – Satisfiable: là một mệnh đề mà có ít nhất một cách gán giá trị (Đúng/Sai) cho các biến 
bên trong để toàn bộ biểu thức nhận giá trị đúng. VD: 𝑃 ∧ 𝑄 là khả thỏa vì khi gán P = True và Q = 
True thì biểu thức nhận giá trị True.
Bất khả thỏa - Unsatisfiable : là một mệnh đề hoặc hệ ràng buộc logic không tồn tại bất kỳ cách gán 
giá trị (Đúng/Sai) nào cho các biến bên trong để toàn bộ biểu thức nhận giá trị đúng. VD: 𝑃 ∧ ¬𝑃


## [trang 12]

Một số khái niệm
12
Tính hợp lệ - Validity: là thuộc tính của một lập luận (argument) mà ở đó kết luận chắc chắn đúng nếu 
tất cả các tiền đề đều đúng. Một lập luận có tính chất này được gọi là lập luận hợp lệ (Valid argument).
Cấu trúc của một lập luận (Argument): Một lập luận bao gồm các tiền đề 𝑃ଵ, 𝑃ଶ, … , 𝑃௡ và một kết 
luận 𝐶. Lập luận đạt chuẩn validity khi phép kéo theo sau đây là một hằng đúng: 𝑃ଵ ∧ 𝑃ଶ ∧ ⋯ ∧ 𝑃௡ ⟶ 𝐶.
Tính đúng đắn – Soundness: là tiêu chuẩn đánh giá cao nhất và toàn diện nhất đối với một lập luận suy 
diễn (deductive argument) trong logic. Một lập luận được gọi là đúng đắn (sound) khi và chỉ khi nó thỏa 
mãn đồng thời hai điều kiện sau:
• Lập luận đó phải hợp lệ (Valid): Cấu trúc logic chuẩn xác, không thể có việc tất cả tiền đề đều đúng 
mà kết luận lại sai.
• Tất cả các tiền đề đều phải đúng trong thực tế: Mọi thông tin đưa ra làm cơ sở lập luận đều phù hợp 
với sự thật khách quan.


## [trang 13]

Ví dụ phân biệt Sound và Unsound
13
Trường hợp 1: Lập luận đúng đắn (Sound)
→ Tiền đề 1: Tất cả các loài động vật có vú đều là động vật có xương sống. (Đúng thực tế)
→ Tiền đề 2: Cá voi là một loài động vật có vú. (Đúng thực tế)
→ Kết luận: Vậy cá voi là động vật có xương sống.
→ Đánh giá: Cấu trúc suy luận hoàn toàn chặt chẽ (Valid) và cả hai tiền đề đều đúng sự thật 
(True). Do đó, lập luận này đúng đắn (Sound) và kết luận chắc chắn đúng.


## [trang 14]

Ví dụ phân biệt Sound và Unsound
14
Trường hợp 2: Hợp lệ nhưng không đúng đắn (Valid nhưng Unsound)
→ Tiền đề 1: Tất cả các hành tinh trong Hệ Mặt Trời đều làm bằng phô mai. (Sai thực tế)
→ Tiền đề 2: Sao Hỏa là một hành tinh trong Hệ Mặt Trời. (Đúng thực tế)
→ Kết luận: Vậy Sao Hỏa được làm bằng phô mai.
→ Đánh giá: Cấu trúc suy luận chuẩn (Valid) nhưng vi phạm điều kiện thứ hai vì Tiền đề 1 
sai. Do đó, lập luận này không đúng đắn (Unsound).


## [trang 15]

Ví dụ phân biệt Sound và Unsound
15
Trường hợp 3: Tiền đề đúng, kết luận đúng nhưng không đúng đắn (Invalid nên Unsound)
→ Tiền đề 1: Nếu trời mưa thì đường ướt. (Đúng thực tế)
→ Tiền đề 2: Đường đang ướt. (Giả sử đúng thực tế)
→ Kết luận: Vậy trời đang mưa. (Giả sử đúng thực tế)
→ Đánh giá: Dù cả tiền đề và kết luận đều vô tình đúng nhưng cấu trúc suy luận bị lỗi ngụy 
biện khẳng định hậu thức (vì đường ướt có thể do xe rửa đường). Vì không hợp lệ nên lập 
luận này không đúng đắn (Unsound).


## [trang 16]

Phương pháp kiểm tra mệnh đề hợp lệ
16
Phương pháp 1: Lập bảng chân lý (Truth Table)
• Lập bảng liệt kê mọi trường hợp Đúng/Sai của các biến mệnh đề.
• Tìm các dòng mà tại đó tất cả các cột tiền đề đều Đúng.
• Kiểm tra cột kết luận ở các dòng đó: Nếu tất cả đều Đúng thì lập luận hợp lệ. Nếu có ít nhất một dòng 
kết luận Sai thì lập luận không hợp lệ.
Phương pháp 2: Suy diễn tự nhiên (Natural Deduction)
• Sử dụng các quy tắc suy luận hợp lệ cơ bản đã được chứng minh sẵn (như Modus Ponens, Modus 
Tollens, Tam đoạn luận giả định, Luật De Morgan...) để biến đổi từng bước từ các tiền đề cho đến khi 
thu được kết luận.


## [trang 17]

Phương pháp kiểm tra lập luận hợp lệ
17
Phương pháp 3: Phương pháp phản chứng (Indirect Truth Table / Reductio ad Absurdum)
• Giả sử lập luận không hợp lệ, ép cho tất cả tiền đề đều Đúng và kết luận là Sai.
• Từ giả định đó, suy ngược lại giá trị Đúng/Sai của từng biến mệnh đề thành phần.
• Nếu việc gán giá trị này dẫn đến mâu thuẫn thì lập luận hợp lệ.
• Nếu tìm được một bộ giá trị nhất quán không mâu thuẫn → Tìm thấy phản ví dụ thì lập luận không 
hợp lệ.


## [trang 18]

Một số khái niệm
18
Literal: là một biến mệnh đề hoặc phủ định của biến đó. VD: 𝑃, ¬𝑄, 𝑅
Mệnh đề tuyển – Clause:là một công thức logic cơ bản được tạo thành từ phép tuyển (hoặc) của một 
hoặc nhiều literal. Các loại Clause đặc biệt:
• Unit Clause (Mệnh đề đơn vị): Là clause chỉ chứa duy nhất một literal.
• Empty Clause (Mệnh đề rỗng): Là clause không chứa bất kỳ literal nào, thường ký hiệu là ⊥
ℎ𝑜ặ𝑐 . Mệnh đề rỗng luôn có giá trị chân lý là Sai → đóng vai trò cốt lõi để phát hiện mâu thuẫn 
trong các thuật toán chứng minh tự động.
• Horn Clause (Mệnh đề Horn): Là clause chứa tối đa một literal khẳng định (không có dấu phủ 
định. Loại clause này rất quan trọng trong lập trình logic (như ngôn ngữ Prolog) và cơ sở dữ liệu.


## [trang 19]

Một số khái niệm
19
Dạng chuẩn hội - Conjunctive Normal Form(CNF): là một dạng biểu diễn tiêu chuẩn của một công 
thức logic mệnh đề, trong đó toàn bộ công thức được viết dưới dạng phép hội (and) của một hoặc 
nhiều mệnh đề tuyển (clause). Có dạng tổng quát: 𝐶ଵ ∧ 𝐶ଶ ∧ ⋯ ∧ 𝐶௡ (𝐶௜ là một clause).
Ví dụ: 𝑃 ∨ 𝑄 ∧ ¬𝑃 ∨ 𝑅 ∧ 𝑄 ∨ ¬𝑅
→ Mọi công thức logic mệnh đề bất kỳ đều có thể biến đổi về dạng CNF tương đương về mặt logic.
Dạng chuẩn tuyển - Disjunctive Normal Form (DNF): là dạng biểu diễn tiêu chuẩn của một công 
thức logic mệnh đề, trong đó toàn bộ công thức được viết dưới dạng phép tuyển (or) của một hoặc 
nhiều mệnh đề hội. Dạng tổng quát: 𝑇ଵ ∨ 𝑇ଶ ∨ ⋯ ∨ 𝑇௡ (𝑇௜ là các literal nối nhau bởi phép hội (and).
Ví dụ: 𝑃 ∧ 𝑄 ∨ ¬𝑃 ∧ 𝑅


## [trang 20]

Một số khái niệm
20
Khử phép kéo theo - Implication Elimination: là một quy tắc tương đương logic dùng để biến đổi một 
mệnh đề chứa dấu suy ra (→) thành một biểu thức chỉ sử dụng các phép toán cơ bản gồm phép phủ định 
và phép tuyển. Cho hai mệnh đề P và Q bất kỳ, ta luôn có tương đương logic sau: 𝑃 → 𝑄 ≡ ¬𝑃 ∨ 𝑄. 
Một số lưu ý: 
• P đúng, Q sai là tình huống duy nhất làm P → Q sai.
• P sai thì P → Q được xem là đúng theo ngữ nghĩa chân trị.
• Không được suy ngược từ Q để kết luận P (affirming the consequent).
• Không được từ ¬P để kết luận ¬Q (denying the antecedent).


## [trang 21]

Quy tắc suy diễn thường gặp
• Modus Ponens: P, P → Q suy ra Q.
• Modus Tollens: ¬Q, P → Q suy ra ¬P.
• AND Introduction: P, Q suy ra P ∧ Q.
• AND Elimination: P ∧ Q suy ra P (hoặc Q).
• Resolution: (A ∨ B) và (¬B ∨ C) suy ra (A ∨ C).
21


## [trang 22]

Horn Clause và luật sinh
Horn Clause dưới dạng luật IF–THEN: ¬𝑃 ∨ ¬𝑄 ∨ 𝑅 ≡  𝑃 ∧ 𝑄 → 𝑅. 
Do đó Horn Clause thường được viết dưới dạng: 𝑃ଵ ∧ 𝑃ଶ ∧ ⋯ ∧ 𝑃௡ → 𝑄
→ Nếu 𝑃ଵ, 𝑃ଶ, … , 𝑃௡ đều đúng thì Q đúng.
Có 3 loại Horn Clause quan trọng:
• Fact: Chỉ có một literal dương (khẳng định)
• Rule / Definite Clause: Có đúng một literal dương và một hoặc nhiều literal âm.
• Goal Clause: Không có literal dương
22


## [trang 23]

Horn Clause và luật sinh
• Luật sinh– Production Rule: là cách biểu diễn tri thức dưới dạng: 
IF condition THEN action/conclusion hay 
condition (Antecedent) ⟶ conclusion (Consequent)
• Mối liên hệ giữa Horn Clause và luật sinh: Horn Clause có thể chuyển thành luật sinh. 
• VD: ¬𝑃 ∨ ¬𝑄 ∨ 𝑅 chuyển thành 𝑃 ∧ 𝑄 → 𝑅 (luật sinh “IF P AND Q THEN R”)
23


## [trang 24]

Suy diễn tiến - Forward Chaining
24
• Là một thuật toán suy luận logic hoạt động theo hướng từ dưới lên (bottom-up) hay
hướng dữ liệu (data-driven).
• Thuật toán này bắt đầu từ tập hợp các sự kiện (facts) đã biết, sau đó áp dụng liên tục
các luật suy diễn (rules) để rút ra các sự kiện mới cho đến khi đạt được mục tiêu (goal)
cần chứng minh hoặc không thể suy ra thêm điều gì mới.
• Đây là một trong hai phương pháp suy diễn kinh điển của Trí tuệ nhân tạo (AI) và Hệ
chuyên gia (Expert Systems), hoạt động trên các mệnh đề Horn (Horn Clauses).


## [trang 25]

Suy diễn tiến - Forward Chaining
25
Thuật toán vận hành dựa trên việc lặp lại quy tắc Modus Ponens tổng quát. Gồm 3 bước chính:
• Bước 1 (Khởi tạo): Nạp tất cả các sự kiện ban đầu đã biết vào KB.
• Bước 2 (So khớp và Kích hoạt): Quét qua các luật có dạng 𝐴ଵ ∧ 𝐴ଶ ∧ ⋯ ∧ 𝐴௡ → 𝐵. Nếu tất cả các
vế trái đều đã có mặt trong KB thì luật đó được kích hoạt và vế phải được thêm vào KB như một sự
kiện mới.
• Bước 3 (Dừng): Lặp lại Bước 2 cho đến khi sự kiện mục tiêu (Query) xuất hiện trong KB (thành
công) hoặc không còn luật nào có thể kích hoạt thêm nữa (thất bại).


## [trang 26]

Suy diễn tiến - Forward Chaining
26
VD1: Giả sử KB có các luật và sự kiện sau:
Tập luật: 𝑃 = 𝐴 ∧ 𝐵 → 𝐶; 𝐶 →  𝐷; 𝐷 ∧ 𝐸 → 𝐹
Tập sự kiện (Facts): A, B, E
Mục tiêu cần chứng minh (Goal): F
Vòng 1: 𝐾𝐵 = A, B, E . Với luật 1, A và B đều xuất hiện trong KB nên nạp C vào 𝐾𝐵
Vòng 2: 𝐾𝐵 = A, B, E, C . Với luật 2, C xuất hiện trong KB nên nạp D vào KB.
Vòng 3: 𝐾𝐵 = A, B, E, C, D . Với luật 3, D và E đều xuất hiện trong KB nên nạp F vào 𝐾𝐵
Kết thúc: Mục tiêu F đã xuất hiện → Kết luận F là đúng


## [trang 27]

Suy diễn tiến - Forward Chaining
27
Ưu điểm:
• Tự nhiên và toàn diện: Rất phù hợp khi có sẵn nhiều dữ liệu đầu vào và muốn khám phá tất cả các
hệ quả có thể xảy ra từ dữ liệu đó.
• Hoạt động tốt trong môi trường thời gian thực: Khi có một cảm biến hoặc sự kiện mới xuất hiện, hệ
thống tự động đẩy suy luận đi tiếp.
Nhược điểm:
• Dễ bị lan man (Tốn tài nguyên): Thuật toán có xu hướng suy ra rất nhiều sự kiện trung gian không
hề liên quan đến mục tiêu cuối cùng cần chứng minh, gây tốn bộ nhớ và thời gian tính toán.


## [trang 28]

Suy diễn lùi - Backward Chaining
28
• Là một thuật toán suy luận logic hoạt động theo hướng từ trên xuống (top-down) hay 
hướng mục tiêu (goal-driven). 
• Thuật toán này bắt đầu từ mục tiêu (goal) cần chứng minh, sau đó truy ngược lại các luật 
suy diễn (rules) để tìm ra những tiền đề (sub-goals) cần thiết và tiếp tục lặp lại cho đến khi 
tất cả các tiền đề đó đều khớp với tập hợp sự kiện (facts) đã biết.
• Đây là cơ chế suy luận cốt lõi của ngôn ngữ lập trình logic Prolog và các hệ thống chẩn 
đoán.


## [trang 29]

Suy diễn lùi - Backward Chaining
29
Thuật toán hoạt động dựa trên cơ chế đệ quy chia nhỏ mục tiêu. Gồm 3 bước chính:
• Bước 1 (Kiểm tra trực tiếp): Xem mục tiêu (Query) cần chứng minh đã có sẵn trong tập sự
kiện chưa. Nếu có rồi thì kết luận đúng ngay lập tức.
• Bước 2 (Tìm luật kết luận ra mục tiêu): Nếu chưa có, tìm tất cả các luật trong KB có vế
phải trùng với mục tiêu đang xét.
• Bước 3 (Chứng minh các mục tiêu con): Lấy toàn bộ các tiền đề ở vế trái của luật vừa tìm
được làm các mục tiêu con (sub-goals) mới và gọi đệ quy lại từ Bước 1 cho từng mục tiêu
con đó. Nếu chứng minh được tất cả mục tiêu con của một luật thì mục tiêu ban đầu là
đúng. Nếu thử mọi nhánh đều thất bại thì mục tiêu là sai.


## [trang 30]

Suy diễn lùi - Backward Chaining
30
VD2: Giả sử KB như ở VD1.
• Xét mục tiêu F: Kiểm tra tập sự kiện {A, B, E}: chưa có F → Tìm luật có kết luận là F: Luật 3 → Chọn 2
mục tiêu con mới là D và E.
• Xét mục tiêu con E: E đã có sẵn trong tập sự kiên nên E đúng.
• Xét mục tiêu con D: Chưa có trong tập sự kiện → Tìm luật kết luận ra D: Luật 2 → Chọn mục tiêu con mới là
C.
• Xét mục tiêu con C: Chưa có trong tập sự kiện → Tìm luật kết luận ra C: Luật 1 → Chọn 2 mục tiêu con mới
là A và B.
• Xét A và B: Cả 2 đều đã có sẵn trong tập sự kiện nên A, B đều đúng.
• Tổng hợp ngược lên: Vì A, B đúng → C đúng → D đúng. Kết hợp với E đã đúng → F đúng.


## [trang 31]

Suy diễn lùi - Backward Chaining
31
Ưu điểm:
• Tập trung cao độ (Tránh lan man): Chỉ kiểm tra và suy diễn đúng những luật liên quan trực tiếp đến
mục tiêu đang hỏi, bỏ qua hoàn toàn hàng ngàn luật thừa thãi khác trong hệ thống.
• Tiết kiệm tài nguyên: Rất nhanh khi KB cực kỳ lớn nhưng câu hỏi chỉ nhắm vào một vấn đề cụ thể.
Nhược điểm:
• Có thể lặp vô hạn: Nếu tập luật chứa vòng thì thuật toán tìm kiếm theo chiều sâu (DFS) có thể bị
kẹt nếu không có cơ chế đánh dấu các mục tiêu đã viếng.
• Không phù hợp khi chưa rõ mục tiêu: Không thể dùng để "khám phá" xem từ dữ liệu hiện tại có thể
rút ra những thông tin mới mẻ nào.


## [trang 32]

Suy diễn tiến Vs. Suy diễn lùi
32
• Chọn Forward Chaining khi: thu thập dữ liệu từ môi trường (như cảm biến, giao
dịch ngân hàng) và muốn hệ thống tự động phát hiện mọi tình huống bất thường
hoặc đưa ra cảnh báo mới.
• Chọn Backward Chaining khi: đã có sẵn một giả thuyết cần kiểm chứng (VD:
"Bệnh nhân này có bị cúm không?“ hoặc "Khách hàng này có đủ điều kiện vay
vốn không?").


## [trang 33]

Chuyển đổi mệnh đề về dạng CNF
33
Bước 1: Khử các phép kéo theo ⟶ và tương đương 
• Thay 𝐴
 𝐵 bằng (𝐴 → 𝐵) ∧ (𝐵 → 𝐴)
• Thay𝐴 →𝐵 bằng ¬𝐴 ∨ 𝐵
Bước 2: Đẩy dấu phủ định vào sát các biến mệnh đề
• Sử dụng Luật De Morgan:
¬ 𝑃 ∧ 𝑄 ≡ ¬𝑃 ∨ ¬𝑄
¬ 𝑃 ∨ 𝑄 ≡ ¬𝑃 ∧ ¬𝑄
• Khử phủ định kép:
¬¬𝑃 ≡ 𝑃
→ Kết quả bước này được gọi là Dạng chuẩn phủ định (NNF).
Bước 3: Áp dụng luật phân phối (Distributive Law) để đưa ∧ ra ngoài, ∨ vào trong
𝑃 ∨ 𝑄 ∧ 𝑅 ≡ 𝑃 ∨ 𝑄 ∧ 𝑃 ∨ 𝑅
𝑃 ∧ 𝑄 ∨ 𝑅 ≡ 𝑃 ∨ 𝑅 ∧ 𝑄 ∨ 𝑅
→ Lặp lại cho đến khi không còn phép ∧ nào nằm bên trong phép ∨.
Bước 4: Rút gọn (Tùy chọn nhưng nên làm)
• Loại bỏ các literal trùng lặp trong cùng một clause (𝑃 ∨ 𝑃 ≡ 𝑃)
• Loại bỏ các clause hằng đúng chứa cả biến và phủ định của nó (𝑃 ∨ ¬𝑃 ∨ 𝑄 ≡ True)


## [trang 34]

Chuyển đổi mệnh đề về dạng CNF
34
Hãy biến đổi công thức sau sang CNF:¬ 𝑃 → 𝑄 ∨ 𝑅 → 𝑃 (1)
B1: Khử phép kéo theo
Ta có 𝑃 → 𝑄 ≡ ¬𝑃 ∨ 𝑄 và 𝑅 → 𝑃 ≡ ¬𝑅 ∨ 𝑃, thay vào (1) ta được: ¬ ¬𝑃 ∨ 𝑄 ∨ ¬𝑅 ∨ 𝑃 (2)
B2: Đẩy phủ định vào trong
Dùng luật De Morgan cho ¬ ¬𝑃 ∨ 𝑄 ta được ¬¬𝑃 ∧ ¬𝑄 mà theo luật phủ định kép thì ¬¬𝑃 ≡ 𝑃 nên
¬ ¬𝑃 ∨ 𝑄 ≡ 𝑃 ∧ ¬𝑄
Khi đó (2) trở thành 𝑃 ∧ ¬𝑄 ∨ ¬𝑅 ∨ 𝑃 (3)
B3: Phân phối để đưa ∧ ra ngoài, ∨ vào trong
Ta có (3) trở thành 𝑃 ∨ ¬𝑅 ∨ 𝑃 ∧ ¬𝑄 ∨ ¬𝑅 ∨ 𝑃 → 𝑃 ∨ ¬𝑅 ∨ 𝑃 ∧ ¬𝑄 ∨ ¬𝑅 ∨ 𝑃 (5)
B4: Rút gọn
Với 𝑃 ∨ ¬𝑅 ∨ 𝑃 (5.1), do 𝑃 ∨ 𝑃 ≡ 𝑃 nên (5.1) trở thành 𝑃 ∨ ¬𝑅. 
Khi đó, (5) trở thành 𝑃 ∨ ¬𝑅 ∧ ¬𝑄 ∨ ¬𝑅 ∨ 𝑃 (6)
Ta thấy clause 𝑃 ∨ ¬𝑅 bao hàm clause ¬𝑄 ∨ ¬𝑅 ∨ 𝑃 nên (6) được viết lại là 𝑃 ∨ ¬𝑅
→ CNF sau khi rút gọn là: 𝑃 ∨ ¬𝑅


## [trang 35]

Resolution
35
• Là một quy tắc suy luận rất quan trọng trong logic mệnh đề, đặc biệt khi làm việc với
CNF và chứng minh bằng phản chứng.
• Ý tưởng: Nếu hai clause chứa một cặp literal đối ngẫu 𝑃 và ¬𝑃, ta có thể loại cặp đó
và hợp nhất phần còn lại để tạo ra một clause mới.
• Dạng tổng quát của quy tắc Resolution:
Cho hai clause: 𝑃 ∨ 𝐴 và ¬𝑃 ∨ 𝐵 thì suy ra 𝐴 ∨ 𝐵. Có thể viết:
𝑃 ∨ 𝐴, ¬𝑃 ∨ 𝐵
𝐴 ∨ 𝐵
𝐴 ∨ 𝐵 được gọi là resolvent.


## [trang 36]

Resolution
36
• Resolution với unit clause:
Ta có 2 clause: 𝑃 và ¬𝑃 ∨ 𝑄 thì Resolution trên P là: Q
• Resolution với clause dài hơn
Ta có 2 clause: 𝑃 ∨ 𝑄 ∨ 𝑅 và ¬𝑃 ∨ 𝑆 ∨ 𝑇 thì Resolution trên P là: 𝑄 ∨ 𝑅 ∨ 𝑆 ∨ 𝑇
• Empty Clause: nếu ta có 𝑃 và ¬𝑃 thì Resolution là • hoặc ⊥, nghĩa là Sai.
• Chứng minh bằng Resolution:
o Bước 1: Chuyển KB sang CNF
o Bước 2: Phủ định kết luận
o Bước 3: Resolution


## [trang 37]

Resolution
37
VD: Cho 𝐾𝐵 = 𝑃 → 𝑄, 𝑄 → 𝑅, 𝑃 . Cần chứng minh: R
B1+2: 
CNFClause
¬𝑃 ∨ 𝑄 (1)𝑃 → 𝑄
¬𝑄 ∨ 𝑅 (2)𝑄 → 𝑅
𝑃 (3)𝑃
(Phủ định kết luận)¬𝑅 (4)
B3: Resolution:
ProofResolution
Từ 1 và 3Q (5)
Từ 2 và 5R (6)
Từ 4 và 6•
Vậy: 𝐾𝐵 ⊨ 𝑅


## [trang 38]

Bài toán SAT và SAT Solver
• SAT (Boolean Satisfiability Problem) là bài toán xác định xem một công thức logic mệnh đề có 
tồn tại ít nhất một phép gán True/False cho các biến sao cho toàn bộ công thức đúng hay không.
• SAT thường được biểu diễn dưới dạng CNF. VD: 𝑃 ∨ 𝑄 ∧ ¬𝑃 ∨ 𝑅 ∧ ¬𝑄 ∨ 𝑅 . Khi đó, SAT 
cần tìm một phép gán: P, Q, R sao cho tất cả các clause đều đúng. Trong đó: 
o Satisfiable: tồn tại ít nhất một model làm công thức đúng.
o Unsatisfiable: không có model nào làm công thức đúng.
o Valid/Tautology: mọi model đều làm công thức đúng.
• SAT Solver là chương trình hoặc thuật toán tự động tìm câu trả lời cho bài toán SAT.
• Nếu có n biến mệnh đề thì có 2௡ phép gán
38


## [trang 39]

Bài toán SAT và SAT Solver
• Thuật toán DPLL (Davis–Putnam–Logemann–Loveland): là thuật toán kết hợp: 
Backtracking, Unit Propagation và Pure Literal Elimination.
• Unit Propagation: Nếu có clause P thì bắt buộc 𝑃 = 𝑇𝑟𝑢𝑒. 
• Pure Literal: Nếu một biến chỉ xuất hiện với một cực tính thì có thể chọn 𝑃 = 𝑇𝑟𝑢𝑒.
• Branching: Nếu không còn suy luận trực tiếp được, DPLL chọn một biến P và thử gán 
𝑃 = 𝑇𝑟𝑢𝑒. Nếu dẫn tới mâu thuẫn thì backtrack và thử 𝑃 = 𝐹𝑎𝑙𝑠𝑒
39


## [trang 40]

Bài toán SAT và SAT Solver
VD: Xét 𝑃 ∨ 𝑄 ∧ ¬𝑃 ∧ ¬𝑄 ∨ 𝑅
40
GánClause
𝑃 = 𝐹𝑎𝑙𝑠𝑒¬𝑃
𝑄 = 𝑇𝑟𝑢𝑒𝑃 ∨ 𝑄 ⟶ 𝑄
𝑅 = 𝑇𝑟𝑢𝑒¬𝑄 ∨ 𝑅 ⟶ 𝑅
Vậy: 𝑃 = 𝐹𝑎𝑙𝑠𝑒,  𝑄 = 𝑇𝑟𝑢𝑒,  𝑅 = 𝑇𝑟𝑢𝑒 là một nghiệm


## [trang 41]

Bài toán SAT và SAT Solver
• Thuật toán (CDCL – Conflict-Driven Clause Learning): phát triển từ DPLL nhưng 
thêm các kỹ thuật rất mạnh như conflict analysis, clause learning, non-
chronological, backtracking, variable selection heuristics, restart strategies…
• Ý tưởng: Khi gặp mâu thuẫn, solver không chỉ backtrack mà còn “học” một clause 
mới để tránh lặp lại cùng sai lầm.
• Clause Learning: Giả sử solver phát hiện 𝑃 = 𝑇𝑟𝑢𝑒,  𝑄 = 𝑇𝑟𝑢𝑒 luôn dẫn tới mâu 
thuẫn. Nó có thể học clause ¬𝑃 ∨ ¬𝑄 (P và Q không thể đồng thời True) → giảm 
kích thước không gian tìm kiếm.
41


## [trang 42]

Logic vị từ bậc nhất
(First Order Logic)


## [trang 43]

Logic vị từ bậc nhất (FOL)
43
• Là một hệ logic mạnh hơn logic mệnh đề vì nó không chỉ biểu diễn một mệnh đề
đúng/sai, mà còn biểu diễn được đối tượng, thuộc tính của đối tượng, quan hệ giữa
các đối tượng và lượng từ.
• Một biểu thức FOL thường gồm các thành phần:
o Hằng - Constant: Đại diện cho một đối tượng cụ thể.
o Biến - Variable: Đại diện cho một đối tượng chưa xác định.
o Vị từ - Predicate: biểu diễn thuộc tính của một đối tượng hoặc quan hệ giữa nhiều
đối tượng. Số lượng đối số của vị từ gọi là arity (số ngôi). Predicate trả về
True/False.
o Hàm – Function: ánh xạ một hoặc nhiều đối tượng thành một đối tượng khác.
Function trả về một object.
o Lượng từ - Quantifier: ∀, ∃. Thứ tự của lượng từ quyết định ý nghĩa của câu.
o Các liên kết logic: ¬, ∧, ∨, →,


## [trang 44]

Logic vị từ bậc nhất (FOL)
44
• Term là biểu thức dùng để chỉ một đối tượng (biến, hằng, hàm).
• Quy tắc phủ định của lượng từ: 
¬∀𝑥 𝑃 𝑥 ≡ ∃𝑥 ¬𝑃 𝑥
Không phải mọi x đều có tính chất P 
 Tồn tại ít nhất một x không có tính chất P.
¬∃𝑥 𝑃 𝑥 ≡ ∀𝑥 ¬𝑃 𝑥
Không tồn tại x nào có tính chất P 
 Mọi x đều không có tính chất P.
• Phép bằng – Equality:  ∃𝑥 𝐾𝑖𝑛𝑔 𝑥 ∧ ∀𝑦 𝐾𝑖𝑛𝑔 𝑦 → 𝑦 = 𝑥 → Có đúng 1 một vua
• Existential Instantiation: Nếu ∃𝑥 𝑃 𝑥 (1) và a là một đối tượng thỏa (1) thì 𝑆𝑡𝑢𝑑𝑒𝑛𝑡 𝑎
• Substitution là việc thay biến bằng term.
• Unification là quá trình tìm substitution làm cho hai biểu thức trở nên giống nhau.


## [trang 45]

Logic vị từ bậc nhất (FOL)
45
Resolution trong FOL tương tự logic mệnh đề nhưng cần thêm unification.
Chuyển FOL sang Clause Form gồm các bước:
• Loại
• Loại→
• Đẩy¬ vào trong
• Chuẩn hóa tên biến
• Loại lượng từ tồn tại bằng Skolemization
• Bỏ lượng từ toàn
• Chuyển sang CNF
* Skolemization: là kỹ thuật dùng để loại bỏ lượng từ tồn tại ∃ bằng cách thay biến tồn tại 
bằng một Skolem constant hoặc Skolem function mới.


## [trang 46]

Đọc và sử dụng hai lượng từ
Lượng từ ∀
∀x (Human(x) → Mortal(x)).
Mọi người đều phải chết.
Thường kết hợp với → để giới hạn đối 
tượng.
Phải chỉ rõ miền lượng hóa (domain).
Lượng từ ∃
∃x (Student(x) ∧ LikesAI(x)).
Có ít nhất một sinh viên thích AI.
Thường kết hợp với ∧ để gom điều kiện.
Không được hoán đổi tùy ý ∀ và ∃.
46


## [trang 47]

Tổng kết chương
Logic cung cấp ngôn ngữ hình thức để mô tả tri thức và kết luận.
Entailment là hệ quả ngữ nghĩa; inference là thao tác chứng minh.
Forward và Backward Chaining phù hợp với Horn rules.
CNF + Resolution hỗ trợ chứng minh qua mâu thuẫn.
FOL mở rộng logic mệnh đề bằng đối tượng, quan hệ và lượng từ.
47

