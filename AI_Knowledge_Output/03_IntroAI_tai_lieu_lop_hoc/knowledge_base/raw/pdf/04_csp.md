---
source: 04_CSP.pdf
pages: 25
---

# Trích xuất văn bản: 04_CSP.pdf

> Trích xuất tự động bằng pypdf, giữ nguyên thứ tự trang. Mỗi khối `## [trang N]` tương ứng một trang PDF.

## [trang 1]

BÀI TOÁN THỎA MÃN RÀNG BUỘC
(Constraint Satisfaction Problem – CSP)
CƠ SỞ TRÍ TUỆ NHÂN TẠO


## [trang 2]

Từ tìm kiếm trạng thái sang CSP
3
Tìm kiếm thông thường xem mỗi trạng thái là một đối tượng nguyên khối.
CSP tách trạng thái thành các biến có miền giá trị.
Có thể suy luận dựa trên cấu trúc ràng buộc, không phụ thuộc ứng dụng.
Nghiệm là phép gán nhất quán và đầy đủ.


## [trang 3]

Định nghĩa hình thức CSP
4
Một CSP thường được biểu diễn bởi bộ ba: 𝐶𝑆𝑃 = 𝑋, 𝐷, 𝐶
Trong đó:
• X là tập biến, mỗi biến Xi nhận một giá trị.
• D là tập miền giá trị Di tương ứng.
• C là tập ràng buộc quy định các tổ hợp hợp lệ.
→ Mục tiêu là tìm một phép gán để: 𝑋ଵ = 𝑣ଵ, 𝑋ଶ = 𝑣ଶ, . . . , 𝑋௡ = 𝑣௡ với 𝑣௜ ∈ 𝐷௜ sao 
cho tất cả các ràng buộc trong 𝐶 đều được thỏa mãn.
Là một mô hình rất quan trọng để biểu diễn những bài toán mà ta cần gán giá trị cho một 
tập biến sao cho tất cả các ràng buộc đều được thỏa mãn.


## [trang 4]

Ví dụ:
4
Giả sử có ba biến: 𝑋 = 𝐴, 𝐵, 𝐶 trong đó, mỗi biến có thể nhận giá trị từ 1 đến 3:
𝐷஺ = 𝐷஻ = 𝐷஼ = 1,2,3
Mặt khác, ta có các ràng buộc: 𝐴 ≠ 𝐵, 𝐵 ≠ 𝐶, 𝐴 < 𝐶
→ Cần tìm một phép gán thỏa mãn toàn bộ các điều kiện trên.
Xét bộ ba: 𝐴 = 1,  𝐵 = 2,  𝐶 = 3, ta thấy:
𝐴 ≠ 𝐵 ⇒ 1 ≠ 2,
𝐵 ≠ 𝐶 ⇒ 2 ≠ 3,
𝐴 < 𝐶 ⇒ 1 < 3
Do đó, bộ ba: 𝐴 = 1, 𝐵 = 2, 𝐶 = 3 là một nghiệm của CSP


## [trang 5]

Bài toán: Tô màu đồ thị
7
WA
NT
SA
Q
V
T
Xét bản đồ có 4 vùng: 𝑊𝐴, 𝑁𝑇, 𝑆𝐴, 𝑄. Ta muốn dùng ba màu: Đỏ, Xanh lá và Xanh biển
sao cho hai vùng có chung biên giới không được cùng màu.
Ta đặt các biến biểu diễn 4 vùng là 𝑋 = 𝑊𝐴, 𝑁𝑇, 𝑆𝐴, 𝑄
Trong đó, mỗi vùng có thể nhận một trong ba màu:
𝐷 𝑊𝐴 = 𝐷 𝑁𝑇 = 𝐷 𝑆𝐴 = 𝐷 𝑄 = 𝑅𝑒𝑑, 𝐺𝑟𝑒𝑒𝑛, 𝐵𝑙𝑢𝑒
Giả sử, quan hệ láng giềng (giáp ranh) giữa các vùng như sau:
• WA giáp NT
• WA giáp SA
• NT giáp SA
• NT giáp Q
• SA giáp Q
Khi đó, ta có các ràng buộc: 𝑊𝐴 ≠ 𝑁𝑇, 𝑊𝐴 ≠ 𝑆𝐴, 𝑁𝑇 ≠ 𝑆𝐴, 𝑁𝑇 ≠ 𝑄, 𝑆𝐴 ≠ 𝑄.
→ Một cách tô màu thỏa các ràng buộc trên là: 𝑊𝐴 = đỏ; 𝑁𝑇 = 𝑋𝑎𝑛ℎ 𝑙á; 𝑆𝐴 =
𝑋𝑎𝑛ℎ 𝑑ươ𝑛𝑔; 𝑄 = Đỏ → là nghiệm của CSP


## [trang 6]

Constraint Graph – Đồ thị ràng buộc
7
V
T
CSP thường được biểu diễn bằng đồ thị ràng buộc – Constraint Graph. Trong đó:
• Node = Biến
• Edge = Ràng buộc giữa hai biến
WA
NT
SA
Q


## [trang 7]

Bài toán: Xếp lịch thi
7
V
T
Giả sử trường cần xếp lịch cho ba môn: 𝐴𝐼, 𝐷B, 𝑃𝑟𝑜𝑔𝑟𝑎𝑚𝑚𝑖𝑛𝑔
Đồng thời, có ba ca thi: {Sáng, Trưa, Tối}
Khi đó, ta đặt các biến: 𝑋 = 𝐴𝐼, 𝐷𝐵, 𝑃𝑟𝑜𝑔𝑟𝑎𝑚𝑚𝑖𝑛𝑔
Miền giá trị tương ứng của các biến là: 𝐷 𝐴𝐼 = 𝐷 𝐷𝐵 = 𝐷 𝑃𝑟𝑜𝑔𝑟𝑎𝑚𝑚𝑖𝑛𝑔 = {Sáng, Trưa, Tối}
Giả sử, lịch thi cần thỏa các điều kiện:
• AI và Database có sinh viên học chung nên không được thi cùng ca (𝐴𝐼 ≠ 𝐷𝐵)
• Database và Programming có sinh viên học chung (𝐷𝐵 ≠ 𝑃𝑟𝑜𝑔𝑟𝑎𝑚𝑚𝑖𝑛𝑔)
• AI chỉ được thi buổi sáng hoặc chiều (𝐴𝐼 ∈ 𝑆á𝑛𝑔, 𝐶ℎ𝑖ề𝑢 )
• Programming không được thi buổi sáng (𝑃𝑟𝑜𝑔𝑟𝑎𝑚𝑚𝑖𝑛𝑔 ≠ 𝑆á𝑛𝑔)
→ Ta có thể tìm thấy một cách sắp xếp: 𝐴𝐼 = 𝑆á𝑛𝑔, 𝐷𝐵 = 𝐶ℎ𝑖ề𝑢, 𝑃𝑟𝑜𝑔𝑟𝑎𝑚𝑚𝑖𝑛𝑔 = 𝑇ố𝑖 thỏa tất cả các điều kiện 
trên.


## [trang 8]

Các loại ràng buộc trong CSP
11
• Phân loại theo số lượng biến tham gia, ta có:
• Unary Constraint - Ràng buộc một biến: Liên quan tới một biến.
• Binary Constraint - Ràng buộc hai biến: Liên quan tới hai biến.
• Higher-order / Global Constraint: Liên quan đến nhiều biến cùng lúc.


## [trang 9]

Gán biến, tính nhất quán và nghiệm
5
• Phép gán riêng phần (Partial Assignment) có thể để trống một số biến.
• Consistent Assignment: không vi phạm ràng buộc đã kiểm tra được.
• Complete Assignment: mọi biến đã được gán.
• Một nghiệm phải đồng thời complete và consistent.
• AllDifferent là một ràng buộc toàn cục yêu cầu tất cả các biến trong một tập phải nhận các 
giá trị khác nhau từng đôi một.


## [trang 10]

Bài toán Sudoku
12
Một bàn cờ Sudoku 9×9 có thể được mô hình hóa bằng CSP:
• Tạo 81 biến mỗi biến tương ứng với một ô.: 𝑋ଵ,ଵ, 𝑋ଵ,ଶ, . . . , 𝑋ଽ,ଽ và có miền giá trị tương ứng: 
𝐷 𝑋௜,௝ = 1,2,3, . . . , 9 .
• Các ràng buộc gồm:
✓ Mỗi hàng không được trùng số: 𝐴𝑙𝑙𝐷𝑖𝑓𝑓𝑒𝑟𝑒𝑛𝑡 𝑋௜,ଵ, . . . , 𝑋௜,ଽ .
✓ Mỗi cột không được trùng số: 𝐴𝑙𝑙𝐷𝑖𝑓𝑓𝑒𝑟𝑒𝑛𝑡 𝑋ଵ,௝, . . . , 𝑋ଽ,௝ .
✓ Mỗi block 3×3 không được trùng số: 
VD: Block đầu 𝐴𝑙𝑙𝐷𝑖𝑓𝑓𝑒𝑟𝑒𝑛𝑡 𝑋ଵ,ଵ, 𝑋ଵ,ଶ, 𝑋ଵ,ଷ, 𝑋ଶ,ଵ, . . . , 𝑋ଷ,ଷ
→ Khi đó, các ô đã cho sẵn sẽ trở thành unary constraint. Như vậy việc giải Sudoku là tìm 
cách gán giá trị 1 đến 9 cho 81 biến sao cho tất cả constraint được thỏa mãn.


## [trang 11]

Giải CSP bằng Backtracking Search
12
Ý tưởng là:
• Chọn một biến chưa được gán.
• Thử một giá trị.
• Kiểm tra constraint.
• Nếu hợp lệ thì tiếp tục.
• Nếu vi phạm thì thử giá trị khác.
• Nếu không còn giá trị nào thì quay lui.


## [trang 12]

Một số bài toán AI có thể mô hình hóa thành CSP
12
• Sudoku
• N-Queens
• tô màu bản đồ
• xếp thời khóa biểu
• xếp lịch thi
• lập lịch nhân viên
• phân công công việc
• lập lịch máy móc
• cấu hình hệ thống
• bài toán logic
• phân bổ tài nguyên
• lập kế hoạch sản xuất
• circuit design.


## [trang 13]

Toán chữ (Cryptarithmetic)
13
• Là dạng bài toán trong đó các chữ cái đại diện cho các chữ số, và ta phải tìm cách 
gán chữ số cho từng chữ cái sao cho phép tính số học là đúng.
• Mỗi chữ cái là một chữ số và các chữ khác nhau nhận số khác nhau.
• Các chữ đầu của số không thể bằng 0.
• Phép cộng cột tạo các ràng buộc số học và nhớ.
• Có thể thêm biến carry cho từng cột.


## [trang 14]

Toán chữ (Cryptarithmetic)
13
Ví dụ kinh điển:  SEND + MORE = MONEY
Mỗi chữ cái S,E,N,D,M,O,R,Y đại diện cho một chữ số từ 0 đến 9, với các ràng buộc thường gặp:
• Hai chữ cái khác nhau phải nhận hai chữ số khác nhau.
• Chữ cái đứng đầu một số không được bằng 0.
• Phép cộng phải đúng theo từng cột.
Trong CSP, ta có thể mô hình hóa:
• 𝑋 = 𝑆, 𝐸, 𝑁, 𝐷, 𝑀, 𝑂, 𝑅, 𝑌
• 𝐷 𝑋௜ = 0,1, … , 9
Ràng buộc: 𝐴𝑙𝑙𝐷𝑖𝑓𝑓𝑒𝑟𝑒𝑛𝑡 𝑆, 𝐸, 𝑁, 𝐷, 𝑀, 𝑂, 𝑅, 𝑌 với 𝑆 ≠ 0, 𝑀 ≠ 0. Ta còn có thể thêm các biến 
nhớ𝐶ଵ, 𝐶ଶ, 𝐶ଷ, 𝐶ସ cho từng cột cộng. Khi đó: 𝐷 + 𝐸 = 𝑌 + 10𝐶ଵ, 𝑁 + 𝑅 + 𝐶ଵ = 𝐸 + 10𝐶ଶ,   𝐸 + 𝑂 + 𝐶ଶ = 𝑁 +
10𝐶ଷ, 𝑆 + 𝑀 + 𝐶ଷ = 𝑂 + 10𝐶ସ, 𝐶ସ = 𝑀. 
Một nghiệm nổi tiếng là: 𝑆 = 9, 𝐸 = 5, 𝑁 = 6, 𝐷 = 7, 𝑀 = 1, 𝑂 = 0, 𝑅 = 8, 𝑌 = 2 → 9567 + 1085 = 10652


## [trang 15]

Nhất quán nút (Node Consistency)
14
Một biến nhất quán nút nếu mọi giá trị còn lại thỏa unary constraints.
Ví dụ: 𝐷 𝑋 = 1,2,3,4,5 với 𝑋 > 2
Khi đó các giá trị 1,2 vi phạm ràng buộc, nên ta loại chúng khỏi miền:
𝐷 𝑋 = 3,4,5
Sau khi loại bỏ, biến X đạt Node Consistency.


## [trang 16]

Nhất quán cung (Arc Consistency)
15
Xét hai biến X và Y, với ràng buộc: 𝐶 𝑋, 𝑌 . Cung X-Y được gọi là arc-consistent nếu
Với mọi giá trị𝑥 ∈ 𝐷 𝑋 tồn tại ít nhất một giá trị𝑦 ∈ 𝐷 𝑌 sao cho cặp 𝑥, 𝑦 thỏa mãn 
ràng buộc𝐶 𝑋, 𝑌 . 
Nói cách khác:
∀𝑥 ∈ 𝐷 𝑋 , ∃𝑦 ∈ 𝐷 𝑌 : 𝐶 𝑥, 𝑦 = 𝑡𝑟𝑢𝑒


## [trang 17]

Thuật toán AC-3
17
• Đưa tất cả các cung vào queue.
• Lấy một cung Xi→Xj
• Với mỗi 𝑥 ∈ 𝐷 𝑋௜ , tìm một 𝑦 ∈ 𝐷 𝑋௝ hỗ trợ nó.
• Nếu không có support thì xóa x.
• Nếu domain Xi thay đổi thì thêm các cung liên quan quay lại queue.
• Nếu domain rỗng thì failure.
• Nếu queue rỗng thì CSP đã đạt Arc Consistency.


## [trang 18]

Ví dụ Backtracking: 4-Queens
20
Biến Qi chỉ hàng đặt hậu ở cột i.
Miền 𝑄௜ = {1,2,3,4}.
Không chung hàng, không chung đường chéo.
Quay lui khi lựa chọn mới xung đột với các quân đã đặt.


## [trang 19]

MRV: chọn biến có ít giá trị còn lại
21
• Chọn biến chưa gán có miền hợp lệ nhỏ nhất.
• MRV còn được gọi là most constrained variable heuristic.


## [trang 20]

Degree heuristic: giải quyết hòa MRV
22
Chọn biến tham gia nhiều ràng buộc với biến chưa gán nhất.
Ưu tiên biến có thể ảnh hưởng lớn đến phần còn lại.
Thường dùng khi nhiều biến có cùng kích thước miền.
Không đồng nghĩa chọn biến có nhiều giá trị nhất.


## [trang 21]

LCV: chọn giá trị ít hạn chế nhất
23
Sau khi chọn biến, thử giá trị ít loại phương án của hàng xóm nhất.
MRV chọn biến; LCV chọn giá trị - hai tiêu chí khác vai trò.
Giúp tìm một nghiệm nhanh hơn, không bảo đảm tổng thời gian tối ưu.
Cần ước lượng tác động của từng giá trị.


## [trang 22]

Forward Checking (FC)
24
Sau khi gán Xi=vi, loại khỏi các hàng xóm chưa gán giá trị không tương thích.
Nếu miền hàng xóm rỗng ⇒ quay lui ngay.
FC chỉ kiểm tra các cạnh kề biến vừa gán.
Có thể bỏ sót mâu thuẫn giữa hai biến chưa gán.


## [trang 23]

Maintaining Arc Consistency (MAC)
26
Sau mỗi phép gán, duy trì tính nhất quán cung cho các biến còn lại.
Mạnh hơn FC vì lan truyền qua các cung không trực tiếp kề biến mới gán.
Có thể giảm số nút tìm kiếm nhưng cần xử lý nhiều cung hơn.
So sánh FC và MAC cần cùng thứ tự biến để công bằng.


## [trang 24]

CSP và Min-Conflicts (tự học)
29
Bắt đầu từ một phép gán đầy đủ, có thể còn xung đột.
Chọn biến tham gia xung đột và đổi sang giá trị giảm số xung đột.
Phù hợp một số bài rất lớn như N-Queens.
Không đảm bảo luôn tìm được nghiệm; nên có giới hạn bước/restart.


## [trang 25]

Cấu trúc đồ thị CSP (tự học)
30
Nếu đồ thị ràng buộc tách thành các thành phần độc lập, giải riêng rồi ghép.
Đồ thị cây có thể giải hiệu quả bằng lan truyền và thứ tự phù hợp.
Cycle cutset: gán vài biến để phần còn lại trở thành cây.
Cấu trúc giúp giảm độ phức tạp so với tìm kiếm mù.

