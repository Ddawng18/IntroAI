---
source: Minesweeper (video game) - Wikipedia.html (nguồn 02)
topics: [skill set, README, danh sách kỹ năng]
last_processed: 2026-12-09
---

# Skill Set — Minesweeper (video game)

Bộ **4 kỹ năng** mà một AI agent có thể thực thi dựa trên tri thức của nguồn 02.

## Danh sách kỹ năng

| # | Skill | Làm được gì | Khi nào dùng |
|---|---|---|---|
| 1 | [`implement-minesweeper-game`](implement-minesweeper-game/SKILL.md) | Cài đặt Minesweeper đúng luật: 3 trạng thái ô, đánh số 8 lân cận, mở lan, chording, minecount, 3 độ khó, đồng hồ | Cần viết bản Minesweeper; cần đặc tả luật; cần audit một bản có sẵn |
| 2 | [`deduce-safe-cells-in-minesweeper`](deduce-safe-cells-in-minesweeper/SKILL.md) | Suy luận trên bàn đang chơi: ô an toàn, ô có mìn, và kết luận có buộc phải đoán | Cần giải bàn; cần kiểm tra nước đi; cần viết bot |
| 3 | [`select-minesweeper-variant`](select-minesweeper-variant/SKILL.md) | Chọn biến thể/phần mềm phù hợp mục đích (speedrun, mobile, puzzle giấy, minigame) | Được hỏi "nên chơi bản nào"; cần phân loại biến thể |
| 4 | [`assess-minesweeper-complexity`](assess-minesweeper-complexity/SKILL.md) | Phân loại độ phức tạp (NP/co-NP/Turing), tính mật độ mìn so ngưỡng 25% | Cần biết bài toán khó đến đâu; cần thiết kế bàn theo độ khó |

## Chọn skill nào?

```text
Cần LÀM GÌ?
├── Viết / đặc tả game                    → 1. implement-minesweeper-game
├── Chơi / giải bàn                       → 2. deduce-safe-cells-in-minesweeper
├── Chọn phiên bản để dùng                → 3. select-minesweeper-variant
└── Đánh giá độ khó lý thuyết             → 4. assess-minesweeper-complexity
```

## Quan hệ phụ thuộc

```text
1. implement-minesweeper-game  ── cung cấp mô hình dữ liệu cho ──▶ 2. deduce-safe-cells-in-minesweeper
2. deduce-safe-cells-in-minesweeper ── dùng ngưỡng 25% từ ──▶ 4. assess-minesweeper-complexity
3. select-minesweeper-variant  ── độc lập (dùng danh sách biến thể) ──
```

## Điều kiện tiên quyết chung

| Điều kiện | Vì sao |
|---|---|
| Hiểu "8 ô lân cận" (dọc, ngang, chéo) | mọi suy luận và đánh số dựa trên đây |
| Biết `minecount` là **hiệu số**, có thể âm | nếu không, sẽ hiểu sai mọi phản hồi của game |
| Biết `chording` và `first-click safety` là **tuỳ chọn** | nếu không, sẽ giả định sai luật |

## Cảnh báo chung

1. **Không skill nào** dạy chiến thuật pattern cụ thể — nguồn chỉ nêu "players memorize patterns", **không** cung cấp danh sách pattern.
2. **Không skill nào** cài đặt được 5 biến thể có luật riêng (Crossmines, Vinesweeper, Minescreeper, tentaizu, Minehunt) đầy đủ — nguồn chỉ cho luật **Minesweeper chuẩn**.
3. **Không skill nào** cung cấp quy chuẩn kỷ lục — nguồn không nêu điều kiện đo.

## Ma trận phủ

Xem [`_skill_coverage.md`](_skill_coverage.md).
