---
source: "AIMA 2nd edition — Chapter 10 Knowledge Representation (PDF 349–403) + Chapter 11 Planning (PDF 404–445)"
topics: [coverage map, traceability, section-to-file mapping, figure inventory, algorithm inventory, exercise inventory]
last_processed: 2026-12-09
---

# Coverage g5 — Bản đồ phủ nội dung Chương 10 và Chương 11

Mỗi mục, hình, thuật toán, ví dụ và nhóm bài tập của hai chương, kèm trang PDF (trang sách = PDF − 29) và nơi đã xử lý. "Topic §" là heading bên trong file topic; "Skill" là bước trong file skill. File topic: [`../topics/10_knowledge_representation.md`](../topics/10_knowledge_representation.md) và [`../topics/11_planning.md`](../topics/11_planning.md).

## A. Chapter 10 — Knowledge Representation (PDF 349–403)

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Ch.10 mở đầu: câu hỏi "nội dung nào vào KB"; roadmap 10.1–10.7; ontological engineering vs knowledge engineering | PDF 349 (320) | 10 §Tóm tắt, §10.1 | Đầy đủ, kèm ghi chú "toy domains" |
| 10.1 Upper ontology; Figure 10.1; "Possibly." cho câu hỏi hội tụ ontology | PDF 349–351 (320–322) | 10 §10.1, §Section map | Figure 10.1 tái tạo dạng bảng cây |
| 10.1 Caveat: generalization có ngoại lệ; hoãn ngoại lệ tới §10.6, bất định tới Ch.13 | PDF 350 (321) | 10 §10.1, Ngoại lệ #1 | Nguyên văn ý "tomatoes are red" |
| 10.1 Circuit ontology mở rộng dần (timing, TTL/MOS/CMOS, reliability, stray capacitance) | PDF 350 (321) | 10 §10.1 | Đủ 5 bước tổng quát hoá |
| 10.1 Wumpus world mở rộng (thay đổi đồng thời, nhiều loại pit, biological taxonomy) | PDF 351 (322) | 10 §10.1 | Full |
| 10.1 Hai đặc trưng của general-purpose ontology; ví dụ robot circuit-repair (nanosecond/minute, angstrom/meter) | PDF 351 (322) | 10 §10.1 | Full |
| 10.2 Vì sao categories (basketball BB9; watermelon → fruit salad) | PDF 351–352 (322–323) | 10 §10.2 | Full |
| 10.2 Hai lựa chọn: predicate vs reification `Member`/`Subset` | PDF 352 (323) | 10 §10.2 | Ký hiệu ∈, ⊂ |
| 10.2 Inheritance; taxonomy (sinh học, Dewey Decimal, thuế) | PDF 352 (323) | 10 §10.2 | Full |
| 10.2 Năm dạng câu FOL về categories | PDF 352 (323) | 10 §10.2, bảng 5 dòng | Tái tạo dạng bảng |
| 10.2 Category of categories (`Dogs ∈ DomesticatedSpecies`) | PDF 352 (323) | 10 §10.2 | Full |
| 10.2 Disjoint / ExhaustiveDecomposition / Partition + 3 định nghĩa hình thức + dual citizenship | PDF 352–353 (323–324) | 10 §10.2 | Công thức đầy đủ |
| 10.2 Natural kinds sidebar (Typical, Wittgenstein, Quine, Pope, filtering) | PDF 355 (326) | 10 §10.2 (Natural kinds) | Toàn bộ sidebar |
| 10.2 Physical composition: PartOf transitive/reflexive; Bucharest→Earth | PDF 353 (324) | 10 §10.2 | Công thức |
| 10.2 Composite objects: `Biped` "exactly two legs"; partPartition; mass = sum of parts | PDF 353–354 (324–325) | 10 §10.2 | Axiom đầy đủ, ghi chú "awkward notation" |
| 10.2 Bunch: `BunchOf`, `BunchOf({x})=x`, `BunchOf(Apples)` vs `Apples`, logical minimization | PDF 354 (325) | 10 §10.2 | Hai axiom |
| 10.2 Measures: units function, conversion, `$(1)` warning, Inches(0)=Centimeters(0)≠Seconds(0) | PDF 354–356 (325–327) | 10 §10.2 | Cảnh báo giữ nguyên |
| 10.2 Measures phi số (difficulty, deliciousness, beauty) + ordering + qualitative physics | PDF 356 (327) | 10 §10.2 | Hai axiom Norvig/Russell |
| 10.2 Stuff vs things (butter vs aardvark); count/mass nouns | PDF 356–357 (327–328) | 10 §10.2 | Full |
| 10.2 Substance axioms (`Butter` part-closure, melting point 30 °C), `PoundOfButter` không phải substance | PDF 357 (328) | 10 §10.2, Ngoại lệ #6 | Full |
| 10.2 Intrinsic vs extrinsic; `Stuff` vs `Thing` coextensive | PDF 357 (328) | 10 §10.2 | Full |
| 10.3 Động cơ: propositional phải copy axiom cho mỗi thời điểm | PDF 357 (328) | 10 §10.3 | Full |
| 10.3 Situation calculus ontology (actions, situations, `Result`/`Do`, fluents, atemporal predicates) | PDF 358 (329) | 10 §10.3 | Full |
| 10.3 Action sequences (2 phương trình); projection vs planning | PDF 359 (330) | 10 §10.3 | Công thức |
| 10.3 Ví dụ wumpus cải tiến: `At(Agent,[1,1],S0)`, query $\exists seq$ | PDF 359 (330) | 10 §10.3 | Full, kể cả danh sách "điều gì không đúng trong S0" |
| 10.3 Possibility axiom / effect axiom schema | PDF 359 (330) | 10 §10.3 | Code block |
| 10.3 Ba possibility axioms + ba effect axioms (Go/Grab/Release) | PDF 360 (331) | 10 §10.3 | Đủ 6 câu |
| 10.3 Thất bại chứng minh `Grab` → frame problem | PDF 360–361 (331–332) | 10 §10.3 | Full |
| 10.3 Frame axiom tường minh; $O(AF)$ vs $O(AE)$; representational vs inferential frame problem; qualification problem | PDF 361 (332) | 10 §10.3, Ngoại lệ #8, #10 | Công thức + 3 độ phức tạp |
| 10.3 Successor-state axiom schema; axioms cho `At` và `Holding`; kích thước $O(AE)$, trung bình $AE/F$ | PDF 361–362 (332–333) | 10 §10.3 | Code block + công thức |
| 10.3 Ramification problem; axiom `At` tổng quát cho implicit effects | PDF 362 (333) | 10 §10.3, Ngoại lệ #9 | Công thức đầy đủ |
| 10.3 Unique names axiom/assumption; unique action axioms (2 phần) | PDF 362–363 (333–334) | 10 §10.3, Ngoại lệ #11 | Full |
| 10.3 Lời giải inferential frame problem: `PosEffect`/`NegEffect`, 3 bước indexing, $O(Et)$ | PDF 363–364 (334–335) | 10 §10.3 | 3 bước dạng danh sách |
| 10.3 Event calculus: `Initiates`, `Terminates`, `Happens`, `Clipped`; ví dụ lightswitch 1:00; danh sách mở rộng | PDF 364 (335) | 10 §10.3, OCR note | Công thức axiom bị mất trong OCR → ghi `[KHÔNG RÕ]` + diễn giải |
| 10.3 Generalized events; Figure 10.3; `SubEvent`, `Period`, `Duration(Period(WWII))>Years(5)`, `In`, `Location` | PDF 364–365 (335–336) | 10 §10.3 | Full |
| 10.3 `Go([1,1],[1,2])` là **category** chứ không phải event (kế hoạch 3 bước) | PDF 365–366 (336–337) | 10 §10.3, Ngoại lệ #12 | Full |
| 10.3 Argument structure: $Go(x,y) \subset GoFrom(x)$; $E(c,i)$ abbreviation; Fly(Shankar,...) | PDF 366 (337) | 10 §10.3 | Công thức |
| 10.3 Processes / liquid events; $T(c,i)$; temporal vs spatial substances; states | PDF 366–367 (337–338) | 10 §10.3 | Full |
| 10.3 Fluent calculus; $e_1 \circ e_2$; OneOf vs Either; Figure 10.4 | PDF 367 (338) | 10 §10.3 | Full, mô tả 3 hình (a)(b)(c) |
| 10.3 Intervals: Partition(Moments, ExtendedIntervals); time scale 1900; 5 con số tuyệt đối; `Date`; Meet/Before/After/During/Overlap; Figure 10.5; Elizabeth II/Elvis | PDF 367–368 (338–339) | 10 §10.3 | Đủ 5 công thức + ví dụ |
| 10.3 Fluents and objects: USA là event; `E(Population(USA,271000000),AD1999)`; `President(USA)`; Figure 10.6; "=" là function symbol; George Washington vs atoms | PDF 369–370 (340–341) | 10 §10.3, Ngoại lệ #13 | Full |
| 10.4 Động cơ: beliefs về beliefs; single-agent (control inference, mua bản đồ) và multi-agent (cảnh sát Romania) | PDF 370 (341) | 10 §10.4 | Full |
| 10.4 Propositional attitudes; reification; Lois/Superman; referential transparency vs opacity; modal logic vs syntactic theory | PDF 370–371 (341–342) | 10 §10.4 | Full |
| 10.4 Strings; `"Flies(Clark)"`; unique string axiom | PDF 371 (342) | 10 §10.4 | Full |
| 10.4 `Den` / `Name`; `ManOfSteel`; Modus Ponens viết sai rồi sửa bằng `Concat`; "p ⇒ q" unquoted; Lisp/Perl analogy | PDF 372 (343) | 10 §10.4 | Code/công thức |
| 10.4 Rule introspection belief; logical omniscience; limited rational agents | PDF 372 (343) | 10 §10.4 | Full |
| 10.4 Knowledge = justified true belief; knowing whether; knowing what; `KnowsWhat` 3 ngôi + `ProperNames`/`DigitStrings` | PDF 372–373 (343–344) | 10 §10.4 | Công thức |
| 10.4 Knowledge, time, action: `T(Believes(...))`; nested T; knowledge preconditions/effects; `Initiates(Lookup...)`; runtime variables `[Lookup(...,n), Dial(n)]` | PDF 373 (344) | 10 §10.4 | Full |
| 10.5 Shopping agent: precise vs partially specified query; Web là môi trường thật; percept = HTML string; Figure 10.7 | PDF 373–374 (344–345) | 10 §10.5 | Full, kể cả `<i>`, `<a href>` |
| 10.5 Axioms: `RelevantOffer`, `Offer`, `InTag`, `In` | PDF 375 (346) | 10 §10.5 | 4 công thức |
| 10.5 Stores/homepage; `Relevant` + `RelevantChain` đệ quy; `LinkText`; `RelevantCategoryName` (same/super/sub) | PDF 375–377 (346–348) | 10 §10.5 | Công thức đầy đủ |
| 10.5 Figure 10.8 taxonomy + `Name` facts; "khoảng 1.000 categories" | PDF 376–377 (347–348) | 10 §10.5, bảng | Tái tạo 2 cột (a)/(b) |
| 10.5 Synonymy & ambiguity ("CDs" = MusicCDs hoặc CertificatesOfDeposit); giới hạn của Name; cần full NLU | PDF 377 (348) | 10 §10.5 | Full |
| 10.5 `GetPage` và procedural attachment | PDF 377 (348) | 10 §10.5 | Full |
| 10.5 Wrappers; hierarchy of wrappers; ví dụ ThinkBook 970 + axiom trích ra; price là thuộc tính của **offer** | PDF 377–378 (348–349) | 10 §10.5, OCR note ($(449) vs $1449.00) | Công thức wrapper |
| 10.5 So sánh offer A/B/C; định nghĩa dominance; undominated list; screen size phụ thuộc preference | PDF 378 (349) | 10 §10.5, bảng | Bảng 3 offer |
| 10.6 Hai họ hệ thống cho categories | PDF 378 (349) | 10 §10.6 | Full |
| 10.6 Semantic networks: Peirce 1909, existential graphs, MemberOf/SubsetOf, Figure 10.9 | PDF 379–380 (350–351) | 10 §10.6 | Full |
| 10.6 Boxed vs double-boxed link (HasMother, Legs); lỗi McDermott 1976; IsA mơ hồ | PDF 379 (350, footnote) | 10 §10.6, Ngoại lệ #2, #3 | Full |
| 10.6 Inheritance algorithm (đi lên tới boxed link đầu tiên) | PDF 379 (350) | 10 §10.6 | Mô tả thủ tục |
| 10.6 Multiple inheritance; bị cấm trong Java | PDF 380 (351) | 10 §10.6, Ngoại lệ #15 | Full |
| 10.6 Inverse links (`HasSister`/`SisterOf`); indexing chỉ theo argument đầu | PDF 380 (351) | 10 §10.6 | Full |
| 10.6 Hạn chế binary relations; `Fly(Shankar,...)` reified; Figure 10.10; thiếu negation/disjunction/nested function/∃; Peirce graphs & Hendrix | PDF 380–382 (351–353) | 10 §10.6, Ngoại lệ #14 | Full |
| 10.6 Default values & overriding (John một chân; OneLeggedPersons; exception tường minh) | PDF 381 (352) | 10 §10.6 | Full |
| 10.6 Description logics: mục đích; subsumption / classification / consistency | PDF 382 (353) | 10 §10.6 | Full |
| 10.6 CLASSIC: `Bachelor ≡ And(...)`; ví dụ "men with 3 sons / 2 daughters"; Figure 10.11 grammar | PDF 382–383 (353–354) | 10 §10.6, OCR note | Grammar tái lập dạng code block |
| 10.6 Tractability: polynomial; "hoặc không nói được bài khó, hoặc description cỡ mũ"; footnote CLASSIC exponential | PDF 382 (353, footnote) | 10 §10.6, Ngoại lệ #16 | Full |
| 10.6 Không có negation/disjunction; lý do (case analysis cỡ mũ); lý do Prolog loại bỏ | PDF 382–383 (354) | 10 §10.6 | Full |
| 10.7 Open vs closed worlds: bảng tin 4 course; database trả 4, FOL trả "1..∞" | PDF 383–384 (354–355) | 10 §10.7 | Full |
| 10.7 CWA, UNA; công thức (10.3) completion | PDF 384 (355) | 10 §10.7 | Công thức đánh số |
| 10.7 Thuật toán Clark completion 4 bước | PDF 384 (355) | 10 §10.7, code block | Mã giả đúng sách |
| 10.7 Figure 10.12 (Horn clauses ↔ Clark completion); kết luận 36 course | PDF 384–385 (355–356) | 10 §10.7, bảng 2 cột | Tái tạo bảng |
| 10.7 Minimal model; unique minimal model cho Horn; nghịch lý "minimal = maximal objects"; Prolog built-in | PDF 384–385 (355–356) | 10 §10.7 | Full |
| 10.7 Cảnh báo CWA (census, em bé tương lai) | PDF 385 (356) | 10 §10.7, Ngoại lệ #17 | Full |
| 10.7 Negation as failure; chương trình Prolog (10.4); hai minimal models $M_1$/$M_2$; chương trình (10.5) | PDF 385–386 (356–357) | 10 §10.7, code block, Ngoại lệ #18 | Nguyên văn |
| 10.7 Stable model: justification, reduct, ví dụ reduct của (10.4) và (10.5) | PDF 386 (357) | 10 §10.7 | Full |
| 10.7 Answer set programming (DLV, SMODELS, planning, ưu/nhược) | PDF 386–387 (357–358) | 10 §10.7 | Full |
| 10.7 Nonmonotonicity; ví dụ bốn bánh xe; hai ví dụ vi phạm monotonicity | PDF 387 (358) | 10 §10.7 | Full |
| 10.7 Circumscription: `Abnormal_1`, Birds fly; model preference logic | PDF 387–388 (358–359) | 10 §10.7 | Công thức + footnote CWA |
| 10.7 Nixon diamond dưới circumscription; prioritized circumscription | PDF 388–389 (359–360) | 10 §10.7, Ngoại lệ #20 | Full |
| 10.7 Default logic: cú pháp $P:J_1..J_n/C$; prerequisite/conclusion/justification; Nixon; extension; prioritized schemes | PDF 389 (360) | 10 §10.7 | Full |
| 10.7 Câu hỏi mở: default sai nghĩa gì; bộ rule tốt; nonmodularity; dùng belief default để quyết định; "threshold probability" (phanh xe, xe tải xuống dốc) | PDF 389–390 (360–361) | 10 §10.7, Ngoại lệ #21 | Full |
| 10.8 Belief revision vs belief update; `TELL`/`RETRACT`; vấn đề justification khác | PDF 390 (361) | 10 §10.8 | Full |
| 10.8 Cách numbering $P_1..P_n$; chi phí $n-i$; không thực tế | PDF 390–391 (361–362) | 10 §10.8 | Full |
| 10.8 JTMS: justification, ví dụ $\{P,P\Rightarrow Q\}$ vs $\{R,P\vee R\Rightarrow Q\}$; in/out marking | PDF 391 (362) | 10 §10.8 | Full |
| 10.8 TMS cho nhiều giả thuyết (Romanian Olympic Committee 2048) | PDF 391 (362) | 10 §10.8 | Full |
| 10.8 ATMS: label = tập assumption sets; khác JTMS | PDF 391 (362) | 10 §10.8 | Full |
| 10.8 Explanations; minimal explanation; ví dụ "car won't start" | PDF 391–392 (362–363) | 10 §10.8 | Full |
| 10.8 Độ phức tạp NP-hard; "not a panacea" | PDF 392 (363) | 10 §10.8, Ngoại lệ #22 | Full |
| 10.9 Summary (10 gạch đầu dòng) | PDF 391–392 (362–363) | 10 §10.9 | Đủ 10 điểm |
| Bibliographical & Historical Notes: Indian grammar, DENDRAL, Aristotle/Linnaeus, natural kinds, CYC/OpenMind/RDF, temporal & dynamic logic, situation calculus, frame problem, cognitive robotics/GOLOG, event calculus, Allen intervals, substances/mereology, modal logic, syntactic theory, semantic networks (Porphyry→Quillian→Minsky frames), Woods/Brachman/Hayes/McDermott, DL (KL-ONE, KRYPTON, CLASSIC), nonmonotonic (3 bài cùng issue), ASP, TMS, 3 chủ đề bị bỏ (qualitative physics, spatial reasoning, psychological reasoning) | PDF 392–398 (363–369) | 10 §Nguồn gốc (danh sách tên/năm) + Ngoại lệ | Các mốc lịch sử chính vào glossary/facts; 3 chủ đề bị bỏ được nêu |
| Exercises 10.1–10.25 | PDF 398–403 (369–374) | 10 §Section map (dòng "Exercises") | Nội dung từng bài được liệt kê trong raw; các bài được dùng làm ví dụ: 10.6 (PartPartition → §10.2), 10.8 (units scheme → §10.2), 10.12 (Meet → §10.3), 10.13 (Link/LinkText → §10.5), 10.22–10.23 (Safeway KB), 10.25 (boxed links) |

## B. Chapter 11 — Planning (PDF 404–445)

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Ch.11 mở đầu: định nghĩa planning; hai tiền lệ (Ch.3 search, Ch.10 logical agent); classical planning environments; nonclassical → Ch.12/17 | PDF 404 (375) | 11 §Tóm tắt, §11.1 | Full |
| 11.1 Ba khó khăn: irrelevant action (ISBN $10^{10}$), heuristic (goal conjunction, $10^{40}$), problem decomposition ($O(n!)$ vs $O((n/k)!k)$) | PDF 405 (376) | 11 §11.1 | Đủ 3 khó khăn + footnote gói hàng |
| 11.1 Nearly decomposable; "perfectly decomposable problems are delicious but rare" | PDF 405–406 (376–377) | 11 §11.1 | Full |
| 11.1 STRIPS: representation of states (ground, function-free, CWA) | PDF 406 (377) | 11 §11.1 | Full |
| 11.1 Representation of goals; goal satisfaction example (Rich∧Famous∧Miserable) | PDF 406 (377) | 11 §11.1 | Full |
| 11.1 Representation of actions: `Fly` schema + 3 thành phần | PDF 406–407 (377–378) | 11 §11.1, code block | Nguyên văn |
| 11.1 Add list / delete list | PDF 407 (378) | 11 §11.1, bảng, Ngoại lệ #2 | Full |
| 11.1 Semantics: applicable + substitution θ; state ví dụ JFK/SFO; `Result`; STRIPS assumption | PDF 407 (378) | 11 §11.1 | Full, kể cả literal đã có/không có |
| 11.1 Solution; mở rộng sang partially ordered set | PDF 407 (378) | 11 §11.1 | Full |
| 11.1 Expressiveness: function-free → propositionalization; 250 action cho 10 planes/5 airports; function symbol ⇒ vô hạn | PDF 407–408 (378–379) | 11 §11.1, facts | Full |
| 11.1 Figure 11.1 STRIPS vs ADL (8 dòng so sánh) | PDF 408 (379) | 11 §11.1, bảng 8 dòng | Tái tạo dạng bảng |
| 11.1 ADL `Fly` với types và `(from ≠ to)`; footnote về `p : Plane` | PDF 408 (379) | 11 §11.1, code block | Full |
| 11.1 PDDL (sublanguages STRIPS/ADL/HTN); hai cách viết tên PDDL | PDF 408 (379) + PDF 438 | 11 §11.1, Ngoại lệ #25 | Mâu thuẫn tên được ghi nhận |
| 11.1 Giới hạn: ramifications, state constraints, qualification problem; Figure 11.1 caption ("goals behave as preconditions of an action with no parameters") | PDF 409 (380) | 11 §11.1, Ngoại lệ #1, #4 | Full |
| 11.1 Ví dụ air cargo (Figure 11.2): Init/Goal/3 action/2 predicate/solution 6 bước; "At" nghĩa "available" | PDF 409 (380) | 11 §11.1, bảng | Tái tạo bảng |
| 11.1 Ví dụ spare tire (Figure 11.3): 4 action, ADL với precondition âm | PDF 410 (381) | 11 §11.1, bảng | Tái tạo bảng |
| 11.1 Ví dụ blocks world: `Move`, `Clear`, vấn đề Table, `MoveToTable`, spurious `Move(B,C,C)`, Figure 11.4 | PDF 410–412 (381–383) | 11 §11.1, bảng, Ngoại lệ #5, #6 | Đủ 3 vấn đề + inequality |
| 11.2 Forward search (progression): 5 điểm công thức hoá; state space hữu hạn ⇒ A* complete | PDF 411–413 (382–384) | 11 §11.2 | Full |
| 11.2 Vì sao forward bị coi là không thực tế; air cargo 10 airports/50 planes/200 cargo/~1000 action/$1000^t$ | PDF 413 (384) | 11 §11.2, facts | Full |
| 11.2 Backward search (regression): relevance, chỉ 20 action, irrelevant vẫn complete | PDF 413–414 (384–385) | 11 §11.2 | Full |
| 11.2 Consistency; quy trình predecessor 2 gạch đầu dòng; substitution $\{p/P_{12}\}$; termination | PDF 414 (385) | 11 §11.2, Ngoại lệ #7 | Full |
| 11.2 Heuristics: NP-hard; relaxed problem vs subgoal independence (optimistic/pessimistic) | PDF 415 (386) | 11 §11.2, Ngoại lệ #8 | Full |
| 11.2 Bỏ mọi precondition ⇒ số goal chưa thoả (2 lý do "almost but not quite") | PDF 415 (386) | 11 §11.2 | Full |
| 11.2 Set-cover heuristic ($X,Y,Z$; NP-hard; greedy $\log n$; mất admissibility) | PDF 415–416 (386–387) | 11 §11.2, code block ví dụ | Full |
| 11.2 Empty-delete-list heuristic (bỏ negative effects, giữ preconditions) | PDF 416 (387) | 11 §11.2, Ngoại lệ #27 | Full |
| 11.2 Progression + empty-delete-list "đang dẫn đầu"; footnote PSPACE-complete (Bylander 1994) | PDF 416 (387) | 11 §11.2, facts | Full |
| 11.3 Động cơ: totally ordered search không decompose; least commitment; ví dụ Berkeley→Monte Carlo | PDF 416–417 (387–388) | 11 §11.3 | Full |
| 11.3 Ví dụ shoes & socks; 6 linearization; Start/Finish | PDF 417–418 (388–389) | 11 §11.3 | Code block + "6" |
| 11.3 Bốn thành phần của plan: actions, ordering constraints (proper partial order, cycle), causal links (**protection intervals**), open preconditions | PDF 418–419 (389–390) | 11 §11.3 | Full |
| 11.3 Plan cuối của Figure 11.6 (liệt kê 4 thành phần); consistent plan; linearization là total-order solution; thực thi partial-order plan | PDF 419 (390) | 11 §11.3 | Full |
| 11.3 Thuật toán POP như search problem (initial plan / successor 2 bước / goal test / path cost) | PDF 419–420 (390–391) | 11 §11.3, code block | Mã giả đúng sách |
| 11.3 Vì sao chỉ chọn một open precondition (commutative, như CSP) | PDF 420–421 (391) | 11 §11.3, Ngoại lệ #9 | Full |
| 11.3 Trace POP trên spare tire (7 bước, conflict với `LeaveOvernight`, backtrack) + Figure 11.7–11.10 | PDF 420–422 (391–393) | 11 §11.3, skill ví dụ | Đủ 7 bước |
| 11.3 Bài học (prune sớm; linh hoạt thực thi); duplication of effort; dependency-directed backtracking | PDF 422 (393) | 11 §11.3, Ngoại lệ #10, #11 | Full |
| 11.3 POP với biến: `Move(A,x,B)` unbound $x$; least commitment; inequality constraints $z \neq X$; substitution check | PDF 422–423 (393–394) | 11 §11.3, Ngoại lệ #12 | Full |
| 11.3 Heuristics cho POP: đếm open precondition (trừ khớp Start); không có state representation; most-constrained-variable + 2 trường hợp đặc biệt | PDF 423–424 (394–395) | 11 §11.3, Ngoại lệ #13 | Full |
| 11.4 Planning graph: levels $S_i$/$A_i$; "roughly speaking"; optimistic; chỉ propositional | PDF 424–425 (395–396) | 11 §11.4 | Full |
| 11.4 Cách xây (S0 → A0 → S1); persistence actions; mutex links; Figure 11.11 + 11.12 (have cake and eat cake too) | PDF 425 (396) | 11 §11.4 | Full |
| 11.4 Leveled off; polynomial vs exponential; không cần chọn action | PDF 426 (397) | 11 §11.4 | Full |
| 11.4 Định nghĩa mutex: inconsistent effects, interference, competing needs; literal mutex = inconsistent support | PDF 426 (397) | 11 §11.4, bảng 3 dòng | Tái tạo bảng |
| 11.4 Heuristic: literal bất khả ⇒ $h=\infty$; level cost; serial planning graph; max-level / level-sum / set-level | PDF 426–427 (397–398) | 11 §11.4, bảng 3 dòng | Full |
| 11.4 Planning graph như relaxed problem; "obvious flaw"; so sánh với 2-consistency của CSP | PDF 427 (398) | 11 §11.4, Ngoại lệ #14, #15 | Full |
| 11.4 GRAPHPLAN: hai bước xen kẽ; Figure 11.13 | PDF 427–428 (398–399) | 11 §11.4, code block | Mã giả đúng sách |
| 11.4 Trace GRAPHPLAN trên spare tire: S0 (5 literal), A0 (3 action), 4 loại mutex tiêu biểu, Figure 11.14 | PDF 429 (400) | 11 §11.4, facts | Đủ 4 ví dụ mutex |
| 11.4 EXTRACT-SOLUTION như Boolean CSP / search problem (initial state, actions, goal, cost); trace tới solution | PDF 429–430 (400–401) | 11 §11.4 | Full |
| 11.4 Heuristic greedy cho extraction (level cost cao nhất trước; action dễ nhất trước) | PDF 430–431 (401) | 11 §11.4 | 2 bước |
| 11.4 Termination: literals/actions tăng đơn điệu, mutexes giảm đơn điệu; level off ⇒ failure nếu thiếu goal/mutex; phần còn lại phức tạp | PDF 431 (402) | 11 §11.4, Ngoại lệ #16, #17 | Full, chứng minh dạng case |
| 11.5 Planning as satisfiability; câu initial ∧ actions ∧ goal; model ↔ plan | PDF 431 (402) | 11 §11.5 | Full |
| 11.5 Air transport ví dụ; superscript time; không có CWA ⇒ phải nêu proposition sai; open world cho unknown | PDF 431–432 (402–403) | 11 §11.5, Ngoại lệ #18 | Full |
| 11.5 $T$ tăng dần + $T_{max}$; công thức (11.1) successor-state; số disjunct tăng theo airport | PDF 432–433 (403–404) | 11 §11.5 | Công thức đánh số |
| 11.5 Model thừa #1 (plane bay từ nơi nó không ở) ⇒ **precondition axioms** | PDF 433 (404) | 11 §11.5, Ngoại lệ #19 | Công thức |
| 11.5 Model thừa #2 (bay tới 2 đích) ⇒ action exclusion axioms: complete vs partial | PDF 433–434 (404–405) | 11 §11.5, Ngoại lệ #20 | Full |
| 11.5 State constraints ($\forall p,x,y,t\ x\neq y \Rightarrow \neg(At(p,x)^t \wedge At(p,y)^t)$); compact nhưng khó dẫn ra | PDF 434 (405) | 11 §11.5, Ngoại lệ #21 | Công thức |
| 11.5 Tóm tắt tập axiom đủ; "mọi linearization là chuỗi hợp lệ" | PDF 434 (405) | 11 §11.5 | Full |
| 11.5 SATPLAN (Figure 11.15) | PDF 432 (403) | 11 §11.5, code block | Mã giả đúng sách |
| 11.5 Độ phức tạp: $T \times \lvert Act\rvert \times \lvert O\rvert^P$; 583 triệu clause; memory là bottleneck; 30-step blocks world | PDF 434–435 (405–406) | 11 §11.5, facts | Full |
| 11.5 Symbol splitting: 3 split symbol; $T\times\lvert Act\rvert\times P\times\lvert O\rvert$; 9.360 clause; axiom mất SFO/LAX; **cấm parallel actions** | PDF 434–435 (405–406) | 11 §11.5, Ngoại lệ #22 | Full |
| 11.5 DPLL > WALKSAT vì phần lớn axiom là Horn; hybrid algorithms | PDF 435 (406) | 11 §11.5 | Full |
| 11.6 Search vs logic; chưa biết kỹ thuật nào tốt nhất | PDF 435–436 (406–407) | 11 §11.6 | Full |
| 11.6 Bùng nổ tổ hợp: $2^p$; $2^{d^3}$ với ternary relations | PDF 436 (407) | 11 §11.6, facts | Công thức |
| 11.6 Divide-and-conquer; POP tốn lựa chọn; GRAPHPLAN/SATPLAN tránh lựa chọn | PDF 436 (407) | 11 §11.6 | Full |
| 11.6 Serializable subgoals; blocks world bottom-to-top; Remote Agent / Deep Space One | PDF 436 (407) | 11 §11.6 | Full |
| 11.6 CSP techniques cho planning; EXTRACT-SOLUTION như Boolean CSP; BLACKBOX (graph→CNF→SAT) hoạt động tốt hơn | PDF 437 (408) | 11 §11.6 | Full |
| 11.6 Giới hạn của propositional (gigabytes cho logistics); cần first-order | PDF 437 (408) | 11 §11.6, Ngoại lệ #23 | Full |
| 11.7 Summary (7 gạch đầu dòng) | PDF 437–438 (408–409) | 11 §11.7 | Đủ 7 điểm |
| Bibliographical & Historical Notes: STRIPS/Shakey/GPS/QA3; Bylander PSPACE; ADL; PDDL/AIPS; linear planning & Sussman anomaly; goal regression; WARPLAN 100 dòng; INTERPLAN; NOAH/NONLIN; TWEAK; SNLP; UCPOP; REPOP; GRAPHPLAN + IPP/STAN/SGP + LPG; SATPLAN + BLACKBOX; UNPOP/HSP/FF; BDD; Helmert analysis; surveys | PDF 438–441 (409–412) | 11 §Nguồn gốc (danh sách tên/năm) + facts + Ngoại lệ #24 | Các mốc vào facts_g5 |
| Exercises 11.1–11.17 | PDF 441–445 (412–416) | 11 §Section map (dòng "Exercises") | Các bài được dùng trong topic: 11.2 (substitution), 11.6 (bỏ negative effects), 11.9 (level cost admissible), 11.11 (Sussman anomaly), 11.12 (180 linearization), 11.16 (symbol splitting), 11.17 (SAT goal disjunction) |

## C. Hình (Figures) — kiểm kê

| Hình | Nội dung | Trang PDF | Nơi tái tạo |
|---|---|---|---|
| 10.1 | Upper ontology của thế giới | 350 | 10 §10.1 (bảng cây) |
| 10.2 | Situation calculus: mỗi situation là kết quả một action | 358 | 10 §10.3 (mô tả) |
| 10.3 | Generalized events (space-time chunk), Interval, Place | 365 | 10 §10.3 (mô tả) |
| 10.4 | Complex events: (a) Both, (b) OneOf, (c) Either | 367 | 10 §10.3 (mô tả 3 hình) |
| 10.5 | Predicates trên time intervals | 368 | 10 §10.3 (5 công thức) |
| 10.6 | `President(USA)` 15 năm đầu | 369 | 10 §10.3 (mô tả) |
| 10.7 | Web page vs HTML string | 374 | 10 §10.5 (mô tả + ví dụ tag) |
| 10.8 | (a) Taxonomy sản phẩm, (b) `Name` facts | 376 | 10 §10.5 (bảng 2 cột) |
| 10.9 | Semantic network: John, Mary, 1, 2 + 4 category | 380 | 10 §10.6 (mô tả) |
| 10.10 | Reified event `Fly(Shankar,...)` trong semantic network | 381 | 10 §10.6 (mô tả) |
| 10.11 | Cú pháp CLASSIC | 383 | 10 §10.6 (code block) |
| 10.12 | Horn clauses ↔ Clark completion | 384 | 10 §10.7 (bảng 2 cột) |
| 11.1 | STRIPS vs ADL | 408 | 11 §11.1 (bảng 8 dòng) |
| 11.2 | Air cargo problem | 409 | 11 §11.1 (bảng) |
| 11.3 | Spare tire problem | 410 | 11 §11.1 (bảng) |
| 11.4 | Blocks world 3 khối | 412 | 11 §11.1 (bảng) |
| 11.5 | (a) forward search, (b) backward search | 412 | 11 §11.2 (mô tả) |
| 11.6 | Partial-order plan shoes & socks + 6 linearization | 418 | 11 §11.3 (mô tả + 6) |
| 11.7 | Spare tire problem (bản lặp) | 420 | 11 §11.3 (bảng) |
| 11.8 | Plan dở dang sau khi chọn 2 action | 421 | 11 §11.3 (trace bước 1–2) |
| 11.9 | Plan sau khi chọn `LeaveOvernight` (dashed arrow) | 421 | 11 §11.3 (trace bước 3) |
| 11.10 | Solution cuối của tire problem | 422 | 11 §11.3 (trace bước 7) |
| 11.11 | "Have cake and eat cake too" problem | 425 | 11 §11.4 (code block) |
| 11.12 | Planning graph của bài cake tới $S_2$ | 425 | 11 §11.4 (mô tả) |
| 11.13 | GRAPHPLAN algorithm | 428 | 11 §11.4 (code block) |
| 11.14 | Planning graph của spare tire tới $S_2$ | 429 | 11 §11.4 (mô tả + 4 mutex) |
| 11.15 | SATPLAN algorithm | 432 | 11 §11.5 (code block) |
| 11.16 | Sussman anomaly | 443 | 11 §Section map + Ngoại lệ (Exercise 11.11) |
| 11.17 | Shakey's world (4 phòng, cửa, switch) | 444 | 11 §facts (6 action) |

## D. Thuật toán / thủ tục có tên — kiểm kê

| Thuật toán | Chương | Dạng trong sách | Độ phức tạp / điều kiện | Nơi xử lý |
|---|---|---|---|---|
| Clark completion (4 bước) | 10 | Mã giả 4 bước + Figure 10.12 | Kích thước tuyến tính theo số clause; cho kết quả đúng chỉ khi thêm UNA | 10 §10.7 |
| Inheritance algorithm (semantic network) | 10 | Mô tả thủ tục (đi lên, dừng ở boxed link đầu tiên) | Đơn giản hơn theorem proving; default semantics "tự nhiên" | 10 §10.6 |
| JTMS retraction | 10 | Mô tả thủ tục | Thời gian phụ thuộc số câu suy ra **từ** $P$ | 10 §10.8 |
| ATMS labeling | 10 | Mô tả thủ tục | Biểu diễn **mọi** trạng thái; dùng cho explanation | 10 §10.8 |
| Ghi chú: truth maintenance | 10 | — | ≥ NP-hard | 10 §10.8 |
| POP (partial-order planning) | 11 | Search problem (initial/successor/goal/cost) | Complete nếu chọn đúng; mỗi bước 1 open precondition | 11 §11.3, skill 1 bước 11 |
| Regression predecessor computation | 11 | 2 gạch đầu dòng | Relevant + consistent; termination khi Init thoả | 11 §11.2 |
| Set-cover heuristic | 11 | Ví dụ $X,Y,Z$ | Set cover NP-hard; greedy trong $\log n$, không admissible | 11 §11.2 |
| Empty-delete-list heuristic | 11 | Mô tả | Đòi chạy planner trên bài nới lỏng; khá chính xác | 11 §11.2 |
| GRAPHPLAN | 11 | Figure 11.13 | Graph xây polynomial; extraction intractable (planning PSPACE-complete) | 11 §11.4, skill 1 bước 8 |
| EXTRACT-SOLUTION | 11 | Boolean CSP / search problem | Mỗi state: chọn conflict-free subset ở $A_{i-1}$ | 11 §11.4 |
| SATPLAN | 11 | Figure 11.15 | Lặp $T=0..T_{max}$; KB cỡ $T \times \lvert Act\rvert \times \lvert O\rvert^P$ | 11 §11.5, skill 1 bước 8 |
| Symbol splitting | 11 | Mô tả 3 split symbol | Giảm symbol xuống $T\times\lvert Act\rvert\times P\times\lvert O\rvert$; cấm parallel actions | 11 §11.5 |

## E. Ghi chú phủ nội dung

- **Không bỏ sót mục nào**: cả 9 mục của Ch.10 (10.1–10.9) và 7 mục của Ch.11 (11.1–11.7) đều có trong bảng A/B, kể cả Bibliographical notes và Exercises.
- **Hai mục trong brief không tồn tại trong nguồn**: (1) "bảng STRIPS cho bài toán mua sữa và chuối" — không có trong 2nd edition (ví dụ mua hàng duy nhất là Internet shopping §10.5); (2) "planning in the real world intro" — Ch.11 chỉ có phần giới thiệu nonclassical planning (trang 404) và các giới hạn (trang 409); toàn bộ "Planning in the Real World" là **Chapter 12**. Cả hai được nêu rõ trong mục "Ngoại lệ & cảnh báo" của topic 10 và topic 11, không được bịa nội dung.
- **Thuật ngữ "threat"**: sách dùng "conflict"; skill `build-classical-planner` dùng cả hai với ghi chú nguồn (topic 11 Ngoại lệ #26).
- **Thuật ngữ "ignore-delete-lists"**: sách dùng "empty-delete-list heuristic" (§11.2) và "delete lists ignored" (ghi chú lịch sử về UNPOP, trang 440); cả hai đều được nêu.
- **Hai cách viết tên PDDL** trong sách (trang 408 vs 438) đã được ghi nhận, không sửa.
- **Công thức event calculus bị OCR mất** (trang 364) được đánh dấu `[KHÔNG RÕ]` kèm diễn giải, không đoán công thức chính xác.
- **Giá laptop trong ví dụ wrapper** ($1449.00 trong text vs `$(449)` trong axiom) được đánh dấu là OCR mất chữ số.
