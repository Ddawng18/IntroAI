---
source: 8 tệp PDF trong IntroAI(tài liệu lớp học) — CSC14003 · Cơ sở Trí tuệ nhân tạo
topics: [glossary, thuật ngữ, viết tắt, định nghĩa]
last_processed: 2026-12-09
---

# Glossary — Cơ sở Trí tuệ nhân tạo (CSC14003)

> Định nghĩa **nguyên nghĩa theo tài liệu**. Cột "Nguồn" ghi tệp + số trang PDF.
> Thuật ngữ chỉ được nêu tên mà không định nghĩa → ghi `[nguồn chỉ nêu tên]`.

## 1. Khái niệm nền tảng (tệp 01)

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| **Trí tuệ (Intelligence)** | "Khả năng nhận biết, suy luận, học, giải quyết vấn đề, sáng tạo và thích nghi." | 01, tr.3 |
| **AI (Artificial Intelligence)** | "Lĩnh vực nghiên cứu và xây dựng hệ thống thực hiện các nhiệm vụ đòi hỏi năng lực thông minh." | 01, tr.3 |
| **Phép thử Turing (Turing Test)** | Đánh giá qua hội thoại văn bản: nếu người thẩm vấn không phân biệt được máy với người thì máy vượt qua. | 01, tr.5 |
| **Khoa học nhận thức (Cognitive science)** | "Nghiên cứu liên ngành về tâm trí và các hệ thống thông minh, tìm hiểu cách thức thông tin được tiếp nhận, xử lý và sử dụng." | 01, tr.8 |
| **General Problem Solver (GPS)** | Của Newell & Simon: mô tả quá trình giải bài toán thành các bước gần với suy nghĩ; dùng heuristics để chia nhỏ mục tiêu. | 01, tr.8 |
| **Tác tử (agent)** | "Thực thể có khả năng nhận thức và sau đó thực hiện hành động." | 01, tr.11 |
| **Tác tử duy lý (rational agent)** | "Hành động nhằm đạt được kết quả tốt nhất hoặc trong điều kiện bất định thì đạt kết quả kỳ vọng tốt nhất." | 01, tr.11 |
| **Hành vi hợp lý** | "Làm điều đúng đắn"; hành động được kỳ vọng tối đa hoá khả năng đạt mục tiêu dựa trên thông tin hiện có. | 01, tr.11 |
| **Hành động phản xạ (reflex action)** | Hành động không qua tư duy; "có thể hợp lý hoặc không". | 01, tr.12 |
| **PEAS** | P–Performance, E–Environment, A–Actuators, S–Sensors. | 01, tr.18 |
| **performance measure** | Tiêu chí đánh giá hiệu quả hành động của tác tử. | 01, tr.13 |
| **sensors / actuators** | Cảm biến nhận tín hiệu từ môi trường / cơ cấu chấp hành tác động lên môi trường. | 01, tr.13 |
| **$f: P \to A$** | Tác nhân ánh xạ lịch sử cảm nhận thành hành động. | 01, tr.13 |
| **Quan sát đầy đủ / một phần** | Môi trường mà tác tử thấy toàn bộ hay chỉ một phần trạng thái. | 01, tr.20 |
| **Xác định / ngẫu nhiên** | Hành động dẫn đến kết quả chắc chắn hay chứa nhiễu. | 01, tr.20 |
| **Tĩnh / động** | Môi trường có đổi trong khi tác tử tính toán hay không. | 01, tr.20 |
| **Đơn tác tử / đa tác tử** | Chỉ một hay nhiều tác tử cùng tham gia. | 01, tr.20 |
| **AI winter** | Giai đoạn suy giảm đầu tư/niềm tin vào AI (1973, 1987). | 01, tr.24–26 |

## 2. Tìm kiếm (tệp 02, 03)

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| **State space — $S$** | "Tập các trạng thái có thể đạt tới." | 02, tr.5 |
| **Initial state — $s_0$** | "Trạng thái lúc bắt đầu." | 02, tr.5 |
| **Actions — $A(s)$** | "Các hành động hợp lệ từ trạng thái $s$." | 02, tr.5 |
| **Result — $Result(s,a)$** | "Trạng thái mới sau khi thực hiện hành động $a$." | 02, tr.5 |
| **Goal test** | "Tiêu chí kiểm tra đã đạt đích chưa." | 02, tr.5 |
| **Action cost — $c(s,a,s')$** | "Giá trị số phản ánh chi phí mỗi bước." | 02, tr.5 |
| **Path cost — $g(n)$** | "Tổng chi phí các đoạn đã đi." | 02, tr.6 |
| **Frontier / OPEN** | "Tập node đã được sinh ra nhưng chưa mở rộng." | 02, tr.23 |
| **Expanded** | "Node đã được lấy ra để sinh các successor." | 02, tr.23 |
| **Reached / Explored** | "Lưu các state đã gặp, đôi khi kèm chi phí tốt nhất." | 02, tr.23 |
| **State space graph** | Đồ thị: mỗi trạng thái biểu diễn một lần; có thể có chu trình. | 02, tr.21 |
| **Search tree** | Cây: mỗi node gắn với một đường đi từ gốc; một trạng thái có thể xuất hiện nhiều lần. | 02, tr.21 |
| **branching factor — $b$** | Số nhánh trung bình từ một node. | 02, tr.30; 03, tr.5 |
| **Completeness** | "Có chắc tìm được lời giải nếu tồn tại?" | 02, tr.29 |
| **Optimality** | "Có đảm bảo cost nhỏ nhất?" | 02, tr.29 |
| **Uninformed Search** | "Không có ước lượng khoảng cách tới đích. Chọn node theo depth hoặc chi phí đã đi." | 03, tr.3 |
| **Informed / Heuristic Search** | "Sử dụng $h(n)$ ước lượng chi phí còn lại để hướng dẫn tìm kiếm." | 03, tr.3 |
| **$g(n)$ / $h(n)$ / $f(n)$** | chi phí đã đi / ước lượng tới đích / độ ưu tiên. | 03, tr.3 |
| **BFS** | Breadth-First Search — mở rộng theo từng lớp độ sâu; frontier FIFO. | 03, tr.5 |
| **UCS** | Uniform-Cost Search — chọn node có $g(n)$ nhỏ nhất; frontier priority queue; goal test lúc pop. | 03, tr.9 |
| **DFS** | Depth-First Search — mở rộng node sâu nhất; frontier Stack (LIFO). | 03, tr.14 |
| **DLS** | Depth-Limited Search — DFS có giới hạn $l$; trả về solution / failure / **cutoff**. | 03, tr.18 |
| **IDS** | Iterative Deepening Search — lặp DLS với $l=0,1,2,\dots$ | 03, tr.20 |
| **Bidirectional Search** | Tìm từ hai đầu Start và Goal tới khi frontier giao nhau. | 03, tr.22 |
| **cutoff** | Kết quả "chưa kết luận" khi chạm giới hạn độ sâu; **khác** failure. | 03, tr.18–19 |
| **Greedy Best-First Search (GBFS)** | Ưu tiên node có $h(n)$ nhỏ nhất; bỏ qua $g(n)$. | 03, tr.27 |
| **A\*** | $f(n) = g(n) + h(n)$; tối ưu nếu $h$ admissible/consistent và cost dương. | 03, tr.30 |
| **admissible** | $h(n) \le h^*(n)$ — không đoán cao hơn chi phí tối ưu thật. | 03, tr.34; 04HS, tr.4 |
| **consistent / monotone** | $h(n) \le c(n,n') + h(n')$ với mọi cạnh. | 03, tr.36; 04HS, tr.4 |
| **dominate / dominance** | So sánh hai heuristic; $h_1$ dominate $h_2$ nếu $h_1 \le h_2 \le h^*$ (theo slide) `[chiều này ngược quy ước phổ biến]`. | 04HS, tr.9 |
| **Weighted A\*** | $f_w(n) = g(n) + w\cdot h(n)$, $w > 1$. | 03, tr.42 |
| **Effective Branching Factor — $b^*$** | Chỉ số đánh giá hiệu quả thực tế; $N = 1 + b^* + \dots + b^{*d}$. | 04HS, tr.10 |
| **Relaxed problem** | Bài toán bỏ bớt ràng buộc; $C^*_{relaxed} \le C^*_{original}$ → heuristic admissible. | 04HS, tr.11 |
| **Composite heuristic** | $h(n) = F(h_1,\dots,h_k)$ với $F$ là sum/max/average. | 04HS, tr.13 |
| **Pattern Database (PDB)** | Bảng tra cứu chi phí tối ưu của bài toán rút gọn. | 04HS, tr.14 |
| **Learning Heuristics** | Học $h(n)\approx h^*(n)$ bằng mô hình học máy; **không đảm bảo admissible**. | 04HS, tr.16 |

## 3. Tìm kiếm cục bộ (tệp 03_Local_Search_TV)

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| **Tìm kiếm cục bộ (Local Search)** | "Phương pháp giải bài toán tối ưu hoá bằng cách liên tục di chuyển từ một giải pháp hiện tại sang một giải pháp lân cận tốt hơn." | LS, tr.3 |
| **$x$ / $N(x)$ / $f(x)$** | trạng thái hiện tại / tập lân cận / hàm mục tiêu. | LS, tr.4 |
| **exploitation / exploration** | Khai thác vùng tốt đã biết / Khám phá vùng chưa khảo sát. | LS, tr.7 |
| **Hill Climbing (HC)** | Leo đồi: chọn lân cận tốt nhất, chỉ đi khi $f(x^*) < f(x)$. | LS, tr.9 |
| **greedy / myopic** | Tham lam (chọn tốt nhất hiện tại) / Thiển cận (không nhìn xa). | LS, tr.9 |
| **cực trị cục bộ (local optimum)** | Không có láng giềng tốt hơn nhưng chưa tối ưu toàn cục. | LS, tr.17 |
| **vùng bằng phẳng (plateau)** | Nhiều lân cận cùng giá trị → không thấy hướng đi. | LS, tr.17 |
| **sống núi hẹp (ridge)** | Cần nhiều bước đổi hướng mới tới vùng tốt hơn. | LS, tr.17 |
| **Stochastic Hill-Climbing** | Chọn ngẫu nhiên trong số các lân cận **có cải tiến**. | LS, tr.19 |
| **First-Choice Hill-Climbing** | Sinh ngẫu nhiên từng lân cận, gặp cái tốt hơn là chọn ngay. | LS, tr.19 |
| **Random Restart / Multi-start HC** | Chạy HC nhiều lần từ điểm ngẫu nhiên, giữ best-so-far. | LS, tr.19–21 |
| **Simulated Annealing (SA)** | Mô phỏng làm nguội kim loại; chấp nhận bước tệ theo xác suất. | LS, tr.25 |
| **nhiệt độ $T$ / lịch nhiệt** | Tham số điều khiển mức chấp nhận; $T \leftarrow \alpha T$, $0<\alpha<1$. | LS, tr.27 |
| **tiêu chuẩn Metropolis** | $P = e^{-\Delta E/T}$ — xác suất chấp nhận bước tệ. | LS, tr.28 |
| **Genetic Algorithm (GA)** | Tìm kiếm cục bộ dựa trên quần thể; cá thể, lai ghép, đột biến, chọn lọc. | LS, tr.33 |
| **cá thể / quần thể** | Một lời giải ứng viên / tập nhiều cá thể cùng tiến hoá. | LS, tr.33 |
| **Chromosome / Fitness** | Chuỗi mã hoá giải pháp / điểm "chất lượng" của giải pháp. | LS, tr.35 |
| **Selection / Crossover / Mutation** | Chọn lọc bố mẹ / lai ghép / đột biến. | LS, tr.35 |
| **Elitism** | Giữ lại một số cá thể tốt nhất để tránh mất lời giải tốt. | LS, tr.34 |
| **Local Beam Search** | Giữ $k$ trạng thái tốt nhất mỗi bước; có chia sẻ thông tin giữa các trạng thái. | LS, tr.42–43 |
| **beam width $K$** | Độ rộng chùm — số trạng thái giữ lại mỗi vòng. | LS, tr.43–45 |

## 4. CSP (tệp 04_CSP)

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| **CSP** | Constraint Satisfaction Problem — bài toán thoả mãn ràng buộc; $CSP = \langle X, D, C\rangle$. | CSP, tr.3 |
| **$X$ / $D$ / $C$** | tập biến / tập miền giá trị / tập ràng buộc. | CSP, tr.3 |
| **Unary / Binary / Higher-order constraint** | Ràng buộc 1 biến / 2 biến / nhiều biến. | CSP, tr.8 |
| **Partial / Complete assignment** | Phép gán để trống một số biến / mọi biến đã gán. | CSP, tr.9 |
| **Consistent assignment** | "Không vi phạm ràng buộc đã kiểm tra được." | CSP, tr.9 |
| **AllDifferent** | "Ràng buộc toàn cục yêu cầu tất cả các biến trong một tập phải nhận các giá trị khác nhau từng đôi một." | CSP, tr.9 |
| **Constraint Graph** | Node = biến; Edge = ràng buộc giữa hai biến. | CSP, tr.6 |
| **Cryptarithmetic** | Bài toán chữ cái đại diện chữ số; phép tính phải đúng. | CSP, tr.13 |
| **Node Consistency** | Mọi giá trị còn lại của biến thoả **unary constraint**. | CSP, tr.15 |
| **Arc Consistency** | $\forall x \in D_X, \exists y \in D_Y: C(x,y) = true$. | CSP, tr.16 |
| **AC-3** | Thuật toán lan truyền cung: đưa cung vào queue, xoá giá trị không có support, thêm lại cung khi domain đổi. | CSP, tr.17 |
| **MRV** | Minimum Remaining Values — chọn biến có miền hợp lệ nhỏ nhất; còn gọi **most constrained variable heuristic**. | CSP, tr.19 |
| **Degree heuristic** | Chọn biến tham gia nhiều ràng buộc với biến chưa gán nhất; dùng khi hoà MRV. | CSP, tr.20 |
| **LCV** | Least Constraining Value — chọn giá trị ít loại phương án của hàng xóm nhất. | CSP, tr.21 |
| **Forward Checking (FC)** | Sau khi gán, loại giá trị không tương thích khỏi miền hàng xóm chưa gán. | CSP, tr.22 |
| **MAC** | Maintaining Arc Consistency — duy trì arc consistency sau mỗi phép gán. | CSP, tr.23 |
| **Min-Conflicts** | Bắt đầu từ phép gán đầy đủ và đổi giá trị để giảm xung đột. | CSP, tr.24 |
| **Cycle cutset** | Gán vài biến để phần còn lại của đồ thị trở thành cây. | CSP, tr.25 |

## 5. Trò chơi đối kháng (tệp 04_MiniMax)

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| **Bài toán đa tác tử (multi-agent problem)** | Nhiều tác tử cùng tồn tại; hành động của một tác tử ảnh hưởng tới trạng thái/kết quả/lựa chọn của tác tử khác. | MM, tr.3 |
| **Cooperative / Competitive / Mixed** | Hợp tác / Cạnh tranh (Adversarial Search) / Tổng quát. | MM, tr.4 |
| **game tree** | Cây trò chơi; mỗi tầng là lượt một người chơi. | MM, tr.7 |
| **Zero-sum game** | Utility của MIN là $-U$ nếu utility của MAX là $U$. | MM, tr.8 |
| **Deterministic / Stochastic game** | Kết quả chắc chắn / phụ thuộc ngẫu nhiên. | MM, tr.8 |
| **Perfect / Imperfect information** | Thấy toàn bộ / có thông tin ẩn. | MM, tr.8 |
| **Minimax** | MAX maximize, MIN minimize; cả hai chơi tối ưu; giá trị truyền ngược từ lá. | MM, tr.9–10 |
| **Evaluation Function — EVAL(s)** | Ước lượng giá trị trạng thái **chưa kết thúc**. | MM, tr.7, 20 |
| **UTILITY(s,p)** | "Điểm cuối cùng" ở trạng thái kết thúc. | MM, tr.6 |
| **Horizon Effect** | "Sự kiện quan trọng nằm ngay bên ngoài 'chân trời tìm kiếm'." | MM, tr.13, 21 |
| **Alpha–Beta Pruning** | Cắt nhánh chắc chắn không ảnh hưởng quyết định; cùng kết quả với Minimax. | MM, tr.15 |
| **$\alpha$ / $\beta$** | Cận dưới (tốt nhất MAX bảo đảm) / cận trên (tốt nhất MIN bảo đảm). | MM, tr.16 |
| **Beta cutoff** | Tại MAX node, nếu $v \ge \beta$ thì tỉa. | MM, tr.17 |
| **Alpha cutoff** | Tại MIN node, nếu $v \le \alpha$ thì tỉa. | MM, tr.17 |
| **Move ordering** | Xét nước đi theo thứ tự tốt trước (bắt quân, chiếu, killer moves, history heuristic…). | MM, tr.18 |
| **Quiescence Search** | Mở rộng tìm kiếm ở trạng thái "chưa ổn định" để giảm horizon effect. | MM, tr.21 |
| **Singular extension** | Tăng độ sâu cho nước đi nổi bật vượt trội. | MM, tr.22 |
| **Forward pruning** | Loại bỏ trước một số nước đi không đủ triển vọng. | MM, tr.22 |
| **Selective search** | Đi sâu ở nhánh quan trọng, bỏ bớt nhánh không đáng xét. | MM, tr.22 |
| **Nút CHANCE (chance node)** | Nút biểu diễn biến cố ngẫu nhiên (xúc xắc, rút bài). | MM, tr.24 |
| **Expectimax** | MAX lấy max, CHANCE lấy giá trị kỳ vọng. | MM, tr.25 |

## 6. Logic và suy luận (tệp 05)

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| **KB (Knowledge Base)** | "Tập hợp các mệnh đề/công thức biểu diễn những điều hệ thống đang 'biết'"; gồm **Facts** và **Rules**. | SL, tr.4 |
| **Entailment ($KB \models \alpha$)** | "Nếu trong mọi mô hình mà KB đúng thì $\alpha$ cũng đúng" — quan hệ **ngữ nghĩa**. | SL, tr.5 |
| **Inference ($KB \vdash \alpha$)** | "Có một quy trình hoặc tập quy tắc suy luận để đi từ KB đến $\alpha$" — **quá trình**. | SL, tr.6 |
| **model** | "Một cách gán giá trị True/False cho các biến mệnh đề." | SL, tr.8 |
| **Tautology** | Mệnh đề **luôn đúng** trong mọi trường hợp (VD $P \vee \neg P$). | SL, tr.11 |
| **Contradiction** | Mệnh đề **luôn sai** trong mọi trường hợp (VD $P \wedge \neg P$). | SL, tr.11 |
| **Satisfiable** | Có **ít nhất một** cách gán làm biểu thức đúng. | SL, tr.11 |
| **Unsatisfiable** | **Không tồn tại** cách gán nào làm biểu thức đúng. | SL, tr.11 |
| **Validity** | Thuộc tính lập luận: kết luận **chắc chắn đúng** nếu mọi tiền đề đúng; $P_1\wedge\dots\wedge P_n \to C$ là hằng đúng. | SL, tr.12 |
| **Soundness** | Lập luận **vừa hợp lệ vừa có mọi tiền đề đúng thực tế**. | SL, tr.12 |
| **Affirming the consequent** | Nguỵ biện suy ngược từ $Q$ ra $P$ — **không hợp lệ**. | SL, tr.15, 20 |
| **Denying the antecedent** | Nguỵ biện từ $\neg P$ suy ra $\neg Q$ — **không hợp lệ**. | SL, tr.20 |
| **Literal** | Biến mệnh đề hoặc phủ định của nó. | SL, tr.18 |
| **Clause** | Tuyển của một hoặc nhiều literal. | SL, tr.18 |
| **Unit Clause** | Clause chỉ chứa duy nhất một literal. | SL, tr.18 |
| **Empty Clause ($\square$/$\bot$)** | Clause không chứa literal nào; **luôn Sai**. | SL, tr.18 |
| **Horn Clause** | Clause chứa **tối đa một literal dương**. | SL, tr.18, 22 |
| **Fact / Rule / Goal Clause** | Horn có một literal dương / đúng một dương + nhiều âm / không có dương. | SL, tr.22 |
| **CNF** | Hội của các clause: $C_1 \wedge \dots \wedge C_n$. | SL, tr.19 |
| **DNF** | Tuyển của các mệnh đề hội: $T_1 \vee \dots \vee T_n$. | SL, tr.19 |
| **NNF** | Dạng chuẩn phủ định — kết quả sau bước đẩy $\neg$ vào trong. | SL, tr.33 |
| **Implication Elimination** | $P \to Q \equiv \neg P \vee Q$. | SL, tr.20 |
| **Modus Ponens** | $P$, $P\to Q$ ⊢ $Q$. | SL, tr.21 |
| **Modus Tollens** | $\neg Q$, $P\to Q$ ⊢ $\neg P$. | SL, tr.21 |
| **Resolution** | $(A \vee B)$, $(\neg B \vee C)$ ⊢ $(A \vee C)$; $A \vee C$ gọi là **resolvent**. | SL, tr.21, 35 |
| **Production Rule** | Luật sinh: IF condition THEN conclusion. | SL, tr.23 |
| **Forward Chaining** | Suy diễn tiến — bottom-up, data-driven, trên Horn clauses. | SL, tr.24 |
| **Backward Chaining** | Suy diễn lùi — top-down, goal-driven; cơ chế của Prolog. | SL, tr.28 |
| **SAT** | Bài toán xác định có tồn tại phép gán làm công thức đúng. | SL, tr.38 |
| **SAT Solver** | Chương trình/thuật toán tự động giải SAT. | SL, tr.38 |
| **DPLL** | Kết hợp Backtracking + Unit Propagation + Pure Literal Elimination. | SL, tr.39 |
| **CDCL** | Conflict-Driven Clause Learning — thêm conflict analysis, clause learning, non-chronological backtracking… | SL, tr.41 |
| **Clause Learning** | Học clause mới để tránh lặp lại sai lầm (VD học $\neg P \vee \neg Q$). | SL, tr.41 |
| **FOL** | Logic vị từ bậc nhất — mạnh hơn logic mệnh đề; có đối tượng, quan hệ, lượng từ. | SL, tr.43 |
| **Constant / Variable / Predicate / Function / Quantifier** | Hằng / Biến / Vị từ (trả True/False) / Hàm (trả object) / Lượng từ ($\forall,\exists$). | SL, tr.43 |
| **arity** | "Số lượng đối số của vị từ" — số ngôi. | SL, tr.43 |
| **Term** | Biểu thức chỉ một đối tượng (biến, hằng, hàm). | SL, tr.44 |
| **Equality** | $\exists x(King(x) \wedge \forall y(King(y) \to y=x))$ → "có đúng 1 vua". | SL, tr.44 |
| **Existential Instantiation** | Từ $\exists x P(x)$ suy ra $P(a)$ với $a$ là đối tượng thoả. | SL, tr.44 |
| **Substitution** | Thay biến bằng term. | SL, tr.44 |
| **Unification** | Tìm substitution làm hai biểu thức giống nhau. | SL, tr.44 |
| **Skolemization** | Loại $\exists$ bằng cách thay biến tồn tại bằng **Skolem constant/function** mới. | SL, tr.45 |

## 7. Viết tắt

| Viết tắt | Nghĩa | Nguồn |
|---|---|---|
| **CSC14003** | Mã môn "Cơ sở Trí tuệ nhân tạo" | bìa các tệp |
| **AI** | Artificial Intelligence | 01 |
| **PEAS** | Performance, Environment, Actuators, Sensors | 01 |
| **GPS** | General Problem Solver | 01 |
| **HC** | Hill Climbing | LS |
| **RR** | Random Restart | LS |
| **SA** | Simulated Annealing | LS |
| **GA** | Genetic Algorithm | LS |
| **TSP** | Travelling Salesman Problem | LS, tr.30 |
| **CSP** | Constraint Satisfaction Problem | CSP |
| **MRV** | Minimum Remaining Values | CSP |
| **LCV** | Least Constraining Value | CSP |
| **FC** | Forward Checking | CSP |
| **MAC** | Maintaining Arc Consistency | CSP |
| **BFS / UCS / DFS / DLS / IDS** | các chiến lược tìm kiếm | 03 |
| **GBFS** | Greedy Best-First Search | 03 |
| **EBF / $b^*$** | Effective Branching Factor | 04HS |
| **PDB** | Pattern Database | 04HS |
| **MM** | (ký hiệu nguồn trong KB này) Minimax & Alpha-Beta | — |
| **KB** | Knowledge Base — và cũng là "Knowledge Base" trong logic | 01, SL |
| **CNF / DNF / NNF** | Conjunctive / Disjunctive / Negation Normal Form | SL |
| **FOL** | First-Order Logic | SL |
| **SAT** | Boolean Satisfiability Problem | SL |
| **DPLL** | Davis–Putnam–Logemann–Loveland | SL |
| **CDCL** | Conflict-Driven Clause Learning | SL |
