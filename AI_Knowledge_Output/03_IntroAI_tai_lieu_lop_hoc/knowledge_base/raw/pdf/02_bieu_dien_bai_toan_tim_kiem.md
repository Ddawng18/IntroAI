---
source: 02_Bieu_dien_bai_toan_tim_kiem.pdf
pages: 31
---

# Trích xuất văn bản: 02_Bieu_dien_bai_toan_tim_kiem.pdf

> Trích xuất tự động bằng pypdf, giữ nguyên thứ tự trang. Mỗi khối `## [trang N]` tương ứng một trang PDF.

## [trang 1]

CSC14003 · Cơ sở Trí tuệ nhân tạo  |  Lecture 02-P1 · Search Formulation 01
CƠ SỞ TRÍ TUỆ NHÂN TẠO
CHƯƠNG 2
BIỂU DIỄN BÀI TOÁN TÌM KIẾM
Problem formulation · Không gian trạng thái · Cây tìm kiếm · Frontier


## [trang 2]

CSC14003 · Cơ sở Trí tuệ nhân tạo  |  Lecture 02-P1 · Search Formulation 03
PHẦN  2
Tác tử giải quyết vấn đề
Từ tình huống thực tế sang mô hình mà máy có thể tìm lời giải.


## [trang 3]

CHƯƠNG 2
Bốn giai đoạn giải quyết bài toán
04
1 · Xác định mục tiêu
Điều gì được xem là thành công?
2 · Biểu diễn bài toán
Những trạng thái, hành động và quy tắc nào cần giữ?
3 · Tìm kiếm
Duyệt các chuỗi hành động trên mô hình để tìm lời giải.
4 · Thực thi
Thực hiện hành động trong môi trường thực, quan sát và 
điều chỉnh.


## [trang 4]

VÍ DỤ GIẢI CHI TIẾT
Ví dụ: Tìm đường đi từ Arad đến Bucharest
05
Một du khách ở Arad muốn đến Bucharest trên bản đồ Romania.
1 Mục tiêu: đến Bucharest.
2 Trạng thái: thành phố hiện tại.
3 Hành động: đi sang một thành phố có đường nối trực tiếp.
4 Chi phí: tổng quãng đường đi (km trong ví dụ minh họa).
KẾT QUẢ : Tìm một đường đi hợp lệ, “tốt nhất” tùy theo hàm chi phí.


## [trang 5]

CHƯƠNG 2
Sáu thành phần của bài toán tìm kiếm
06
State space — S
Tập các trạng thái có thể đạt tới.
Initial state — s₀
Trạng thái lúc bắt đầu.
Actions — A(s)
Các hành động hợp lệ từ trạng thái s.
Result(s,a)
Trạng thái mới sau khi thực hiện hành 
động a.
Goal test
Tiêu chí kiểm tra đã đạt đích chưa.
Action cost — c(s,a,s′)
Giá trị số phản ánh chi phí mỗi bước.


## [trang 6]

CHƯƠNG 2
Mô hình đi đường ở Romania
07
Thành phần
 Ánh xạ vào bài toán
State
 Một tên thành phố, ví dụ Arad hoặc Sibiu
Initial
 Arad
Actions
 Đường đi từ thành phố đang đứng đến láng giềng
Result
 Result(Arad, đi Sibiu) = Sibiu
Goal
 CurrentCity = Bucharest
Step cost
 Độ dài đoạn đường cụ thể
Path cost g(n)
 Tổng chi phí các đoạn đã đi


## [trang 7]

CHƯƠNG 2
Đồ thị ví dụ: các tuyến đường rút gọn
08
75
 14
0
14
0
99
80
97
10
1
21
1
A
Z
S
F
R
P
B
Các nút đại diện cho thành phố; cạnh có trọng số là chi phí.
Đường tô cam: A → S → R → P → B


## [trang 8]

Tính chi phí của hai đường đi
09
Cho A→S=140, S→F=99, F→B=211; S→R=80, R→P=97, P→B=101.
1 Đường 1: A → S → F → B.
2 g(đường 1) = 140 + 99 + 211 = 450.
3 Đường 2: A → S → R → P → B.
4 g(đường 2) = 140 + 80 + 97 + 101 = 418.
KẾT QUẢ: Trong hai ứng viên, đường 2 ngắn hơn 32 đơn vị nhưng chưa chứng minh tối ưu toàn đồ thị.


## [trang 9]

CHƯƠNG 2
Trạng thái và tính trừu tượng hóa
10
Trạng thái không cần mô tả toàn bộ thế giới thực; chỉ giữ thông tin thiết yếu.
Với bài toán đi đường cơ bản, thành phố hiện tại đủ xác định các hành động tiếp theo.
Nếu cần tránh kẹt xe hoặc giới hạn nhiên liệu, trạng thái phải thêm các thông tin tương ứng.
Mô hình càng chi tiết, không gian trạng thái càng lớn và khó tìm kiếm.
Lưu ý: Một biểu diễn tốt bỏ bớt chi tiết nhưng không loại bỏ thông tin cần thiết.


## [trang 10]

Ví dụ:
11
Robot cần tới đích nhưng không được hết pin giữa đường.
1 Biểu diễn đơn giản: state = (x,y) → chưa mô tả năng lượng còn lại.
2 Sửa: state = (x,y,battery).
3 Di chuyển làm giảm battery; sạc làm tăng battery.
4 Goal: ở đích và battery ≥ 0; một số đường ngắn nhất không còn khả thi.
KẾT QUẢ · Hai trạng thái có cùng vị trí nhưng pin khác nhau KHÔNG tương đương.


## [trang 11]

CHƯƠNG 2
Bài toán chuẩn và bài toán thực tế
12
Bài toán chuẩn (toy/benchmark)
Mô tả chính xác, dễ so sánh thuật toán: vacuum, 8-puzzle, 
8-queens.
Bài toán thực tế
Dữ liệu nhiễu, chi phí đa tiêu chí, ràng buộc thay đổi: giao 
hàng, robot, lịch trình.
Mục đích học thuật
Hiểu hoạt động và tính chất thuật toán trước khi triển khai 
phức tạp.
Mục đích ứng dụng
Biết chọn những giả định không làm mất yêu cầu quan 
trọng.


## [trang 12]

CSC14003 · Cơ sở Trí tuệ nhân tạo  |  Lecture 02-P1 · Search Formulation 13
PHẦN  2
Các ví dụ mô hình hóa
Robot hút bụi · 8-puzzle · 8 quân hậu · Tháp Hà Nội · Lộ trình


## [trang 13]

CHƯƠNG 2
Vacuum world: chỉ có hai ô A và B
14
A
 B
••• •••
R
Trạng thái: (vị trí robot, bẩn A?, bẩn B?)
2 vị trí × 2² cấu hình sạch/bẩn = 8 trạng thái.
Hành động: Left, Right, Suck.  
Đích: cả A và B đều sạch.


## [trang 14]

VÍ DỤ GIẢI CHI TIẾT
Vacuum world: giải bài từng bước
15
Trạng thái ban đầu (A,1,1): robot ở A, cả hai ô đều bẩn.
1 Thực hiện Suck → (A,0,1).
2 Thực hiện Right → (B,0,1).
3 Thực hiện Suck → (B,0,0).
4 Kiểm tra đích: cả A, B đều sạch.
KẾT QUẢ: Chuỗi 3 hành động. Nếu mỗi hành động cost=1 thì path cost=3.


## [trang 15]

CHƯƠNG 2
8-puzzle: biểu diễn trạng thái
16
1
 2
 3
4
 6
7
 5
 8
Trạng thái đầu
1
 2
 3
4
 5
 6
7
 8
Trạng thái đích
Thao tác: di chuyển ô trống 
lên/xuống/trái/phải; cost mỗi bước = 1.


## [trang 16]

VÍ DỤ GIẢI CHI TIẾT
8-puzzle:
17
Trạng thái đầu [1,2,3 / 4,0,6 / 7,5,8].
1 Ô trống đang ở giữa; số 5 ở dưới.
2 Di chuyển ô trống xuống: [1,2,3 / 4,5,6 / 7,0,8].
3 Di chuyển ô trống sang phải: [1,2,3 / 4,5,6 / 7,8,0].
4 So sánh với đích: khớp hoàn toàn → dừng.
KẾT QUẢ: Path cost=2 → bài toán này có lời giải tối ưu dài 2 bước.


## [trang 17]

CHƯƠNG 2
8 quân hậu: hai kiểu biểu diễn
18
Incremental formulation
Bắt đầu bàn trống; lần lượt thêm hậu vào các 
cột, tránh những ô bị tấn công.
Complete-state formulation
Đặt đủ 8 quân hậu, sau đó thay đổi vị trí để 
giảm số cặp xung đột.
Nhận xét
Biểu diễn tốt giúp cắt giảm đáng kể nhánh 
không hợp lệ.
Liên hệ
Incremental phù hợp với backtracking; 
complete-state phù hợp với local search.


## [trang 18]

Ví dụ 4-queens có nghiệm
19
Trên bàn cờ 4×4, đặt một hậu trên mỗi cột sao cho không tấn công nhau.
1 Mỗi trạng thái có thể biểu diễn bởi vị trí hàng của từng cột.
2 Một nghiệm: [2,4,1,3] (hàng đánh số 1–4).
3 Các hàng khác nhau; |rᵢ-rⱼ| ≠ |i-j| nên không trùng đường chéo.
4 Kiểm tra từng cặp cột là cách xác minh nghiệm.
Phân biệt “kiểm tra một nghiệm” và “tìm ra nghiệm”.


## [trang 19]

Tháp Hà Nội: mô hình hóa
20
Ba cọc A, B, C. Có 2 đĩa → cần chuyển từ A sang C.
1 Trạng thái có thể mã hóa bằng cọc đang chứa mỗi đĩa: (p₁,p₂).
2 Hành động: lấy đĩa trên cùng và đặt lên đĩa lớn hơn hoặc cọc trống.
3 Lời giải: đĩa nhỏ A→B; đĩa lớn A→C; đĩa nhỏ B→C.
4 Tối ưu với n đĩa cần 2ⁿ − 1 lần di chuyển.
Với n=2, cần ít nhất 3 bước
Với n=3, cần 7 bước.


## [trang 20]

CSC14003 · Cơ sở Trí tuệ nhân tạo  |  Lecture 02-P1 · Search Formulation 22
PHẦN  2
Từ đồ thị trạng thái đến thuật toán tìm kiếm


## [trang 21]

CHƯƠNG 2
State space graph ≠ Search tree
23
Đồ thị trạng thái
Mỗi trạng thái vật lý được biểu diễn một lần; có thể chứa chu 
trình.
Cây tìm kiếm
Mỗi node gắn với một đường đi từ gốc; một trạng thái có thể 
xuất hiện nhiều lần.
Node ≠ state
Node còn lưu parent, action, depth, path cost g.
Rủi ro trùng lặp
Cùng một trạng thái xuất hiện qua nhiều đường → tăng chi 
phí nếu không lọc/tỉa.


## [trang 22]

CHƯƠNG 2
Ví dụ: cùng trạng thái, nhiều đường đi
24
2
1
2
5
S
A
B
G
Cây tìm kiếm chứa 2 node G:
S → A → G   (g=4)
S → B → G   (g=6)
State “G” là một, nhưng đường dẫn 
không giống nhau.


## [trang 23]

CHƯƠNG 2
Thuật ngữ của thuật toán tìm kiếm
25
Frontier / OPEN
Tập node đã được sinh ra nhưng chưa mở rộng.
Expanded
Node đã được lấy ra để sinh các successor.
Reached / Explored
Lưu các state đã gặp, đôi khi kèm chi phí tốt nhất.
Parent / g(n) / depth
Dùng để tái dựng lời giải, tính chi phí và độ sâu.


## [trang 24]

Ví dụ cập nhật frontier theo BFS
26
ĐỀ BÀI · Đồ thị S→{A,B}, A→{C}, B→{D}; đích là D.
1 Khởi tạo frontier=[S], reached={S}.
2 Mở rộng S: frontier=[A,B], reached={S,A,B}.
3 Mở rộng A: frontier=[B,C].
4 Mở rộng B: tìm được D; truy vết parent D←B←S.
→cách tổ chức frontier quyết định thứ tự duyệt.


## [trang 25]

CHƯƠNG 2
Best-first search: ý tưởng chung
27
Duy trì frontier chứa các node có thể mở rộng tiếp.
Chọn node n có giá trị hàm đánh giá f(n) nhỏ nhất.
Mở rộng n, nếu đã đạt mục tiêu thì trả lời giải.
Cập nhật frontier khi xuất hiện đường đi tốt hơn đến một trạng thái.
BFS, UCS, Greedy và A* khác nhau chủ yếu ở cách ưu tiên node.


## [trang 26]

CHƯƠNG 2
Frontier dùng cấu trúc dữ liệu nào?
28
Chiến lược
 Cấu trúc frontier
 Quy tắc lựa chọn
BFS
 FIFO Queue
 Node vào trước ra trước / độ sâu thấp
DFS
 Stack (LIFO)
 Node được thêm sau cùng ra trước
UCS
 Priority Queue
 g(n) nhỏ nhất
Greedy
 Priority Queue
 h(n) nhỏ nhất
A*
 Priority Queue
 f(n)=g(n)+h(n) nhỏ nhất


## [trang 27]

Ví dụ: vì sao phải cập nhật đường tốt hơn?
29
Đến C có thể qua S→A→C (cost 12) hoặc S→B→C (cost 5).
1 Nếu chỉ lưu “C đã gặp” khi đi từ A, có thể bỏ qua đường tốt hơn.
2 Với UCS/A*, reached nên lưu best_g[C].
3 Khi phát hiện cost 5 < 12, thay phiên bản C cũ bằng đường mới.
4 Kết quả tối ưu chỉ đảm bảo với các điều kiện thích hợp.
Một state có thể cần cập nhật nếu tìm thấy đường có cost nhỏ hơn.


## [trang 28]

CHƯƠNG 2
Loại bỏ đường dư thừa
30
Tree search
Không chống trùng lặp → dễ lặp vô hạn trên đồ thị có chu 
trình.
Cycle checking
Không cho state lặp trên đường hiện tại → ngăn chu trình
A→B→A.
Graph search
Theo dõi state đã gặp hoặc cost tốt nhất để tránh mở rộng vô 
ích.
Lưu ý
Cách quản lý reached thay đổi theo BFS/DFS/UCS/A*.


## [trang 29]

CHƯƠNG 2
Bốn tiêu chí đánh giá tìm kiếm
31
Tiêu chí
 Ý nghĩa
 Câu hỏi kiểm tra
Completeness
 Tính đầy đủ
 Có chắc tìm được lời giải nếu tồn tại?
Optimality
 Tính tối ưu
 Có đảm bảo cost nhỏ nhất?
Time complexity
 Độ phức tạp thời gian
 Cần sinh hoặc mở rộng bao nhiêu node?
Space complexity
 Độ phức tạp bộ nhớ
 Cần giữ bao nhiêu node cùng lúc?


## [trang 30]

Ví dụ: Phân tích không gian tìm kiếm
32
Cây có branching factor b=3 và lời giải ở depth d=4.
1 Depth 0: 1 node.
2 Depth 1: 3 → depth 2: 9 → depth 3: 27 → depth 4: 81.
3 Tổng số node đến depth 4: 1+3+9+27+81=121.
4 Nếu b tăng lên 10, depth 4 đã có 11.111 node.


## [trang 31]

CHƯƠNG 2
Tổng kết chương 2
34
Biểu diễn bài toán là bước quyết định tính đúng và hiệu quả tìm kiếm.
Định nghĩa rõ s₀, Actions, Result, Goal, cost và state space.
State graph và search tree là hai đối tượng khác nhau.
Frontier và quy tắc chọn node tạo ra các chiến lược tìm kiếm.
Luôn đánh giá độ đầy đủ, tối ưu, thời gian và bộ nhớ.
Buổi tới: BFS, DFS, UCS, Greedy và A*.

