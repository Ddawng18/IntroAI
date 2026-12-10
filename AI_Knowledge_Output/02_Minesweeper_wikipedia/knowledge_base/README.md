---
source: Minesweeper (video game) - Wikipedia.html (nguồn 02)
topics: [README, phạm vi, cách dùng, cấu trúc]
last_processed: 2026-12-09
---

# Knowledge Base — Minesweeper (video game)

## Mục tiêu (Goal)

Chuyển toàn bộ nội dung trang Wikipedia về **Minesweeper (video game)** — luật chơi, lịch sử, 13 biến thể, thi đấu/kỷ lục, độ phức tạp tính toán, 16 ảnh minh hoạ — thành một knowledge base **tự đủ**, để người đọc hoặc AI agent trả lời được mọi câu hỏi về nội dung nguồn mà không cần mở lại HTML.

## Phạm vi (Scope)

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Toàn văn 6 mục của bài + lead + 23 chú thích + 3 tham khảo chung + external links | Luật chi tiết của các biến thể mà nguồn chỉ nêu tên (Crossmines, Vinesweeper, Minescreeper…) |
| Tham số luật chơi, ba độ khó, công thức minecount | Chiến thuật nâng cao ngoài những gì nguồn nêu (pattern cụ thể) |
| Danh sách 13 biến thể + đặc điểm | Mã nguồn của bất kỳ bản Minesweeper nào |
| Mô tả bằng chữ cho 16 ảnh PNG + 5 SVG | Nội dung CSS/JS minified của MediaWiki (284 KB) |
| Toàn bộ số liệu, niên đại, kỷ lục | Đánh giá cá nhân về "bản nào hay nhất" |

## Cách dùng (How to use)

| Bạn cần | Đọc file |
|---|---|
| Hiểu luật chơi / viết đặc tả | [`topics/01_gameplay-rules-and-objective.md`](topics/01_gameplay-rules-and-objective.md) |
| Biết lịch sử và tranh chấp nguồn gốc | [`topics/02_history.md`](topics/02_history.md) |
| Chọn biến thể | [`topics/03_variants.md`](topics/03_variants.md) |
| Biết kỷ lục / kỹ thuật chơi nhanh | [`topics/04_competitive-play.md`](topics/04_competitive-play.md) |
| Hiểu vì sao đôi khi phải đoán | [`topics/05_computational-complexity.md`](topics/05_computational-complexity.md) |
| Xem mô tả hình minh hoạ | [`topics/06_visual-illustrations.md`](topics/06_visual-illustrations.md) |
| Tra số liệu | [`facts_and_data.md`](facts_and_data.md) |
| Tra thuật ngữ | [`glossary.md`](glossary.md) |
| Hỏi đáp nhanh | [`faq.md`](faq.md) |
| Kiểm kê nguồn | [`_inventory.md`](_inventory.md) |
| Mâu thuẫn & điểm mờ | [`_analysis_notes.md`](_analysis_notes.md) |
| Báo cáo kiểm tra | [`_verification_report.md`](_verification_report.md) |
| Skill set đi kèm | [`../skill_set/README.md`](../skill_set/README.md) |

## Cấu trúc (Structure)

```
knowledge_base/
├── README.md
├── _inventory.md
├── _analysis_notes.md
├── _verification_report.md
├── index.md
├── glossary.md
├── facts_and_data.md
├── faq.md
├── topics/
│   ├── 01_gameplay-rules-and-objective.md
│   ├── 02_history.md
│   ├── 03_variants.md
│   ├── 04_competitive-play.md
│   ├── 05_computational-complexity.md
│   └── 06_visual-illustrations.md
└── raw/
    ├── wikipedia/minesweeper_video_game_wikipedia.md
    ├── images/_image_descriptions.md
    └── assets/_assets_digest.md
```

## Quy ước (Conventions)

1. **Ngôn ngữ:** nội dung giữ **tiếng Anh** (ngôn ngữ gốc); khung/ghi chú biên soạn bằng tiếng Việt.
2. **Truy vết:** "(raw dòng N)" trỏ tới `raw/wikipedia/minesweeper_video_game_wikipedia.md`.
3. **Không bịa:** suy luận ngoài nguồn được đánh dấu rõ; phép tính tự làm được ghi "do người biên soạn tính".
4. **Điểm mờ:** `[KHÔNG RÕ: lý do]`.
5. **Mâu thuẫn của nguồn được giữ nguyên**, không tự sửa (xem `_analysis_notes.md` §3).

## Thống kê nguồn

| Đại lượng | Giá trị |
|---|---|
| Số tệp nguồn | 27 |
| Tổng dung lượng | 1.319.372 byte |
| Số mục lớn | 6 (+ lead) |
| Số biến thể được nêu tên | 13 |
| Số ảnh minh hoạ | 16 PNG + 5 SVG |
| Số chú thích chân trang | 23 |
| Số tham khảo chung | 3 |
| Số external link | 2 |
| Điểm `[KHÔNG RÕ]` | 12 (liệt kê trong `_analysis_notes.md` §5) |

## Giới hạn đã biết (Known limits)

1. Nguồn là **bài bách khoa**, không phải tài liệu thiết kế game: **không** có chi tiết triển khai (đồ hoạ, âm thanh, kiến trúc).
2. **Ba mâu thuẫn nội tại** của nguồn được giữ nguyên (niên đại Windows 3.11; tên "Sadie"/"Richard" Kaye; ai phát minh) — xem `_analysis_notes.md`.
3. **Luật của 5 biến thể** chỉ được nêu tên, không có mô tả → không thể cài đặt chúng chỉ từ nguồn này.
4. Ảnh minh hoạ được mô tả bằng chữ; chỗ không đọc được đánh dấu `[KHÔNG RÕ]` trong `raw/images/_image_descriptions.md`.
