---
source: 04_MiniMax-Alpha-Beta.pdf
pages: 29
---

# Trích xuất văn bản: 04_MiniMax-Alpha-Beta.pdf

> Trích xuất tự động bằng pypdf, giữ nguyên thứ tự trang. Mỗi khối `## [trang N]` tương ứng một trang PDF.

## [trang 1]

MINIMAX VÀ CẮT TỈA ALPHA–BETA
Phần tự học


## [trang 2]

Mục tiêu học tập
2
• Mô hình hóa trò chơi hai người tổng bằng 0.
• Lan truyền Minimax và tìm nước đi tốt nhất.
• Thực hiện α–β pruning với dấu vết biên α/β.
• Hiểu đánh giá giới hạn độ sâu, expectimax và các nút may rủi.


## [trang 3]

Bài toán đa tác tử và trò chơi
3
• Bài toán đa tác tử (multi-agent problem) là bài toán có nhiều tác tử cùng tồn tại trong một 
môi trường và hành động của một tác tử có thể ảnh hưởng đến trạng thái, kết quả hoặc 
lựa chọn của các tác tử khác.
• Trò chơi (game) là một trường hợp đặc biệt rất quan trọng của bài toán đa tác tử, trong đó
các tác tử thường có mục tiêu đối kháng hoặc cạnh tranh.


## [trang 4]

Bài toán đa tác tử và trò chơi
3
Các loại bài toán đa tác tử:
• Hợp tác – Cooperative: Các agent có chung mục tiêu.
VD: robot trong kho cùng vận chuyển hàng, đội drone tìm người mất tích.
• Cạnh tranh – Competitive: Các agent có mục tiêu đối nghịch (còn gọi là Adversarial 
Search)
VD: Cờ vua, game đối kháng
• Mixed / General-sum: Các agent vừa có thể hợp tác vừa cạnh tranh.
VD: game chiến thuật nhiều người.


## [trang 5]

Trò chơi
3
Trong AI, game thường được mô hình hóa bằng:
States + Players + Actions + Transition Model + Terminal Test + Utility
VD: Cờ ca rô
State: Trạng thái bàn cờ
Players: MAX = X, MIN = O
Actions: Đánh dấu X hoặc O vào một ô trống.
Terminal Test: Kiểm tra X thắng hay O thắng hay hòa?
Utility:


## [trang 6]

Đặc tả game theo AIMA
4
• S₀: trạng thái ban đầu.
• TO-MOVE(s): ai đi ở lượt này
• ACTIONS(s): nước đi hợp lệ.
• RESULT(s,a): trạng thái sau hành động.
• IS-TERMINAL(s): kết thúc?
• UTILITY(s,p): điểm cuối cùng.


## [trang 7]

Cây trò chơi & độ phức tạp
6
• Không gian trạng thái của game thường được biểu diễn bằng game tree. Mỗi tầng tương
ứng với lượt của một người chơi.
• Game tree mở ra tất cả các chuỗi nước đi từ vị trí hiện tại.
• Game tree thường rất lớn -> Hệ số phân nhánh b và độ sâu m có thể rất lớn.
• Tìm kiếm thường bất khả thi với cờ vua hoặc cờ vây do việc duyệt toàn bộ game tree bằng
search thuần túy là không khả thi do số trạng thái và số nhánh quá lớn.
• Nếu không thể search tới trạng thái thắng/thua cuối cùng, ta dừng ở một độ sâu nào đó và
đánh giá trạng thái bằng Evaluation Function để ước lượng trạng thái đang lợi cho ai.


## [trang 8]

Cây trò chơi & độ phức tạp
6
• Deterministic game: một game là Deterministic nếu một hành động luôn dẫn đến đúng
một trạng thái (cờ vua, ca rô)
• Stochastic game: là game mà kết quả còn phụ thuộc vào ngẫu nhiên (xúc xắc, cardgame)
• Perfect information: mọi người chơi đều thấy toàn bộ trạng thái (cờ vua)
• Imperfect information: có thông tin bị ẩn (poker, bài tiến lên…)
• Zero-sum game: Nếu utility của MAX là 𝑈 thì thì utility của MIN là −𝑈.


## [trang 9]

Nguyên lý Minimax
7
Là nguyên lý ra quyết định trong trò chơi đối kháng hai người với giả định rằng:
• Người chơi MAX cố gắng làm giá trị kết quả lớn nhất.
• Người chơi MIN cố gắng làm giá trị kết quả nhỏ nhất.
• Cả hai đều chơi tối ưu.
→ MAX cố maximize kết quả trong trường hợp MIN sẽ minimize kết quả đó.
Nếu MAX chọn A, đến lượt MIN thì MIN sẽ chọn: min(3,5) = 3
Nếu MAX chọn B, MIN sẽ chọn: min(2,9) = 2
Vậy tại nút MAX, m𝑎𝑥(3,2) = 3 → Do đó MAX chọn A


## [trang 10]

Nguyên lý Minimax
7
Giá trị Minimax của một trạng thái s: 
Nếu s là trạng thái kết thúc thì 𝑀𝑖𝑛𝑖𝑚𝑎𝑥 𝑠 = 𝑈𝑡𝑖𝑙𝑖𝑡𝑦 𝑠
Nếu đến lượt MAX:
Nếu đến lượt MIN:
→ Giá trị được truyền ngược từ lá lên gốc.
→ MAX giả định MIN luôn chọn phương án tệ nhất cho MAX, rồi MAX chọn hành 
động có kết quả tệ nhất đó là tốt nhất có thể.


## [trang 11]

Ví dụ:
8
MAX
MIN: 3
3 12 8
MIN: 2
2 4 6
MIN: 2
14 5 2
3


## [trang 12]

Bảo đảm và giới hạn Minimax
11
Minimax đảm bảo rằng nếu:
• trò chơi là hai người chơi đối kháng,
• hai bên luân phiên lượt,
• trò chơi deterministic,
• có perfect information,
• và cả hai người chơi đều chơi tối ưu,
thì Minimax sẽ chọn nước đi có kết quả tốt nhất có thể bảo đảm được cho MAX.
→ Max tối đa hóa kết quả tệ nhất mà Min có thể gây ra.


## [trang 13]

Bảo đảm và giới hạn Minimax
11
• Tính tối ưu của Minimax: Nếu duyệt toàn bộ game tree tới terminal states và utility chính 
xác thì Minimax là tối ưu. Minimax không bảo đảm rằng mình luôn thắng
• Giới hạn lớn nhất của Minimax : Cây trò chơi rất lớn: 𝑂 𝑏ௗ với b là branching factor và d 
là độ sâu của cây
• Minimax đầy đủ cần rất nhiều thời gian → Vì vậy trong game thật, người ta thường chỉ 
search đến một độ sâu giới hạn 𝑑௟௜௠௜௧ rồi dùng 𝐸𝑣𝑎𝑙𝑢𝑎𝑡𝑖𝑜𝑛 𝑠 để ước lượng trạng thái.
• Horizon Effect: Giả sử một trạng thái xấu sẽ xảy ra ở độ sâu 𝑑 =  𝑛 nhưng nhưng Minimax 
chỉ search đến 𝑑 =  𝑛 − 1 → không nhìn thấy hậu quả → nước tiếp theo lại xảy ra thảm 
họa.
→ sự kiện quan trọng nằm ngay bên ngoài “chân trời tìm kiếm”.


## [trang 14]

Nguyên lý Minimax
7
Minimax cổ điển thường giả định:
• Hai người chơi.
• Luân phiên lượt.
• Trò chơi deterministic.
• Perfect information.
• Hai người chơi đối kháng.
• Cả hai đều chơi tối ưu.


## [trang 15]

Alpha–Beta Pruning
12
• Là kỹ thuật tối ưu hóa Minimax bằng cách cắt bỏ những nhánh chắc chắn không thể 
ảnh hưởng đến quyết định cuối cùng.
• Alpha–Beta Pruning cho cùng kết quả với Minimax nhưng thường phải xét ít node 
hơn rất nhiều.
Ý tưởng: 
• Trong Minimax, MAX muốn giá trị lớn nhất, MIN muốn giá trị nhỏ nhất.
• Trong quá trình duyệt cây, nếu ta đã biết một nhánh hiện tại không thể tốt hơn một 
lựa chọn đã có thì không cần duyệt tiếp nhánh đó.


## [trang 16]

Ý nghĩa α và β
13
• α: giá trị tốt nhất MAX đã bảo đảm được đến hiện tại (cận dưới).
• β: giá trị tốt nhất MIN đã bảo đảm được (cận trên).
• Nếu α ≥ β, nhánh con còn lại không làm thay đổi quyết định của tổ tiên nữa → điều kiện 
tỉa (pruning)
Nhánh A
MIN xét [ 3,5 ] → 𝐴 = min 3,5 = 3 → MAX cập nhật 𝛼 = 3
Sang nhánh B
MIN xét con đầu tiên 2 → tại B: 𝛽 = 2
Ta đã có: 𝛼 = 3 và 𝛽 = 2 (𝛼 ≥ 𝛽) → ta có thể prune node 9 vì Vì MIN đã có lựa chọn 2 thì 
dù node còn lại có là bao nhiêu → MIN vẫn chọn 2
Mặt khác, MAX đã có nhánh A giá trị 3 nên MAX sẽ không bao giờ chọn 2 → nên không cần 
xét tiếp.


## [trang 17]

Alpha cutoff và Beta cutoff
15
Hai tình huống tỉa nhánh:
• Beta cutoff tại MAX node:
Tại một MAX node, nếu MAX tìm được giá trị 𝑣 ≥ 𝛽 thì MIN ở phía trên sẽ không chọn 
nhánh này → có thể tỉa đi.
• Alpha cutoff tại MIN node: 
Tại một MIN node, nếu MIN tìm được 𝑣 ≤ 𝛼 thì thì MAX ở phía trên sẽ không chọn 
nhánh này → có thể tỉa đi.
→ nếu 𝛼 ≤ 𝛽 → có thể tỉa


## [trang 18]

Thứ tự xét nước đi (Move Ordering)
15
Cách xét thứ tự thường dùng:
Trong game thực tế có thể ưu tiên:
• nước bắt quân,
• nước chiếu,
• nước thắng từ lần search trước,
• heuristic move ordering,
• killer moves,
• history heuristic.
Mục tiêu là:
• MAX: xét nước có vẻ tốt trước.
• MIN: xét nước có vẻ xấu cho MAX trước.


## [trang 19]

Độ phức tạp α–β
18
• Trường hợp xấu (thứ tự kém): O(𝑏ௗ).
• Nếu sắp thứ tự nước đi lý tưởng: khoảng 𝑂(𝑏
೏ మൗ ).
• Cùng tài nguyên có thể tìm sâu hơn đáng kể nhưng không phải lúc nào cũng được.


## [trang 20]

Trò chơi rất lớn: phải cắt theo độ sâu
21
• Khi chưa tới terminal nhưng hết ngân sách thì sử dụng EVAL(s) để ước lượng.
• Lựa chọn giải pháp: depth-limited minimax + alpha-beta.
• EVAL khác UTILITY: điểm xấp xỉ của trạng thái chưa kết thúc.


## [trang 21]

Horizon Effect và Quiescence
• 25
• Horizon effect: nước xấu không biến mất, chỉ bị đẩy ra ngoài độ sâu đang tìm.
• Quiescence Search là kỹ thuật mở rộng tìm kiếm thêm một số nước đi sau độ sâu giới 
hạn nhưng chỉ ở những trạng thái “chưa ổn định” hoặc đang có biến động chiến thuật 
mạnh.
• Mục tiêu chính là giảm Horizon Effect nhưng không loại bỏ hoàn toàn. Nếu trạng thái 
nguy hiểm không thuộc loại nước đi mà quiescence search xét thì AI vẫn có thể bỏ sót.
→ Quiescence Search mở rộng thêm các nước đi chiến thuật sau depth limit để tránh đánh 
giá một vị trí đang ở giữa một chuỗi biến động.


## [trang 22]

Singular extension và forward pruning
26
• Singular extension: Là kỹ thuật tăng độ sâu tìm kiếm cho một nước đi nếu nước đi đó có 
vẻ nổi bật vượt trội so với tất cả các lựa chọn còn lại.
• Forward pruning: là kỹ thuật loại bỏ một số nước đi ngay từ trước, không search đầy đủ 
chúng vì chúng có vẻ không đủ triển vọng.
• Forward pruning có thể loại mất nước thực sự tốt nên cần kiểm định.
• Là kỹ thuật của selective search trong game AI: thay vì search mọi nhánh đến cùng
một độ sâu, ta đi sâu hơn ở nhánh quan trọng và bỏ bớt nhánh có vẻ không đáng xét.


## [trang 23]

Một số kỹ thuật forward pruning
26


## [trang 24]

Khi kết quả hành động có ngẫu nhiên
27
• Trò chơi có nút CHANCE: gieo xúc xắc, rút quân bài, sinh sự kiện.
• Không thể dùng MIN cho biến cố ngẫu nhiên không có ý chí đối kháng.
• Sử dụng kỳ vọng theo xác suất các kết quả.


## [trang 25]

Expectimax: max và chance
28
• Là thuật toán tìm kiếm cho các bài toán mà kết quả của hành động có yếu tố ngẫu nhiên hoặc
khi ta mô hình hóa hành vi của đối thủ bằng xác suất thay vì giả định đối thủ luôn chơi tối
ưu như Minimax.
• MAX chọn hành động có giá trị kỳ vọng lớn nhất → Max node lấy Max
• Chance lấy trung bình có trọng số của hậu quả → Change node lấy giá trị kỳ vọng
Giả sử mỗi kết quả tại Chance 
node có xác suất 0.5.
Với A: 𝑉 𝐴 = 0.5 4 + 0.5 8 = 6
Với B: 𝑉 𝐵 = 0.5 5 + 0.5 10 = 7.5
MAX sẽ chọn B (7.5 > 6)


## [trang 26]

Ví dụ: Expectimax
29
MAX
CHANCE: 
6
0 12
CHANCE: 
4
3 5
CHANCE: 
5
1 9
6.0
Mỗi nút CHANCE có 2 kết quả xác suất 1/2: E=[6,4,5] → MAX chọn nhánh đầu (6).


## [trang 27]

Minimax Vs.Expectimax
31
• Minimax: đối thủ cố ý chọn trường hợp bất lợi nhất cho ta.
• Expectimax: ngẫu nhiên xảy ra theo phân phối xác suất.
• Expectimax phụ thuộc mạnh vào mô hình xác suất. Nếu xác suất sai, quyết định có thể 
kém → Tối ưu giá trị kỳ vọng.
• Minimax thì bảo thủ hơn vì không cần biết xác suất hành vi của đối thủ chỉ giả định 
worst case → Tối ưu cho trường hợp xấu nhất


## [trang 28]

Tại sao pruning expectimax khó hơn?
32
• Một kết quả chưa xem có thể rất tốt/xấu và ảnh hưởng kỳ vọng.
• Muốn cắt có cơ sở cần biết cận trên/cận dưới của utility và xác suất.
• Không thể áp dụng α–β y hệt ở các node CHANCE.


## [trang 29]

Tổng kết Adversarial Search
37
• Minimax lan truyền giá trị từ cuối cây, tối ưu theo giả định đối thủ lý trí.
• Alpha–Beta bỏ nhánh an toàn, kết quả không đổi nhưng có thể nhanh hơn.
• Depth limit + evaluation giúp áp dụng trò chơi lớn; chú ý horizon effect.
• Expectimax mô hình hóa may rủi bằng kỳ vọng thay vì MIN.

