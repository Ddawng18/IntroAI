---
source: 03_Local_Search_TV.pdf
pages: 51
---

# Trích xuất văn bản: 03_Local_Search_TV.pdf

> Trích xuất tự động bằng pypdf, giữ nguyên thứ tự trang. Mỗi khối `## [trang N]` tương ứng một trang PDF.

## [trang 1]

CÁC CHIẾN LƯỢC TÌM KIẾM CỤC BỘ
CHƯƠNG 3


## [trang 2]

Khi lời giải quan trọng hơn đường đi
04
Tìm đường trong mê cung
Kết quả thường là một chuỗi hành động nối 
trạng thái đầu với đích.
Ta quan tâm đến đường đi, chi phí của đường 
đi và tính khả thi của từng bước.
Lập lịch giao hàng
Kết quả là lịch hoặc tập tuyến đường đáp ứng 
ràng buộc với tổng chi phí càng thấp càng tốt.
Các bước thử và điều chỉnh thường không cần 
xuất ra cho người dùng.


## [trang 3]

Tìm kiếm cục bộ (Local Search)
04
Định nghĩa
Là một phương pháp giải bài toán tối ưu hóa bằng cách liên tục di chuyển từ một giải pháp hiện tại sang 
một giải pháp lân cận tốt hơn.
Ý tưởng: bắt đầu từ một giải pháp ứng cử viên ban đầu, sau đó liên tục cải tiến giải pháp này bằng cách thực 
hiện các thay đổi nhỏ (khám phá các trạng thái lân cận) thay vì xem xét toàn bộ không gian tìm kiếm
Đặc điểm
• Không cần lưu lại toàn bộ đường đi hoặc lịch sử trạng thái đã qua.
• Phù hợp với các bài toán có không gian trạng thái cực kỳ lớn, phức tạp.
• Có thể bị kẹt ở cực trị địa phương (local optima) thay vì tìm ra điểm tối ưu toàn cục (global optima).


## [trang 4]

Bốn thành phần của tìm kiếm cục bộ
Ta biểu diễn bài toán tối ưu hóa bằng trạng thái, lân cận và tiêu chuẩn đánh giá.
05
x : Trạng thái hiện tại
Một phương án hoàn chỉnh hoặc một ứng viên
N(x): tập hợp lân cận/láng giềng của x
Các phương án tạo ra từ phép biến đổi nhỏ
f(x): Hàm mục tiêu
Điểm hoặc chi phí
Điều kiện dừng
Đạt mục tiêu, hết vòng lặp hoặc không còn thay đổi


## [trang 5]

Trực giác: một không gian có nhiều điểm tối ưu
Cải thiện ở vùng lân cận không đồng nghĩa đã tìm được phương án tốt nhất toàn cục.
06
Tốt nhất trong vùng lân cận
Tốt nhất trên toàn miền minh họa
Hướng cải thiện →


## [trang 6]

Tìm kiếm toàn cục và tìm kiếm cục bộ
“Toàn cục” ở đây dùng để chỉ hướng tìm kiếm khảo sát không gian trạng thái vì thế không phải mọi thuật toán đều 
đảm bảo tối ưu.
07
Tiêu chí Tìm kiếm toàn cục Tìm kiếm cục bộ
Mục tiêu Tìm chuỗi bước tới đích Tìm một cấu hình có chất lượng cao
Đại diện Nút, đường đi, biên tìm kiếm Một hoặc nhiều lời giải ứng viên
Bộ nhớ Có thể lưu nhiều nút Thường gọn hơn, tùy thuật toán
Ví dụ BFS, UCS, A* HC, RR, SA, GA, Local Beam
Tối ưu Tùy thuật toán và giả thiết Không mặc nhiên đảm bảo tối ưu


## [trang 7]

Phương pháp chung
Các thuật toán khác nhau chủ yếu ở cách chọn ứng viên và có cho phép bước đi kém đi hay không.
08
01
Khởi tạo lời giải
02
Sinh lân cận hoặc 
quần thể
03
Đánh giá bằng 
hàm mục tiêu f(x)
04
Chọn và cập nhật
05
Kiểm tra điều 
kiện dừng
Khai thác (exploitation)
Ưu tiên vùng có chất lượng tốt đã biết.
Khám phá (exploration)
Thử các vùng chưa được khảo sát.


## [trang 8]

Thuật toán leo đồi (Hill Climbing)


## [trang 9]

Ý tưởng
10
Quy tắc ra quyết định
• Từ x, xét tất cả trạng thái thuộc N(x).
• Chọn x* có f(x*) nhỏ nhất.
• Chỉ chuyển sang x* khi f(x*) < f(x).
Là biến thể cơ bản nhất của chiến lược tìm kiếm cục bộ. 
Giống như việc bạn cố gắng leo lên đỉnh một ngọn núi trong sương mù bằng cách luôn chọn bước đi hướng lên trên 
cho đến khi không thể lên cao được nữa (không có bước lân cận nào là hướng lên nữa).
Đặc điểm:
• Tham lam (greedy ): Luôn chọn trạng thái lân cận tốt nhất ở thời 
điểm hiện tại để chuyển sang.
• Thiển cận (myopic ): Chỉ nhìn vào các trạng thái ngay sát (lân cận) 
mà không hề có kế hoạch dài hạn hay nhìn xa hơn về tương lai.


## [trang 10]

Các bước thực hiện
11
while true:  x* ← argmin f(y), y ∈ N(x)
if f(x*) ≥ f(x): return x     else: x ← x*
1. Khởi tạo: Chọn ngẫu nhiên một trạng thái ban đầu.
2. Đánh giá: Tính giá trị của trạng thái hiện tại bằng một hàm đánh giá (Hàm thích nghi - Fitness function hoặc Hàm chi 
phí - Heuristic cost).
3. Tìm kiếm lân cận: Xét các trạng thái "hàng xóm" (những trạng thái có thể đạt được bằng một thay đổi nhỏ từ trạng thái 
hiện tại).
4. Lựa chọn:
• Tìm trạng thái lân cận có kết quả tốt nhất.
• Nếu trạng thái lân cận này tốt hơn trạng thái hiện tại →Cập nhật trạng thái hiện tại bằng trạng thái lân cận này và 
quay lại Bước 3.
• Nếu không có trạng thái lân cận nào tốt hơn → Dừng thuật toán và trả về trạng thái hiện tại (coi như đã tìm thấy 
đỉnh).


## [trang 11]

Bài toán 4 quân hậu
Xếp 4 quân hậu trên bàn cờ 4x4 sao cho không có hai quân hậu nào tấn công nhau 
(không cùng hàng, cùng cột, cùng đường chéo).
12
Trạng thái ban đầu
♛ ♛ ♛ ♛
1 2 3 4
1
2
3
4
h = 6
x = (r₁, r₂, r₃, r₄), với rᵢ ∈ {1, 2, 3, 4}
Không gian: 4⁴ = 256 trạng thái. Mỗi trạng thái có 4 × 3 = 12 lân cận.
Trạng thái (State): Mỗi cột xếp đúng 1 quân hậu. Vị trí các quân hậu được biểu diễn 
bằng mảng [hàng_cột_1, hàng_cột_2, hàng_cột_3, hàng_cột_4].
Hàm chi phí (Heuristic Cost): h(x) là số cặp quân hậu đang tấn công nhau trực tiếp hoặc gián tiếp. 
Mục tiêu là tìm trạng thái có h(x) = 0 (Tối thiểu hóa chi phí). 
Do đó, trạng thái lân cận nào có h(x) thấp hơn trạng thái hiện tại sẽ được coi là "tốt hơn" (đi lên đồi).
Trạng thái lân cận (Neighbors): là trạng thái có được bằng cách chọn 1 quân hậu ở một cột và di chuyển nó sang một hàng 
khác trên cùng cột đó.


## [trang 12]

Bước 1: Khởi tạo ngẫu nhiên một trạng thái
13
x₀ = (1, 1, 1, 1)
♛ ♛ ♛ ♛
1 2 3 4
1
2
3
4
h = 6
Một số ứng viên tiêu biểu
Di chuyển Trạng thái mới h
Cột 2: hàng 1 → 4 (1, 4, 1, 1) 3
Cột 3: hàng 1 → 4 (1, 1, 4, 1) 3
Cột 4: hàng 1 → 2 (1, 1, 1, 2) 4
Cột 1: hàng 1 → 2 (2, 1, 1, 1) 4
Có 2 ứng viên cùng đạt h = 3. Chọn (1, 1, 4, 1) khi hòa.
• Giả sử bàn cờ ban đầu có cấu hình: x0 =[1, 1, 1, 1] (Quân hậu cột 1 ở hàng 1, cột 2 ở hàng 2...).
• Tính toán hàm chi phí hiện tại: Các quân hậu đang xung đột lẫn nhau. Giả sử đếm được h = 6 cặp tấn công nhau.
Bước 2: Khám phá không gian lân cận


## [trang 13]

Bước 3: Lựa chọn bước đi
Di chuyển quân hậu tại cột 3 từ hàng 1 xuống hàng 4.
14
Trước bước di chuyển
♛ ♛ ♛ ♛
1 2 3 4
1
2
3
4
h = 6
→
Sau bước di chuyển
♛ ♛ ♛
♛
1 2 3 4
1
2
3
4
h = 3
h giảm từ 6 → 3


## [trang 14]

Bước 4: Lặp bước 2 và 3
Ứng viên tốt nhất tiếp theo là di chuyển quân hậu tại cột 4 xuống hàng 2.
15
x₁ = (1, 1, 4, 1)
♛ ♛ ♛
♛
1 2 3 4
1
2
3
4
h = 3
→
x₂ = (1, 1, 4, 2)
♛ ♛
♛
♛
1 2 3 4
1
2
3
4
h = 1
Chỉ còn cặp hậu tại cột 1 và 2 cùng hàng 1.
h giảm từ 3 → 1


## [trang 15]

Bước 4: 
Di chuyển quân hậu tại cột 1 từ hàng 1 xuống hàng 3.
TRÍ TUỆ NHÂN TẠO · TÌM KIẾM CỤC BỘ 16
x₂ = (1, 1, 4, 2)
♛ ♛
♛
♛
1 2 3 4
1
2
3
4
h = 1
→
x₃ = (3, 1, 4, 2)
♛
♛
♛
♛
1 2 3 4
1
2
3
4
h = 0
h = 0. Không có cặp hậu nào tấn công nhau.
h giảm từ 1 → 0


## [trang 16]

Giá trị h giảm nghiêm ngặt ở từng bước.
17
x0
♛ ♛ ♛ ♛
1 2 3 4
1
2
3
4
h = 6
→
x1
♛ ♛ ♛
♛
1 2 3 4
1
2
3
4
h = 3
→
x2
♛ ♛
♛
♛
1 2 3 4
1
2
3
4
h = 1
→
x3
♛
♛
♛
♛
1 2 3 4
1
2
3
4
h = 0
Đường đi: 6 → 3 → 1 → 0
Lời giải


## [trang 17]

Vì sao Hill Climbing có thể mắc kẹt?
Thuật toán có thể dừng dù tồn tại lời giải tốt hơn ở vùng xa hơn.
18
Cực trị cục bộ
Không có láng giềng nào tốt hơn 
nhưng phương án hiện tại chưa 
đạt tối ưu toàn cục.
Vùng bằng phẳng
Nhiều trạng thái lân cận có cùng 
giá trị đánh giá. 
Không thấy hướng đi rõ ràng.
Sống núi hẹp
Đường đi đến khu vực tốt hơn
cần nhiều bước đổi hướng.
Phép di chuyển hiện tại có thể
không phù hợp.


## [trang 18]

Độ phức tạp, ưu điểm và hạn chế
Định nghĩa b = |N(x)|, I là số vòng lặp và C là chi phí đánh giá một ứng viên.
TRÍ TUỆ NHÂN TẠO · TÌM KIẾM CỤC BỘ 19
Chi phí
Thời gian: O(I × b × C)
Bộ nhớ: O(S) khi duyệt tuần tự và chỉ giữ ứng viên tốt nhất. S là kích thước lưu một trạng thái.
Với 4 hậu thì có 12 trạng thái: b = 12.
Ưu điểm
Đơn giản, ít bộ nhớ, thường cải thiện nhanh.
Hạn chế
Phụ thuộc điểm đầu. Dễ mắc kẹt. Không bảo đảm 
tối ưu toàn cục.


## [trang 19]

Độ phức tạp, ưu điểm và hạn chế
• Stochastic Hill-Climbing (Leo đồi xác suất): Thay vì chọn lân cận tốt nhất, nó chọn ngẫu nhiên trong số các lân 
cận có cải tiến. 
• First-Choice Hill-Climbing (Leo đồi lựa chọn đầu tiên): Thích hợp khi có quá nhiều lân cận. Thuật toán sinh ngẫu 
nhiên từng lân cận một, thấy cái nào tốt hơn trạng thái hiện tại cái là chọn luôn chứ không đợi duyệt hết.
• Random-Restart Hill-Climbing (Leo đồi khởi động lại ngẫu nhiên): Thuật toán chạy leo đồi nhiều lần, mỗi lần bắt 
đầu ở một trạng thái ngẫu nhiên hoàn toàn khác nhau. Sau đó chọn kết quả tốt nhất trong tất cả các lần chạy. Đây là 
một chiến lược rất hiệu quả và thực tế ("Nếu không thành công, hãy làm lại ở một nơi khác").
TRÍ TUỆ NHÂN TẠO · TÌM KIẾM CỤC BỘ 19


## [trang 20]

Thuật toán Random Restart
Multi-start Hill Climbing


## [trang 21]

Ý tưởng và quy trình
Mỗi lần chạy Hill Climbing bắt đầu từ một trạng thái được lấy ngẫu nhiên.
21
01
Khởi tạo ngẫu 
nhiên
02
Chạy Hill 
Climbing
03
Ghi nhận 
phương án tốt 
nhất
04
Thử điểm khởi 
tạo mới
05
Dừng theo mục 
tiêu hoặc ngân 
sách
Giữ best-so-far
Luôn lưu lời giải tốt nhất trong tất cả lần chạy.
Kịch bản sử dụng
Phù hợp khi mỗi lần Hill Climbing chạy nhanh nhưng 
nhạy với điểm đầu.


## [trang 22]

Bài toán 4 hậu, ba điểm khởi tạo
Một số lần tìm kiếm dừng tại cực tiểu cục bộ. Một lần khác có thể tìm được h = 0.
22
Lần 1 (1, 1, 1, 4) 4 → 2 → 1 Dừng ở h = 1
Lần 2 (1, 1, 2, 3) 4 → 1 Dừng ở h = 1
Lần 3 (1, 1, 1, 1) 6 → 3 → 1 → 0 Tìm được h = 0
→ Các đường đi phụ thuộc vào quy tắc xử lý khi gặp trường hợp có nhiều lân cận tốt bằng nhau.


## [trang 23]

Độ phức tạp, ưu điểm và hạn chế
Giả sử có r lần khởi động và mỗi lần tối đa I vòng lặp Hill Climbing.
23
Chi phí
Thời gian: O(r × I × b × C)
Bộ nhớ: O(S) nếu chạy tuần tự và chỉ lưu kết quả tốt nhất.
Nếu mỗi lần thành công với xác suất p độc lập, số lần thử kỳ vọng là 1/p.
Ưu điểm
Dễ triển khai song song. Giảm phụ thuộc một 
điểm khởi tạo.
Hạn chế
Tốn thời gian khi p nhỏ. Nhiều lần thử có thể lặp 
lại vùng tương tự.


## [trang 24]

Thuật toán Simulated Annealing


## [trang 25]

Ý tưởng
Mô phỏng quá trình làm nguội kim loại để thoát khỏi cực tiểu cục bộ.
24
Khi nhiệt độ cao
Thuật toán có thể chấp nhận một phương án có chi 
phí cao hơn.
Việc di chuyển linh hoạt giúp khám phá những 
vùng mới.
Khi nhiệt độ thấp
Khả năng chấp nhận phương án kém đi giảm dần.
Thuật toán tập trung khai thác các vùng có chi phí 
thấp.
→ Đôi khi ta phải chấp nhận đi lùi (chọn một giải pháp tệ hơn) để trong tương lai có cơ hội tìm thấy 
đỉnh cao hơn.


## [trang 26]

Quy tắc chấp nhận phương án mới
Bài toán tối thiểu hóa f(x), với Δ = f(x mới) − f(x hiện tại).
TRÍ TUỆ NHÂN TẠO · TÌM KIẾM CỤC BỘ 25
Hàm chi phí: cần tối ưu hóa đóng vai trò như Năng lượng E của hệ thống
→ cần tìm trạng thái có năng lượng thấp nhất (hoặc ngược lại)
Simulated Annealing đưa vào một biến số gọi là Nhiệt độ (T):
• Khi nhiệt độ (T) còn cao (giai đoạn đầu): Thuật toán rất "linh hoạt" và dễ tính → sẵn sàng nhảy sang các trạng thái 
tệ hơn với xác suất rất cao để thoải mái khám phá không gian bài toán, giúp dễ dàng thoát khỏi các bẫy đỉnh cục bộ.
• Khi nhiệt độ (T) giảm dần (giai đoạn sau): Thuật toán trở nên "khắt khe" hơn → Xác suất chấp nhận bước đi tệ sẽ 
giảm xuống gần bằng 0. Lúc này, thuật toán hoạt động y hệt như một thuật toán Leo đồi thuần túy để hội tụ thật nhanh 
vào vị trí tối ưu.


## [trang 27]

Các bước thực hiện và lịch giảm nhiệt
T thường giảm dần theo số vòng lặp, ví dụ làm nguội nhân.
26
01
Chọn x, nhiệt độ 
T₀
02
Lấy ngẫu nhiên y 
∈ N(x)
03
Tính Δ và quy tắc 
chấp nhận
04
Cập nhật x và 
best-so-far
05
Giảm T, kiểm tra 
dừng
Lịch nhiệt thường dùng
T ← αT, với 0 < α < 1, ví dụ α = 0,95.
Điều kiện dừng
T thấp, hết số lần lặp hoặc lâu không cải thiện.


## [trang 28]

Tiêu chuẩn Metropolis
Giả sử ta đang ở trạng thái hiện tại S và thử nghiệm một trạng thái lân cận S’. Gọi độ chênh lệch năng lượng (giả sử bài toán 
tìm cực tiểu) là: ∆𝐸 = 𝐶𝑜𝑠𝑡 𝑆ᇱ − 𝐶𝑜𝑠𝑡(𝑆)
• Nếu 𝑆′ tốt hơn 𝑆 (∆𝐸 < 0): Chấp nhận 𝑺′ ngay lập tức.
• Nếu 𝑆′ tệ hơn 𝑆 (∆𝐸 > 0 ): Thuật toán không từ chối ngay mà sẽ tính một xác suất chấp nhận 𝑷:
𝑃 = 𝑒
ି∆ா
்
Sau đó, thuật toán sinh một số ngẫu nhiên từ 0 đến 1. Nếu số ngẫu nhiên này nhỏ hơn P thì thuật toán sẽ chấp nhận bước đi 
tệ này.
26
Nhận xét
• Nhiệt độ T càng lớn → P càng tiến gần về 1 (càng dễ chấp nhận bước đi tệ).
• Mức độ tệ ∆𝐸 càng lớn → P càng nhỏ (tệ vừa thì xem xét, tệ quá thì loại).


## [trang 29]

Độ phức tạp, ưu điểm và hạn chế
I là số lần lấy mẫu ứng viên. Mỗi lần lấy một lân cận và đánh giá chi phí C.
28
Chi phí
Thời gian: O(I × C)
Bộ nhớ: O(S) khi giữ trạng thái hiện tại và lời giải tốt nhất.
Chi phí có thể thay đổi nếu việc tạo hoặc đánh giá ứng viên tốn kém.
Ưu điểm
Có thể thoát cực tiểu cục bộ. Linh hoạt với nhiều 
dạng lân cận.
Hạn chế
Nhạy với lịch nhiệt. Có thể chạy lâu và kết quả có 
tính ngẫu nhiên.


## [trang 30]

Ví dụ: Bài toán TSP
27
Tìm lộ trình đi qua 5 thành phố A, B, C, D, E sao cho tổng quãng đường là ngắn nhất.
Bước 1: Khởi tạo
• Đặt nhiệt độ ban đầu rất cao: 𝑇 =  1000.
• Thiết lập hệ số hạ nhiệt:  α =  0.95 (mỗi bước 𝑇௠ớ௜ = 𝑇௖ũ×0.95).
Bước 2: Thử nghiệm trạng thái lân cận tệ hơn
• Thuật toán xáo trộn ngẫu nhiên lộ trình hiện tại bằng cách đổi chỗ C và D,  tạo ra lộ trình mới 𝑆ᇱ:
A -> B -> D -> C -> E -> A.
• Giả sử tổng quãng đường của 𝑆ᇱ là 170 km.
• Vì 170 > 150 nên lộ trình này tệ hơn ( ∆𝐸 =  170 −  150 =  20).


## [trang 31]

Ví dụ: Bài toán TSP
27
Bước 3: Ra quyết định dựa trên xác suất
Thuật toán tính xác suất chấp nhận ở nhiệt độ 𝑇 = 1000:
𝑃 = 𝑒
ିଶ଴
ଵ଴଴଴ = 𝑒ି଴.଴ଶ ≈ 0.98
Vì xác suất 98% là rất cao nên thuật toán chấp nhận đổi sang lộ trình mới 𝑆′ (170km) này để tìm kiếm cơ hội bứt phá ra 
khỏi khu vực hiện tại.
Bước 4: Khi nhiệt độ giảm xuống 
• Sau nhiều vòng lặp, nhiệt độ giảm chỉ còn 𝑇 =  5.
• Thuật toán lại đứng ở một lộ trình nào đó và ngẫu nhiên tạo ra một lộ trình lân cận khác tệ hơn lộ trình hiện tại một 
khoảng ∆𝐸 =  20.
• Lúc này, xác suất chấp nhận là: 𝑃 = 𝑒
షమ
ఱ = 𝑒ିସ ≈ 0.018 --> quá thấp nên thuật toán sẽ từ chối bước đi tệ này và chỉ 
tập trung đi vào những đường ngắn hơn, giúp cố định lộ trình tốt nhất mà nó tìm được.


## [trang 32]

Thuật toán di truyền
(Genetic Algorithm)


## [trang 33]

Ý tưởng
GA (hay Thuật toán tiến hóa ) là thuật toán tìm kiếm cục bộ dựa trên quần thể (Population-based Local Search)
TRÍ TUỆ NHÂN TẠO · TÌM KIẾM CỤC BỘ 29
Cá thể
Một lời giải ứng viên được 
biểu diễn bằng chuỗi bit, vector 
số hoặc hoán vị.
Quần thể
Tập nhiều cá thể tồn tại đồng 
thời và cùng tham gia tiến hóa 
qua các thế hệ.
Toán tử tiến hóa
Chọn lọc cá thể bố mẹ, lai 
ghép, đột biến và chọn thế hệ 
tiếp theo.
• GA quản lý đồng thời một tập hợp nhiều giải pháp (gọi là quần thể). 
• Các giải pháp này sẽ "giao phối", "đột biến" và "cạnh tranh" với nhau để tiến hóa thành các giải pháp 
tốt hơn qua từng thế hệ.


## [trang 34]

Quy trình của thuật toán di truyền
Lặp lại chu kỳ tiến hóa cho đến khi đạt điều kiện dừng.
30
01
Khởi tạo quần 
thế
02
Đánh giá độ 
thích nghi
03
Chọn lọc tự 
nhiên (bố, mẹ)
04
Lai ghép và đột 
biến
05
Chọn thế hệ mới
Elitism
Có thể giữ lại một số cá thể tốt nhất để tránh 
mất lời giải tốt.
Duy trì đa dạng
Hạn chế cả quần thể trở nên quá giống nhau và 
hội tụ sớm.


## [trang 35]

31
Quy trình của thuật toán di truyền
1. Khởi tạo quần thể (Initialization): Tạo ra ngẫu nhiên một tập hợp các cá thể. Mỗi cá thể đại diện 
cho một giải pháp và được mã hóa thành một chuỗi (thường là chuỗi nhị phân 0101) gọi là nhiễm sắc 
thể (Chromosome).
2. Hàm thích nghi (Fitness Function): Là hàm đánh giá "chất lượng" của giải pháp. Cá thể nào có 
điểm thích nghi càng cao thì giải pháp đó càng tối ưu.
3. Chọn lọc (Selection): Lựa chọn những cá thể xuất sắc nhất dựa trên điểm thích nghi để làm "bố mẹ" 
sinh sản cho thế hệ sau. Các cá thể yếu hơn sẽ bị loại bỏ.
4. Lai ghép (Crossover): Kết hợp các phần nhiễm sắc thể của bố và mẹ để tạo ra cá thể con mang 
những đặc điểm tốt của cả hai.
5. Đột biến (Mutation): Thay đổi ngẫu nhiên một tỷ lệ rất nhỏ trên nhiễm sắc thể của con nhằm tạo ra 
các đặc điểm hoàn toàn mới, giúp thuật toán thoát khỏi bẫy cực trị cục bộ.


## [trang 36]

31
Ví dụ: Bài toán xếp balô (Knapsack Problem)
Bạn có một cái balô chỉ chịu được trọng lượng tối đa là 15 kg. Bạn có 4 món đồ với trọng 
lượng và giá trị (độ hữu dụng) như sau:
• Đồ A: 2 kg — Giá trị: $20
• Đồ B: 3 kg — Giá trị: $30
• Đồ C: 4 kg — Giá trị: $40
• Đồ D: 10 kg — Giá trị: $60
Mục tiêu: Chọn các món đồ sao cho tổng giá trị là lớn nhất nhưng tổng trọng lượng không 
vượt quá 15 kg.


## [trang 37]

31
Ví dụ: Bài toán xếp balô (Knapsack Problem)
Bước 1: Mã hóa cá thể (Nhiễm sắc thể)
Mỗi giải pháp được biểu diễn bằng một chuỗi 4 bit nhị phân tương ứng với 4 món đồ [A, B, C, D]. Trong đó, 
0: Không chọn đồ và 1: Chọn đồ
Ví dụ: Cá thể 1100 nghĩa là chọn đồ A và B (Nặng: 2+3=5kg, Giá trị: 20+30=$50).
• Bước 2: Khởi tạo quần thể ban đầu (Ví dụ gồm 4 cá thể ngẫu nhiên)
• Cá thể 1: 1001 (Chọn A, D→ Nặng 12kg → Hợp lệ
• Cá thể 2: 0110 (Chọn B, C) →Nặng 7kg →Hợp lệ
• Cá thể 3: 1111 (Chọn tất cả) →Nặng 19kg → Quá tải!
• Cá thể 4: 0010 (Chọn C) → Nặng 4kg →Hợp lệ


## [trang 38]

31
Ví dụ: Bài toán xếp balô (Knapsack Problem)
Bước 3: Tính điểm thích nghi (Fitness)
Điểm thích nghi = tổng giá trị tiền của các món đồ. 
Nếu quá tải (nặng > 15kg), điểm thích nghi sẽ bằng 0 (bị phạt nặng).
• Cá thể 1 (1001): Điểm thích nghi = 20 + 60 = 80
• Cá thể 2 (0110): Điểm thích nghi = 30 + 40 = 70
• Cá thể 3 (1111): Quá tải → Điểm thích nghi = 0
• Cá thể 4 (0010): Điểm thích nghi = 40
Bước 4: Chọn lọc (Selection)
Thuật toán sẽ chọn các cá thể có điểm cao để nhân bản và làm bố mẹ. 
Cá thể 1 (80 điểm) và Cá thể 2 (70 điểm) có cơ hội trúng tuyển cao nhất. 
Cá thể 3 (0 điểm) bị loại bỏ.


## [trang 39]

31
Ví dụ: Bài toán xếp balô (Knapsack Problem)
Bước 5: Lai ghép (Crossover)
Giả sử ta lai ghép Cá thể 1 (1001) và Cá thể 2 (0110) tại điểm cắt ở chính giữa:
Bố: 10 | 01
Mẹ: 01 | 10
Con tạo ra: 10 + 10 = 1010 (Chọn đồ A và C → Nặng 6kg, Giá trị $60).
Bước 6: Đột biến (Mutation)
Giả sử cá thể con 1010 bị đột biến ngẫu nhiên ở bit thứ 2 (đổi từ 0 thành 1).
Cá thể mới sau đột biến: 1110 (Chọn đồ A, B, C).
Kiểm tra: Trọng lượng = 2 + 3 + 4 = 9 kg (Dưới 15kg). Giá trị = 20 + 30 + 40 = $90.
Kết quả: Nhờ có đột biến, ta đã tìm ra một giải pháp mới xuất sắc hơn cả bố và mẹ ($90 > $80).


## [trang 40]

Độ phức tạp, ưu điểm và hạn chế
P là kích thước quần thể, G là số thế hệ, m là độ dài mã hóa, C là chi phí tính fitness.
32
Chi phí
Thời gian điển hình: O(G × P × (C + m)) khi chọn lọc và tái tạo tuyến tính.
Bộ nhớ: O(P × m) để lưu quần thể.
Tùy cách chọn lọc có thể phát sinh chi phí sắp xếp.
Ưu điểm
Khám phá nhiều vùng cùng lúc. 
Dễ kết hợp ràng buộc và toán tử đặc thù.
Hạn chế
Nhiều tham số. Tốn đánh giá fitness. 
Dễ hội tụ sớm nếu thiếu đa dạng.


## [trang 41]

Thuật toán Local BeamSearch


## [trang 42]

Ý tưởng: chỉ giữ k trạng thái tốt nhất
Là một biến thể nâng cấp trực tiếp từ thuật toán Leo đồi. Thay vì chỉ duy trì và cải tiến duy nhất một trạng thái, Local 
Beam Search theo dõi và tối ưu đồng thời K trạng thái tại mỗi bước lặp.
33
01
Chọn k trạng thái 
ban đầu
02
Sinh lân cận của 
cả k trạng thái
03
Gom toàn bộ ứng 
viên
04
Chọn k ứng viên 
tốt nhất
05
Lặp lại đến khi 
dừng
Khác Random Restart
Các đường tìm kiếm chia sẻ chung thông tin qua 
bước chọn toàn cục.
Khác GA
Local Beam không bắt buộc có lai ghép hoặc đột 
biến.


## [trang 43]

Quy trình
Thuật toán hoạt động theo một chu kỳ lặp chọn lọc khắt khe dựa trên hằng số K (độ rộng của chùm - beam width):
33
1. Khởi tạo: Chọn ngẫu nhiên (hoặc theo quy tắc) \(K\) trạng thái ban đầu.
2. Sinh trạng thái lân cận: Tại mỗi bước lặp, thuật toán sẽ tìm tất cả các trạng thái lân cận (hàng xóm) của cả K trạng 
thái hiện tại. 
3. Đánh giá và Sàng lọc (The "Beam" Filter):
1. Nếu có bất kỳ trạng thái lân cận nào đạt mục tiêu → Dừng thuật toán và trả về kết quả.
2. Nếu chưa đạt mục tiêu, thuật toán sẽ tính điểm hàm mục tiêu (Fitness) cho tất cả 𝑲×𝑵 trạng thái mới này. Sau đó, 
xếp hạng và chỉ giữ lại K trạng thái tốt nhất. Tất cả các trạng thái còn lại bị xóa bỏ hoàn toàn khỏi bộ nhớ.
4. Lặp lại: Gán K trạng thái tốt nhất vừa chọn làm tập hợp trạng thái hiện tại và quay lại Bước 2.


## [trang 44]

Quy trình
33
• Local Beam Search không phải là chạy K lần Leo đồi độc lập. 
• Giữa K trạng thái có sự chia sẻ thông tin. 
• Nếu một trạng thái sinh ra những "đứa con" cực kỳ xuất sắc, các con của nó có thể chiếm trọn cả K vị trí 
trong danh sách giữ lại, đẩy các trạng thái kém hiệu quả khác ra ngoài.


## [trang 45]

Bài toán phân bổ công việc (Job Scheduling)
34
Bạn cần sắp xếp 3 công việc (Job 1, Job 2, Job 3) vào 2 máy tính (Máy A, Máy B).
• Mục tiêu: Phân chia sao cho tổng thời gian xử lý của 2 máy gần bằng nhau nhất (chênh lệch thời gian 
giữa 2 máy là nhỏ nhất).
• Thời gian của các việc: Job 1 = 5 giờ, Job 2 = 3 giờ, Job 3 = 2 giờ.
• Hàm mục tiêu (Điểm phạt): Càng chênh lệch nhiều càng tệ. Thuật toán sẽ tìm trạng thái có điểm phạt 
nhỏ nhất.
Giả sử ta chọn độ rộng chum là K =2 → Thuật toán luôn duy trì 2 trạng thái tốt nhất.


## [trang 46]

Bài toán phân bổ công việc (Job Scheduling)
34
Bước 1: Khởi tạo ngẫu nhiên 2 trạng thái ban đầu K=2
Trạng thái 1 (S1): Máy A làm [Job 1], Máy B làm [Job 2, Job 3].
Thời gian: Máy A = 5 giờ, Máy B = 3 + 2 = 5 giờ.
Chênh lệch (Điểm phạt): |5 - 5| = 0 → Đây vốn dĩ đã là trạng thái tối ưu nhưng để minh họa thuật toán hoạt động, giả sử 
ta khởi tạo ra 2 trạng thái chưa tối ưu hơn dưới đây:
Trạng thái S1: Máy A làm [Job 1, Job 2], Máy B làm [Job 3].
Thời gian: Máy A = 8 giờ, Máy B = 2 giờ → Điểm phạt = 6.
Trạng thái S2: Máy A làm [Tất cả 1, 2, 3], Máy B làm [Trống].
Thời gian: Máy A = 10 giờ, Máy B = 0 giờ → Điểm phạt = 10.


## [trang 47]

Bài toán phân bổ công việc (Job Scheduling)
34
Bước 2: Sinh tất cả các trạng thái lân cận của S1 và S2
("Lân cận" : Chuyển 1 việc từ máy này sang máy kia)
Từ S1, sinh ra các lân cận:
• Chuyển Job 1 sang Máy B →S1.1: Máy A [Job 2], Máy B [Job 1, Job 3] (Thời gian: A=3, B=7) →Điểm phạt = 4.
• Chuyển Job 2 sang Máy B →S1.2: Máy A [Job 1], Máy B [Job 2, Job 3] (Thời gian: A=5, B=5) →Điểm phạt = 0.
Từ S2, sinh ra các lân cận:
• Chuyển Job 1 sang Máy B →S2.1: Máy A [Job 2, Job 3], Máy B [Job 1] (Thời gian: A=5, B=5) →Điểm phạt = 0
• Chuyển Job 2 sang Máy B →S2.2: Máy A [Job 1, Job 3], Máy B [Job 2] (Thời gian: A=7, B=3) →Điểm phạt = 4.
• Chuyển Job 3 sang Máy B → S2.3: Máy A [Job 1, Job 2], Máy B [Job 3] (Thời gian: A=8, B=2) →Điểm phạt = 6.


## [trang 48]

Bài toán phân bổ công việc (Job Scheduling)
34
Bước 3: Sàng lọc thu hẹp chùm về lại K=2
Tổng cộng ở Bước 2 ta sinh ra 5 trạng thái lân cận gồm:
• S1.1: Điểm phạt 4
• S1.2: Điểm phạt 0 (Đạt mục tiêu tối ưu tuyệt đối!)
• S2.1: Điểm phạt 0 (Đạt mục tiêu tối ưu tuyệt đối!)
• S2.2: Điểm phạt 4
• S2.3: Điểm phạt 6
Kết quả: Phương án tối ưu là Máy A làm Job 1, Máy B làm Job 2 và Job 3 (hoặc ngược lại).


## [trang 49]

Độ phức tạp, ưu điểm và hạn chế
k là beam width, b là số lân cận mỗi trạng thái, I là số vòng lặp.
35
Chi phí
Mỗi vòng sinh tối đa 𝑘 × 𝑏 ứng viên.
Thời gian: 𝑂(𝐼 × [𝑘 × 𝑏 × 𝐶 +  𝑘 × 𝑏 × log(𝑘 × 𝑏)]) khi sắp xếp toàn bộ.
Bộ nhớ: 𝑂(𝑘 × 𝑏 × 𝑆) nếu lưu mọi ứng viên.
Ưu điểm
Xem xét nhiều vùng và chia sẻ kết quả trong mỗi 
vòng.
Hạn chế
Các trạng thái dễ tụ về cùng một vùng, khiến 
quần thể mất đa dạng.


## [trang 50]

TỔNG KẾT
36
Thuật toán Đối tượng lưu Cách thoát mắc kẹt Tuning quan trọng
Hill Climbing 1 lời giải Không tự thoát Lân cận và dừng
Random Restart 1 lời giải/lần Đổi điểm khởi tạo Số lần thử
SA 1 lời giải Nhận bước xấu có xác suất T₀, lịch nhiệt
GA P cá thể Quần thể, biến dị, tái tổ hợp P, tỉ lệ toán tử
Local Beam k trạng thái Nhiều trạng thái song song k, cách giữ đa dạng


## [trang 51]

TỔNG KẾT
46
Tìm kiếm cục bộ tối ưu trực tiếp trạng thái, thường không cần xuất đường đi.
Chất lượng của trạng thái phụ thuộc vào cách mã hóa, hàm mục tiêu và phép tạo lân cận.
Hill Climbing đơn giản nhưng dễ dừng ở cực trị cục bộ.
Random Restart, SA, GA và Local Beam mở rộng khả năng khám phá theo các cơ chế khác nhau.
Không đánh giá thuật toán chỉ bằng một lần chạy. Nên so sánh nhiều seed và cùng ngân sách.

