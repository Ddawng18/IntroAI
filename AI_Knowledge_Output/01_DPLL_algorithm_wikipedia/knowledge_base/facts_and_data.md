---
source: DPLL algorithm - Wikipedia.html (toàn văn)
topics: [số liệu, dữ kiện, tham số, bảng tra cứu nhanh]
last_processed: 2026-12-09
---

# Facts & Data — DPLL

> Bảng tra cứu mọi **số liệu, ngày tháng, tên riêng, tham số, danh sách cố định** trong nguồn. Không thêm ngoài nguồn.

## 1. Độ phức tạp (infobox)

| Đại lượng | Giá trị | Nguồn |
|---|---|---|
| Lớp bài toán | Boolean satisfiability problem | raw dòng 10 |
| Cấu trúc dữ liệu | Binary tree | raw dòng 11 |
| Worst-case performance | $O(2^n)$ | raw dòng 12 |
| Best-case performance | $O(1)$ (constant) | raw dòng 12 |
| Worst-case space complexity | $O(n)$ (basic algorithm) | raw dòng 13 |

## 2. Mốc thời gian

| Năm | Sự kiện | Nguồn |
|---|---|---|
| 1960 | Davis & Hilary Putnam: "A Computing Procedure for Quantification Theory" (thuật toán Davis–Putnam) | raw dòng 27, 148 |
| 1961 | Davis, Logemann, Loveland giới thiệu DPLL | raw dòng 27, 100 |
| 1962 | Bài báo "A Machine Program for Theorem Proving" (CACM 5(7):394–397) | raw dòng 149 |
| 1986 | BDD bắt đầu được dùng cho SAT solving | raw dòng 124 |
| 1989–1990 | Phương pháp Stålmarck (IFAC Proceedings Volumes 23(6):31–36, tháng 10/1990) | raw dòng 126, 162 |
| 1996 | Học mệnh đề + non-chronological backtracking được giới thiệu | raw dòng 105, 130 |
| 1996–1999 | GRASP — hiện thực DPLL sớm | raw dòng 34 |
| 1998 | Ouyang: "How Good Are Branching Rules in DPLL?" | raw dòng 150 |
| 1999 | Marques-Silva: "The Impact of Branching Heuristics…" | raw dòng 159 |
| 1999–2004 | — | — |
| 2004 | Nieuwenhuis, Oliveras, Tinelli: "Abstract DPLL…" (LPAR 2004, tr. 36–50) | raw dòng 155 |
| 2004, 2005 | zChaff & MiniSat đứng đầu các kỳ thi SAT quốc tế | raw dòng 34 |
| 2006 | Van Beek: "Backtracking search algorithms" (Handbook of constraint programming, tr. 122) | raw dòng 164 |
| 2006-11-01 | Nieuwenhuis, Oliveras, Tinelli: "Solving SAT and SAT Modulo Theories…" (J. ACM 53(6):937–977) | raw dòng 160 |
| 2007 | Krstić & Goel: "Architecting Solvers for SAT Modulo Theories…" (tr. 1–27) | raw dòng 161 |
| 2007 | Ganai & Gupta: "SAT-based scalable formal verification solutions" (tr. 23–32) | raw dòng 169 |
| 2008 | Gomes, Kautz, Sabharwal, Selman: "Satisfiability Solvers" (tr. 89–134) | raw dòng 170 |
| 2009 | John Harrison: "Handbook of practical logic and automated reasoning" (tr. 79–90) | raw dòng 151 |
| 2010–2019 | Thập kỷ cải tiến branching literal + cấu trúc dữ liệu cho unit propagation | raw dòng 130 |
| 2019 | CDCL là nền tảng của hầu hết SAT solver hiện đại; Möhle & Biere: "Backing Backtracking" (tr. 250–266) | raw dòng 130, 163 |

## 3. Tên riêng (người)

| Tên | Vai trò trong nguồn | Nguồn |
|---|---|---|
| Martin Davis | đồng tác giả Davis–Putnam 1960 và DPLL 1961 | raw dòng 27 |
| Hilary Putnam | đồng tác giả thuật toán Davis–Putnam 1960 | raw dòng 27 |
| George Logemann | đồng tác giả DPLL 1961 | raw dòng 27 |
| Donald W. Loveland | đồng tác giả DPLL 1961 | raw dòng 27 |
| Ming Ouyang | tác giả 1998 về branching rules | raw dòng 150 |
| João P. Marques-Silva | tác giả 1999 về branching heuristics | raw dòng 159 |
| Robert Nieuwenhuis, Albert Oliveras, Cesar(a) Tinelli | tác giả DPLL(T) / abstract DPLL (2004, 2006) | raw dòng 155, 160 |
| Sava Krstić, Amit Goel | tác giả 2007 về kiến trúc solver SMT | raw dòng 161 |
| G. Stålmarck, M. Säflund | tác giả phương pháp Stålmarck | raw dòng 162 |
| Sibylle Möhle, Armin Biere | tác giả "Backing Backtracking" 2019 | raw dòng 163 |
| Peter Van Beek | tác giả chương "Backtracking search algorithms" 2006 | raw dòng 164 |
| John Harrison | tác giả sách 2009 | raw dòng 151 |
| Malay Ganai, Aarti Gupta | tác giả 2007 | raw dòng 169 |
| Carla P. Gomes, Henry Kautz, Ashish Sabharwal, Bart Selman | tác giả 2008 | raw dòng 170 |
| Francesca Rossi, Peter Van Beek, Toby Walsh | biên tập "Handbook of constraint programming" | raw dòng 164 |
| Frank Van Harmelen, Vladimir Lifschitz, Bruce Porter | biên tập "Handbook of knowledge representation" | raw dòng 170 |
| Pedro Barahona, José J. Alferes | biên tập proceedings EPIA '99 | raw dòng 159 |
| Boris Konev, Frank Wolter | biên tập "Frontiers of Combining Systems" 2007 | raw dòng 161 |

## 4. Hiện thực & sản phẩm

| Tên | Loại | Ghi chú | Nguồn |
|---|---|---|---|
| GRASP | SAT solver (DPLL) | 1996–1999, "early implementation" | raw dòng 34 |
| zChaff | SAT solver (DPLL) | top kỳ thi SAT 2004, 2005 | raw dòng 34 |
| MiniSat | SAT solver (DPLL) | top kỳ thi SAT 2004, 2005 | raw dòng 34 |

## 5. Danh sách cố định

### 5.1 Năm quy tắc hình thức hoá

| # | Tên |
|---|---|
| 1 | Propagate |
| 2 | Pure |
| 3 | Decide |
| 4 | Backtrack |
| 5 | Fail |

### 5.2 Hai quy tắc cải tiến của DPLL so với quay lui ngây thơ

| # | Tên |
|---|---|
| 1 | Unit propagation |
| 2 | Pure literal elimination |

### 5.3 Ba tính chất của DPLL nguyên bản 1961

| # | Tính chất |
|---|---|
| 1 | Dựa trên tìm kiếm (based on search) |
| 2 | Là nền tảng cho hầu hết SAT solver hiện đại |
| 3 | **Không** dùng learning và **không** dùng non-chronological backtracking (hai kỹ thuật này ra đời 1996) |

### 5.4 Ứng dụng của SAT

| # | Ứng dụng |
|---|---|
| 1 | Model checking (kiểm mô hình) |
| 2 | Automated planning and scheduling (lập kế hoạch & lập lịch tự động) |
| 3 | Diagnosis in artificial intelligence (chẩn đoán trong AI) |
| 4 | Automated theorem proving (chứng minh định lý tự động) — "often involves DPLL" |
| 5 | SMT (satisfiability modulo theories) |

### 5.5 "See also"

| # | Khái niệm |
|---|---|
| 1 | Proof complexity |
| 2 | Herbrandization |

## 6. Số đếm

| Đại lượng | Giá trị | Ghi chú |
|---|---|---|
| Số quy tắc hình thức | 5 | Propagate, Pure, Decide, Backtrack, Fail |
| Số nhánh đệ quy mỗi bước | 2 | `Φ ∧ {l}` và `Φ ∧ {¬l}` |
| Số bước minh hoạ trong gallery | 11 | Dpll1 … Dpll11(1) |
| Số tài liệu "General" | 4 | raw dòng 148–151 |
| Số tài liệu "Specific" | 10 | raw dòng 155–164 |
| Số tài liệu "Further reading" | 2 | raw dòng 169–170 |
| Số hình ảnh PNG trong thư mục nguồn | 12 | Dpll1–Dpll10, Dpll11, Dpll11(1) |
| Số tệp logo/wordmark SVG | 5 | enwiki-25, mediawiki_compact, wikimedia, wikipedia-tagline-en-25, wikipedia-wordmark-en-25 |

## 7. Thông số kỹ thuật của tệp nguồn

| Tệp | Byte | Định dạng | Ghi chú |
|---|---|---|---|
| `DPLL algorithm - Wikipedia.html` | 714.406 | text/html | 90 phần tử math, 8 heading h2, 1 bảng, 10 mục tham khảo chân trang |
| `svg(1).js.tải xuống` | 976.702 | JS minified | MathJax 4.1.3 SVG font data |
| `load.php` | 207.893 | CSS minified | MediaWiki ResourceLoader |
| `svg.js.tải xuống` | 159.356 | JS minified | MathJax 4.1.3 output/svg |
| `core.js.tải xuống` | 141.170 | JS minified | MathJax 4.1.3 core |
| `enwiki-25.svg` | 115.918 | SVG | logo |
| `load(1).php` | 71.274 | JS minified | MediaWiki startup |
| `Dpll11.png` | 33.644 | PNG 330×223 | ảnh infobox |
| `Dpll11(1).png` | 23.577 | PNG 250×169 | bước 11 của gallery |
| `Dpll9.png` | 21.285 | PNG 250×159 | bước 9 |
| `Dpll8.png` | 21.180 | PNG 250×164 | bước 8 |
| `Dpll10.png` | 20.217 | PNG 250×159 | bước 10 |
| `Dpll6.png` | 19.870 | PNG 250×162 | bước 6 |
| `Dpll1.png` | 19.654 | PNG 120×190 | bước 1 |
| `Dpll4.png` | 19.320 | PNG 250×166 | bước 4 |
| `Dpll5.png` | 17.947 | PNG 250×157 | bước 5 |
| `Dpll7.png` | 17.509 | PNG 250×141 | bước 7 |
| `Dpll2.png` | 16.222 | PNG 250×157 | bước 2 |
| `wikipedia-tagline-en-25.svg` | 15.219 | SVG | tagline |
| `Dpll3.png` | 14.023 | PNG 250×133 | bước 3 |
| `wikipedia-wordmark-en-25.svg` | 9.865 | SVG | wordmark |
| `mml.js.tải xuống` | 8.673 | JS minified | MathJax input/mml |
| `load(2).php` | 6.782 | JS/CSS minified | MediaWiki content styles |
| `lazy.js.tải xuống` | 6.599 | JS minified | MathJax ui/lazy |
| `mediawiki_compact.svg` | 3.517 | SVG | logo |
| `wikimedia.svg` | 742 | SVG | logo |
