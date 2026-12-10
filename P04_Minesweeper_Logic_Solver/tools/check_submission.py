"""Tự kiểm tra bộ nộp bài: cấu trúc, số liệu, báo cáo, ZIP có khớp nhau không.

    python tools/check_submission.py

In bảng PASS/WARN/FAIL cho từng mục của checklist trong đề P04 và trả mã lỗi 1
nếu có mục FAIL. Dùng trước khi nộp để chắc chắn mã nguồn, outputs, báo cáo và
README không lệch nhau.
"""

from __future__ import annotations

import csv
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from Source.console import setup_console            # noqa: E402

setup_console()

RESULTS: list[tuple[str, str, str]] = []            # (mức, tên, chi tiết)
FAILS = 0


def check(name: str, ok: bool, detail: str = "", warn: bool = False) -> None:
    global FAILS
    if ok:
        RESULTS.append(("PASS", name, detail))
    elif warn:
        RESULTS.append(("WARN", name, detail))
    else:
        RESULTS.append(("FAIL", name, detail))
        FAILS += 1


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def load_results() -> list[dict]:
    path = ROOT / "outputs" / "results.csv"
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


# --------------------------------------------------------------- 1. cấu trúc
def check_structure() -> None:
    required = ["Source", "tests", "tests/boards", "outputs", "main.py",
                "README.md", "requirements.txt", "Report.pdf", "Report.docx",
                "gui.py", "DEMO.md"]
    missing = [item for item in required if not (ROOT / item).exists()]
    check("Cấu trúc nộp bài", not missing,
          "thiếu: " + ", ".join(missing) if missing else
          "Source/, tests/, outputs/, main.py, README.md, requirements.txt, "
          "Report.pdf, Report.docx")

    zips = list(ROOT.glob("*.zip"))
    check("ZIP nộp bài", len(zips) == 1,
          zips[0].name if zips else
          "bỏ qua: đang chạy trong bản giải nén (ZIP không chứa chính nó)",
          warn=not zips)


# ------------------------------------------------------------- 2. bộ test
def check_boards(rows: list[dict]) -> None:
    boards = sorted((ROOT / "tests" / "boards").glob("*.json"))
    check("Số bàn kiểm thử ≥ 12", len(boards) >= 12, f"{len(boards)} bàn")

    sizes, in_range = [], 0
    for path in boards:
        data = json.loads(path.read_text(encoding="utf-8"))
        h, w = len(data["board"]), len(data["board"][0])
        sizes.append((h, w))
        if 4 <= max(h, w) <= 10 and min(h, w) >= 4:
            in_range += 1
    check("Số bàn trong khoảng 4×4…10×10 ≥ 12", in_range >= 12,
          f"{in_range} bàn")

    no_t = any(json.loads(p.read_text(encoding="utf-8")).get("total_mines") is None
               for p in boards)
    with_t = any(json.loads(p.read_text(encoding="utf-8")).get("total_mines")
                 is not None for p in boards)
    check("Có bàn khai báo T và bàn không khai báo", no_t and with_t)

    status = {r["board"]: r["status"] for r in rows if r["method"] == "dpll_T"}
    check("Có bàn mâu thuẫn (UNSAT)", "UNSAT" in status.values(),
          f"{sum(1 for s in status.values() if s == 'UNSAT')} bàn")
    unknown_left = {r["board"]: int(r["undetermined"]) for r in rows
                    if r["method"] == "dpll_T"}
    check("Có bàn còn ô chưa kết luận (UNKNOWN)",
          any(v > 0 for v in unknown_left.values()),
          f"{sum(1 for v in unknown_left.values() if v > 0)} bàn")
    all_known = {r["board"]: int(r["undetermined"]) == 0 and int(r["unknown"]) > 0
                 for r in rows if r["method"] == "dpll_T"}
    check("Có bàn chắc chắn (mọi ô suy ra được)",
          any(all_known.values()), f"{sum(all_known.values())} bàn")


# ------------------------------------------------------- 3. outputs & số liệu
def check_outputs(rows: list[dict]) -> None:
    for name in ("results.csv", "results.json", "summary.md",
                 "report_tables.md", "ablation.md", "experiment_log.json",
                 "demo_transcript.txt", "selftest_transcript.txt"):
        check(f"outputs/{name}", (ROOT / "outputs" / name).exists())

    methods = {r["method"] for r in rows}
    expect = {"dpll_T", "dpll_noT", "local_T", "local_noT"}
    check("Đủ 4 cấu hình DPLL/cục bộ", expect <= methods,
          ", ".join(sorted(methods)))
    check("Có chạy baseline vét cạn", "exhaustive" in methods)

    dpll = [r for r in rows if r["method"] == "dpll_T"]
    concluded = sum(int(r["safe"]) + int(r["mine"]) for r in dpll)
    unknown = sum(int(r["unknown"]) for r in dpll)
    calls = sum(int(r["sat_calls"]) for r in dpll)
    sat_boards = [r for r in dpll if r["status"] == "SAT"]
    unsat_boards = [r for r in dpll if r["status"] != "SAT"]
    # 1 lần kiểm KB cho mỗi bàn + 1 tru vấn cho mỗi ô chưa mở (bàn SAT)
    expect_calls = sum(1 + int(r["unknown"]) for r in sat_boards) + len(unsat_boards)
    check("SAT calls = 1 + số ô chưa mở (mỗi bàn SAT)", calls == expect_calls,
          f"{calls} = {expect_calls}")

    bad = sum(int(r["false_claims"]) for r in dpll)
    check("Không có kết luận sai so với đáp án", bad == 0, f"{bad} kết luận sai")

    invalid = sum(int(r.get("models_invalid") or 0) for r in dpll)
    checked = sum(int(r.get("models_checked") or 0) for r in dpll)
    check("Mọi model được validator kiểm lại", invalid == 0 and checked > 0,
          f"{checked} model kiểm, {invalid} sai")

    summary = read(ROOT / "outputs" / "summary.md")
    for label, value in (("kết luận đúng", concluded), ("SAT calls", calls)):
        pass
    check("summary.md khớp results.csv",
          f"**{concluded}**" in summary and f"**{calls}**" in summary,
          f"{concluded} ô kết luận, {calls} tru vấn")

    figures = list((ROOT / "outputs" / "figures").glob("*.png"))
    check("Có biểu đồ", len(figures) >= 3, f"{len(figures)} ảnh")


# ------------------------------------------------------------- 4. báo cáo
def check_report() -> None:
    pdf = ROOT / "Report.pdf"
    if not pdf.exists():
        check("Report.pdf", False, "không có tệp")
        return
    try:
        import pypdf
    except ImportError:                                  # pragma: no cover
        check("Report.pdf đọc được", False, "thiếu pypdf", warn=True)
        return
    reader = pypdf.PdfReader(str(pdf))
    pages = len(reader.pages)
    content_pages = pages
    for index, page in enumerate(reader.pages, start=1):
        if "Phụ lục A —" in (page.extract_text() or ""):
            content_pages = index - 1
            break
    check("Report.pdf ≤ 15 trang nội dung", content_pages <= 15,
          f"{content_pages} trang nội dung + {pages - content_pages} phụ lục")

    fonts = set()
    for page in reader.pages:
        resources = page.get("/Resources", {}).get("/Font")
        if not resources:
            continue
        for _, ref in resources.items():
            fonts.add(str(ref.get_object().get("/BaseFont")))
    only_tnr = all("TimesNewRoman" in name for name in fonts)
    check("Report.pdf chỉ dùng Times New Roman", only_tnr,
          ", ".join(sorted(fonts)))

    from docx import Document
    doc = Document(str(ROOT / "Report.docx"))
    chunks = [p.text for p in doc.paragraphs]
    for table in doc.tables:                      # số liệu thường nằm trong bảng
        for row in table.rows:
            for cell in row.cells:
                chunks.extend(p.text for p in cell.paragraphs)
    text = "\n".join(chunks)
    total, gui = count_tests()
    logic = total - gui
    counts = re.findall(r"(\d+)\s+kiểm thử", text)
    check("Số kiểm thử trong báo cáo khớp mã nguồn",
          str(total) in counts, f"báo cáo: {sorted(set(counts))}, thực tế: {total}")
    split = re.search(r"(\d+)\s+kiểm thử\s+\((\d+)\s+logic\s*\+\s*(\d+)\s+giao diện\)", text)
    check("Tách logic/giao diện trong báo cáo khớp",
          bool(split) and int(split.group(2)) == logic and int(split.group(3)) == gui,
          f"báo cáo: {split.groups()[1:] if split else '—'}, thực tế: {logic}/{gui}")

    readme = read(ROOT / "README.md")
    check("README nêu đúng số kiểm thử", f"{total} kiểm thử" in readme,
          f"{total}")
    check("README nêu đúng tách logic/giao diện",
          f"{logic} logic + {gui} giao diện" in readme, f"{logic}/{gui}")

    for keyword in ("Phụ lục B", "Liên kết video", "phân công", "Tài liệu tham khảo"):
        check(f"Report có mục “{keyword}”", keyword in text)


def count_tests() -> tuple[int, int]:
    """Đếm tổng số test và số test riêng của giao diện."""
    total = 0
    gui = 0
    for path in (ROOT / "tests").glob("test_*.py"):
        found = len(re.findall(r"^\s*def test_", read(path), flags=re.M))
        total += found
        if path.name == "test_gui.py":
            gui = found
    return total, gui


# ------------------------------------------------- 5. README / tài liệu khớp
def check_docs(rows: list[dict]) -> None:
    readme = read(ROOT / "README.md")
    demo = read(ROOT / "DEMO.md")
    dpll = [r for r in rows if r["method"] == "dpll_T"]
    concluded = sum(int(r["safe"]) + int(r["mine"]) for r in dpll)
    check("README nêu số ô kết luận đúng", f"{concluded} ô" in readme,
          f"{concluded} ô")
    check("README có hướng dẫn chạy", "python main.py solve" in readme)
    check("README công bố schema input", "true_mines" in readme and "schema" in readme.lower())
    check("README có link video (placeholder)", "video" in readme.lower())
    check("DEMO.md có kịch bản demo", "demo" in demo.lower())

    check("main.py có đủ lệnh", all(cmd in read(ROOT / "Source" / "cli.py")
                                    for cmd in ("solve", "batch", "compare",
                                                "demo", "gui", "selftest")))

    requirements = read(ROOT / "requirements.txt")
    for package in ("matplotlib", "psutil", "python-docx", "pillow", "fonttools"):
        check(f"requirements.txt có {package}", package in requirements.lower())


# ------------------------------------------------------------------ 6. ZIP
def check_zip() -> None:
    zips = list(ROOT.glob("*.zip"))
    if not zips:
        return
    archive = zips[0]
    with zipfile.ZipFile(archive) as handle:
        names = handle.namelist()
    check("ZIP có thư mục gốc đúng tên", all(
        n.startswith("P04_Minesweeper_Logic_Solver/") for n in names),
        archive.name)
    check("ZIP không chứa __pycache__/*.pyc",
          not any("__pycache__" in n or n.endswith(".pyc") for n in names))
    for must in ("main.py", "README.md", "Report.pdf", "Source/dpll.py"):
        check(f"ZIP có {must}",
              any(n.endswith("P04_Minesweeper_Logic_Solver/" + must) for n in names))
    check("ZIP có số tệp hợp lí", len(names) >= 50, f"{len(names)} mục")


def main() -> int:
    rows = load_results()
    check_structure()
    if rows:
        check_boards(rows)
        check_outputs(rows)
        check_docs(rows)
    else:
        check("Đọc outputs/results.csv", False, "chưa có — chạy tools/run_experiments.py")
    check_report()
    check_zip()

    width = max(len(name) for _, name, _ in RESULTS) + 2
    for level, name, detail in RESULTS:
        print(f"[{level}] {name:<{width}} {detail}")
    print(f"\n{sum(1 for r in RESULTS if r[0] == 'PASS')} PASS, "
          f"{sum(1 for r in RESULTS if r[0] == 'WARN')} WARN, {FAILS} FAIL")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
