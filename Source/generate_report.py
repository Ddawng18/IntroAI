"""Build the final report PDF from Report_VI.md (or Report_EN.md)."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import tempfile
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SUMMARY = ROOT / "outputs" / "experiment_summary.json"
HTML_OUT = ROOT / "outputs" / "Report_preview.html"

TABLE_HEADERS = {
    "vi": [
        "Bảng", "Kích thước", "T", "Thuật toán", "Trạng thái",
        "S/M/U", "Gọi SAT", "Lan truyền", "Nhánh", "ms", "KB", "Kiểm chứng",
    ],
    "en": [
        "Board", "Size", "T", "Algorithm", "Status",
        "S/M/U", "SAT calls", "Prop", "Branches", "ms", "KB", "Valid",
    ],
}


def _full_table(lang: str) -> str:
    data = json.loads(SUMMARY.read_text(encoding="utf-8"))
    headers = TABLE_HEADERS[lang]
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]

    def na(value: object) -> str:
        return "N/A" if value is None else str(value)

    for board in data["benchmarks"]:
        for algo in ("dpll", "backtracking", "local"):
            r = board["results"][algo]
            valid = "N/A" if r["valid"] is None else ("✓" if r["valid"] else "✗")
            if r["status"] == "SAT":
                smu = f"{r['safe']}/{r['mine']}/{r['unknown']}"
            else:
                # UNSAT/TIMEOUT do not classify cells; 0/0/0 would be misleading.
                smu = "—"
            lines.append(
                "| "
                + " | ".join(
                    [
                        f"`{board['name']}`",
                        board["size"],
                        "-" if board["total_mines"] is None else str(board["total_mines"]),
                        f"`{algo}`",
                        f"`{r['status']}`",
                        smu,
                        na(r["sat_calls"]),
                        na(r["propagations"]),
                        str(r["branches"]),
                        f"{r['time_ms']:.2f}",
                        f"{r['peak_ram_kb']:.1f}",
                        valid,
                    ]
                )
                + " |"
            )
    return "\n".join(lines)


def _browsers() -> list[Path]:
    env = os.environ.get("CHROME_PATH")
    candidates = [
        Path(env) if env else None,
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
        Path("/usr/bin/google-chrome"),
        Path("/usr/bin/chromium"),
        Path("/usr/bin/chromium-browser"),
    ]
    return [p for p in candidates if p is not None and p.exists()]


CSS = """
@page { size: A4; margin: 16mm 14mm 16mm 14mm; }
body { font-family: "Segoe UI", "Noto Sans", "DejaVu Sans", Arial, sans-serif;
       color: #1e293b; font-size: 11.6pt; line-height: 1.55; margin: 0; }
h1 { font-size: 20pt; color: #0f172a; margin: 0 0 8px; line-height: 1.2; }
h2 { font-size: 13.5pt; color: #1e3a8a; border-bottom: 1.5px solid #bfdbfe;
     padding-bottom: 3px; margin: 18px 0 8px; page-break-after: avoid; }
h3 { font-size: 11.5pt; color: #0f172a; margin: 12px 0 5px; page-break-after: avoid; }
p { margin: 5px 0 7px; text-align: justify; }
ul, ol { margin: 4px 0 8px 20px; padding: 0; }
li { margin-bottom: 3px; }
code { font-family: "Cascadia Mono", Consolas, monospace; font-size: 9pt;
       background: #f1f5f9; padding: 0 2px; border-radius: 2px; }
pre { background: #f8fafc; border: 1px solid #e2e8f0; border-left: 4px solid #3b82f6;
      padding: 9px 11px; overflow-x: auto; page-break-inside: avoid; }
pre code { background: transparent; padding: 0; font-size: 8.6pt; }
table { border-collapse: collapse; width: 100%; font-size: 7.1pt;
        margin: 7px 0 10px; page-break-inside: auto; }
th { background: #0f2a5f; color: #ffffff; padding: 3px 3px; text-align: left;
     font-weight: 600; font-family: "Segoe UI", Arial, sans-serif; }
th code { background: transparent; color: inherit; padding: 0; font-size: inherit; }
td { border-bottom: 1px solid #e2e8f0; padding: 2px 3px; vertical-align: top; }
td:first-child { font-size: 6.7pt; }
tr { page-break-inside: avoid; }
blockquote { border-left: 3px solid #f59e0b; margin: 8px 0; padding: 4px 10px;
             background: #fffbeb; color: #78350f; }
img { max-width: 100%; height: auto; display: block; margin: 8px auto; page-break-inside: avoid; }
hr { border: none; border-top: 1px solid #cbd5e1; margin: 14px 0; }
a { color: #1d4ed8; text-decoration: none; }
"""


def build(lang: str, source: Path, pdf_path: Path) -> None:
    if not source.exists():
        raise SystemExit(f"Missing Markdown source: {source}")
    if not SUMMARY.exists():
        raise SystemExit("Missing outputs/experiment_summary.json; run `python -m Source.benchmark` first.")
    screenshot = ROOT / "outputs" / "charts" / "gui_screenshot.png"
    if not screenshot.exists():
        raise SystemExit(
            "Missing outputs/charts/gui_screenshot.png (required for Figure 4). "
            "Restore the committed screenshot or regenerate the GUI capture; "
            "the benchmark only writes the three SVG charts."
        )
    pdf_path = Path(pdf_path).resolve()
    md = source.read_text(encoding="utf-8").replace("{{FULL_RESULTS_TABLE}}", _full_table(lang))
    body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists", "toc"])
    body = body.replace('src="outputs/charts/', 'src="charts/')
    html = f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">
<title>P04 — Minesweeper Logic Solver</title><style>{CSS}</style></head><body>{body}</body></html>"""
    HTML_OUT.parent.mkdir(parents=True, exist_ok=True)
    HTML_OUT.write_text(html, encoding="utf-8")

    browsers = _browsers()
    if not browsers:
        raise SystemExit("No Chrome/Edge/Chromium found. Set CHROME_PATH or install a browser.")
    with tempfile.TemporaryDirectory(prefix="p04_pdf_") as td:
        subprocess.run([
            str(browsers[0]), "--headless=new", "--disable-gpu", "--no-sandbox",
            f"--user-data-dir={td}", "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}", HTML_OUT.as_uri(),
        ], check=True)
    if not pdf_path.exists() or pdf_path.stat().st_size < 1000:
        raise SystemExit(f"PDF was not produced: {pdf_path}")
    with pdf_path.open("rb") as f:
        if f.read(5) != b"%PDF-":
            raise SystemExit(f"Not a PDF: {pdf_path}")
    print(f"Generated {HTML_OUT} and {pdf_path} ({browsers[0]})")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lang", choices=["vi", "en"], default="vi")
    parser.add_argument("--out", default=None)
    args = parser.parse_args(argv)
    source = ROOT / ("Report_VI.md" if args.lang == "vi" else "Report_EN.md")
    out = Path(args.out) if args.out else (ROOT / "Report.pdf" if args.lang == "vi" else ROOT / "Report_EN.pdf")
    build(args.lang, source, out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
