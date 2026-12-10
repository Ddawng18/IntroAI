---
source: 8 tệp PDF trong IntroAI(tài liệu lớp học)
topics: [FAQ, câu hỏi đáp]
last_processed: 2026-12-09
---

# FAQ — Cơ sở Trí tuệ nhân tạo (CSC14003)

> Câu trả lời **chỉ dựa trên nguồn**. Câu không trả lời được → `[KHÔNG RÕ]`.

## A. Nền tảng

**A1. AI là gì?**
"Lĩnh vực **nghiên cứu và xây dựng hệ thống** thực hiện các nhiệm vụ **đòi hỏi năng lực thông minh**." Trí tuệ là "khả năng **nhận biết, suy luận, học, giải quyết vấn đề, sáng tạo và thích nghi**". (01, tr.3)

**A2. Bốn cách tiếp cận AI là gì?**
Tư duy như con người; hành động như con người; tư duy hợp lý; hành động hợp lý. Môn học **ưu tiên hành động hợp lý**. (01, tr.6–7)

**A3. Phép thử Turing là gì, và giới hạn?**
Người đánh giá trò chuyện bằng văn bản với một người và một máy; nếu không phân biệt được thì máy vượt qua. Giới hạn: **tập trung vào hành vi hội thoại**, không đo toàn bộ trí tuệ; **đánh lừa được ≠ lập luận đáng tin cậy**. (01, tr.5)

**A4. Tác tử duy lý là gì?**
"Hành động nhằm **đạt được kết quả tốt nhất**, hoặc **trong điều kiện bất định thì đạt kết quả kỳ vọng tốt nhất**." (01, tr.11)

**A5. PEAS là gì?**
P–Performance (tiêu chí đánh giá), E–Environment (môi trường), A–Actuators (hành động), S–Sensors (quan sát). (01, tr.18)

**A6. Bốn chiều phân loại môi trường?**
Quan sát đầy đủ/một phần; xác định/ngẫu nhiên; tĩnh/động; đơn tác tử/đa tác tử. (01, tr.20)

**A7. Tính hợp lý có cần toàn tri không?**
**Không.** "Tính hợp lý **không có nghĩa là toàn tri**: tác tử **có thể thiếu thông tin**." (01, tr.16)

## B. Tìm kiếm

**B1. Sáu thành phần của bài toán tìm kiếm?**
State space $S$; Initial state $s_0$; Actions $A(s)$; Result $(s,a)$; Goal test; Action cost $c(s,a,s')$. (02, tr.5)

**B2. State space graph khác search tree thế nào?**
Đồ thị: "mỗi trạng thái **biểu diễn một lần**; có thể chứa **chu trình**". Cây: "mỗi node **gắn với một đường đi từ gốc**; **một trạng thái có thể xuất hiện nhiều lần**". (02, tr.21)

**B3. Frontier, expanded, reached là gì?**
Frontier/OPEN = "node **đã sinh ra nhưng chưa mở rộng**"; Expanded = "node **đã lấy ra** để sinh successor"; Reached/Explored = "**state đã gặp**, đôi khi kèm chi phí tốt nhất". (02, tr.23)

**B4. Bốn tiêu chí đánh giá thuật toán tìm kiếm?**
Completeness, Optimality, Time complexity, Space complexity. (02, tr.29)

**B5. BFS có tối ưu không?**
"**Đầy đủ** nếu branching factor hữu hạn và **tối ưu theo số bước khi cost các hành động bằng nhau**." (03, tr.5)

**B6. UCS kiểm tra goal test khi nào?**
"**Chỉ kiểm tra đích khi lấy node khỏi priority queue** để bảo đảm tối ưu." (03, tr.9)

**B7. DFS có đầy đủ không?**
"**Không đảm bảo tối ưu**: trên **không gian vô hạn** hoặc **chu trình** nếu không kiểm soát **có thể không hoàn thành**." (03, tr.14)

**B8. Cutoff khác failure thế nào?**
"**Cutoff không đồng nghĩa 'không có lời giải'**" — cutoff nghĩa là chạm giới hạn độ sâu, **chưa kết luận**. (03, tr.18–19)

**B9. A\* dùng hàm gì?**
$f(n) = g(n) + h(n)$, chọn node có $f$ nhỏ nhất. (03, tr.30)

**B10. Admissible là gì?**
$h(n) \le h^*(n)$ — "**không bao giờ lớn hơn chi phí tối ưu thực tới đích**". (03, tr.34)

**B11. Consistent là gì?**
$h(n) \le c(n,n') + h(n')$ với **mọi cạnh**. Consistency **suy ra admissibility** (khi $h(goal)=0$). (03, tr.36)

**B12. A\* có tối ưu không?**
"Dưới điều kiện thích hợp (**$h$ admissible/consistent, cost dương**), A\* **đảm bảo tối ưu**." (03, tr.30)

**B13. Weighted A\* là gì?**
$f_w(n) = g(n) + w\cdot h(n)$ với $w > 1$; **có thể trả lời giải không tối ưu**. (03, tr.42)

## C. Tìm kiếm cục bộ

**C1. Tìm kiếm cục bộ là gì?**
"Phương pháp giải bài toán **tối ưu hoá** bằng cách **liên tục di chuyển** từ một giải pháp hiện tại sang một **giải pháp lân cận tốt hơn**." (LS, tr.3)

**C2. Bốn thành phần?**
$x$ (trạng thái), $N(x)$ (lân cận), $f(x)$ (hàm mục tiêu), điều kiện dừng. (LS, tr.4)

**C3. Hill Climbing có mấy cách mắc kẹt?**
Ba: **cực trị cục bộ**, **vùng bằng phẳng**, **sống núi hẹp**. (LS, tr.17)

**C4. Tiêu chuẩn Metropolis là gì?**
$P = e^{-\Delta E/T}$ — xác suất chấp nhận bước tệ. $T$ càng lớn → $P$ càng gần 1; $\Delta E$ càng lớn → $P$ càng nhỏ. (LS, tr.28)

**C5. Lịch nhiệt thường dùng?**
$T \leftarrow \alpha T$ với $0 < \alpha < 1$, ví dụ $\alpha = 0{,}95$. (LS, tr.27)

**C6. GA có mấy bước?**
Năm: khởi tạo quần thể → đánh giá fitness → chọn lọc → lai ghép & đột biến → chọn thế hệ mới. (LS, tr.34)

**C7. Local Beam khác Random Restart thế nào?**
"Các đường tìm kiếm **chia sẻ chung thông tin** qua **bước chọn toàn cục**" — không phải chạy K lần HC độc lập. (LS, tr.42–44)

**C8. Nên đánh giá thuật toán cục bộ thế nào?**
"**Không đánh giá thuật toán chỉ bằng một lần chạy**. Nên **so sánh nhiều seed** và **cùng ngân sách**." (LS, tr.51)

## D. CSP

**D1. CSP là gì?**
Bộ ba $CSP = \langle X, D, C\rangle$: $X$ tập biến, $D$ tập miền, $C$ tập ràng buộc. Nghiệm là **phép gán nhất quán và đầy đủ**. (CSP, tr.3)

**D2. Ba loại ràng buộc theo số biến?**
Unary (1 biến), Binary (2 biến), Higher-order/Global (nhiều biến). (CSP, tr.8)

**D3. AllDifferent là gì?**
"Ràng buộc **toàn cục** yêu cầu **tất cả các biến trong một tập** phải nhận các **giá trị khác nhau từng đôi một**." (CSP, tr.9)

**D4. Arc consistency là gì?**
$\forall x \in D_X, \exists y \in D_Y: C(x,y) = true$. (CSP, tr.16)

**D5. AC-3 làm gì?**
Đưa cung vào queue; lấy cung; với mỗi giá trị tìm support; không có support thì xoá; domain đổi thì thêm cung lại queue; domain rỗng → failure; queue rỗng → đạt arc consistency. (CSP, tr.17)

**D6. MRV khác LCV thế nào?**
"**MRV chọn biến; LCV chọn giá trị** — hai tiêu chí **khác vai trò**." (CSP, tr.21)

**D7. Forward Checking yếu ở đâu?**
"**Chỉ kiểm tra các cạnh kề biến vừa gán**" → "**có thể bỏ sót mâu thuẫn giữa hai biến chưa gán**". (CSP, tr.22)

**D8. MAC mạnh hơn FC thế nào?**
"**Mạnh hơn FC** vì **lan truyền qua các cung không trực tiếp kề** biến mới gán." (CSP, tr.23)

**D9. Min-conflicts có đảm bảo tìm được nghiệm?**
**Không.** "**Không đảm bảo luôn tìm được nghiệm**; nên có **giới hạn bước/restart**." (CSP, tr.24)

## E. Heuristic

**E1. $h_1$ và $h_2$ cho 8-puzzle?**
$h_1$ = số ô sai vị trí; $h_2$ = Manhattan distance. Trên ví dụ: $h_1 = 8$. (04HS, tr.6–7)

**E2. Vì sao $h_2$ tốt hơn $h_1$?**
"Mỗi ô số sai vị trí **đóng góp ít nhất 1** vào Manhattan → $h_2(n) \ge h_1(n)$ với mọi $n$; **cả hai admissible** nhưng $h_2$ giúp A\* **ít mở rộng hơn**. (04HS, tr.8)

**E3. Dominance là gì?**
So sánh hai heuristic; theo slide: "$h_1$ dominate $h_2$ nếu $h_1(n) \le h_2(n) \le h^*(n)$". **Cảnh báo:** chiều này **ngược quy ước phổ biến** và **mâu thuẫn với câu "heuristic càng lớn càng tốt"** cùng trang. (04HS, tr.9)

**E4. Effective Branching Factor là gì?**
Chỉ số đánh giá hiệu quả thực tế; $N = 1 + b^* + b^{*2} + \dots + b^{*d}$. (04HS, tr.10)

**E5. Relaxed problem cho heuristic thế nào?**
Bỏ bớt ràng buộc → $C^*_{relaxed}(n) \le C^*_{original}(n)$ → đặt $h(n) = C^*_{relaxed}(n)$ là **admissible**. (04HS, tr.11)

**E6. Pattern Database là gì?**
Giải trước phiên bản rút gọn, **lưu chi phí tối ưu vào bảng tra cứu**; thường **admissible**; **mạnh nhưng tốn bộ nhớ**. (04HS, tr.14)

**E7. Learned heuristic có admissible không?**
**Không đảm bảo.** "Heuristic mà mô hình dự đoán **không thể đảm bảo admissible**." (04HS, tr.16)

## F. Trò chơi

**F1. Minimax hoạt động thế nào?**
MAX maximize, MIN minimize, cả hai chơi tối ưu; giá trị **truyền ngược từ lá lên gốc**. (MM, tr.9–10)

**F2. Minimax cần điều kiện gì để bảo đảm?**
5 điều kiện: hai người đối kháng, luân phiên lượt, deterministic, perfect information, cả hai chơi tối ưu. (MM, tr.12)

**F3. Độ phức tạp Minimax?**
$O(b^d)$. (MM, tr.13)

**F4. Horizon effect là gì?**
"Sự kiện quan trọng nằm **ngay bên ngoài 'chân trời tìm kiếm'**" — nước xấu **bị đẩy ra ngoài độ sâu đang tìm**. (MM, tr.13, 21)

**F5. $\alpha$ và $\beta$ nghĩa là gì?**
$\alpha$ = giá trị tốt nhất MAX đã bảo đảm (cận dưới); $\beta$ = giá trị tốt nhất MIN đã bảo đảm (cận trên). (MM, tr.16)

**F6. Điều kiện tỉa là gì?**
Trang 16 nói $\alpha \ge \beta$; trang 17 nói $\alpha \le \beta$. **Nguồn tự mâu thuẫn** — điều kiện chuẩn là $\alpha \ge \beta$. (MM, tr.16–17)

**F7. Alpha–Beta có đổi kết quả không?**
**Không.** "Cho **cùng kết quả với Minimax** nhưng thường phải xét **ít node hơn rất nhiều**." (MM, tr.15)

**F8. Độ phức tạp Alpha–Beta?**
Xấu: $O(b^d)$; thứ tự lý tưởng: $O(b^{d/2})$. (MM, tr.19)

**F9. Expectimax khác Minimax thế nào?**
Minimax giả định đối thủ **cố ý chọn bất lợi nhất**; Expectimax mô hình **ngẫu nhiên theo phân phối xác suất**, **tối ưu giá trị kỳ vọng**. (MM, tr.27)

## G. Logic

**G1. Entailment khác inference thế nào?**
"**Entailment**: quan hệ **ngữ nghĩa**" ($KB \models \alpha$); "**Inference**: **quá trình suy luận**" ($KB \vdash \alpha$). (SL, tr.5–6)

**G2. Soundness cần gì?**
Hai điều kiện: **hợp lệ (valid)** **và** **mọi tiền đề đúng thực tế**. (SL, tr.12)

**G3. Hợp lệ có nghĩa sound không?**
**Không.** Ví dụ "hành tinh làm bằng phô mai" là **valid nhưng unsound**. (SL, tr.14)

**G4. Ba phương pháp kiểm tra hợp lệ?**
Bảng chân lý; suy diễn tự nhiên; phản chứng. (SL, tr.16–17)

**G5. Horn Clause là gì, mấy loại?**
Clause chứa **tối đa một literal dương**; ba loại: Fact, Rule/Definite Clause, Goal Clause. (SL, tr.18, 22)

**G6. Forward chaining hoạt động thế nào?**
Bottom-up, data-driven: nạp facts → quét luật, nếu mọi vế trái có trong KB thì thêm vế phải → lặp tới khi có goal hoặc không kích hoạt được nữa. (SL, tr.24–25)

**G7. Backward chaining hoạt động thế nào?**
Top-down, goal-driven: kiểm tra goal có trong facts chưa → tìm luật có vế phải trùng goal → đệ quy chứng minh các mục tiêu con. (SL, tr.28–29)

**G8. Khi nào chọn forward, khi nào chọn backward?**
Forward khi **thu thập dữ liệu từ môi trường** và muốn **phát hiện bất thường/cảnh báo**; Backward khi **đã có giả thuyết cần kiểm chứng**. (SL, tr.32)

**G9. DPLL gồm những gì?**
"**Backtracking, Unit Propagation và Pure Literal Elimination**." (SL, tr.39)

**G10. CDCL hơn DPLL ở đâu?**
Thêm **conflict analysis, clause learning, non-chronological backtracking, variable selection heuristics, restart strategies**; khi mâu thuẫn thì **học clause mới**. (SL, tr.41)

**G11. FOL mạnh hơn logic mệnh đề ở đâu?**
"**Không chỉ biểu diễn một mệnh đề đúng/sai**, mà còn biểu diễn được **đối tượng, thuộc tính, quan hệ và lượng từ**." (SL, tr.43)

**G12. Skolemization là gì?**
"Loại bỏ lượng từ tồn tại $\exists$ bằng cách **thay biến tồn tại bằng một Skolem constant hoặc Skolem function mới**." (SL, tr.45)

## H. Câu hỏi nguồn KHÔNG trả lời

| Câu hỏi | Lý do |
|---|---|
| Đáp án câu hỏi khởi động "AI hay không phải AI?" | `[KHÔNG RÕ: 01 tr.2 không nêu đáp án]` |
| Utility của cờ carô | `[KHÔNG RÕ: MM tr.5 để trống]` |
| Nội dung "Một số kỹ thuật forward pruning" | `[KHÔNG RÕ: MM tr.23 chỉ có tiêu đề]` |
| Điều kiện tỉa đúng là $\ge$ hay $\le$ | `[KHÔNG RÕ: MM tr.16 vs tr.17 mâu thuẫn]` |
| Miền CSP xếp lịch thi có "Chiều" hay không | `[KHÔNG RÕ: CSP tr.7 mâu thuẫn]` |
| Các vùng V, T trong hình tô màu | `[KHÔNG RÕ: CSP tr.5]` |
| Chiều của "dominate" | `[KHÔNG RÕ: 04HS tr.9 ngược quy ước]` |
| Toạ độ từng ô 8-puzzle | `[KHÔNG RÕ: mất cấu trúc lưới khi trích xuất]` |
| Tên giảng viên / ngày soạn bài | `[KHÔNG RÕ: không có metadata]` |
| Tài liệu tham khảo chính thức của môn | `[KHÔNG RÕ: 8 tệp không có danh mục tham khảo]` |
| Đáp án bài tập | `[KHÔNG RÕ: nguồn không có bài tập/đáp án]` |
