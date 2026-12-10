---
source: "AIMA 2nd edition — Chapter 10 Knowledge Representation (PDF 349–403) + Chapter 11 Planning (PDF 404–445)"
topics: [facts, numbers, dates, parameters, proper names, bibliographic data]
last_processed: 2026-12-09
---

# Facts g5 — Số liệu, ngày, tên riêng, tham số (Ch.10 & Ch.11)

Format: `| Dữ kiện | Giá trị | Nguồn |`. Nguồn ghi file raw + trang PDF; trang sách = PDF − 29. Chỉ ghi dữ kiện **có trong hai chương**. Con số bị OCR hỏng được đánh dấu rõ.

## A. Chapter 10 — Knowledge Representation

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Số action mua hàng nếu mỗi ISBN 10 chữ số có một action | 10 tỷ ($10^{10}$) | 10_knowledge_representation.md, PDF 405 |
| ISBN dùng trong ví dụ mua sách | 0137903952 | PDF 405 |
| Số kế hoạch 4 bước khi mỗi bước có $10^{10}$ action | $10^{40}$ (OCR "lo4'") | PDF 405 |
| Cost giao $n$ gói, worst case | $O(n!)$ | PDF 405 |
| Cost giao $n$ gói khi chia $k$ phần bằng nhau | $O((n/k)! \times k)$ | PDF 405 |
| Đường kính bóng rổ trong ví dụ `Diameter` | Inches(9.5) | PDF 356 |
| Giá niêm yết bóng rổ trong ví dụ `ListPrice` | $(19) | PDF 356 |
| Độ dài đoạn L1 trong ví dụ units | Inches(1.5) = Centimeters(3.81) | PDF 354 |
| Hệ số quy đổi cm ↔ inch | Centimeters(2.54 × d) = Inches(d) | PDF 354 |
| Thời lượng một ngày trong ví dụ `Duration(d)` cho `d ∈ Days` | Hours(24) | PDF 356 |
| Nhiệt độ nóng chảy của bơ | Centigrade(30) | PDF 357 |
| Khởi điểm của time scale | nửa đêm GMT ngày 1/1/1900, time = 0 | PDF 367 |
| `Time(Start(AD2001))` | Seconds(3187324800) | PDF 367 |
| `Time(End(AD2001))` | Seconds(3218860800) | PDF 367 |
| `Duration(AD2001)` | Seconds(31536000) | PDF 367 |
| `Date(0,20,21,24,1,1995)` | Seconds(3000000000) | PDF 368 |
| `Duration(Period(WorldWarII))` | > Years(5) | PDF 364 |
| Khoảng thời gian chứa WWII | TwentiethCentury | PDF 364 |
| Năm bắt đầu của USA như một event (ví dụ) | 1776, 13 bang; hiện 50 bang | PDF 369 |
| Dân số USA năm 1999 (ví dụ state fluent) | 271,000,000 | PDF 369 |
| Năm Washington làm tổng thống (ví dụ `President(USA)`) | 1789–1796; John Adams 1796–1800 | PDF 370 |
| Năm Peirce đề xuất existential graphs | 1909 | PDF 379 |
| Năm Wittgenstein, *Philosophical Investigations* | 1953 | PDF 355 |
| Năm Quine (phê bình định nghĩa "bachelor") | 1953 | PDF 355 |
| Năm McDermott "AI Meets Natural Stupidity" | 1976 | PDF 379 (footnote) |
| Năm Hendrix partitioned semantic networks | 1975 | PDF 381 |
| Năm CLASSIC (Borgida et al.) | 1989 | PDF 382 |
| Cú pháp CLASSIC: số construct trong grammar | 9 (`Thing`, `ConceptName`, `And`, `All`, `AtLeast`, `AtMost`, `Fills`, `SameAs`, `OneOf`) | PDF 383 |
| Độ phức tạp subsumption trong CLASSIC (lý thuyết) | polynomial theo kích thước descriptions | PDF 382 |
| Độ phức tạp worst-case thực tế của CLASSIC | exponential | PDF 382 (footnote) |
| Số course liệt kê tường minh trong ví dụ CWA | 4: CS101, CS102, CS106, EE101 | PDF 383 |
| Số course kết luận được sau Clark completion + UNA | **36** = 30 EE + 6 CS | PDF 385 |
| Range EE course trong ví dụ | 101 ≤ i ≤ 130 (30 course) | PDF 384 |
| Range CS course trong ví dụ | 100 ≤ m < 200; `Course(CS, m+100)` | PDF 384 |
| Số minimal model của chương trình `IDEdrive/SCSIdrive` | 2: $M_1=\{Drive,IDEdrive\}$, $M_2=\{Drive,SCSIdrive,SCSIcontroller\}$ | PDF 386 |
| Số minimal model của $P \leftarrow not\ Q$ | 2: $\{P\}$ và $\{Q\}$; chỉ $\{P\}$ là stable model | PDF 386 |
| Số preferred model của Nixon diamond dưới circumscription | 2 | PDF 388 |
| Số extension của Nixon diamond trong default logic | 2 | PDF 389 |
| Số category "đủ dùng" cho ontology mua sắm | khoảng 1.000 categories | PDF 377 |
| CYC upper ontology | 6.000 concept, 60.000 fact | PDF 393 |
| Open Mind Initiative | > 7.000 người dùng Internet nhập > 400.000 fact | PDF 393 |
| IEEE standard upper ontology working group | subcommittee **P1600.1** | PDF 393 |
| Offer A (so sánh) | 2.4 GHz, 512 MB RAM, 80 GB disk, DVD, CDRW, **$1695** | PDF 378 |
| Offer B (so sánh) | 2.0 GHz, 1 GB RAM, 120 GB disk, DVD, CDRW, **$1800** | PDF 378 |
| Offer C (so sánh) | 2.2 GHz, 512 MB RAM, 80 GB disk, DVD, CDRW, **$1800** | PDF 378 |
| Quan hệ dominance trong ví dụ | C bị A dominate; A và B undominated | PDF 378 |
| Laptop trong ví dụ wrapper (text page) | "YVM ThinkBook 970. Our price: $1449.00" | PDF 377 |
| Thuộc tính laptop wrapper trích ra | 14" ColorLCD, 512 MB, 2.4 GHz, URL genstore.com/comps/34356.html, Date = Today | PDF 377 |
| Giá trong axiom wrapper (OCR mất chữ số) | `Price(offer, $(449))` — đối chiếu text "$1449.00" | PDF 377 |
| Độ phức tạp truth maintenance | ít nhất NP-hard (≥ propositional inference) | PDF 392 |
| Số thành phần của một partial-order plan | 4 | PDF 418 (Ch.11) |
| Năm McCarthy situation calculus | 1963 | PDF 393 |
| Năm Kowalski & Sergot event calculus | 1986 | PDF 393 |
| Năm Reiter successor-state axioms | 1991 | PDF 394 |
| Năm Allen time intervals | 1983, 1984 | PDF 394 |
| Năm Clark completion / negation as failure | 1978 | PDF 396 |
| Năm Gelfond & Lifschitz stable model semantics | 1988 | PDF 396 |
| Năm circumscription / default logic / modal nonmonotonic | 1980 (cùng một special issue của AI Journal) | PDF 396 |
| Năm Doyle TMS | 1979; McAllester RUP 1980; de Kleer ATMS 1986 | PDF 397 |
| Năm Hintikka modal logic of knowledge | 1962; Kripke 1963 (possible worlds) | PDF 395 |
| Hệ thống answer set programming tiêu biểu | DLV (Eiter et al., 1998), SMODELS (Niemelä et al., 2000) | PDF 396 |

## B. Chapter 11 — Planning

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Số action trong ví dụ ISBN | $10^{10}$ (10 tỷ) | 11_planning.md, PDF 405 |
| Số kế hoạch 4 bước (4 sách) | $10^{40}$ | PDF 405 |
| Cost giao $n$ gói worst case / decompose | $O(n!)$ / $O((n/k)! \times k)$ với $k$ phần bằng nhau | PDF 405 |
| Số action propositional khi propositionalize `Fly` | 10 planes × 5 airports × 5 = **250** | PDF 407 |
| Branching factor trung bình bài air cargo lớn | ~**1.000** action | PDF 413 |
| Cấu hình bài air cargo lớn | 10 airports; 5 planes/airport (50 planes); 20 cargo/airport (200 packages) | PDF 413 |
| Số node cây search tới độ sâu solution | ~$1000^t$ | PDF 413 |
| Số action backward từ goal (cùng bài) | ~**20** | PDF 414 |
| Số action forward từ initial state (cùng bài) | ~**1.000** | PDF 414 |
| Set-cover: số action tối thiểu cho goal $\{A,B,C\}$ | **2** ($\{X,Y\}$) vs 3 của subgoal independence | PDF 416 |
| Bảo đảm của greedy set cover | trong hệ số $\log n$ ($n$ = số literal trong goal); **không** admissible | PDF 416 |
| Độ phức tạp STRIPS planning | **PSPACE-complete** (trừ khi chỉ positive preconditions + một effect literal; Bylander 1994) | PDF 416 (footnote) |
| Số action trong spare tire problem | 4: `Remove(Spare,Trunk)`, `Remove(Flat,Axle)`, `PutOn(Spare,Axle)`, `LeaveOvernight` | PDF 410 |
| Số literal ở $S_0$ của spare tire planning graph | **5** literal của initial state | PDF 429 |
| Số action ở $A_0$ của spare tire planning graph | 3 (mọi action **trừ** `PutOn(Spare,Axle)`) | PDF 429 |
| Số action trong shoes & socks | 4 (RightSock, RightShoe, LeftSock, LeftShoe) | PDF 417 |
| Số linearization của shoes & socks | **6** | PDF 418 |
| Số linearization khi thêm coat và hat | **180** (Exercise 11.12) | PDF 443 |
| Level cost trong "have cake and eat cake too" | $Have(Cake)=0$; $Eaten(Cake)=1$ | PDF 426 |
| Max-level / level-sum / set-level cho bài cake | 1 / 1 / **2**; đáp án đúng = 2 | PDF 427 |
| Set-level khi bỏ `Bake(Cake)` | $\infty$ (bài bất khả) | PDF 427 |
| Số block trong blocks world Figure 11.4 | 3 (A, B, C) | PDF 412 |
| Solution cho blocks world Figure 11.4 | `[Move(B, Table, C), Move(A, Table, B)]` | PDF 412 |
| Số action trong solution air cargo Figure 11.2 | 6 (Load, Fly, Unload, Load, Fly, Unload) | PDF 409 |
| Số clause của complete action exclusion axiom | **583 triệu** (10 time steps, 12 planes, 30 airports) | PDF 434 |
| Số clause sau symbol splitting | **9.360** | PDF 435 |
| Số action symbol (chặn trên) | $T \times \lvert Act \rvert \times \lvert O \rvert^{P}$ | PDF 434 |
| Số action symbol sau symbol splitting | $T \times \lvert Act \rvert \times P \times \lvert O \rvert$ | PDF 435 |
| Số state với $p$ primitive proposition | $2^{p}$ | PDF 436 |
| Số state với $d$ object và quan hệ ternary | $2^{d^{3}}$ | PDF 436 |
| Bài blocks-world tối ưu SAT planner giải được | 30-step solutions, "hàng chục blocks" | PDF 435 |
| $T_{max}$ trong SATPLAN | tham số bắt buộc, upper limit cho plan length | PDF 431 |
| Số action của Shakey trong Exercise 11.13 | 6: `Go`, `Push`, `ClimbUp`, `ClimbDown`, `TurnOn`, `TurnOff` | PDF 443 |
| Số action của monkey-and-bananas | 6: `Go`, `Push`, `ClimbUp`, `ClimbDown`, `Grasp`, `Ungrasp` | PDF 441–442 |
| STRIPS ra đời | Fikes & Nilsson, **1971** (Shakey robot, SRI) | PDF 438 |
| GPS (General Problem Solver) | Newell & Simon, 1961 — mô hình control structure của STRIPS | PDF 438 |
| QA3 dùng làm subroutine | Green, 1969b | PDF 438 |
| ADL | Pednault, **1986** | PDF 438 |
| PDDL | Ghallab et al., **1998**; chuẩn cho AIPS planning competitions từ **1998** | PDF 438 |
| Linear planning / HACKER / Sussman anomaly | Sacerdoti 1975a; Sussman 1975 | PDF 439 |
| Goal regression planning | Waldinger, 1975; WARPLAN (Warren, 1974) ~**100 dòng Prolog** | PDF 439 |
| INTERPLAN | Tate, 1975a, 1975b | PDF 439 |
| NOAH / NONLIN | Sacerdoti 1975, 1977 / Tate 1975b, 1977 | PDF 439 |
| TWEAK | Chapman, **1987** | PDF 439 |
| SNLP (POP trong chương dựa trên) | Soderland & Weld, **1991**; McAllester & Rosenblitt 1991 | PDF 439 |
| UCPOP | Penberthy & Weld, **1992** | PDF 439 |
| REPOP | Nguyen & Kambhampati, 2001 | PDF 439 |
| GRAPHPLAN | Blum & Furst, 1995, 1997 | PDF 439–440 |
| Các hệ graph planning nối tiếp | IPP (Koehler et al., 1997), STAN (Fox & Long, 1998), SGP (Weld et al., 1998) | PDF 440 |
| LPG — winner AIPS 2002 | Gerevini & Serina, 2002 | PDF 440 |
| SATPLAN | Kautz & Selman, **1992** | PDF 440 |
| BLACKBOX | Kautz & Selman, **1998** | PDF 440 |
| UNPOP (heuristic bỏ delete list) | McDermott, **1996** | PDF 440 |
| HSP | Bonet & Geffner, **1999** | PDF 440 |
| FF (FASTFORWARD) — winner AIPS 2000 | Hoffmann, **2000** | PDF 440 |
| Hội nghị chuẩn hoá | AIPS (International Conference on AI Planning Systems) | PDF 441 |
