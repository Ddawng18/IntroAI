"""Đối chiếu chéo: code ↔ outputs ↔ Report.pdf ↔ README ↔ nhật ký.

Khác với ``check_submission.py`` (kiểm cấu trúc và sự tồn tại), công cụ này kiểm
**giá trị**: mỗi con số trong báo cáo/README/nhật ký phải khớp số liệu sinh ra từ
mã nguồn, và mỗi khẳng định về thuật toán phải khớp hằng số trong code.

Chạy: ``python tools/check_consistency.py`` (exit code 1 nếu có FAIL).
"""

from __future__ import annotations

import csv
import importlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

RESULTS: list[tuple[bool, str, str]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append((bool(ok), name, detail))


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def vn(value: int | float) -> str:
    """Số kiểu Việt Nam: 8 522 ; 6,0."""
    if isinstance(value, int):
        return f"{value:,}".replace(",", " ")
    text = f"{value:,.2f}".replace(",", " ").replace(".", ",")
    return text


def fnum(value: float, digits: int = 1) -> str:
    """Số thập phân kiểu Việt Nam: 6,0."""
    return f"{value:.{digits}f}".replace(".", ",")


def report_text() -> str:
    from docx import Document

    doc = Document(str(ROOT / "Report.docx"))
    chunks = [p.text for p in doc.paragraphs]
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                chunks.extend(p.text for p in cell.paragraphs)
    return re.sub(r"\s+", " ", "\n".join(chunks))


def docx_tables() -> list[list[list[str]]]:
    from docx import Document

    doc = Document(str(ROOT / "Report.docx"))
    out = []
    for table in doc.tables:
        out.append([[cell.text.strip() for cell in row.cells] for row in table.rows])
    return out


def csv_rows() -> list[dict]:
    with (ROOT / "outputs" / "results.csv").open(encoding="utf-8") as fh:
        return [row for row in csv.DictReader(fh) if row["method"] == "dpll_T"]


def board_ids() -> list[str]:
    return sorted(p.stem for p in (ROOT / "tests" / "boards").glob("*.json"))


def main() -> int:
    rows = csv_rows()
    text = report_text()
    readme = read(ROOT / "README.md")
    log = read(ROOT / "NHAT_KY_THUC_HIEN.md")

    concluded = sum(int(r["safe"]) + int(r["mine"]) for r in rows)
    unknown = sum(int(r["unknown"]) for r in rows)
    calls = sum(int(r["sat_calls"]) for r in rows)
    models = sum(int(r.get("models_checked") or 0) for r in rows)
    invalid = sum(int(r.get("models_invalid") or 0) for r in rows)
    clauses = sum(int(r["kb_clauses"]) for r in rows)
    aux = sum(int(r["aux_vars"]) for r in rows)
    times = [float(r["time_ms"]) for r in rows]
    ram = max(float(r["peak_ram_mb"]) for r in rows)
    med = sorted(times)[len(times) // 2 - 1: len(times) // 2 + 1]
    median = sum(med) / 2
    statuses = {r["board"]: r["status"] for r in rows}
    unsat = [b for b, s in statuses.items() if s == "UNSAT"]
    sat_calls_sum = sum(1 + int(r["unknown"]) for r in rows if r["status"] == "SAT")

    # ---------------- A. Số liệu trong báo cáo khớp results.csv
    for label, value in (("ô kết luận", concluded), ("ô chưa mở", unknown),
                         ("truy vấn SAT", calls), ("model kiểm", models),
                         ("mệnh đề", clauses), ("biến phụ", aux)):
        check(f"Report nêu đúng {label}", vn(value) in text, vn(value))
    check("Report nêu 0 model sai", str(invalid) == "0" and "0 sai" in text, str(invalid))
    check("Report nêu trung vị thời gian", fnum(median, 1) in text, fnum(median, 1))

    # ---------------- B. Đẳng thức SAT calls = Σ(1+|U|) + số bàn UNSAT
    check("Đẳng thức SAT calls trong code", sat_calls_sum + len(unsat) == calls,
          f"{sat_calls_sum} + {len(unsat)} = {calls}")
    check("Report nêu cả hai thành phần đẳng thức",
          vn(sat_calls_sum) in text and str(len(unsat)) in text,
          f"{vn(sat_calls_sum)} / {len(unsat)}")

    # ---------------- C. Bảng A2 khớp CSV từng dòng
    a2 = next((t for t in docx_tables()
               if t and t[0] == ["Bàn", "Ô chưa mở", "Số biến", "Số mệnh đề",
                                 "Biến phụ"]), None)
    if a2 is None:
        check("Có bảng A2 trong Report", False, "không tìm thấy")
    else:
        body = {r[0]: r for r in a2[1:] if r and r[0].startswith("b")}
        bad = []
        for r in rows:
            bid = r["board"][:3]
            row = body.get(bid)
            if row is None:
                bad.append(f"{bid} thiếu")
                continue
            expect = [r["unknown"], r["kb_vars"], r["kb_clauses"], r["aux_vars"]]
            got = [c.replace(" ", "").replace(".", "") for c in row[1:5]]
            if got != expect:
                bad.append(f"{bid}: {got} != {expect}")
        check("Bảng A2 khớp results.csv (16 dòng)", not bad, "; ".join(bad[:3]))

    # ---------------- D. Bảng A1 khớp danh mục bàn
    a1 = next((t for t in docx_tables()
               if t and t[0][:2] == ["ID", "Tệp"]), None)
    if a1 is None:
        check("Có bảng A1 trong Report", False, "không tìm thấy")
    else:
        ids = [r[0] for r in a1[1:] if r]
        files = [r[1] for r in a1[1:] if r]
        expect_ids = [b[:3] for b in board_ids()]
        check("Bảng A1 đúng 16 bàn", ids == expect_ids, f"{len(ids)} dòng")
        check("Bảng A1 đúng tên tệp", files == board_ids(), files[:2])

    # ---------------- E. Bảng ablation khớp outputs/ablation.md
    abl = read(ROOT / "outputs" / "ablation.md")
    table4 = next((t for t in docx_tables()
                   if t and t[0] and t[0][0].startswith("Cấu hình")), None)
    if table4 is None:
        check("Có bảng ablation trong Report", False, "không tìm thấy")
    else:
        def cells(line: str) -> list[int]:
            return [int(x.replace(".", "").replace(",", ""))
                    for x in re.findall(r"\| *([\d.,]+) *", line)
                    if re.fullmatch(r"[\d.,]+", x.strip())]

        abl_rows = [cells(l) for l in abl.splitlines() if l.startswith("| ")][1:]
        rep_rows = [[int(c.replace(" ", "").replace(".", "")) for c in row[1:6]]
                    for row in table4[1:]]
        # ablation.md: [ô, calls, branches, propagations, time] ; report: [ô, calls, branches, prop, time]
        ok = len(abl_rows) == len(rep_rows) and all(
            a[:4] == b[:4] for a, b in zip(abl_rows, rep_rows))
        check("Bảng ablation khớp outputs/ablation.md", ok,
              f"{len(abl_rows)} vs {len(rep_rows)}")

    # ---------------- F. Hằng số thuật toán trong code khớp báo cáo
    from Source import cnf as cnf_mod
    from Source import board as board_mod

    limit = getattr(cnf_mod, "SMALL_LIMIT", 8)
    check("Code: ngưỡng liệt kê tập con = 8", limit == 8, str(limit))
    check("Report nêu ngưỡng |N| ≤ 8", "≤ 8" in text, "≤ 8")

    demo = cnf_mod.CNF()
    demo.reserve_vars(3)
    cnf_mod.add_exactly_k_subsets(demo, [1, 2, 3], 1)
    check("Report: ví dụ tập con 4 mệnh đề, 0 biến phụ",
          len(demo.clauses) == 4 and demo.num_vars - 3 == 0,
          f"{len(demo.clauses)}/{demo.num_vars - 3}")
    demo = cnf_mod.CNF()
    demo.reserve_vars(3)
    cnf_mod.add_exactly_k_sequential(demo, [1, 2, 3], 1)
    check("Report: ví dụ bộ đếm 13 mệnh đề, 6 biến phụ",
          len(demo.clauses) == 13 and demo.num_vars - 3 == 6,
          f"{len(demo.clauses)}/{demo.num_vars - 3}")

    ok_sinz = ok_aux = True
    for n in range(2, 9):
        for k in range(1, n):
            probe = cnf_mod.CNF()
            probe.reserve_vars(n)
            cnf_mod._at_most_k_sequential(probe, list(range(1, n + 1)), k)
            ok_sinz &= len(probe.clauses) == 2 * n * k + n - 3 * k - 1
            ok_aux &= probe.num_vars - n == (n - 1) * k
    check("Code: Sinz 2nk+n−3k−1 mệnh đề", ok_sinz, "n ≤ 8")
    check("Code: Sinz (n−1)k biến phụ", ok_aux, "n ≤ 8")
    check("Report nêu công thức Sinz", "2nk + n − 3k − 1" in text, "")
    check("Report nêu (n−1)·n biến phụ cho exactly-k", "(n−1)·n" in text, "")

    for n in (9, 12, 20):
        probe = cnf_mod.CNF()
        probe.reserve_vars(n)
        cnf_mod.add_exactly_k_sequential(probe, list(range(1, n + 1)), 3)
        check(f"Code: exactly-k aux = n(n−1) với n={n}",
              probe.num_vars - n == n * (n - 1), str(probe.num_vars - n))

    # ---------------- G. GUI: nhãn hiển thị khớp mô tả trong báo cáo
    gui_src = read(ROOT / "Source" / "gui.py")
    for label in ("Hai truy vấn/ô", "Dùng tổng mìn T", "Hiện bàn thật",
                  "Model kiểm", "Model sai", "Chứng cứ"):
        check(f"GUI có nhãn “{label}”", label in gui_src, "")
        in_report = label in text or label.replace("/ô", "") in text
        check(f"Report mô tả nhãn “{label}”", in_report, "")

    # ---------------- H. CLI: mọi lệnh/tuỳ chọn nêu trong tài liệu đều tồn tại
    cli_src = read(ROOT / "Source" / "cli.py")
    for command in ("solve", "batch", "compare", "demo", "gui", "selftest"):
        check(f"CLI có lệnh “{command}”", f'"{command}"' in cli_src or
              f"'{command}'" in cli_src, "")
    for flag in ("--no-total", "--two-pass", "--witness", "--trace",
                 "--trace-limit", "--heuristic", "--no-pure", "--encoding",
                 "--budget", "--output", "--input", "--dir"):
        check(f"CLI có tuỳ chọn {flag}", flag in cli_src, "")

    # ---------------- I. README / nhật ký khớp số liệu
    for label, value in (("ô kết luận", concluded), ("truy vấn", calls),
                         ("model", models), ("bàn", len(rows))):
        token = vn(value)
        check(f"README nêu đúng {label}", token in readme, token)
    check("Nhật ký nêu 105 kiểm thử", "105 kiểm thử" in log, "")
    check("Nhật ký nêu đúng mệnh đề b16", vn(8522) in log, vn(8522))
    check("Nhật ký nêu đúng tổng mệnh đề", vn(clauses) in log, vn(clauses))

    # ---------------- I2. Thời gian / RAM khớp giữa báo cáo – README – nhật ký
    med_s = fnum(median, 1)
    max_s = fnum(max(times) / 1000, 1)
    ram_s = fnum(ram, 1)
    check("Report nêu đúng thời gian cực đại", max_s in text, max_s)
    check("Report nêu đúng RAM đỉnh", ram_s in text, ram_s)
    check("Nhật ký nêu đúng trung vị/cực đại/RAM",
          med_s in log and max_s in log and ram_s in log,
          f"{med_s} / {max_s} / {ram_s}")
    check("README nêu đúng cực đại/RAM", max_s in readme and ram_s in readme,
          f"{max_s} / {ram_s}")

    # ---------------- I3. Mọi hình nêu trong báo cáo đều có tệp
    for name in ("fig1_thoi_gian.png", "fig3_dpll_vs_local.png",
                 "fig4_ablation.png", "gui_ket_qua.png", "gui_ban_that.png",
                 "gui_ban_goc.png"):
        check(f"Có tệp hình {name}",
              (ROOT / "outputs" / "figures" / name).exists(), "")

    # ---------------- I4. summary.md khớp CSV
    summary = read(ROOT / "outputs" / "summary.md")
    check("summary.md nêu đúng ô kết luận", vn(concluded) in summary, vn(concluded))
    check("summary.md nêu đúng tổng tru vấn", vn(calls) in summary, vn(calls))

    # ---------------- J. Định dạng số trong báo cáo: không trộn dấu thập phân
    bad_dec = re.findall(r"\b\d+\.\d+\s*(?:ms|s|MB|giây)\b", text)
    check("Report dùng dấu phẩy thập phân (không lẫn dấu chấm)", not bad_dec,
          "; ".join(bad_dec[:4]))
    check("Report dùng dấu cách phân tách nghìn", "19647" not in text and
          "4260 mệnh" not in text, "")

    # ---------------- in kết quả
    width = max(len(name) for _, name, _ in RESULTS) + 2
    fails = 0
    for ok, name, detail in RESULTS:
        mark = "PASS" if ok else "FAIL"
        if not ok:
            fails += 1
        print(f"[{mark}] {name:<{width}} {detail}")
    print()
    print(f"{len(RESULTS) - fails} PASS, {fails} FAIL")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
