---
source: 04_HeuristicFunction.pdf
pages: 17
---

# Trích xuất văn bản: 04_HeuristicFunction.pdf

> Trích xuất tự động bằng pypdf, giữ nguyên thứ tự trang. Mỗi khối `## [trang N]` tương ứng một trang PDF.

## [trang 1]

HÀM HEURISTIC
Phần tự học


## [trang 2]

Mục tiêu:
2
• Tính chính xác h₁, h₂ cho 8-puzzle.
• Phân biệt admissibility, consistency và dominance.
• Giải thích heuristic từ bài toán nới lỏng, bài toán con, pattern database.
• Biết phân tích lợi ích tìm kiếm so với chi phí tính heuristic.


## [trang 3]

Heuristic là gì?
3
Là một hàm ước lượng mức độ “gần đích” của một trạng thái trong bài toán tìm kiếm.
Thường ký hiệu là h(n): ước lượng chi phí còn lại từ n tới đích.
• Trong A*: g(n) là chi phí đã trả, f(n) kết hợp g và h:
• Ước lượng tốt giúp giảm số trạng thái phải mở rộng.
• g(n): đã đi bao nhiêu
• h(n): ước lượng còn bao nhiêu
• (f(n): ước lượng tổng hành trình


## [trang 4]

Admissible và Consistent 
4
Admissible: Gọi h(n) là heuristic tại trạng thái n và h*(n) là chi phí tối ưu thật sự từ n 
đến Goal. Heuristic được gọi là admissible nếu ℎ 𝑛 ≤ ℎ∗(𝑛)
→ Heuristic không được đoán cao hơn chi phí tối ưu thật sự.
Consistent: còn gọi là monotonicity. Nếu từ n có thể đi trực tiếp sang n' với chi phí 
𝑐 𝑛, 𝑛′ thì heuristic consistent phải thỏa: ℎ(𝑛)  ≤  𝑐(𝑛, 𝑎, 𝑛′)  +  ℎ(𝑛′), với mọi cạnh 
trong đồ thị.
→ Ước lượng từ n đến đích không được lớn hơn chi phí đi một bước tới n' cộng với ước 
lượng từ n' đến đích.


## [trang 5]

8-puzzle: bài toán gốc
VÍ DỤ 8-PUZZLE
5
TRẠNG THÁI BAN ĐẦU
7 2 4
5 6
8 3 1
TRẠNG THÁI ĐÍCH
1 2
3 4 5
6 7 8


## [trang 6]

Heuristic h₁: số ô sai vị trí
6
• Đếm các quân số từ 1 đến 8 chưa đứng tại vị trí đích.
• Mỗi hành động di chuyển tối đa một ô số về đúng vị trí.
• Do đó h₁ không vượt số nước đi còn lại tối ưu.
TRẠNG THÁI BAN ĐẦU
7 2 4
5 6
8 3 1
TRẠNG THÁI ĐÍCH
1 2
3 4 5
6 7 8
ℎଵ = 8


## [trang 7]

Heuristic h₂: Manhattan distance
7
Manhattan Distance đo khoảng cách giữa hai điểm bằng tổng số bước cần đi theo các trục 
ngang và dọc.
Hai điểm 𝐴 𝑥ଵ, 𝑥ଶ và B 𝑦ଵ, 𝑦ଶ thì 𝑑ெ௔௡௛௔௧௧௔௡ 𝐴, 𝐵 = 𝑥ଵ − 𝑥ଶ + 𝑦ଵ − 𝑦ଶ
TRẠNG THÁI BAN ĐẦU
7 2 4
5 6
8 3 1
TRẠNG THÁI ĐÍCH
1 2
3 4 5
6 7 8
Gọi 𝑑௜ là khoảng cách Manhattan của ô thứ i. 
+ Ô 1: đang ở vị trí (3,3) trong khi đó vị trí đích là (1,2) nên:
𝑑ଵ = 3 − 1 + 3 − 2 = 3
+ Tương tự, ta có 𝑑ଶ = 1 − 1 + 2 − 3 = 1
𝑑ଷ = 3 − 2 + 2 − 1 = 2…
→ ℎ 𝑛 = ∑ 𝑟௜ − 𝑟∗௜ ଼ ଵ + 𝑐௜ − 𝑐∗௜ = ∑ 𝑑௜ ଼ ଵ
Với 𝑟௜, 𝑐௜ : hàng và cột hiện tại của ô i
𝑟∗௜ , 𝑐∗௜ hàng và cột đích của ô i


## [trang 8]

Vì sao h₂ thường dùng trong 8-puzzle hơn h₁?
KIẾN THỨC
10
• Mỗi ô số sai vị trí đóng góp ít nhất 1 vào Manhattan.
• Do đó h₂(n) ≥ h₁(n) với mọi trạng thái n.
• Cả hai admissible nhưng h₂ thường giúp A* ít mở rộng hơn.


## [trang 9]

Dominance
11
Trong heuristic search, dominance dùng để so sánh hai hàm heuristic xem hàm nào cung cấp 
nhiều thông tin hơn cho thuật toán tìm kiếm.
Giả sử có hai heuristic ℎଵ 𝑛 , ℎଶ 𝑛 ta nói ℎଵ dominate ℎଶ nếu với mọi trạng thái n 
thì ℎଵ 𝑛 ≤ ℎଶ 𝑛 ≤ ℎ∗ 𝑛
Lưu ý:
• Heuristic dominating thường giúp A* mở rộng ít trạng thái hơn.
• Heuristic càng lớn càng tốt nếu không vượt quá chi phí tối ưu thật.


## [trang 10]

Effective Branching Factor (b*)
12
EBF (hệ số phân nhánh hiệu dụng) là một chỉ số dùng để đánh giá hiệu quả thực tế của 
một thuật toán tìm kiếm hoặc một heuristic.
Ý tưởng là: thay vì tính mỗi trạng thái thực tế có bao nhiêu trạng thái con, ta tính trung
bình mỗi nút phải sinh ra bao nhiêu nút con để tạo ra số nút mà thuật toán thực tế đã
phải duyệt?
Nếu lời giải nằm ở độ sâu d và thuật toán đã xét tổng cộng N nút thì 𝑏∗ xấp xỉ bởi:
𝑁 = 1 + 𝑏∗ + 𝑏∗ ଶ + ⋯ + 𝑏∗ ௗ
→ thuật toán hoạt động tương đương với việc tìm kiếm trên một cây đều mà mỗi node có
trung bình khoảng N node con.


## [trang 11]

Bài toán nới lỏng (Relaxed Problem)
15
• Bài toán nới lỏng là bài toán được tạo ra từ bài toán gốc bằng cách loại bỏ một hoặc nhiều
ràng buộc đối với trạng thái hoặc hành động.
• Chi phí của lời giải tối ưu trong bài toán nới lỏng có thể được sử dụng làm giá trị heuristic
cho bài toán gốc.
Nếu bài toán gốc là P → tạo một bài toán nới lỏng P' bằng cách bỏ bớt ràng buộc. Khi đó, chi 
phí tối ưu của bài toán nới lỏng thường nhỏ hơn hoặc bằng chi phí tối ưu của bài toán gốc:
𝐶௥௘௟௔௫௘ௗ ∗ 𝑛 ≤ 𝐶௢௥௜௚௜௔௟ ∗ 𝑛
Ta có thể đặt ℎ 𝑛 = 𝐶௥௘௟௔௫௘ௗ ∗ 𝑛 → ℎ 𝑛 là admissible.


## [trang 12]

Nới lỏng cho 8-puzzle
16
• Luật gốc: một quân chỉ di chuyển sang ô kề ngang/dọc và ô đó phải trống.
• Bỏ điều kiện ô trống → khoảng cách Manhattan (ℎଶ).
• Bỏ điều kiện liền kề → số ô sai vị trí (ℎଵ).


## [trang 13]

Composite heuristic
18
Là heuristic được tạo ra bằng cách kết hợp nhiều heuristic khác nhau để tận dụng thông tin của 
từng heuristic và tạo ra một ước lượng tốt hơn. Giả sử ta có các heuristic:
ℎଵ 𝑛 , ℎଶ 𝑛 , … , ℎ௞ 𝑛
thì composite heuristic có dạng tổng quát:
ℎ 𝑛 = 𝐹 ℎଵ 𝑛 , ℎଶ 𝑛 , … , ℎ௞ 𝑛
Trong đó F là một phép kết hợp nào đó (sum/max/average…)
→ Nếu cả hai heuristic ban đầu admissible thì composite heuristic này thường tốt hơn hoặc ít 
nhất không tệ hơn từng heuristic riêng lẻ trong A*.
Lưu ý:
• Nếu tất cả thành phần consistent thì hàm max vẫn consistent.
• Không cộng tùy tiện các heuristic vì có thể không admissible.


## [trang 14]

Pattern Database (PDB)
21
• Là một kỹ thuật tạo heuristic bằng cách giải trước một phiên bản rút gọn của bài toán 
và lưu sẵn chi phí tối ưu trong một bảng tra cứu.
• Khi A* gặp một trạng thái mới thì thay vì tính heuristic phức tạp từ đầu, nó chỉ cần biến 
trạng thái đó về dạng trừu tượng rồi tra bảng.
• PDB thường admissible vì bài toán trừu tượng đã bỏ bớt thông tin hoặc ràng buộc, 
nên việc giải nó không khó hơn bài toán thật.
• Điểm mạnh của PDB là heuristic thường mạnh hơn các heuristic đơn giản.
• Điểm yếu của PDB là tốn bộ nhớ.
→ Pattern Database là một trong những kỹ thuật heuristic mạnh nhất cho các bài toán có 
không gian trạng thái lớn nhưng cấu trúc đủ rõ để tiền xử lý.


## [trang 15]

Đánh đổi tiền xử lý và truy vấn
26
• PDB càng lớn thì thời gian dựng bảng và bộ nhớ càng lớn.
• Giá trị sử dụng cao nếu cần giải rất nhiều thể hiện cùng loại.
• Cân nhắc nén PDB hoặc chọn tập pattern nhỏ nếu tài nguyên hạn chế.


## [trang 16]

Learning Heuristics
27
• Là cách học một hàm heuristic từ dữ liệu hoặc kinh nghiệm giải bài toán thay vì tự
thiết kế heuristic bằng công thức như Manhattan Distance hay Pattern Database.
• Nghĩa là sử dụng mô hình học máy để học cách dự đoán ℎ(𝑛) sao cho ℎ 𝑛 ≈ ℎ∗ 𝑛 ,
với với ℎ∗ 𝑛 là chi phí tối ưu thật sự từ trạng thái n đến Goal.
• Đối với những bài toán phức tạp như: lập kế hoạch cho robot, scheduling, game,…thì 
việc tự thiết kế một heuristic mạnh có thể rất khó → cần Learning Heuristics
• Tuy nhiên, heuristic mà mô hình dự đoán không thể đảm bảo admissible.


## [trang 17]

Heuristic phụ thuộc bài toán
29
• Tìm đường: Euclidean/Manhattan là cận dưới khi giả định hình học đúng.
• 8-puzzle: Manhattan và PDB.
• Lập lịch: số xung đột có thể dùng làm heuristic nhưng không chắc admissible.

