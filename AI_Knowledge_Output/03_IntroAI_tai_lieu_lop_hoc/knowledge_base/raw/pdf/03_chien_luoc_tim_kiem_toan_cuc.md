---
source: 03_Chien_luoc_tim_kiem_toan_cuc.pdf
pages: 45
---

# Trích xuất văn bản: 03_Chien_luoc_tim_kiem_toan_cuc.pdf

> Trích xuất tự động bằng pypdf, giữ nguyên thứ tự trang. Mỗi khối `## [trang N]` tương ứng một trang PDF.

## [trang 1]

CSC14003 · Cơ sở Trí tuệ nhân tạo  |  Lecture 02-P2 · Global Search 01
CHƯƠNG 3
CÁC CHIẾN LƯỢC TÌM KIẾM TOÀN CỤC
BFS · DFS · UCS · IDS · Greedy · A* · Heuristic · Weighted A*


## [trang 2]

CHƯƠNG 3
Mục tiêu học tập
02
Mô tả cách hoạt động và cấu trúc dữ liệu cho BFS, UCS, DFS, DLS, IDS.
Thực hiện trace frontier/reached trên một đồ thị đơn giản.
Phân biệt Greedy với A* và vai trò của heuristic h(n).
Phân tích tính đầy đủ, tối ưu, thời gian, bộ nhớ theo giả thiết.
Tính Manhattan distance trong 8-puzzle và so sánh kết quả tìm kiếm.


## [trang 3]

CHƯƠNG 3
Hai họ chiến lược tìm kiếm
03
Uninformed Search-Tìm kiếm không có thông 
tin
Không có ước lượng khoảng cách tới đích. Chọn 
node dựa trên depth hoặc chi phí đã đi.
Informed / Heuristic Search
Sử dụng h(n) ước lượng chi phí còn lại để 
hướng dẫn tìm kiếm.
Các ký hiệu cơ bản
g(n): chi phí đã đi
h(n): ước lượng tới đích
f(n): độ ưu tiên.
Điều cần phân biệt
Số bước ≠ chi phí, nhất là khi trọng số các cạnh 
không bằng nhau.


## [trang 4]

04
PHẦN  3
Tìm kiếm không có thông tin
BFS · UCS · DFS · DLS · IDS · Bidirectional Search


## [trang 5]

CHƯƠNG 3
BFS — Breadth-First Search
05
Mở rộng các node theo từng lớp độ sâu, từ nông đến sâu.
Frontier dùng hàng đợi FIFO: vào trước → ra trước.
Đầy đủ nếu branching factor hữu hạn và tối ưu theo số bước khi cost các hành động bằng nhau.
Thời gian và bộ nhớ có thể tăng theo O(bᵈ) với branching factor b, độ sâu nghiệm d.


## [trang 6]

CHƯƠNG 3
BFS: đồ thị ví dụ 6 đỉnh30
06
S
A
B
C
D
G
PHÂN TÍCH
Láng giềng xét theo thứ tự chữ cái.
BFS đi theo độ sâu: S, A/B, C/D, G.
Đích G có độ sâu 3.
Cây thực tế phụ thuộc quy tắc goal test.


## [trang 7]

CHƯƠNG 3
Trace BFS — thao tác Queue
07
Bước
 Node lấy ra
 Queue sau mở rộng
 Reached
0
 —
 [S]
 {S}
1
 S
 [A,B]
 {S,A,B}
2
 A
 [B,C]
 {S,A,B,C}
3
 B
 [C,D]
 {S,A,B,C,D}
4
 C
 [D,G]
 {S,A,B,C,D,G}
5
 D
 [G]
 không thêm G lần 2
6
 G
 []
 Đạt mục tiêu


## [trang 8]

BFS trong mê cung: ít bước nhất
08
ĐỀ BÀI · Mọi lần đi sang ô kề đều tốn 1 đơn vị, cần tìm đường từ S đến G.
1 BFS mở rộng lần lượt các ô khoảng cách 0,1,2,...
2 Ô đầu tiên chứa G ở độ sâu d là lời giải ít bước nhất.
3 Ghi parent để truy ngược đường đi.
4 Nếu đường có chi phí khác nhau (đường trơn vs đường dốc), BFS không đảm bảo tổng chi phí 
nhỏ nhất.
KẾT QUẢ · BFS tối ưu theo số bước khi các bước có cùng chi phí.


## [trang 9]

CHƯƠNG 3
UCS — Uniform-Cost Search
10
Chọn node có tổng path cost g(n) nhỏ nhất để mở rộng.
Frontier dùng hàng đợi ưu tiên (min-priority queue).
Tương đương tư tưởng Dijkstra cho bài toán đường đi chi phí không âm.
Chỉ kiểm tra đích khi lấy node khỏi priority queue để bảo đảm tối ưu.
Khi mọi bước có cùng cost dương, thứ tự UCS gần với BFS.


## [trang 10]

CHƯƠNG 3
UCS: đường ít cạnh chưa chắc chi phí thấp nhất
11
2
1
9
1
1
S
A
B
C
G
PHÂN TÍCH
S→A→G = 2+9 = 11
S→B→C→G = 1+1+1 = 3
UCS luôn ưu tiên g nhỏ nhất.
Đường qua B,C là đường tối ưu.


## [trang 11]

CHƯƠNG 3
Trace UCS — ưu tiên g(n) thấp
12
Bước
 Pop
 Frontier (state: g)
 Nhận xét
0
 —
 S:0
 Bắt đầu
1
 S
 B:1, A:2
 Sinh hai láng giềng
2
 B
 A:2, C:2
 C có cost 2
3
 A
 C:2, G:11
 G cost cao chưa được trả về
4
 C
 G:3
 Cập nhật G từ 11 thành 3
5
 G
 —
 Dừng: cost tối ưu = 3


## [trang 12]

Vì sao không dừng khi vừa sinh Goal?
13
ĐỀ BÀI · Đồ thị S→G cost 12; S→A cost 2; A→G cost 3.
1 Mở rộng S: thấy G cost 12 và A cost 2.
2 Nếu dừng ngay lúc sinh G sẽ trả lời giải cost 12.
3 UCS pop A (g=2), cập nhật G có g=5.
4 Cuối cùng pop G với g=5 → tối ưu.
KẾT QUẢ · Goal test của UCS cần thực hiện lúc pop node (với điều kiện chi phí phù hợp).


## [trang 13]

CHƯƠNG 3
Đánh giá UCS
14
Đầy đủ và tối ưu nếu có cận dưới chi phí bước ε > 0 (trong không gian có branching hữu hạn).
Ưu tiên theo g(n), không biết đích ở hướng nào → có thể mở rộng nhiều node không liên quan.
Độ phức tạp thường được mô tả theo số đường có g ≤ C*, ví dụ 𝑂(𝑏(1+⌊𝐶∗/𝜀⌋)) trong mô hình cây.
Cần bộ nhớ lớn để giữ frontier và g tốt nhất.


## [trang 14]

CHƯƠNG 3
DFS — Depth-First Search
15
Luôn mở rộng node sâu nhất trong frontier.
Frontier dùng Stack (LIFO), phù hợp cài đặt đệ quy.
Tiết kiệm bộ nhớ hơn BFS trong mô hình tìm kiếm theo nhánh.
Không đảm bảo tối ưu: trên không gian vô hạn hoặc chu trình nếu không kiểm soát có thể không hoàn 
thành.


## [trang 15]

CHƯƠNG 3
Ví dụ trace DFS (duyệt A trước B)
16
Bước
 Stack hoặc call stack
 Thao tác
0
 [S]
 Bắt đầu
1
 [S,A]
 Đi sâu S→A
2
 [S,A,C]
 Đi sâu A→C
3
 [S,A,C,G]
 Tìm thấy G
—
 Không đi qua B, D
 DFS ưu tiên nhánh hiện tại


## [trang 16]

DFS không đảm bảo tìm đường ngắn
17
ĐỀ BÀI · S có hai nhánh: S→A→X→Y→G (4 bước), S→B→G (2 bước).
1 Nếu chọn A trước, DFS đi sâu hết nhánh A.
2 DFS gặp G sau 4 bước và có thể dừng.
3 Nhánh B chứa lời giải chỉ 2 bước vẫn chưa được xét.
4 BFS sẽ tìm nghiệm độ sâu 2 trước khi sang độ sâu 4.
KẾT QUẢ · DFS phù hợp khi bộ nhớ hạn chế và không thích hợp khi bắt buộc ít bước.


## [trang 17]

CHƯƠNG 3
DFS: cycle checking và backtracking
18
Vấn đề vòng lặp
Nếu A→B→A, DFS trên cây tìm kiếm có thể 
lặp vô tận.
Kiểm tra trên đường hiện tại
Không thăm lại state đã nằm trên current path.
Backtracking
Khi gặp bế tắc, quay về node trước rồi thử lựa 
chọn khác.
Đừng đồng nhất
Graph-search DFS với explored toàn cục có đặc 
tính khác tree-search DFS.


## [trang 18]

CHƯƠNG 3
DLS — Depth-Limited Search
19
DFS nhưng không đi sâu hơn giới hạn l.
Có thể trả về một trong ba kết quả: solution, failure hoặc cutoff.
Tránh lạc vào nhánh sâu vô hạn; đổi lại có thể bỏ sót nghiệm sâu hơn l.
Ví dụ: giới hạn l=2 sẽ không tìm được Goal ở depth 3.


## [trang 19]

DLS trên cây nhị phân
20
ĐỀ BÀI · Đích G nằm ở depth 3; đặt depth limit l=2.
1 Lần tìm kiếm DLS(2) chỉ xét các node từ depth 0 đến 2.
2 Nếu còn node ở depth 2 có con, trả về cutoff (chưa kết luận vô nghiệm).
3 Tăng l lên 3 → có thể tới G.
4 Phân biệt cutoff do ngưỡng độ sâu với failure thực sự.
KẾT QUẢ · Cutoff không đồng nghĩa “không có lời giải”.


## [trang 20]

CHƯƠNG 3
IDS — Iterative Deepening Search
21
Lặp DLS với l=0,1,2,… cho đến khi tìm ra lời giải.
Kết hợp hiệu quả bộ nhớ của DFS và tính đầy đủ của BFS (khi b hữu hạn).
Nếu chi phí mỗi bước bằng nhau thì tìm nghiệm nông nhất → tối ưu.
Lặp lại các node nông nhiều lần, nhưng phần lớn node nằm ở lớp sâu nhất.


## [trang 21]

CHƯƠNG 3
IDS: cùng cây, tăng dần giới hạn
22
Lần
 Giới hạn l
 Các tầng có thể duyệt
 Kết quả
1
 0
 0
 cutoff
2
 1
 0 → 1
 cutoff
3
 2
 0 → 1 → 2
 cutoff
4
 3
 0 → 1 → 2 → 3
 Thấy Goal depth 3


## [trang 22]

CHƯƠNG 3
Bidirectional Search: tìm từ hai đầu
23
Ý tưởng
Một phía tìm từ Start, một phía tìm ngược từ 
Goal cho đến khi frontier giao nhau.
Ưu điểm tiềm năng
Thay O(bᵈ) bằng khoảng O(b^(d/2)) cho mỗi 
hướng trong trường hợp lý tưởng.
Ví dụ
b=10, d=6: khoảng 10⁶ so với 2×10³ node ở lớp 
sâu nhất.
Giới hạn
Cần có thể sinh predecessor, biết Goal rõ và 
kiểm tra được điểm gặp.


## [trang 23]

CHƯƠNG 3
Tổng hợp tìm kiếm không thông tin
24
Thuật toán
 Ưu tiên
 Tối ưu?
 Điểm yếu
BFS
 Depth thấp
 Nếu cost bằng nhau
 Tốn bộ nhớ
UCS
 g nhỏ
 Có, với điều kiện cost
 Mở rộng rộng
DFS
 Depth cao
 Không
 Lạc sâu, có thể không đầy đủ
DLS
 Depth ≤ l
 Không
 Chọn khó
IDS
 DLS l tăng dần
 Nếu cost bằng nhau
 Tính lại node tầng nông
Bidirectional
 Hai đầu gặp nhau
 Tùy thuật toán hai phía
 Khó tìm ngược


## [trang 24]

26
PHẦN  3
Tìm kiếm có thông tin
Dùng heuristic h(n) để hướng dẫn tiến về phía đích.


## [trang 25]

CHƯƠNG 3
Heuristic là gì?
27
h(n) là ước lượng chi phí tốt nhất từ node n đến goal.
Không bắt buộc phải chính xác và cần đủ nhanh để tính.
Heuristic tốt giúp giảm vùng trạng thái mở rộng.
Đối với A*, các thuộc tính admissible/consistent quyết định đảm bảo tối ưu.


## [trang 26]

Heuristic khi tìm đường trên bản đồ
28
ĐỀ BÀI · Đi từ thành phố A tới B, đường bộ ngoằn ngoèo.
1 g(n): số km đã thực sự đi từ A tới n.
2 h(n): khoảng cách đường chim bay từ n đến B.
3 Đường chim bay không vượt quá đường thực ngắn nhất nếu cost là khoảng cách.
4 Nếu mục tiêu là thời gian, cần đổi heuristic sang cận dưới thời gian phù hợp.
KẾT QUẢ · Heuristic phải cùng đơn vị với chi phí mà A* tối ưu.


## [trang 27]

CHƯƠNG 3
Greedy Best-First Search (GBFS)
29
Luôn ưu tiên node có h(n) nhỏ nhất.
Không quan tâm chi phí đã đi g(n), có thể chọn đường vòng tốn kém.
Thường có xu hướng hướng về đích rất nhanh nếu heuristic đủ tốt.
Không đảm bảo tối ưu; tính đầy đủ phụ thuộc loại không gian và cơ chế tránh trùng lặp.


## [trang 28]

CHƯƠNG 3
Greedy: gần đích không đồng nghĩa rẻ nhất
30
2
1
12
3
S
A
B
G
PHÂN TÍCH
h(A)=1, h(B)=3, h(G)=0.
Greedy chọn A trước B.
Nhánh qua A có cost 14.
Nhánh qua B có cost 4.


## [trang 29]

Trace Greedy Best-First
31
ĐỀ BÀI · S có A(h=1) và B(h=3). Chi phí S→A=2, A→G=12; S→B=1, B→G=3.
1 Pop S: frontier A(h=1), B(h=3).
2 Pop A do h nhỏ hơn.
3 Sinh G(h=0) và pop G tiếp.
4 Trả S→A→G cost 14, dù đường tốt hơn cost 4 tồn tại.
KẾT QUẢ · Greedy dùng h mà bỏ qua g: nhanh nhưng không đảm bảo cost tối ưu.


## [trang 30]

CHƯƠNG 3
A* — ý tưởng then chốt
32
Dùng f(n)=g(n)+h(n) để đánh giá tổng chi phí dự kiến.
g(n): chi phí đã đi, h(n): ước lượng tốt nhất còn lại.
Chọn node có f(n) nhỏ nhất và ưu tiên vừa “rẻ từ đầu” vừa “gần đích”.
Dưới điều kiện thích hợp (h admissible/consistent, cost dương), A* đảm bảo tối ưu.


## [trang 31]

CHƯƠNG 3
UCS vs Greedy vs A*
33
Chiến lược
 Hàm ưu tiên
 Hành vi
UCS
 f(n)=g(n)
 Duyệt các đường đi theo cost đã chi
Greedy
 f(n)=h(n)
 Tập trung trạng thái trông gần goal
A*
 f(n)=g(n)+h(n)
 Cân bằng cost đã đi và cost ước lượng


## [trang 32]

VÍ DỤ GIẢI CHI TIẾT
A*: tính f(n) và chọn node
34
ĐỀ BÀI · Frontier hiện có A: g=4,h=7; B: g=6,h=3; C: g=2,h=8.
1 f(A) = 4+7 = 11.
2 f(B) = 6+3 = 9.
3 f(C) = 2+8 = 10.
4 Chọn B (f=9) để mở rộng tiếp.
KẾT QUẢ · A* không nhất thiết chọn g thấp nhất hoặc h thấp nhất.


## [trang 33]

CHƯƠNG 3
A* trace đầy đủ trên đồ thị nhỏ
35
Bước
 Pop
 Frontier g,h,f
 Thao tác
0
 —
 S(0,3,3)
 Khởi tạo
1
 S
 A(2,1,3); B(1,2,3)
 Sinh A, B
2
 A
 B(1,2,3); G(14,0,14)
 Xét A trước khi hòa điểm
3
 B
 G(4,0,4)
 Giảm g(G) từ 14 xuống 4
4
 G
 —
 Kết thúc cost=4


## [trang 34]

CHƯƠNG 3
Admissible heuristic
36
h là admissible nếu không bao giờ lớn hơn chi phí tối ưu thực tới đích: h(n) ≤ h*(n).
Ví dụ trên bản đồ: khoảng cách đường chim bay là cận dưới của quãng đường thực.
h(n)=0 cho mọi n luôn admissible và biến A* thành UCS.
Admissible giúp A* tree-search bảo đảm tối ưu dưới các giả thiết chuẩn.


## [trang 35]

Kiểm tra admissible bằng một bảng
37
ĐỀ BÀI · Biết chi phí tối ưu thật đến Goal: h*(A)=7, h*(B)=4, h*(C)=1.
1 h₁: A=5, B=4, C=0 → không vượt h* ở đâu.
2 h₂: A=9, B=3, C=1 → tại A, 9>7.
3 Vậy h₁ admissible; h₂ không admissible.
4 Một heuristic không admissible vẫn có thể may mắn tìm nghiệm tốt, nhưng mất bảo 
đảm.
KẾT QUẢ · Phải kiểm tra trên mọi trạng thái, không chỉ vài mẫu.


## [trang 36]

CHƯƠNG 3
Consistent (monotone) heuristic
38
Với mọi cạnh n→n′: h(n) ≤ c(n,n′)+h(n′).
Kết hợp với h(goal)=0, consistency suy ra admissibility trong điều kiện phù hợp.
Consistency bảo đảm f không giảm trên một đường đi.
Với A* graph search chuẩn, khi pop state lần đầu, g của state là tối ưu (khi h consistent).


## [trang 37]

Kiểm tra consistency
39
ĐỀ BÀI · Có cạnh A→B chi phí 3; h(A)=8; h(B)=4.
1 Kiểm tra: 8 ≤ 3+4 = 7 ? Sai.
2 Heuristic này không consistent trên cạnh A→B.
3 Sửa h(A)=7 → 7 ≤ 3+4 đúng với cạnh này.
4 Vẫn phải kiểm tra mọi cạnh còn lại và h(goal)=0.
KẾT QUẢ · Một vi phạm là đủ kết luận heuristic không consistent.


## [trang 38]

CHƯƠNG 3
8-puzzle: hamming và Manhattan distance
40
1
 2
 3
4
 6
7
 5
 8
1
 2
 3
4
 5
 6
7
 8
Hiện tại Đích
h₁: ô sai vị trí
Hai ô số 5 và 8 sai vị trí → h₁=2.
h₂: Manhattan
Tile 5: 1 bước; tile 8: 1 bước → h₂=2.


## [trang 39]

VÍ DỤ GIẢI CHI TIẾT
Manhattan distance: một trường hợp khác
41
ĐỀ BÀI · State [1,2,3 / 4,5,6 / 0,7,8] đến Goal [1,2,3 / 4,5,6 / 7,8,0].
1 Số 7 hiện tại (3,2), đích (3,1) → 1 bước.
2 Số 8 hiện tại (3,3), đích (3,2) → 1 bước.
3 Các số còn lại ở đúng chỗ, tổng Manhattan = 2.
4 Ô trống (0) không tính vào heuristic.
KẾT QUẢ · h(n)=2 là cận dưới số lần di chuyển; lời giải 2 bước đạt cận đó.


## [trang 40]

CHƯƠNG 3
Thiết kế heuristic tốt
42
Cận dưới chặt
h càng gần h* nhưng không vượt h* càng giúp 
A* mở rộng ít node hơn.
Chi phí tính toán
Heuristic phức tạp quá có thể làm mất lợi ích về 
thời gian.
Dominance
Nếu h₂≥h₁ ở mọi state và cả hai admissible thì 
h₂ có thông tin mạnh hơn.
Relaxed problem
Bỏ một số ràng buộc để giải bài dễ hơn; chi phí 
tối ưu bài đơn giản là cận dưới.


## [trang 41]

CHƯƠNG 3
Khi nào A* tốn bộ nhớ?
43
Mỗi node chưa mở rộng phải được giữ trong frontier; reached cũng chiếm RAM.
Vùng f(n) ≤ C* có thể chứa rất nhiều state.
Nếu bài toán có branching lớn và đích sâu, A* vẫn có tăng trưởng bộ nhớ cấp số nhân.
Các biến thể memory-bounded và IDA* được dùng khi RAM hạn chế.


## [trang 42]

CHƯƠNG 3
Weighted A*: đánh đổi tối ưu và tốc độ
CSC14003 · Cơ sở Trí tuệ nhân tạo  |  Lecture 02-P2 · Global Search 44
Hàm ưu tiên: f_w(n)=g(n)+w·h(n), với w>1.
Tăng ảnh hưởng heuristic, thường tập trung nhanh hơn vào hướng mục tiêu.
Có thể trả lời giải không tối ưu; với giả thiết phù hợp có thể có chặn tỷ lệ chi phí.
Phù hợp khi giải nhanh quan trọng hơn tối ưu tuyệt đối.


## [trang 43]

Weighted A*: cùng dữ liệu, khác ưu tiên
45
ĐỀ BÀI · Frontier có A: g=3,h=4 và B: g=6,h=1.
1 A*: f(A)=7, f(B)=7 → hòa điểm.
2 Weighted A* với w=2: fw(A)=3+8=11.
3 fw(B)=6+2=8 → ưu tiên B.
4 Do nhấn mạnh h, thuật toán có thể đổi thứ tự duyệt và chi phí trả về.
KẾT QUẢ · Tăng w không mặc định tốt hơn; cần đo trade-off thực nghiệm.


## [trang 44]

CHƯƠNG 3
Nên dùng thuật toán nào?
46
Tình huống
 Lựa chọn gợi ý
 Lý do
Mọi bước có cùng cost, nghiệm nông
 BFS
 Ít bước nhất
Trọng số khác nhau, không có h
 UCS
 Tối ưu theo tổng cost
Bộ nhớ ít, chỉ cần nghiệm khả thi
 DFS/DLS
 Lưu ít node hơn
Nghiệm chưa biết depth, cost bằng
 IDS
 Ít RAM, vẫn tìm độ sâu thấp
Có heuristic tin cậy, cần tối ưu
 A*
 Kết hợp g và h
Ưu tiên tốc độ hơn tối ưu
 Greedy / Weighted A*
 Ít đảm bảo, có thể nhanh hơn


## [trang 45]

CHƯƠNG 3
Tổng kết chương 3
51
BFS: FIFO, ít bước khi cost bằng. UCS: priority theo g, tối ưu cost.
DFS: LIFO, tiết kiệm RAM nhưng không đảm bảo tối ưu. IDS kết hợp ưu điểm của BFS/DFS.
Greedy chọn h nhỏ; A* chọn g+h và có bảo đảm khi heuristic đáp ứng điều kiện.
Admissibility và consistency là hai tính chất quan trọng của heuristic.
Khi so sánh thuật toán phải ghi rõ giả định, cơ chế xử lý trùng lặp và goal test.

