# Ablation

| Cấu hình | Ô kết luận | SAT calls | Branches | Propagations | Thời gian (ms) |
|---|---|---|---|---|---|
| mặc định (T, pure, static) | 101 | 137 | 23 | 14779 | 414.16 |
| tắt pure literal | 101 | 137 | 18 | 15930 | 418.39 |
| không dùng T | 97 | 139 | 14 | 1965 | 53.00 |
| heuristic jw (động) | 101 | 137 | 28 | 14788 | 451.95 |
| heuristic first | 101 | 137 | 23 | 14820 | 449.25 |
