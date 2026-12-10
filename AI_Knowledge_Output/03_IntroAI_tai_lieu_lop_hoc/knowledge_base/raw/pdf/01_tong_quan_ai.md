---
source: 01_Tong_quan_AI.pdf
pages: 29
---

# Trích xuất văn bản: 01_Tong_quan_AI.pdf

> Trích xuất tự động bằng pypdf, giữ nguyên thứ tự trang. Mỗi khối `## [trang N]` tương ứng một trang PDF.

## [trang 1]

CSC14003 · Cơ sở Trí tuệ nhân tạo  |  Lecture 01 · Introduction to AI 01
CƠ SỞ TRÍ TUỆ NHÂN TẠO
CHƯƠNG 1
TỔNG QUAN VỀ TRÍ TUỆ NHÂN TẠO


## [trang 2]

Khởi động: AI hay không phải AI?
03
Trong bốn hệ thống sau, hệ thống nào được xem là AI?
A.  Máy tính bỏ túi thực hiện phép cộng.
B.  Bộ lọc thư rác học từ email đã gắn nhãn.
C.  Đồng hồ báo thức kêu vào đúng 7 giờ.
D.  Chương trình tự học chiến thuật cờ vua.


## [trang 3]

CHƯƠNG 1
Trí tuệ và Trí tuệ nhân tạo
04
Trí tuệ (Intelligence)
Khả năng nhận biết, suy luận, học, giải quyết vấn đề, sáng tạo và thích nghi.
AI (Artificial Intelligence)
Lĩnh vực nghiên cứu và xây dựng hệ thống thực hiện các nhiệm vụ đòi hỏi năng lực thông minh.
Trí tuệ nhân tạo không chỉ nỗ lực tìm hiểu mà còn cố gắng xây dựng các thực thể thông minh.


## [trang 4]

Mục tiêu của AI
06
Xây dựng các thực thể thông minh mô phỏng con người trên nhiều phương diện khác nhau.
1 Tư duy: học hỏi, lập kế hoạch và trau dồi kiến ​​thức
2 Tri giác: nhìn, nghe, cảm nhận, v.v.
3 Giao tiếp bằng ngôn ngữ tự nhiên
4 Thao tác và di chuyển vật thể
AI nghiên cứu khía cạnh trí tuệ liên quan đến con người và mô phỏng các hành động đó bằng máy tính.


## [trang 5]

CHƯƠNG 1
Phép thử Turing (1950)
07
Người đánh giá trò chuyện bằng văn bản với một con người và một máy.
Nếu không thể phân biệt, máy được xem là vượt qua phép thử trong điều kiện đánh giá.
Phép thử tập trung vào hành vi hội thoại chứ không đo toàn bộ năng lực trí tuệ.
Khả năng đánh lừa không đồng nghĩa với lập luận đáng tin cậy hoặc có kiến thức chính xác.
Một máy tính vượt qua bài kiểm tra nếu người thẩm vấn đặt ra một số câu hỏi bằng văn bản nhưng 
không thể phân biệt được các câu trả lời là của một con người hay một chiếc máy tính.


## [trang 6]

CHƯƠNG 1
Bốn cách tiếp cận AI
05
Tuy duy như con người
Mô phỏng quá trình tư duy và các bước giải 
quyết vấn đề của con người.
Hành động như con người
Hệ thống thể hiện hành vi khó phân biệt với 
hành vi con người.
Tư duy hợp lý
Lập luận theo quy tắc logic để rút ra kết luận 
đúng từ tiền đề.
Hành động hợp lý
Chọn hành động dự kiến tối ưu theo mục tiêu 
và thông tin sẵn có.


## [trang 7]

Ví dụ: 
06
Trợ lý hỗ trợ người dùng đặt vé tàu.
1 Bắt chước cách người tư vấn suy nghĩ → suy nghĩ như con người.
2 Trao đổi tự nhiên khiến người dùng tưởng đang chat với nhân viên → hành động như con người.
3 Suy diễn điều kiện đổi vé từ các luật hình thức → suy nghĩ hợp lý.
4 Chọn chuyến tàu đáp ứng thời gian và chi phí tốt nhất → hành động hợp lý.
KẾT QUẢ: Cùng một hệ thống có thể thể hiện nhiều cách tiếp cận→ môn học ưu tiên tác tử hành 
động hợp lý.


## [trang 8]

CHƯƠNG 1
Tư duy như con người: khoa học nhận thức
09
Khoa học nhận thức: Một nghiên cứu liên ngành về tâm trí và các hệ thống 
thông minh, tìm hiểu cách thức thông tin được tiếp nhận, xử lý và sử dụng.
General Problem Solver
Newell & Simon nghiên cứu mô tả quá trình giải bài toán thành các bước gần với suy nghĩ.
• Áp dụng quy trình có hệ thống và mang tính lặp lại để chia nhỏ vấn đề thành 
các mục tiêu nhỏ hơn, đồng thời sử dụng các phương pháp phỏng đoán 
(heuristics) để tiến gần hơn đến lời giải
• So sánh trình tự các bước suy luận của hệ thống với trình tự suy luận của con người


## [trang 9]

Tư duy hợp lý – System that think rationally
10
“Tư duy đúng đắn” = các quy trình lập luận không thể chối cãi
Những trở ngại:
• Không phải mọi dạng trí tuệ đều được thể hiện thông qua hành vi dựa trên logic.
• Việc giải quyết một vấn đề "về mặt nguyên tắc" khác biệt so với việc thực hiện nó trong thực tế.


## [trang 10]

Logic hình thức: tam đoạn luận
10
Cho hai mệnh đề: Tất cả sinh viên lớp AI học lập trình. An là sinh viên lớp AI.
1 Biểu diễn ∀x [HocAI(x) ⇒ HocLapTrinh(x)].
2 Thêm sự kiện HocAI(An).
3 Áp dụng suy diễn: HocLapTrinh(An).
4 Kiểm tra: kết luận phụ thuộc vào tính đúng của hai tiền đề.
Tư duy hợp lý: quy tắc suy luận bảo toàn tính đúng của tiền đề.


## [trang 11]

Hành vi hợp lý (duy lý) – System that act rationally
10
➢ Cách tiếp cận dựa trên tác tử duy lý
• Hành vi hợp lý = “làm điều đúng đắn”.
• “Điều đúng đắn” là hành động được kỳ vọng sẽ tối đa hóa khả năng đạt được mục tiêu dựa trên những 
thông tin hiện có.
➢ Tác tử (agent) đơn thuần là một thực thể có khả năng nhận thức và sau đó thực hiện hành động.
➢ Tác tử duy lý (rational agent) hành động nhằm đạt được kết quả tốt nhất hoặc trong điều kiện bất định thì 
đạt kết quả kỳ vọng tốt nhất.
• Bao gồm tư duy và suy luận như một phần của việc trở thành tác nhân duy lý.
• Bao gồm cả các khía cạnh khác: hành động không qua tư duy, ví dụ như phản xạ.


## [trang 12]

Hành vi hợp lý (duy lý) – System that act rationally
10
• Hành vi (behavior) có thể là phản xạ hoặc hành động mang tính trí tuệ.
• Hành động phản xạ (reflex action) có thể hợp lý hoặc không trong khi hành vi có trí tuệ thường hợp lý.
• Hành vi mang tính trí tuệ thường được hình thành thông qua quá trình học hỏi.
• Tổng quát hơn so với cách tiếp cận "luật tư duy“:
✓ Suy luận đúng không phải là tất cả của tính hợp lý.
✓ Trong một số trường hợp, không có điều gì được chứng minh là đúng, nhưng vẫn phải làm điều gì đó.
✓ Dễ phát triển khoa học hơn so với những lý thuyết dựa trên hành vi hoặc tư duy của con người.


## [trang 13]

CHƯƠNG 1
Tác tử (agent) và môi trường
11
Tác tử nhận tín hiệu từ môi trường qua cảm biến (sensors).
Tác tử tác động lên môi trường qua cơ cấu chấp hành hoặc hành động (actuators/actions).
Tác nhân ánh xạ lịch sử cảm nhận thành hành động: 𝑓:  𝑃 →  𝐴.
Hiệu quả hành động được đánh giá bằng performance measure.


## [trang 14]

CHƯƠNG 1
Vòng lặp cảm nhận - quyết định - hành động
12
MÔI TRƯỜNG
 TÁC TỬ AI
 HÀNH ĐỘNG
Quan sát
Phản hồi môi trường


## [trang 15]

CHƯƠNG 1
Ví dụ: tác tử robot hút bụi
13
Cảm nhận
Vị trí hiện tại, ô đang bẩn/sạch, mức pin và vật 
cản.
Hành động
Di chuyển, hút bụi, quay về trạm sạc.
Mục tiêu
Làm sạch nhiều diện tích, giảm thời gian và 
điện năng.
Chính sách
Nếu ô hiện tại bẩn → hút; nếu không → chọn vị 
trí phù hợp để đi tiếp.


## [trang 16]

CHƯƠNG 1
Tính hợp lý của tác tử
14
Một hành động hợp lý tối đa hóa kết quả được kỳ vọng theo thông tin mà tác tử có.
Tính hợp lý không có nghĩa là toàn tri: tác tử có thể thiếu thông tin.
Một hành động tối ưu về mặt kết quả cuối cùng có thể không suy ra được khi quyết định.
Hành động phản xạ đôi khi hợp lý: rút tay khỏi vật nóng mà không cần suy luận dài.


## [trang 17]

Ví dụ: Chọn đường khi chưa biết kẹt xe
15
Từ A đến B có hai đường: đường 1 mất 15 phút bình thường nhưng 50% kẹt xe thành 35 phút và
đường 2 ổn định 22 phút.
1 Kỳ vọng đường 1: 0,5 × 15 + 0,5 × 35 = 25 phút.
2 Kỳ vọng đường 2: 22 phút.
3 Theo mục tiêu “giảm thời gian kỳ vọng”, chọn đường 2.
4 Nếu vừa biết đường 1 không kẹt xe, quyết định có thể đổi.
KẾT QUẢ: Hành động hợp lý phụ thuộc thông tin hiện có và hàm mục tiêu.


## [trang 18]

CHƯƠNG 1
PEAS: mô tả bài toán tác tử
16
P – Performance
Tiêu chí đánh giá kết quả và chi phí.
E – Environment
Môi trường tác tử hoạt động.
A – Actuators
Những hành động tác tử có thể thực hiện.
S – Sensors
Những gì tác tử có thể quan sát.


## [trang 19]

CHƯƠNG 1
Ví dụ PEAS: trợ lý đặt xe
17
Thành phần
 Mô tả cụ thể
P
 Tổng tiền, thời gian chờ, an toàn, tỷ lệ đặt thành công
E
 Bản đồ, đường phố, tài xế, khách, thời tiết
A
 Chọn tài xế, đề xuất lộ trình, thông báo
S
 GPS, giao thông, vị trí tài xế, yêu cầu khách


## [trang 20]

CHƯƠNG 1
Các loại môi trường thường gặp
18
Quan sát đầy đủ / một phần
Robot có thể nhìn toàn bộ bản đồ hay chỉ ô lân 
cận?
Xác định / ngẫu nhiên
Hành động có dẫn đến kết quả chắc chắn hay 
chứa nhiễu?
Tĩnh / động
Môi trường có đổi trong khi tác tử tính toán?
Đơn tác tử / đa tác tử
Chỉ một robot hay nhiều xe tự hành cùng tham 
gia?


## [trang 21]

Ví dụ: robot giao hàng
19
Robot giao hàng trong trường học có camera, GPS và bản đồ.
1 Không nhìn thấy sau góc tường → quan sát một phần.
2 Người đi bộ thay đổi vị trí → môi trường động.
3 Tốc độ và chướng ngại vật khó đoán → có yếu tố ngẫu nhiên.
4 Nếu nhiều robot giao hàng cùng chạy → đa tác tử.
→ Việc lựa chọn thuật toán phải phù hợp tính chất môi trường.


## [trang 22]

CSC14003 · Cơ sở Trí tuệ nhân tạo  |  Lecture 01 · Introduction to AI 20
PHẦN  1
Nền tảng và lịch sử AI


## [trang 23]

CHƯƠNG 1
Nền tảng liên ngành của AI
21
Triết học và logic
Thế nào là tri thức, lập luận, 
hành động hợp lý?
Toán học và thống kê
Logic hình thức, tối ưu hóa, 
xác suất, học từ dữ liệu.
Khoa học máy tính
Thuật toán, độ phức tạp, biểu 
diễn dữ liệu, phần mềm.
Thần kinh học và tâm lý
Mô hình xử lý thông tin, nhận 
thức, hành vi học tập.
Kinh tế học
Ra quyết định dưới ràng 
buộc, hàm lợi ích, trò chơi.
Điều khiển học và ngôn ngữ
Phản hồi, robot, xử lý ngôn 
ngữ tự nhiên.


## [trang 24]

CHƯƠNG 1
Lược sử AI: những cột mốc
22
Thời kỳ
 Dấu mốc
 Ý nghĩa
1943–1956
 Mô hình neuron; hội thảo Dartmouth (1956)
 AI hình thành như lĩnh vực nghiên cứu
1956–1970s
 Search, logic, General Problem Solver
 AI ký hiệu và suy luận
1970s–1990s
 Hệ chuyên gia và những giai đoạn AI winter
 Lợi ích và giới hạn của luật thủ công
1990s–2010s
 Thống kê, học máy, dữ liệu lớn
 Học từ dữ liệu tăng vai trò
2010s–nay
 Deep learning, Transformer, Generative AI
 Khả năng nhận biết và tạo nội dung


## [trang 25]

CHƯƠNG 1
Lược sử AI
04
1950
Alan Turing
Turing Test
1952
Chương trình 
chơi cờ caro
Arthur Samuel
1955
Thuật ngữ AI
John McCarthy John McCarthy
1958
LIPS
1959
Arthur Samuel
Machine Learning
1961
Robot Unimate
1965
Edward 
Feigenbaum
Expert system
1966
Joseph 
Weizenbaum
ELIZA
1968
Alexey 
Ivakhnenko
Deep Learning
1956
Ngành AI khai sinh tại 
Dartmouth
Allen 
Newell
Herbert  
Simon
1973
James Lighthill
AI winter I
Hiệp hội Trí tuệ 
Nhân tạo Hoa Kỳ
1979


## [trang 26]

CHƯƠNG 1
Lược sử AI
04
Hội nghị lần đầu
1980
XCON 
1980 1981
Dự án máy tính 
thế hệ 5
1985
AARON
1986
Ernst Dickmanns
self-driving car
1987
Alacrity
Alacrious Inc
1987
LISP phá sản
Mùa đông AI II
1997
Deep Blue
IBM Inc
2010
Xbox 360 Kinect
Microsoft
2011
Watson Siri
IBM Apple
2016
Robot Sophia
Hanson Robotics
2020
GPT-3 (•)
OpenAI
2022
ChatGPT
OpenAI


## [trang 27]

CHƯƠNG 1
Lợi ích và thách thức của AI
24
Lợi ích
 Thách thức và kiểm soát
Tự động hóa tác vụ lặp lại
 Sai lệch, lỗi hệ thống, giám sát con người
Cá nhân hóa hỗ trợ người dùng
 Riêng tư và bảo mật dữ liệu
Phân tích dữ liệu quy mô lớn
 Chất lượng dữ liệu, thiên lệch (bias)
Hỗ trợ sáng tạo nội dung
 Thông tin sai, kiểm chứng, nguồn gốc
Hỗ trợ quyết định
 Minh bạch và trách nhiệm giải trình


## [trang 28]

CHƯƠNG 1
Chúng ta học gì?
25
01 · Search
Biểu diễn bài toán và tìm chuỗi hành động để 
đạt mục tiêu.
02 · Logic và suy luận
Mô tả tri thức, suy ra hệ quả, giải thích kết luận.
03 · Machine Learning
Học quy luật từ dữ liệu, ra quyết định khi không 
thể viết hết luật.
Điểm chung: AI agent
Quan sát → biểu diễn kiến thức/trạng thái → 
quyết định → hành động.


## [trang 29]

CHƯƠNG 1
Tổng kết chương 1
27
AI xây dựng những hệ thống thông minh để cảm nhận, suy luận, học và hành động.
Bốn góc nhìn AI → môn học nhấn mạnh hành động hợp lý.
Tác tử được mô tả qua cảm nhận, hành động, mục tiêu và môi trường.
AI là lĩnh vực liên ngành với nhiều ứng dụng và rủi ro cần được quản trị.

