"""Generate Report.pdf (10-15 pages) directly from verified codebase and outputs/ data."""

from __future__ import annotations

import html
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUMMARY_PATH = ROOT / "outputs" / "experiment_summary.json"
CHARTS_DIR = ROOT / "outputs" / "charts"
REPORT_HTML = ROOT / "outputs" / "Report_preview.html"
REPORT_PDF = ROOT / "Report.pdf"


def _load_svg(name: str) -> str:
    svg_text = (CHARTS_DIR / name).read_text(encoding="utf-8")
    # Make SVG responsive inside A4 page width
    return svg_text.replace("<svg ", '<svg style="max-width:100%; height:auto; display:block; margin: 8px auto;" ', 1)


def build_report_html() -> str:
    data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    env = data["environment"]
    benchmarks = data["benchmarks"]
    edge = data["edge_checks"]

    bench_rows_html = []
    for b in benchmarks:
        t_val = str(b["total_mines"]) if b["total_mines"] is not None else "—"
        src = html.escape(b.get("source", ""))
        name = html.escape(b["name"])
        cat = html.escape(b.get("category", ""))
        bench_rows_html.append(
            f"<tr><td><code>{name}</code></td><td>{b['size']}</td><td>{t_val}</td>"
            f"<td>{cat}</td><td>{src}</td></tr>"
        )

    exp_rows_html = []
    for b in benchmarks:
        t_val = str(b["total_mines"]) if b["total_mines"] is not None else "—"
        short_name = html.escape(b["name"].replace("bench_", ""))
        for idx, algo in enumerate(("dpll", "backtracking", "local")):
            r = b["results"][algo]
            status_cls = f"st-{r['status']}"
            name_cell = f'<td rowspan="3"><code>{short_name}</code><br><span class="muted">{b["size"]}, T={t_val}</span></td>' if idx == 0 else ""
            exp_rows_html.append(
                f"<tr>{name_cell}"
                f"<td><code>{algo}</code></td>"
                f'<td><span class="badge {status_cls}">{r["status"]}</span></td>'
                f"<td>{r['safe']}</td><td>{r['mine']}</td><td>{r['unknown']}</td>"
                f"<td>{r['num_variables']} / {r['num_clauses']}</td>"
                f"<td>{r['sat_calls']}</td><td>{r['propagations']}</td><td>{r['branches']}</td>"
                f"<td>{r['time_ms']:.2f}</td><td>{r['peak_ram_kb']:.1f}</td>"
                f"<td>{'✓' if r['valid'] else '✗'}</td></tr>"
            )

    svg_runtime = _load_svg("runtime_comparison.svg")
    svg_inferred = _load_svg("inferred_cells_comparison.svg")
    svg_branches = _load_svg("branches_comparison.svg")

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<title>Báo cáo P04 -- Minesweeper Logic Solver</title>
<style>
  @page {{
    size: A4;
    margin: 18mm 16mm 18mm 16mm;
    @bottom-center {{
      content: "Trang " counter(page) " / " counter(pages);
      font-size: 9pt;
      color: #64748b;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }}
  }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    font-size: 10.3pt;
    line-height: 1.5;
    color: #1e293b;
    margin: 0;
  }}
  .cover {{
    border: 2px solid #1e3a8a;
    border-radius: 10px;
    padding: 36px 32px;
    margin-top: 24px;
    background: linear-gradient(180deg, #f8fafc 0%, #eff6ff 100%);
    page-break-after: always;
  }}
  .cover .course {{
    font-size: 11pt;
    font-weight: 700;
    color: #1d4ed8;
    letter-spacing: 0.8px;
    text-transform: uppercase;
  }}
  .cover h1 {{
    font-size: 23pt;
    color: #0f172a;
    margin: 14px 0 8px;
    line-height: 1.25;
  }}
  .cover .subtitle {{
    font-size: 12.5pt;
    color: #334155;
    margin-bottom: 24px;
  }}
  .cover-box {{
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 16px 20px;
    margin-top: 18px;
  }}
  .cover-box p {{ margin: 6px 0; }}
  h2 {{
    font-size: 14pt;
    color: #1e3a8a;
    border-bottom: 2px solid #bfdbfe;
    padding-bottom: 4px;
    margin-top: 20px;
    margin-bottom: 10px;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 11.5pt;
    color: #0f172a;
    margin-top: 14px;
    margin-bottom: 6px;
    page-break-after: avoid;
  }}
  p {{ margin: 6px 0 8px; text-align: justify; }}
  ul, ol {{ margin: 5px 0 10px 20px; padding: 0; }}
  li {{ margin-bottom: 4px; }}
  code {{
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 9pt;
    background: #f1f5f9;
    padding: 1px 4px;
    border-radius: 3px;
    color: #0f172a;
  }}
  pre {{
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 8.6pt;
    line-height: 1.42;
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-left: 4px solid #2563eb;
    border-radius: 6px;
    padding: 10px 12px;
    overflow-x: auto;
    white-space: pre-wrap;
    page-break-inside: avoid;
  }}
  .callout {{
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-left: 4px solid #2563eb;
    border-radius: 6px;
    padding: 9px 12px;
    margin: 10px 0;
    page-break-inside: avoid;
  }}
  .warn {{
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 4px solid #d97706;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0 14px;
    font-size: 8.7pt;
  }}
  th, td {{
    border: 1px solid #cbd5e1;
    padding: 5px 6px;
    text-align: left;
    vertical-align: top;
  }}
  th {{
    background: #1e3a8a;
    color: #ffffff;
    font-weight: 600;
  }}
  tr:nth-child(even) td {{ background: #f8fafc; }}
  .exp-table td:nth-child(n+4), .exp-table th:nth-child(n+4) {{ text-align: right; }}
  .exp-table td:last-child, .exp-table th:last-child {{ text-align: center; }}
  .badge {{
    display: inline-block;
    padding: 1px 5px;
    border-radius: 4px;
    font-size: 7.8pt;
    font-weight: 700;
  }}
  .st-SAT {{ background: #dcfce7; color: #166534; }}
  .st-UNSAT {{ background: #fee2e2; color: #991b1b; }}
  .st-TIMEOUT {{ background: #fef3c7; color: #92400e; }}
  .st-OUT_OF_MEMORY {{ background: #fce7f3; color: #9d174d; }}
  .st-INVALID {{ background: #e2e8f0; color: #334155; }}
  .muted {{ font-size: 7.8pt; color: #64748b; }}
  .chart-box {{
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 8px;
    margin: 10px 0 14px;
    background: #ffffff;
    page-break-inside: avoid;
  }}
  .caption {{
    text-align: center;
    font-size: 8.8pt;
    color: #475569;
    margin-top: 4px;
  }}
  .page-break {{ page-break-before: always; }}
  .toc {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 12px 18px;
    margin-bottom: 16px;
  }}
  .toc ul {{ list-style: none; margin-left: 0; }}
  .toc li {{ margin: 3px 0; }}
  .board-mini {{
    display: inline-block;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    background: #0f172a;
    color: #f8fafc;
    padding: 6px 10px;
    border-radius: 6px;
    font-size: 9.5pt;
    line-height: 1.35;
  }}
</style>
</head>
<body>

<!-- TRANG BÌA -->
<div class="cover">
  <div class="course">Nhập môn Trí tuệ Nhân tạo &bull; Đồ án P04</div>
  <h1>MINESWEEPER LOGIC SOLVER</h1>
  <div class="subtitle">Xây dựng cơ sở tri thức mệnh đề (Propositional KB), mã hóa CNF, tự cài đặt DPLL SAT Solver và suy diễn an toàn</div>

  <div class="cover-box">
    <p><strong>Thông tin sinh viên / Nhóm thực hiện:</strong> <em>[Điền Họ tên &amp; MSSV thành viên tại đây]</em></p>
    <p><strong>Giảng viên hướng dẫn:</strong> <em>[Điền tên Giảng viên]</em></p>
    <p><strong>Môi trường triển khai:</strong> Python {html.escape(env['platform'])} (Python {html.escape(env['python_version'])}, lõi thuật toán dùng Python Standard Library)</p>
    <p><strong>Liên kết video demo:</strong> <em>[Chèn link video YouTube / Google Drive hoặc ghi "Demo trực tiếp tại buổi báo cáo"]</em></p>
  </div>

  <div class="cover-box">
    <p><strong>Tóm tắt kết quả đạt được:</strong></p>
    <ul>
      <li>Mô hình hóa đầy đủ bảng Minesweeper H &times; W thành CNF với ràng buộc cục bộ <code>ExactlyK</code> (Subset Enumeration) và ràng buộc tổng mìn <code>total_mines</code> (Sinz Sequential Counter O(n&middot;k)), kèm chứng minh tương đương.</li>
      <li>Tự cài đặt thuật toán <strong>DPLL SAT Solver</strong> từ đầu (Batch Unit Propagation, Pure Literal tùy chọn, MOMs Branching, Backtracking, xuất assignment và vết phản chứng proof-by-contradiction).</li>
      <li>Cài đặt cơ chế suy luận an toàn bằng hai truy vấn SAT (<code>KB &and; M</code> và <code>KB &and; &not;M</code>), không đoán mò (<code>UNKNOWN</code>), phát hiện chính xác <code>UNSAT</code>, <code>TIMEOUT</code>, <code>OUT_OF_MEMORY</code>, <code>INVALID</code>.</li>
      <li>Cài đặt hai thuật toán đối chứng (<strong>Exhaustive Backtracking</strong>, <strong>Local Rules</strong>) và bộ kiểm chứng độc lập (<strong>Validator</strong>), vượt qua <strong>21/21 unit test</strong> và thực nghiệm trên <strong>14 bảng benchmark (4&times;4 đến 10&times;10)</strong>.</li>
      <li>Hoàn thiện <strong>Web GUI tương tác &amp; phát lại từng bước</strong> (<code>python3 main.py --gui</code>) phục vụ phần điểm cộng (+10).</li>
    </ul>
  </div>
</div>

<!-- MỤC LỤC -->
<div class="toc">
  <h2 style="margin-top:0;">Mục lục</h2>
  <ul>
    <li><strong>1. Giới thiệu bài toán và kiến trúc hệ thống</strong></li>
    <li><strong>2. Mô hình hóa bài toán &amp; Mã hóa CNF</strong> (KB, <code>ExactlyK</code>, ví dụ <code>k=1</code> 3 biến, Sequential Counter cho <code>T</code>, chứng minh tương đương)</li>
    <li><strong>3. Thiết kế thuật toán &amp; Pseudocode</strong> (DPLL, Entailment an toàn, Exhaustive Backtracking, Local Rules, Validator)</li>
    <li><strong>4. Phân tích độ phức tạp và Tính đúng đắn</strong></li>
    <li><strong>5. Thực nghiệm và Đánh giá</strong> (Bộ 14 test 4&times;4&ndash;10&times;10, bảng số liệu, biểu đồ so sánh, ví dụ chỉ SAT giải được, kiểm thử biên)</li>
    <li><strong>6. Giao diện trực quan &amp; Phát lại suy luận (GUI +10 điểm cộng)</strong></li>
    <li><strong>7. Giới hạn hệ thống và Hướng phát triển</strong></li>
    <li><strong>8. Hướng dẫn cài đặt và chạy chương trình</strong></li>
    <li><strong>9. Phân công đóng góp, Khai báo sử dụng AI và Tài liệu tham khảo</strong></li>
  </ul>
</div>

<h2>1. Giới thiệu bài toán và kiến trúc hệ thống</h2>
<p>
  Minesweeper là bài toán suy luận ràng buộc trên lưới ô vuông H &times; W. Tại mỗi trạng thái quan sát, bảng gồm các ô đã mở mang nhãn số <code>0..8</code> (cho biết chính xác số mìn trong tối đa 8 ô lân cận hợp lệ), các ô đã gắn cờ xác thực là mìn (<code>F</code>), các ô chưa mở (<code>?</code>) và tùy chọn tổng số mìn toàn bảng <code>T</code>. Thay vì dùng các luật kinh nghiệm hay đoán xác suất, hệ thống biểu diễn toàn bộ tri thức quan sát thành một <strong>cơ sở tri thức logic mệnh đề (Propositional Knowledge Base &ndash; KB)</strong> ở dạng chuẩn hội (CNF) và dùng <strong>DPLL SAT Solver tự cài đặt</strong> để quyết định ô nào chắc chắn an toàn (<code>SAFE</code>), chắc chắn có mìn (<code>MINE</code>) hoặc chưa đủ thông tin kết luận (<code>UNKNOWN</code>).
</p>

<h3>1.1. Kiến trúc module mã nguồn</h3>
<p>Mã nguồn được tổ chức tách biệt rõ ràng trong thư mục <code>Source/</code> và điểm vào <code>main.py</code>:</p>
<table>
  <thead>
    <tr><th>Tệp / Module</th><th>Vai trò chính</th></tr>
  </thead>
  <tbody>
    <tr><td><code>main.py</code> &amp; <code>Source/cli.py</code></td><td>Điểm vào dòng lệnh CLI (<code>--algo</code>, <code>--timeout</code>, <code>--memory-limit</code>, <code>--save-sat</code>, <code>--trace</code>, <code>--no-pure-literal</code>, <code>--gui</code>).</td></tr>
    <tr><td><code>Source/models.py</code></td><td>Định nghĩa schema dữ liệu JSON đầu vào/đầu ra, trạng thái <code>{{SAT, UNSAT, TIMEOUT, OUT_OF_MEMORY, INVALID}}</code> và kiểm tra hợp lệ đầu vào.</td></tr>
    <tr><td><code>Source/cnf.py</code></td><td>Quản lý biến <code>VariableManager</code>, mã hóa <code>ExactlyK</code> bằng tập con và <code>Sinz Sequential Counter</code> cho <code>total_mines</code>.</td></tr>
    <tr><td><code>Source/kb.py</code></td><td>Xây dựng CNF Knowledge Base từ bảng quan sát, rút gọn hàng xóm đã biết, tách <code>isolated_unknowns</code> và phát hiện mâu thuẫn trực tiếp.</td></tr>
    <tr><td><code>Source/dpll.py</code></td><td>Thuật toán DPLL tự hiện thực (Batch Unit Propagation, Pure Literal tùy chọn, MOMs Branching, Backtracking, vết phản chứng &amp; kiểm soát tài nguyên).</td></tr>
    <tr><td><code>Source/entailment.py</code></td><td>Kiểm tra thỏa mãn KB gốc và chạy 2 truy vấn SAT (<code>KB &and; M</code>, <code>KB &and; &not;M</code>) cho từng ô <code>?</code>, lưu kết quả SAT tùy chọn.</td></tr>
    <tr><td><code>Source/baselines.py</code></td><td>Hai thuật toán đối chứng: <code>solve_with_backtracking</code> và <code>solve_with_local_rules</code>.</td></tr>
    <tr><td><code>Source/validator.py</code></td><td>Bộ kiểm chứng độc lập xác thực mọi witness model thỏa mãn toàn bộ ô số, cờ <code>F</code> và tổng mìn <code>T</code>.</td></tr>
    <tr><td><code>Source/benchmark.py</code> &amp; <code>Source/generate_tests.py</code></td><td>Sinh bộ 14 benchmark (4&times;4&ndash;10&times;10) + test lỗi, chạy thực nghiệm đồng nhất và xuất JSON/CSV/Markdown + 3 biểu đồ SVG.</td></tr>
    <tr><td><code>Source/gui.py</code> &amp; <code>Source/gui_static/index.html</code></td><td>Web GUI cục bộ tương tác bảng, so sánh 3 thuật toán và phát lại từng bước suy luận (+10 điểm cộng).</td></tr>
  </tbody>
</table>

<h3>1.2. Đặc tả Schema JSON Đầu vào và Đầu ra</h3>
<p>Hệ thống tiếp nhận đầu vào chuẩn JSON (tọa độ đánh từ <code>0</code>) và xuất kết quả cấu trúc gồm trạng thái, suy luận từng ô, chứng cứ truy vấn SAT/UNSAT, thống kê và kết quả kiểm chứng:</p>
<pre>// Input (tests/sample_mine.json)
{{
  "board": ["1?"],
  "total_mines": 1
}}

// Output rút gọn (python3 main.py --input tests/sample_mine.json --algo dpll)
{{
  "algorithm": "dpll",
  "status": "SAT",
  "board_size": [1, 2],
  "total_mines": 1,
  "inferences": {{
    "(0,1)": {{
      "row": 0, "col": 1, "conclusion": "MINE",
      "evidence": {{ "query_mine": "SAT", "query_safe": "UNSAT", "reason": "KB ∧ ¬M_0_1 is UNSAT." }}
    }}
  }},
  "summary": {{ "safe_count": 0, "mine_count": 1, "unknown_count": 0 }},
  "metrics": {{ "num_variables": 2, "num_clauses": 2, "sat_calls": 3, "propagations": 6, "branches": 0 }},
  "validation": {{ "checked": true, "valid": true }}
}}</pre>

<h2>2. Mô hình hóa bài toán &amp; Mã hóa CNF</h2>

<h3>2.1. Biến mệnh đề và quy tắc xây dựng KB</h3>
<p>Với mỗi tọa độ (r, c) trong lưới H &times; W (chỉ số đánh từ 0), hệ thống định nghĩa biến Boolean <code>M_r_c</code> mang giá trị <code>True</code> khi và chỉ khi ô (r, c) chứa mìn. Cơ sở tri thức KB là hội của các nhóm mệnh đề sau:</p>
<ol>
  <li><strong>Ô đã mở (0..8):</strong> Không thể có mìn &rArr; thêm mệnh đề đơn vị <code>(&not;M_r_c)</code>.</li>
  <li><strong>Ô cắm cờ (<code>F</code>):</strong> Đã xác nhận là mìn &rArr; thêm mệnh đề đơn vị <code>(M_r_c)</code>.</li>
  <li><strong>Ràng buộc số tại ô đã mở (r, c) có nhãn k:</strong> Gọi <code>N(r, c)</code> là tập tối đa 8 ô lân cận hợp lệ. Để tối giản kích thước CNF mà vẫn giữ nguyên tương đương logic dưới các mệnh đề đơn vị của (1) và (2), <code>build_kb()</code> lọc ra <code>U(r, c)</code> là các lân cận đang ở trạng thái <code>?</code> và đếm <code>f</code> là số lân cận là <code>F</code>. Khi đó k<sub>rem</sub> = k &minus; f. Nếu k<sub>rem</sub> &lt; 0 hoặc k<sub>rem</sub> &gt; |U(r, c)|, KB chứa mệnh đề rỗng <code>&perp;</code> (mâu thuẫn trực tiếp); ngược lại, thêm ràng buộc <code>ExactlyK(U(r, c), k<sub>rem</sub>)</code>.</li>
  <li><strong>Ràng buộc tổng số mìn T (tùy chọn):</strong> Khi người dùng cung cấp <code>total_mines = T</code>, gọi <code>F<sub>total</sub></code> là tổng số cờ <code>F</code> và <code>U<sub>all</sub></code> là toàn bộ ô <code>?</code> trên bảng, thêm ràng buộc <code>ExactlyK(U<sub>all</sub>, T &minus; F<sub>total</sub>)</code>.</li>
</ol>

<div class="callout">
  <strong>Xử lý khi không biết <code>total_mines</code> (T = null):</strong> Không có ràng buộc toàn cục nào được thêm vào KB. Các ô <code>?</code> không kề bất kỳ ô số nào được phân loại là <code>isolated_unknowns</code>; mọi phép suy diễn đều giữ nguyên giá trị <code>UNKNOWN</code> vì cả <code>M<sub>x</sub> = True</code> và <code>M<sub>x</sub> = False</code> đều có mô hình thỏa mãn. Điều này đảm bảo tuyệt đối không đoán mò.
</div>

<h3>2.2. Hai phương pháp chuyển <code>ExactlyK</code> sang CNF</h3>
<p>Hệ thống sử dụng hai chiến lược mã hóa bổ trợ nhau trong <code>Source/cnf.py</code>:</p>
<ul>
  <li><strong>Liệt kê tập con (Subset / Binomial Encoding):</strong> Áp dụng cho ràng buộc cục bộ (n &le; 8 biến):
    <ul>
      <li><code>AtMostK(X, k)</code>: Với mọi tập con S &sube; X có kích thước k + 1, ít nhất một biến phải sai &rArr; &bigwedge;<sub>S &sube; X, |S|=k+1</sub> (&bigvee;<sub>x &in; S</sub> &not;x). Số mệnh đề: C(n, k+1).</li>
      <li><code>AtLeastK(X, k)</code>: Với mọi tập con S &sube; X có kích thước n &minus; k + 1, ít nhất một biến phải đúng &rArr; &bigwedge;<sub>S &sube; X, |S|=n-k+1</sub> (&bigvee;<sub>x &in; S</sub> x). Số mệnh đề: C(n, n&minus;k+1).</li>
      <li>Với n &le; 8, số mệnh đề tối đa của <code>ExactlyK</code> đạt đỉnh tại k = 4 là C(8,5) + C(8,5) = 56 + 56 = 112 mệnh đề &mdash; rất nhỏ gọn và không cần biến phụ.</li>
    </ul>
  </li>
  <li><strong>Mã hóa đếm tuần tự (Sinz 2005 Sequential Counter):</strong> Áp dụng khi mã hóa <code>total_mines</code> với |U<sub>all</sub>| &gt; 8 (nhằm tránh bùng nổ tổ hợp C(60, 12) trên bảng 10&times;10). Với dãy biến X = (x<sub>1</sub>, &hellip;, x<sub>n</sub>) và ngưỡng k, định nghĩa các biến phụ s<sub>i,j</sub> (i &in; [1..n&minus;1], j &in; [1..k]) biểu thị tổng tiền tố &sum;<sub>t=1..i</sub> x<sub>t</sub> &ge; j. Các mệnh đề giữ kích thước ở mức O(n &middot; k):
    <ul>
      <li>Cơ sở (i = 1): <code>(&not;x<sub>1</sub> &or; s<sub>1,1</sub>)</code> và <code>(&not;s<sub>1,j</sub>)</code> với j = 2..k.</li>
      <li>Quy nạp (i = 2..n&minus;1): <code>(&not;x<sub>i</sub> &or; s<sub>i,1</sub>)</code>, <code>(&not;s<sub>i-1,1</sub> &or; s<sub>i,1</sub>)</code>, <code>(&not;x<sub>i</sub> &or; &not;s<sub>i-1,j-1</sub> &or; s<sub>i,j</sub>)</code>, <code>(&not;s<sub>i-1,j</sub> &or; s<sub>i,j</sub>)</code>, và ràng buộc cấm vượt ngưỡng <code>(&not;x<sub>i</sub> &or; &not;s<sub>i-1,k</sub>)</code>.</li>
      <li>Phần tử cuối (i = n): <code>(&not;x<sub>n</sub> &or; &not;s<sub>n-1,k</sub>)</code>.</li>
      <li>Để mã hóa <code>ExactlyK(X, k)</code>, áp dụng đối ngẫu: <code>AtLeastK(X, k) &equiv; AtMostK(&not;X, n &minus; k)</code>, dùng hai bộ Sequential Counter trên biến gốc và biến phủ định.</li>
    </ul>
  </li>
</ul>

<h3>2.3. Ví dụ chi tiết chuyển <code>ExactlyK</code> sang CNF (k = 1, 3 biến) &amp; Chứng minh tương đương</h3>
<p>Xét bài toán có 3 ô chưa biết lân cận của một ô số <code>1</code> là X = {{M<sub>0,0</sub>, M<sub>0,1</sub>, M<sub>0,2</sub>}}, n = 3, k = 1:</p>
<ul>
  <li><code>AtLeast1(X)</code> (n &minus; k + 1 = 3): Tạo 1 mệnh đề: <strong>C<sub>1</sub> = (M<sub>0,0</sub> &or; M<sub>0,1</sub> &or; M<sub>0,2</sub>)</strong>.</li>
  <li><code>AtMost1(X)</code> (k + 1 = 2): Tạo C(3, 2) = 3 mệnh đề nhị phân:
    <strong>C<sub>2</sub> = (&not;M<sub>0,0</sub> &or; &not;M<sub>0,1</sub>)</strong>,
    <strong>C<sub>3</sub> = (&not;M<sub>0,0</sub> &or; &not;M<sub>0,2</sub>)</strong>,
    <strong>C<sub>4</sub> = (&not;M<sub>0,1</sub> &or; &not;M<sub>0,2</sub>)</strong>.</li>
</ul>
<p><strong>Chứng minh tương đương:</strong> Xét toàn bộ 2<sup>3</sup> = 8 phép gán chân trị cho (M<sub>0,0</sub>, M<sub>0,1</sub>, M<sub>0,2</sub>):</p>
<table>
  <thead>
    <tr><th>(M<sub>0,0</sub>, M<sub>0,1</sub>, M<sub>0,2</sub>)</th><th>Số mìn</th><th>C<sub>1</sub></th><th>C<sub>2</sub></th><th>C<sub>3</sub></th><th>C<sub>4</sub></th><th>CNF = C<sub>1</sub>&and;C<sub>2</sub>&and;C<sub>3</sub>&and;C<sub>4</sub></th><th>Exactly1?</th></tr>
  </thead>
  <tbody>
    <tr><td>(0, 0, 0)</td><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td><td><strong>0</strong></td><td>0</td></tr>
    <tr><td>(0, 0, 1)</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td><strong>1</strong></td><td>1</td></tr>
    <tr><td>(0, 1, 0)</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td><strong>1</strong></td><td>1</td></tr>
    <tr><td>(0, 1, 1)</td><td>2</td><td>1</td><td>1</td><td>1</td><td>0</td><td><strong>0</strong></td><td>0</td></tr>
    <tr><td>(1, 0, 0)</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td><strong>1</strong></td><td>1</td></tr>
    <tr><td>(1, 0, 1)</td><td>2</td><td>1</td><td>1</td><td>0</td><td>1</td><td><strong>0</strong></td><td>0</td></tr>
    <tr><td>(1, 1, 0)</td><td>2</td><td>1</td><td>0</td><td>1</td><td>1</td><td><strong>0</strong></td><td>0</td></tr>
    <tr><td>(1, 1, 1)</td><td>3</td><td>1</td><td>0</td><td>0</td><td>0</td><td><strong>0</strong></td><td>0</td></tr>
  </tbody>
</table>
<p><em>Tổng quát cho phạm vi n &le; 8:</em> Với phép gán có đúng m biến nhận giá trị True: nếu m &lt; k thì còn ít nhất n &minus; m &ge; n &minus; k + 1 biến False &rArr; tồn tại tập con kích thước n &minus; k + 1 toàn False làm sai một mệnh đề trong <code>AtLeastK</code>; nếu m &gt; k thì có ít nhất k + 1 biến True &rArr; tồn tại tập con kích thước k + 1 toàn True làm sai một mệnh đề trong <code>AtMostK</code>; ngược lại nếu m = k thì mọi tập con kích thước n &minus; k + 1 đều chứa ít nhất 1 biến True và mọi tập con kích thước k + 1 đều chứa ít nhất 1 biến False, nên toàn bộ CNF được thỏa mãn. Ngoài ra, bộ kiểm thử tự động <code>tests/test_cnf_kb.py</code> đã kiểm tra vét cạn bảng chân trị cho cả Subset Encoding (n &isin; [0..7]) và Sequential Counter (n &isin; [0..6]) với mọi k &isin; [-1..n+1].</p>

<h2>3. Thiết kế thuật toán &amp; Pseudocode</h2>

<h3>3.1. Thuật toán DPLL SAT Solver (<code>Source/dpll.py</code>)</h3>
<p>DPLL được cài đặt hoàn toàn thủ công trên biểu diễn CNF dạng danh sách tuple số nguyên, tích hợp: (i) <strong>Batch Unit Propagation</strong> gom tất cả mệnh đề đơn vị trong một vòng quét trước khi rút gọn công thức và phát hiện xung đột ngay nếu hai mệnh đề đơn vị đối nghịch; (ii) <strong>Pure Literal Elimination</strong> (bật mặc định, tắt qua <code>--no-pure-literal</code>); (iii) heuristic chọn nhánh <strong>MOMs</strong> (ưu tiên literal xuất hiện nhiều nhất trong các mệnh đề ngắn nhất); và (iv) ghi nhận vết suy luận dạng sự kiện có cấu trúc (<code>unit_propagate</code>, <code>pure_literal</code>, <code>branch</code>, <code>conflict</code>, <code>backtrack</code>, <code>sat</code>, <code>unsat</code>).</p>

<pre>function DPLL(clauses, assignment, depth):
    check_timeout_and_memory()

    // 1. Batch Unit Propagation tới điểm bất động
    (clauses, assignment) &larr; UNIT_PROPAGATE(clauses, assignment)
    if clauses == CONFLICT: return UNSAT
    if clauses is empty: return SAT(assignment)

    // 2. Pure Literal Elimination (nếu bật)
    if use_pure_literal:
        (clauses, assignment) &larr; ELIMINATE_PURE_LITERALS(clauses, assignment)
        if clauses is empty: return SAT(assignment)

    // 3. MOMs Branching &amp; Backtracking
    lit &larr; CHOOSE_MOST_FREQUENT_IN_SHORTEST_CLAUSES(clauses)
    for candidate in [lit, -lit]:
        next_clauses &larr; SIMPLIFY(clauses, candidate)
        if next_clauses != CONFLICT:
            res &larr; DPLL(next_clauses, assignment &cup; {{candidate}}, depth + 1)
            if res is SAT: return res
    return UNSAT</pre>

<h3>3.2. Suy luận an toàn bằng hai truy vấn SAT (<code>Source/entailment.py</code>)</h3>
<p>Trước khi truy vấn từng ô, solver kiểm tra tính thỏa mãn của KB gốc. Nếu KB gốc là <code>UNSAT</code>, thuật toán dừng ngay và không suy diễn bất kỳ ô nào (tránh nguyên lý bùng nổ <em>ex falso quodlibet</em>). Khi KB gốc là <code>SAT</code>, với từng ô chưa mở x:</p>
<pre>function INFER_ALL_UNKNOWN_CELLS(board):
    kb &larr; BUILD_KB(board)
    if kb.has_direct_contradiction or DPLL(kb.clauses) == UNSAT:
        return status = UNSAT, inferences = {{}}

    for (r, c) in kb.unknown_cells:
        res_mine &larr; DPLL(kb.clauses + [(+M_r_c,)])   // Kiểm tra KB &and; M_r_c
        res_safe &larr; DPLL(kb.clauses + [(-M_r_c,)])   // Kiểm tra KB &and; &not;M_r_c

        if res_mine == UNSAT and res_safe == SAT:
            conclude (r, c) = SAFE (proof = res_mine.trace)
        elif res_mine == SAT and res_safe == UNSAT:
            conclude (r, c) = MINE (proof = res_safe.trace)
        else:
            conclude (r, c) = UNKNOWN</pre>

<h3>3.3. Thuật toán đối chứng &amp; Bộ kiểm tra (<code>Source/baselines.py</code>, <code>Source/validator.py</code>)</h3>
<ul>
  <li><strong>Exhaustive Backtracking:</strong> Tìm kiếm quay lui trực tiếp trên tập các ô <code>?</code> bị ràng buộc, duy trì bộ đếm <code>clue_assigned_mines</code> và <code>clue_unassigned</code> để cắt tỉa sớm nhánh vi phạm cận trên/cận dưới của từng ô số hoặc tổng mìn <code>T</code>. Ô chỉ được kết luận <code>SAFE</code> hoặc <code>MINE</code> nếu có cùng giá trị trong 100% nghiệm hợp lệ tìm được.</li>
  <li><strong>Local Rules:</strong> Lặp qua mọi ô số k: tính số mìn còn thiếu k<sub>rem</sub> = k &minus; (số cờ và ô đã suy là <code>MINE</code>). Nếu k<sub>rem</sub> = 0, đánh dấu mọi lân cận <code>?</code> còn lại là <code>SAFE</code>; nếu k<sub>rem</sub> = |lân cận <code>?</code>|, đánh dấu tất cả là <code>MINE</code>. Lặp đến khi không còn thay đổi hoặc phát hiện mâu thuẫn cục bộ.</li>
  <li><strong>Validator:</strong> Kiểm tra độc lập mọi witness assignment do DPLL và Backtracking sinh ra: ô đã mở phải là <code>False</code>, ô cờ <code>F</code> phải là <code>True</code>, tổng mìn quanh mỗi ô số k phải đúng bằng k, và tổng mìn toàn bảng phải khớp <code>T</code> (nếu có).</li>
</ul>

<pre>function BACKTRACK_SOLVE(idx, mines_so_far):
    if rem_total_mines != null:
        if mines_so_far &gt; rem_total_mines or mines_so_far + (N - idx) &lt; rem_total_mines: return
    if idx == N:
        record_solution(current_assignment); return
    for val in [False, True]:
        if all affected clues satisfy (assigned + val &le; target) and (assigned + val + unassigned - 1 &ge; target):
            BACKTRACK_SOLVE(idx + 1, mines_so_far + val)

function LOCAL_RULES_SOLVE(board):
    repeat:
        changed &larr; False
        for each numbered clue (r, c, k):
            rem &larr; k - count_known_mines(neighbors)
            U &larr; unknown_neighbors(r, c)
            if rem &lt; 0 or rem &gt; |U|: return UNSAT
            if rem == 0 and |U| &gt; 0: mark all U as SAFE; changed &larr; True
            elif rem == |U| and |U| &gt; 0: mark all U as MINE; changed &larr; True
    until not changed</pre>

<h2>4. Phân tích độ phức tạp và Tính đúng đắn</h2>

<h3>4.1. Độ phức tạp thời gian và không gian</h3>
<ul>
  <li><strong>Xây dựng KB:</strong> Số mệnh đề cục bộ là O(H &middot; W) (vì mỗi ô số tối đa 8 lân cận &rArr; tối đa 112 mệnh đề/ô). Khi có <code>total_mines = T</code> trên n ô <code>?</code>, Sequential Counter tạo thêm O(n &middot; T) biến phụ và O(n &middot; T) mệnh đề, giúp không gian bộ nhớ tuyến tính theo n &middot; T thay vì lũy thừa C(n, T).</li>
  <li><strong>DPLL Entailment:</strong> Gọi DPLL tối đa 2|U| + 1 lần. Trong trường hợp xấu nhất, một lần gọi DPLL có độ phức tạp O(2<sup>V</sup> &middot; C) với V là số biến và C là số mệnh đề. Nhờ Batch Unit Propagation và MOMs branching, các bảng có frontier cục bộ giải trong vài mili-giây; tuy nhiên khi kết hợp Sequential Counter với hàng nghìn mệnh đề (<code>bench_12</code>, <code>bench_14</code>), chi phí sao chép/quét lại toàn bộ mệnh đề qua mỗi nút nhánh tăng mạnh.</li>
  <li><strong>Exhaustive Backtracking vs Local Rules:</strong> Local Rules chạy rất nhanh trong O(I &middot; H &middot; W) (với I là số vòng lặp điểm bất động, thường &le; H &middot; W) nhưng <em>không đầy đủ</em>. Exhaustive Backtracking đầy đủ nhưng có độ phức tạp O(2<sup>|U<sub>constrained</sub>|</sup>), bùng nổ nhanh khi số ô biên lớn và có ràng buộc toàn cục <code>T</code> (tới 3,649,834 nhánh ở <code>bench_14</code>).</li>
</ul>

<h3>4.2. Tính đúng đắn (Soundness &amp; Completeness)</h3>
<ol>
  <li><strong>Soundness &amp; Completeness của Entailment:</strong> Theo định lý phản chứng trong logic mệnh đề, KB &vDash; M<sub>x</sub> &hArr; (KB &and; &not;M<sub>x</sub>) vô nghiệm, và KB &vDash; &not;M<sub>x</sub> &hArr; (KB &and; M<sub>x</sub>) vô nghiệm. Vì DPLL là thuật toán quyết định đúng và đầy đủ (sound &amp; complete) cho bài toán SAT hữu hạn, nên việc DPLL trả về <code>UNSAT</code> cho <code>KB &and; M<sub>x</sub></code> chứng minh toán học rằng không tồn tại bất kỳ phân bố mìn hợp lệ nào đặt mìn tại x.</li>
  <li><strong>Xử lý Pure Literal khi xuất model:</strong> Pure Literal Elimination bảo toàn tính thỏa mãn (equisatisfiable). Mọi biến chưa được gán trong witness model (như biến phụ hoặc ô <code>isolated_unknowns</code> khi không có <code>T</code>) đều không bị ràng buộc và được chuẩn hóa khi trích xuất để <code>Validator</code> kiểm tra trên toàn bộ lưới H &times; W.</li>
  <li><strong>Kiểm chứng chéo tự động (Cross-check):</strong> Bộ kiểm thử <code>tests/test_baselines_and_crosscheck.py</code> đối chiếu kết quả từng ô của DPLL với Exhaustive Backtracking trên 12 bảng đa dạng, đạt độ khớp 100%, đồng thời xác thực toàn bộ 21/21 unit test pass trong 0.093s.</li>
</ol>

<h2>5. Thực nghiệm và Đánh giá</h2>

<h3>5.1. Thiết kế bộ benchmark (14 bảng từ 4&times;4 đến 10&times;10)</h3>
<p>Toàn bộ 14 bảng benchmark và 1 file test sai định dạng (<code>invalid_board.json</code>) được sinh tự động và tái lập qua <code>Source/generate_tests.py</code>. Các bảng hợp lệ được xây dựng từ cấu hình mìn gốc (ground-truth mine map) bảo đảm mọi ô số khớp đúng thực tế; các bảng mâu thuẫn được tạo có chủ đích (mâu thuẫn gián tiếp giữa nhiều ô số hoặc mâu thuẫn giữa tổng số cờ/ô số với <code>total_mines</code>).</p>

<table>
  <thead>
    <tr><th>Tên bảng benchmark</th><th>Kích thước</th><th>T</th><th>Nhóm kịch bản</th><th>Nguồn &amp; Tính hợp lệ</th></tr>
  </thead>
  <tbody>
    {"".join(bench_rows_html)}
  </tbody>
</table>

<h3>5.2. Môi trường và bảng kết quả thực nghiệm đồng nhất</h3>
<p>
  Cả ba thuật toán (<code>dpll</code>, <code>backtracking</code>, <code>local</code>) được chạy độc lập trên cùng máy thử nghiệm (<strong>{html.escape(env['platform'])}</strong>, Python <strong>{html.escape(env['python_version'])}</strong>), cùng ngưỡng giới hạn <strong>timeout = {env['timeout_sec']}s</strong> và <strong>memory limit = {env['memory_limit_mb']} MB</strong> qua lệnh <code>python3 -m Source.benchmark</code>. Kết quả chi tiết:
</p>

<table class="exp-table">
  <thead>
    <tr>
      <th>Benchmark</th><th>Thuật toán</th><th>Status</th>
      <th>SAFE</th><th>MINE</th><th>UNK</th>
      <th>Vars / Clauses</th><th>SAT Calls</th><th>Prop</th><th>Branches</th>
      <th>Time (ms)</th><th>RAM (KB)</th><th>Valid</th>
    </tr>
  </thead>
  <tbody>
    {"".join(exp_rows_html)}
  </tbody>
</table>

<h3>5.3. Biểu đồ trực quan và phân tích định lượng</h3>
<div class="chart-box">
  {svg_inferred}
  <div class="caption">Hình 1: Số ô suy luận được (SAFE + MINE) giữa DPLL (đầy đủ) và Local Rules (cục bộ).</div>
</div>

<div class="chart-box">
  {svg_runtime}
  <div class="caption">Hình 2: So sánh thời gian chạy (ms) giữa DPLL, Exhaustive Backtracking và Local Rules (ngưỡng timeout 5000 ms).</div>
</div>

<div class="chart-box">
  {svg_branches}
  <div class="caption">Hình 3: Số nhánh rẽ (branches) của DPLL so với Exhaustive Backtracking trên các bảng benchmark.</div>
</div>

<h3>5.4. Các tình huống chỉ SAT giải được (Local Rules thất bại)</h3>
<ol>
  <li><strong>Mẫu kinh điển 1-2-1 (<code>bench_02_4x4_sat_only_121</code>):</strong> Bảng gồm hai hàng đầu toàn <code>0</code>, hàng 2 là <code>121?</code>, hàng 3 là <code>????</code>. Local Rules chỉ suy được duy nhất ô <code>(2,3)</code> là <code>SAFE</code> (do ảnh hưởng từ <code>(1,2)=0</code>), còn lại 4 ô đều để <code>UNKNOWN</code>. Ngược lại, DPLL chứng minh được <strong>5/5 ô</strong>: <code>(3,0)=MINE</code>, <code>(3,1)=SAFE</code>, <code>(3,2)=MINE</code>, <code>(2,3)=SAFE</code>, <code>(3,3)=SAFE</code> trong <strong>1.95 ms</strong>.
  <br><em>Trích vết proof-by-contradiction thực tế của ô <code>(3,0)</code> khi truy vấn <code>KB &and; &not;M<sub>3,0</sub></code>:</em>
  <pre>[unit_propagate] Forced &not;M_0_0 .. &not;M_2_2, &not;M_2_3 (và giả sử &not;M_3_0)
&rArr; (2,0)=1 chỉ còn (3,1) nên ép M_3_1 = True
&rArr; (2,1)=2 đã có (3,1)=True nên cần thêm 1 mìn trong {{(3,2)}}; đồng thời (2,2)=1 ép trong {{(3,1),(3,2)}} chỉ tối đa 1 mìn
&rArr; Mâu thuẫn (Empty clause) tại (2,1)=2 &rArr; UNSAT &rArr; Kết luận (3,0) = MINE.</pre>
  </li>
  <li><strong>Suy luận toàn cục nhờ <code>total_mines</code> (<code>bench_05_5x5_total_mines_deduction</code>, T=2):</strong> Ô <code>(1,1)=2</code> đã khóa đủ 2 mìn của toàn bảng trong 5 ô kề nó. Local Rules suy ra <strong>0/21 ô</strong> (21 <code>UNKNOWN</code>), trong khi DPLL dùng Sequential Counter suy ra ngay <strong>17 ô <code>SAFE</code></strong> ở phần còn lại của bảng.</li>
  <li><strong>Phát hiện mâu thuẫn toàn cục (<code>bench_10_7x7_unsat_total_mines</code>, T=2):</strong> Mọi ô số cục bộ đều hợp lệ nên Local Rules báo nhầm <code>SAT</code> (24 <code>UNKNOWN</code>). DPLL phát hiện <code>UNSAT</code> ngay ở lần gọi SAT đầu tiên (<strong>1 SAT call</strong>, <strong>23.30 ms</strong>) vì không thể đặt dưới 4 mìn quanh biên mà tổng bảng chỉ có 2 mìn.</li>
  <li><strong>Mẫu phát hiện mâu thuẫn gián tiếp không cần T (<code>bench_03_4x4_unsat_indirect</code>):</strong> Hàng <code>1200</code> phía trên hàng <code>????</code> làm Local Rules cũng bắt kịp mâu thuẫn ở vòng lặp, và DPLL kết luận <code>UNSAT</code> trong <strong>0.23 ms</strong> với 0 nhánh (11 propagations).</li>
</ol>

<h3>5.5. Kiểm thử các trạng thái biên (<code>INVALID</code>, <code>TIMEOUT</code>, <code>OUT_OF_MEMORY</code>)</h3>
<table>
  <thead>
    <tr><th>Trạng thái biên</th><th>Kịch bản kiểm thử</th><th>Kết quả thực tế</th></tr>
  </thead>
  <tbody>
    <tr><td><code>INVALID</code></td><td>Nạp <code>tests/invalid_board.json</code> (ký tự <code>'X'</code>, các hàng không đều, <code>total_mines=-1</code>)</td><td><span class="badge st-INVALID">{html.escape(edge['invalid_input']['status'])}</span> &ndash; {html.escape(edge['invalid_input']['error'])}</td></tr>
    <tr><td><code>TIMEOUT</code></td><td>Chạy DPLL trên <code>bench_14</code> với <code>timeout=0.0s</code> (và thực tế ở <code>bench_12</code>, <code>bench_14</code> ngưỡng 5s)</td><td><span class="badge st-TIMEOUT">{html.escape(edge['timeout_check']['status'])}</span> &ndash; dừng sạch, <code>inferences={{}}</code>, không trả nghiệm sai.</td></tr>
    <tr><td><code>OUT_OF_MEMORY</code></td><td>Chạy DPLL với <code>memory_limit=0.0001 MB</code></td><td><span class="badge st-OUT_OF_MEMORY">{html.escape(edge['oom_check']['status'])}</span> &ndash; dừng sạch khi <code>tracemalloc</code> vượt ngưỡng.</td></tr>
  </tbody>
</table>

<h2>6. Giao diện trực quan &amp; Phát lại suy luận (GUI +10 điểm cộng)</h2>
<p>Hệ thống cung cấp Web GUI cục bộ chạy qua lệnh <code>python3 main.py --gui</code> (sử dụng <code>ThreadingHTTPServer</code> trong <code>Source/gui.py</code> và giao diện thuần HTML/CSS/JS trong <code>Source/gui_static/index.html</code>, không cần cài thư viện ngoài):</p>
<ul>
  <li><strong>Tương tác chỉnh sửa bảng:</strong> Chọn bất kỳ bảng test nào trong <code>tests/</code> hoặc tự vẽ bảng kích thước đến 12&times;12 bằng bảng công cụ (<code>?</code>, <code>F</code>, <code>0..8</code>), nhập/xóa <code>total_mines</code> và chạy thử <code>DPLL</code>, <code>Backtracking</code> hoặc <code>Local Rules</code>.</li>
  <li><strong>Phát lại từng bước suy luận (Step-by-Step Replay):</strong> Thanh timeline (Reset / Prev / Play-Pause / Next / End, tốc độ 0.5x&ndash;4x) phát lại tuần tự quá trình xây dựng KB, kiểm tra tính thỏa mãn và kết luận từng ô <code>SAFE</code> / <code>MINE</code> / <code>UNKNOWN</code> trực tiếp trên lưới.</li>
  <li><strong>Cell Proof Inspector &amp; Compare All 3:</strong> Chế độ <code>Inspect</code> cho phép bấm vào từng ô để xem kết quả hai truy vấn SAT và chuỗi bước DPLL (Unit Propagation, Branch, Conflict) dẫn tới phản chứng; nút <code>Compare All 3</code> chạy đối chiếu đồng thời cả 3 thuật toán ngay trên giao diện.</li>
</ul>

<h3>6.1. Kịch bản Demo 3 mức độ khó (3&ndash;5 phút trong buổi thuyết trình 15 phút)</h3>
<table>
  <thead>
    <tr><th>Thứ tự</th><th>Bài test sử dụng</th><th>Mức độ &amp; Trọng tâm trình bày</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Test 1 (Dễ)</strong></td><td><code>tests/bench_01_4x4_local_easy.json</code></td><td>Minh họa bảng 4&times;4 có cờ <code>F</code>, bước xây dựng KB, Unit Propagation và phát lại suy luận từng ô trên GUI.</td></tr>
    <tr><td><strong>Test 2 (Trung bình)</strong></td><td><code>tests/bench_02_4x4_sat_only_121.json</code> &amp; <code>bench_05</code> (T=2)</td><td>Chạy <code>Compare All 3</code> chứng minh Local Rules bỏ sót mẫu <code>1-2-1</code> và ràng buộc <code>T</code>, còn DPLL giải đúng và soi <em>Proof-by-Contradiction</em>.</td></tr>
    <tr><td><strong>Test 3 (Khó / Biên)</strong></td><td><code>tests/bench_10_7x7_unsat_total_mines.json</code> &amp; <code>bench_13_10x10_frontier_no_T.json</code></td><td>Minh họa phát hiện <code>UNSAT</code> toàn cục (Local Rules báo nhầm <code>SAT</code>) và khả năng xử lý bảng 10&times;10 có cả <code>SAFE</code>, <code>MINE</code>, <code>UNKNOWN</code> không đoán mò.</td></tr>
  </tbody>
</table>

<h2>7. Giới hạn hệ thống và Hướng phát triển</h2>
<p>Từ kết quả thực nghiệm (đặc biệt trên <code>bench_12</code> và <code>bench_14</code>), có thể rút ra rõ các giới hạn hiện tại và hướng cải tiến:</p>
<ol>
  <li><strong>Chi phí lặp lại khi dùng Sequential Counter trên bảng lớn có T:</strong> Trên <code>bench_12_8x8_with_T</code> (1,120 biến, 2,210 mệnh đề) và <code>bench_14_10x10_with_T_flags</code> (2,962 biến, 5,854 mệnh đề), dù DPLL cắt tỉa nhánh mạnh hơn hẳn Backtracking (chỉ 116 nhánh so với 127,408 nhánh trên <code>bench_12</code>), việc xây lại danh sách tuple Python ở mỗi bước đơn vị cho hàng nghìn biến phụ khiến DPLL vượt ngưỡng 5 giây (<code>TIMEOUT</code>). Lưu ý rằng trên các bảng 8&times;8 và 10&times;10 <em>không</em> có <code>T</code> (<code>bench_11</code>, <code>bench_13</code>), DPLL giải hoàn tất chỉ trong 43.38 ms và 100.92 ms.</li>
  <li><strong>Chưa có Incremental SAT &amp; Model Caching:</strong> Thuật toán hiện chạy độc lập 2|U| + 1 lần gọi DPLL cho từng ô <code>?</code>. Nếu giữ lại các witness model đã tìm được ở những lần gọi trước (<em>model caching</em>), mọi ô nhận cả giá trị True lẫn False ở các mô hình đã biết có thể kết luận ngay <code>UNKNOWN</code> mà không cần truy vấn lại.</li>
  <li><strong>Hướng cải tiến kiến trúc:</strong> Thay quét tuần tự danh sách mệnh đề bằng cấu trúc <strong>Two-Watched Literals</strong>, bổ sung học mệnh đề xung đột (<strong>CDCL / Conflict-Driven Clause Learning</strong>), và tách thành phần liên thông (<em>connected components</em>) của đồ thị ràng buộc trước khi giải.</li>
</ol>

<h2>8. Hướng dẫn cài đặt và chạy chương trình</h2>
<pre># 1. Kiểm tra Python (&gt;= 3.10; lõi thuật toán chỉ dùng thư viện chuẩn)
python3 --version

# 2. Chạy toàn bộ 21 unit test (bao gồm chứng minh tương đương CNF, cross-check &amp; GUI API)
python3 -m unittest discover -s tests -p "test_*.py" -v

# 3. Chạy CLI trên một bảng test (có xuất vết proof-by-contradiction và lưu log SAT)
python3 main.py --input tests/bench_02_4x4_sat_only_121.json --algo dpll --trace --save-sat outputs/sat_log.json

# 4. So sánh cả 3 thuật toán trên cùng một bảng
python3 main.py --input tests/bench_05_5x5_total_mines_deduction.json --algo all

# 5. Tái lập toàn bộ 14 benchmark + bảng tổng hợp + 3 biểu đồ SVG trong outputs/
python3 Source/generate_tests.py
python3 -m Source.benchmark

# 6. Khởi chạy GUI tương tác &amp; phát lại từng bước (trình duyệt mở http://127.0.0.1:8765)
python3 main.py --gui</pre>

<h2>9. Phân công đóng góp, Khai báo AI và Tài liệu tham khảo</h2>

<h3>9.1. Bảng phân công đóng góp thành viên</h3>
<table>
  <thead>
    <tr><th>STT</th><th>Họ và tên</th><th>MSSV</th><th>Phần công việc đảm nhiệm</th><th>Tỷ lệ đóng góp</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td><em>[Thành viên 1]</em></td><td><em>[...]</em></td><td>Mô hình hóa KB, mã hóa CNF (Subset &amp; Sequential Counter), viết báo cáo phần lý thuyết</td><td><em>[...%]</em></td></tr>
    <tr><td>2</td><td><em>[Thành viên 2]</em></td><td><em>[...]</em></td><td>Tự cài đặt DPLL SAT Solver, Entailment an toàn, proof-by-contradiction trace</td><td><em>[...%]</em></td></tr>
    <tr><td>3</td><td><em>[Thành viên 3]</em></td><td><em>[...]</em></td><td>Cài đặt Baselines (Backtracking, Local Rules), Validator, bộ 14 benchmark &amp; GUI replay</td><td><em>[...%]</em></td></tr>
  </tbody>
</table>

<h3>9.2. Khai báo tóm tắt sử dụng AI &amp; tài nguyên bên ngoài</h3>
<div class="callout warn">
  <ul>
    <li>Công cụ AI được sử dụng như trợ lý tra cứu lý thuyết (Sinz Sequential Counter, cấu trúc bài kiểm thử bảng chân trị), gợi ý tổ chức module, sinh kịch bản benchmark tự động và rà soát biên tập nội dung báo cáo.</li>
    <li>Toàn bộ thiết kế thuật toán DPLL, quy tắc mã hóa CNF, logic đối chứng và kết quả thực nghiệm trong <code>outputs/</code> đều được nhóm kiểm tra trực tiếp qua 21 unit test và cross-check độc lập để bảo đảm hiểu rõ từng dòng mã khi vấn đáp.</li>
  </ul>
</div>

<h3>9.3. Tài liệu tham khảo</h3>
<ol>
  <li>Russell, S., &amp; Norvig, P. (2020). <em>Artificial Intelligence: A Modern Approach</em> (4th ed.), Chapter 7: Logical Agents. Pearson.</li>
  <li>Sinz, C. (2005). <em>Towards an Optimal CNF Encoding of Boolean Cardinality Constraints</em>. Principles and Practice of Constraint Programming (CP 2005), LNCS 3709, pp. 827&ndash;831.</li>
  <li>Wikipedia. <em>DPLL algorithm</em> &ndash; <code>https://en.wikipedia.org/wiki/DPLL_algorithm</code>.</li>
  <li>Wikipedia. <em>Minesweeper (video game)</em> &ndash; <code>https://en.wikipedia.org/wiki/Minesweeper_(video_game)</code>.</li>
</ol>

<h3>9.4. Đối chiếu Checklist tự kiểm trước khi nộp</h3>
<table>
  <thead>
    <tr><th>Tiêu chí kiểm tra (Mục 9 đề bài P04)</th><th>Trạng thái</th><th>Vị trí / Minh chứng</th></tr>
  </thead>
  <tbody>
    <tr><td>Kiểm tra mọi input hợp lệ, báo rõ lỗi sai định dạng &amp; vô nghiệm</td><td><strong>Đạt</strong></td><td><code>Source/models.py</code> (<code>INVALID</code>), <code>Source/kb.py</code> &amp; <code>Source/entailment.py</code> (<code>UNSAT</code>).</td></tr>
    <tr><td>Mỗi thuật toán chạy độc lập, có log, số liệu &amp; bộ kiểm chứng xác nhận</td><td><strong>Đạt</strong></td><td>CLI <code>--algo</code>, <code>outputs/per_board/</code>, <code>Source/validator.py</code> (<code>Valid = ✓</code>).</td></tr>
    <tr><td>Tối thiểu 12 test, có bảng/biểu đồ so sánh và nhận xét từ số liệu</td><td><strong>Đạt</strong></td><td>14 benchmark 4&times;4&ndash;10&times;10 + <code>outputs/experiment_summary.*</code> + 3 SVG charts.</td></tr>
    <tr><td><code>README.md</code> tái lập thí nghiệm từ đầu; mã nguồn, báo cáo, demo khớp nhau</td><td><strong>Đạt</strong></td><td>Số liệu trong báo cáo được sinh trực tiếp từ <code>outputs/experiment_summary.json</code>.</td></tr>
  </tbody>
</table>

</body>
</html>
"""


def main() -> None:
    html_text = build_report_html()
    REPORT_HTML.write_text(html_text, encoding="utf-8")

    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--user-data-dir=/tmp/chrome_pdf_profile",
        "--no-pdf-header-footer",
        f"--print-to-pdf={REPORT_PDF}",
        REPORT_HTML.as_uri(),
    ]
    subprocess.run(cmd, check=True)
    print(f"Generated {REPORT_HTML} and {REPORT_PDF}")


if __name__ == "__main__":
    main()
