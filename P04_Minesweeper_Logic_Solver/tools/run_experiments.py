"""Chạy toàn bộ thí nghiệm và sinh số liệu/biểu đồ cho Report.pdf.

Cách dùng (từ thư mục gốc dự án):

    python tools/run_experiments.py
"""

from __future__ import annotations

import json
import platform
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from Source.console import setup_console                        # noqa: E402

setup_console()                                                # in được tiếng Việt

from Source.board import load_observation                        # noqa: E402
from Source.dpll import SolverOptions                            # noqa: E402
from Source.entailment import classify_observation               # noqa: E402
from Source.metrics import measure                               # noqa: E402
from Source.runner import (run_all, run_exhaustive, summary_stats,  # noqa: E402
                           table_ablation, table_compare_small, table_main,
                           table_soundness, write_summary)

BOARD_DIR = ROOT / "tests" / "boards"
OUT_DIR = ROOT / "outputs"
FIG_DIR = OUT_DIR / "figures"

ABLATION_LIMIT = 26          # chỉ chạy ablation trên bàn vừa phải cho nhanh


def load_boards():
    return [load_observation(p) for p in sorted(BOARD_DIR.glob("*.json"))]


# --------------------------------------------------------------- biểu đồ
def make_figures(runs, ablation_rows) -> list[Path]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.grid": True,
        "grid.alpha": 0.3,
        "figure.dpi": 160,
        "savefig.bbox": "tight",
    })
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    made: list[Path] = []

    by_board: dict[str, dict] = {}
    for run in runs:
        by_board.setdefault(run.board, {})[run.method] = run
    names = sorted(by_board)
    short = [n.split("_")[0] for n in names]

    # --- Hình 1: thời gian theo số ô chưa mở (thang log)
    times = [by_board[n]["dpll_T"].time_ms for n in names]
    unknowns = [by_board[n]["dpll_T"].unknown for n in names]
    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    ax.scatter(unknowns, times, s=34, color="#1f4e79", zorder=3)
    for name, x, y in zip(short, unknowns, times):
        dx, dy = (4, 4)
        if name == "b16":
            dx, dy = (-26, 6)
        ax.annotate(name, (x, y), textcoords="offset points", xytext=(dx, dy),
                    fontsize=7)
    ax.set_yscale("log")
    ax.margins(x=0.08)
    ax.set_xlabel("Số ô chưa mở")
    ax.set_ylabel("Thời gian suy diễn toàn bàn (ms, thang log)")
    path = FIG_DIR / "fig1_thoi_gian.png"
    fig.savefig(path)
    plt.close(fig)
    made.append(path)

    # --- Hình 2: số SAT calls
    calls = [by_board[n]["dpll_T"].sat_calls for n in names]
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    ax.bar(short, calls, color="#2e75b6")
    ax.set_ylabel("Số lần gọi SAT")
    ax.axhline(y=1, color="#c00000", linestyle="--", linewidth=1,
               label="1 tru vấn kiểm tra KB")
    ax.legend(fontsize=7)
    plt.setp(ax.get_xticklabels(), rotation=60, ha="right", fontsize=7)
    path = FIG_DIR / "fig2_sat_calls.png"
    fig.savefig(path)
    plt.close(fig)
    made.append(path)

    # --- Hình 3: DPLL vs luật cục bộ (số ô kết luận được)
    dpll_conc = [by_board[n]["dpll_T"].safe + by_board[n]["dpll_T"].mine for n in names]
    local_conc = []
    for n in names:
        run = by_board[n].get("local_T")
        local_conc.append(0 if run is None else run.safe + run.mine)
    idx = range(len(names))
    fig, ax = plt.subplots(figsize=(6.8, 3.4))
    ax.bar([i - 0.2 for i in idx], dpll_conc, width=0.4, label="DPLL (SAT)",
           color="#1f4e79")
    ax.bar([i + 0.2 for i in idx], local_conc, width=0.4,
           label="Luật cục bộ", color="#a6a6a6")
    ax.set_xticks(list(idx))
    ax.set_xticklabels(short, rotation=60, ha="right", fontsize=7)
    ax.set_ylabel("Số ô kết luận được")
    ax.legend(fontsize=8)
    path = FIG_DIR / "fig3_dpll_vs_local.png"
    fig.savefig(path)
    plt.close(fig)
    made.append(path)

    # --- Hình 4: ablation
    labels = [row["label"] for row in ablation_rows]
    branches = [row["branches"] for row in ablation_rows]
    secs = [row["time_ms"] / 1000.0 for row in ablation_rows]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.4))
    ax1.barh(labels[::-1], branches[::-1], color="#2e75b6")
    ax1.set_xlabel("Số lần rẽ nhánh")
    ax1.set_title("(a) Branches", fontsize=9)
    ax2.barh(labels[::-1], secs[::-1], color="#c55a11")
    ax2.set_xlabel("Tổng thời gian (s)")
    ax2.set_title("(b) Thời gian", fontsize=9)
    ax2.tick_params(labelleft=False)
    path = FIG_DIR / "fig4_ablation.png"
    fig.savefig(path)
    plt.close(fig)
    made.append(path)

    # --- Hình 5: kích thước KB
    clauses = [by_board[n]["dpll_T"].kb_clauses for n in names]
    aux = [by_board[n]["dpll_T"].aux_vars for n in names]
    fig, ax = plt.subplots(figsize=(6.8, 3.4))
    ax.bar([i - 0.2 for i in idx], clauses, width=0.4, label="Mệnh đề",
           color="#548235")
    ax.bar([i + 0.2 for i in idx], aux, width=0.4, label="Biến phụ",
           color="#bf8f00")
    ax.set_xticks(list(idx))
    ax.set_xticklabels(short, rotation=60, ha="right", fontsize=7)
    ax.set_yscale("symlog")
    ax.set_ylabel("Số lượng (thang symlog)")
    ax.legend(fontsize=8)
    path = FIG_DIR / "fig5_kb_size.png"
    fig.savefig(path)
    plt.close(fig)
    made.append(path)
    return made


def environment() -> dict:
    info = {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "processor": platform.processor() or "n/a",
        "machine": platform.machine(),
    }
    try:
        import psutil
        info["cpu_logical"] = psutil.cpu_count(logical=True)
        info["ram_gb"] = round(psutil.virtual_memory().total / (1024 ** 3), 1)
    except Exception:
        pass
    try:
        import matplotlib
        info["matplotlib"] = matplotlib.__version__
    except Exception:
        pass
    return info


def crossover_table(runs, extra_rows: list[dict]) -> str:
    """Bảng so DPLL với vét cạn, gồm cả trường hợp vét cạn không hoàn tất."""
    by_board: dict[str, dict] = {}
    for run in runs:
        by_board.setdefault(run.board, {})[run.method] = run

    def done(status: str) -> str:
        if status == "OK":
            return "có"
        if status == "NO_SOLUTION":
            return "có (0 nghiệm)"
        return "không"

    lines = [
        "| Bàn | Ô chưa mở | Số nghiệm | DPLL (ms) | Vét cạn (ms) | Hoàn tất "
        "| Kết luận khớp |",
        "|---|---|---|---|---|---|---|",
    ]
    for name in sorted(by_board):
        group = by_board[name]
        dpll, exh = group.get("dpll_T"), group.get("exhaustive")
        if dpll is None or exh is None:
            continue
        same = (dpll.safe == exh.safe and dpll.mine == exh.mine
                and dpll.undetermined == exh.undetermined)
        lines.append(f"| {name} | {dpll.unknown} | {exh.note} | "
                     f"{dpll.time_ms:.1f} | {exh.time_ms:.1f} | "
                     f"{done(exh.status)} | {'có' if same else 'KHÔNG'} |")
    for row in extra_rows:
        lines.append(f"| {row['board']} | {row['unknown']} | {row['note']} | "
                     f"{row['dpll_ms']:.1f} | {row['exhaustive_ms']:.1f} | "
                     f"{'có' if row['complete'] else 'không'} | — |")
    return "\n".join(lines)


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()

    print("1) Chạy toàn bộ 16 bàn …")
    options = SolverOptions(max_seconds=30.0)
    runs = run_all(BOARD_DIR, OUT_DIR, options, budget_s=120.0)
    write_summary(runs, OUT_DIR / "summary.md")
    stats = summary_stats(runs)
    print(f"   xong: {stats['boards']} bàn, {stats['sat_calls_total']} SAT calls")

    print("2) Trường hợp vét cạn không hoàn tất (b16) + minh hoạ TIMEOUT …")
    obs16 = load_observation(BOARD_DIR / "b16_10x10_nhieu_o_chua_mo.json")
    exh16 = run_exhaustive(obs16, max_unknown=70, max_nodes=3_000_000)
    dpll16 = next(r for r in runs if r.board == obs16.name and r.method == "dpll_T")
    extra_row = {
        "board": obs16.name, "unknown": dpll16.unknown,
        "note": exh16.note, "dpll_ms": dpll16.time_ms,
        "exhaustive_ms": exh16.time_ms, "complete": exh16.status == "OK",
    }
    timeout_res, timeout_metrics = measure(
        lambda: classify_observation(obs16, SolverOptions(max_seconds=1.0),
                                     total_budget_s=5.0))
    print(f"   b16 với ngân sách 5 s → {timeout_res.status} "
          f"({timeout_res.count('SAFE')} SAFE, {timeout_res.count('MINE')} MINE, "
          f"{timeout_res.count('UNKNOWN')} UNKNOWN), "
          f"{timeout_metrics.elapsed_ms:.0f} ms")

    print("3) Ablation (pure literal / T / heuristic) …")
    boards = [b for b in load_boards() if len(b.unknown_cells()) <= ABLATION_LIMIT]
    ab_start = time.perf_counter()
    ablation_md = table_ablation(boards, budget_s=120.0)
    ab_elapsed = time.perf_counter() - ab_start
    # đọc lại số liệu ablation từ bảng markdown để vẽ hình
    rows = []
    for line in ablation_md.splitlines()[2:]:
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 6:
            continue
        rows.append({"label": cells[0], "concluded": int(cells[1]),
                     "sat_calls": int(cells[2]), "branches": int(cells[3]),
                     "propagations": int(cells[4]),
                     "time_ms": float(cells[5])})
    (OUT_DIR / "ablation.md").write_text(
        "# Ablation\n\n" + ablation_md + "\n", encoding="utf-8")
    print(f"   xong sau {ab_elapsed:.1f}s trên {len(boards)} bàn")

    print("4) Vẽ biểu đồ …")
    figures = make_figures(runs, rows)
    for fig in figures:
        print(f"   {fig.relative_to(ROOT)}")

    elapsed = time.perf_counter() - start
    log = {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "environment": environment(),
        "total_runtime_s": round(elapsed, 2),
        "summary": stats,
        "ablation_runtime_s": round(ab_elapsed, 2),
        "ablation_boards": [b.name for b in boards],
        "figures": [str(f.relative_to(ROOT)) for f in figures],
        "exhaustive_hard_case": extra_row,
        "timeout_experiment": {
            "board": obs16.name,
            "budget_s": 5.0,
            "status": timeout_res.status,
            "safe": timeout_res.count("SAFE"),
            "mine": timeout_res.count("MINE"),
            "unknown": timeout_res.count("UNKNOWN"),
            "elapsed_ms": round(timeout_metrics.elapsed_ms, 1),
        },
        "tables": {
            "main": table_main(runs),
            "soundness": table_soundness(runs),
            "compare_small": table_compare_small(runs),
        },
    }
    (OUT_DIR / "experiment_log.json").write_text(
        json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Bảng cho báo cáo (markdown)
    report_tables = "\n\n".join([
        "# Bảng dùng cho Report.pdf",
        "## Bảng 1 — Kết quả từng bàn",
        table_main(runs),
        "## Bảng 2 — Soundness",
        table_soundness(runs),
        "## Bảng 3 — DPLL so với vét cạn",
        crossover_table(runs, [extra_row]),
        "## Bảng 4 — Ablation",
        ablation_md,
        "## Bảng 5 — Minh hoạ TIMEOUT",
        "\n".join([
            "| Bàn | Ngân sách | Trạng thái | SAFE | MINE | UNKNOWN | Thời gian (ms) |",
            "|---|---|---|---|---|---|---|",
            f"| {obs16.name} | 5 s | {timeout_res.status} | "
            f"{timeout_res.count('SAFE')} | {timeout_res.count('MINE')} | "
            f"{timeout_res.count('UNKNOWN')} | {timeout_metrics.elapsed_ms:.0f} |",
        ]),
    ])
    (OUT_DIR / "report_tables.md").write_text(report_tables + "\n",
                                             encoding="utf-8")
    print(f"\nHoàn tất sau {elapsed:.1f}s. Số liệu ở {OUT_DIR}")
    print(f"Trung vị thời gian: {stats['time_ms_median']:.1f} ms, "
          f"cực đại {stats['time_ms_max']:.0f} ms, RAM đỉnh {stats['ram_max']:.1f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
