"""Uniform benchmark runner, summary exporter (JSON/CSV/MD), and SVG chart generator."""

from __future__ import annotations

import csv
import json
import platform
import sys
from pathlib import Path
from typing import Any

from Source.baselines import solve_with_backtracking, solve_with_local_rules
from Source.entailment import solve_with_dpll
from Source.models import InputValidationError, SolverOutput, Status, load_board_file
from Source.validator import validate_run

CHART_TEXT = {
    "vi": {
        "runtime_title": "So sánh thời gian chạy (ms): DPLL vs Quay lui vs Luật cục bộ",
        "runtime_y": "Thời gian (ms)",
        "inferred_title": "Số ô suy luận được (SAFE + MINE): DPLL vs Luật cục bộ",
        "inferred_y": "Số ô",
        "branches_title": "Số nhánh: DPLL vs Quay lui vét cạn",
        "branches_y": "Số nhánh",
        "dpll": "DPLL",
        "dpll_complete": "DPLL (đầy đủ)",
        "backtracking": "Quay lui",
        "local": "Luật cục bộ",
        "inferred_note": "0 = không phân loại (UNSAT/TIMEOUT); xem bảng kết quả.",
    },
    "en": {
        "runtime_title": "Runtime Comparison (ms): DPLL vs Backtracking vs Local Rules",
        "runtime_y": "Time (ms)",
        "inferred_title": "Inferred Cells (SAFE + MINE): DPLL vs Local Rules",
        "inferred_y": "Inferred Cells",
        "branches_title": "Branching Nodes: DPLL vs Exhaustive Backtracking",
        "branches_y": "Branches",
        "dpll": "DPLL",
        "dpll_complete": "DPLL (complete)",
        "backtracking": "Backtracking",
        "local": "Local Rules",
        "inferred_note": "0 = no classification (UNSAT/TIMEOUT); see the results table.",
    },
}


def _na(value: Any) -> Any:
    """Render a metric that does not apply as the literal string N/A."""
    return "N/A" if value is None else value


def _run_single(
    board_path: Path,
    algo: str,
    timeout_sec: float,
    memory_limit_mb: float | None,
) -> SolverOutput:
    board = load_board_file(board_path)
    if algo == "dpll":
        out, witnesses = solve_with_dpll(
            board,
            timeout_sec=timeout_sec,
            memory_limit_mb=memory_limit_mb,
            use_pure_literal=True,
            record_trace=False,
        )
        out.validation = validate_run(board, out, witnesses)
        return out
    if algo == "backtracking":
        out, witnesses = solve_with_backtracking(
            board,
            timeout_sec=timeout_sec,
            memory_limit_mb=memory_limit_mb,
            record_trace=False,
        )
        out.validation = validate_run(board, out, witnesses)
        return out
    if algo == "local":
        out = solve_with_local_rules(
            board,
            timeout_sec=timeout_sec,
            memory_limit_mb=memory_limit_mb,
            record_trace=False,
        )
        out.validation = validate_run(board, out, [])
        return out
    raise ValueError(f"Unsupported algorithm: {algo}")


def _render_grouped_bar_svg(
    title: str,
    y_label: str,
    labels: list[str],
    series: list[tuple[str, str, list[float]]],
    out_path: Path,
    note: str | None = None,
) -> None:
    """Render a clean, zero-dependency grouped bar chart as SVG."""
    width = max(860, 120 + len(labels) * 62)
    height = 420
    margin_l, margin_r = 75, 30
    margin_t = 72 if note else 55
    margin_b = 115
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b

    max_val = max((v for _, _, vals in series for v in vals), default=1.0)
    if max_val <= 0:
        max_val = 1.0

    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" style="font-family: -apple-system, Arial, sans-serif; background: #ffffff;">',
        f'<text x="{width / 2:.1f}" y="24" text-anchor="middle" font-size="16" font-weight="bold" fill="#1f2937">{title}</text>',
    ]
    if note:
        lines.append(
            f'<text x="{width / 2:.1f}" y="42" text-anchor="middle" font-size="11" fill="#6b7280">{note}</text>'
        )

    # Legend
    leg_y = 50 if note else 38
    leg_x = margin_l
    for name, color, _ in series:
        lines.append(f'<rect x="{leg_x}" y="{leg_y}" width="12" height="12" fill="{color}" rx="2"/>')
        lines.append(f'<text x="{leg_x + 17}" y="{leg_y + 10}" font-size="12" fill="#374151">{name}</text>')
        leg_x += 125

    # Y-axis gridlines & ticks
    def _fmt_tick(v: float) -> str:
        if v >= 1_000_000:
            return f"{v / 1_000_000:.2f}M"
        if v >= 1_000:
            return f"{v / 1_000:.1f}k"
        return f"{v:.0f}"

    for i in range(6):
        frac = i / 5.0
        val = max_val * frac
        y = margin_t + plot_h * (1.0 - frac)
        lines.append(
            f'<line x1="{margin_l}" y1="{y:.1f}" x2="{width - margin_r}" y2="{y:.1f}" '
            f'stroke="#e5e7eb" stroke-width="1"/>'
        )
        lines.append(
            f'<text x="{margin_l - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="11" fill="#4b5563">{_fmt_tick(val)}</text>'
        )

    # Axes
    lines.append(
        f'<line x1="{margin_l}" y1="{margin_t}" x2="{margin_l}" y2="{margin_t + plot_h}" stroke="#374151" stroke-width="1.2"/>'
    )
    lines.append(
        f'<line x1="{margin_l}" y1="{margin_t + plot_h}" x2="{width - margin_r}" y2="{margin_t + plot_h}" stroke="#374151" stroke-width="1.2"/>'
    )
    lines.append(
        f'<text x="18" y="{margin_t + plot_h / 2:.1f}" text-anchor="middle" font-size="12" fill="#374151" '
        f'transform="rotate(-90 18 {margin_t + plot_h / 2:.1f})">{y_label}</text>'
    )

    # Bars
    n_groups = max(1, len(labels))
    n_series = max(1, len(series))
    group_w = plot_w / n_groups
    bar_w = min(22.0, (group_w * 0.72) / n_series)
    group_inner_w = bar_w * n_series

    for g_idx, label in enumerate(labels):
        g_center = margin_l + (g_idx + 0.5) * group_w
        start_x = g_center - group_inner_w / 2.0

        for s_idx, (_, color, vals) in enumerate(series):
            val = vals[g_idx]
            bh = (val / max_val) * plot_h
            x = start_x + s_idx * bar_w
            y = margin_t + plot_h - bh
            lines.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w - 2:.1f}" height="{max(1.0, bh):.1f}" '
                f'fill="{color}" rx="2"><title>{label}: {val:.2f}</title></rect>'
            )

        # Rotated X label
        lx = g_center
        ly = margin_t + plot_h + 14
        lines.append(
            f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="end" font-size="11" fill="#374151" '
            f'transform="rotate(-35 {lx:.1f} {ly:.1f})">{label}</text>'
        )

    lines.append("</svg>")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_benchmark_suite(
    tests_dir: Path = Path("tests"),
    outputs_dir: Path = Path("outputs"),
    timeout_sec: float = 30.0,
    memory_limit_mb: float | None = 256.0,
    chart_language: str = "vi",
) -> dict[str, Any]:
    if chart_language not in CHART_TEXT:
        raise ValueError(f"Unsupported chart language: {chart_language}")
    chart_text = CHART_TEXT[chart_language]
    bench_files = sorted(tests_dir.glob("bench_*.json"))
    per_board_dir = outputs_dir / "per_board"
    per_board_dir.mkdir(parents=True, exist_ok=True)

    env_info = {
        "python_version": sys.version.split()[0],
        "platform": platform.platform(),
        "processor": platform.processor() or platform.machine(),
        "timeout_sec": timeout_sec,
        "memory_limit_mb": memory_limit_mb,
        "num_benchmarks": len(bench_files),
    }

    rows: list[dict[str, Any]] = []
    short_labels: list[str] = []
    dpll_times: list[float] = []
    bt_times: list[float] = []
    local_times: list[float] = []
    dpll_inferred: list[float] = []
    local_inferred: list[float] = []
    dpll_branches: list[float] = []
    bt_branches: list[float] = []

    for bf in bench_files:
        raw_meta = json.loads(bf.read_text(encoding="utf-8"))
        name = raw_meta.get("name", bf.stem)
        size = f"{len(raw_meta['board'])}x{len(raw_meta['board'][0])}"
        parts = bf.stem.split("_")
        short_label = f"{parts[1]} ({size})" if len(parts) > 2 else bf.stem
        short_labels.append(short_label)

        board_record: dict[str, Any] = {
            "name": name,
            "file": str(bf),
            "size": size,
            "total_mines": raw_meta.get("total_mines"),
            "category": raw_meta.get("category", ""),
            "source": raw_meta.get("source", ""),
            "results": {},
        }

        for algo in ("dpll", "backtracking", "local"):
            out = _run_single(bf, algo, timeout_sec=timeout_sec, memory_limit_mb=memory_limit_mb)
            out_dict = out.to_dict(include_trace=False)
            (per_board_dir / f"{name}_{algo}.json").write_text(
                json.dumps(out_dict, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            board_record["results"][algo] = {
                "status": out_dict["status"],
                "safe": out_dict["summary"]["safe_count"],
                "mine": out_dict["summary"]["mine_count"],
                "unknown": out_dict["summary"]["unknown_count"],
                "num_variables": out_dict["metrics"]["num_variables"],
                "num_clauses": out_dict["metrics"]["num_clauses"],
                "sat_calls": out_dict["metrics"]["sat_calls"],
                "propagations": out_dict["metrics"]["propagations"],
                "branches": out_dict["metrics"]["branches"],
                "time_ms": out_dict["metrics"]["time_ms"],
                "peak_ram_kb": out_dict["metrics"]["peak_ram_kb"],
                "valid": out_dict["validation"]["valid"],
                "board_unknown_count": out_dict["summary"].get("board_unknown_count"),
            }

        r_dpll = board_record["results"]["dpll"]
        r_bt = board_record["results"]["backtracking"]
        r_loc = board_record["results"]["local"]

        dpll_times.append(r_dpll["time_ms"])
        bt_times.append(r_bt["time_ms"])
        local_times.append(r_loc["time_ms"])
        dpll_inferred.append(float(r_dpll["safe"] + r_dpll["mine"]))
        local_inferred.append(float(r_loc["safe"] + r_loc["mine"]))
        dpll_branches.append(float(r_dpll["branches"]))
        bt_branches.append(float(r_bt["branches"]))

        rows.append(board_record)

    # Verify INVALID, TIMEOUT, OUT_OF_MEMORY edge-case handling
    edge_checks: dict[str, Any] = {}
    invalid_path = tests_dir / "invalid_board.json"
    if invalid_path.exists():
        try:
            load_board_file(invalid_path)
            edge_checks["invalid_input"] = {"status": "UNEXPECTED_PASS"}
        except InputValidationError as exc:
            edge_checks["invalid_input"] = {"status": Status.INVALID.value, "error": str(exc)}

    if bench_files:
        sample_board = load_board_file(bench_files[-1])
        to_out, _ = solve_with_dpll(sample_board, timeout_sec=0.0)
        edge_checks["timeout_check"] = {"status": to_out.status.value, "error": to_out.error}

        oom_out, _ = solve_with_dpll(sample_board, timeout_sec=5.0, memory_limit_mb=0.0001)
        edge_checks["oom_check"] = {"status": oom_out.status.value, "error": oom_out.error}

    summary = {
        "environment": env_info,
        "benchmarks": rows,
        "edge_checks": edge_checks,
    }

    # Save JSON summary
    (outputs_dir / "experiment_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # Save CSV summary
    csv_path = outputs_dir / "experiment_summary.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "benchmark",
                "size",
                "total_mines",
                "category",
                "algorithm",
                "status",
                "safe",
                "mine",
                "unknown",
                "num_vars",
                "num_clauses",
                "sat_calls",
                "propagations",
                "branches",
                "time_ms",
                "peak_ram_kb",
                "valid",
            ]
        )
        for row in rows:
            for algo in ("dpll", "backtracking", "local"):
                r = row["results"][algo]
                writer.writerow(
                    [
                        row["name"],
                        row["size"],
                        row["total_mines"] if row["total_mines"] is not None else "None",
                        row["category"],
                        algo,
                        r["status"],
                        r["safe"],
                        r["mine"],
                        r["unknown"],
                        r["num_variables"],
                        r["num_clauses"],
                        _na(r["sat_calls"]),
                        _na(r["propagations"]),
                        r["branches"],
                        r["time_ms"],
                        r["peak_ram_kb"],
                        "N/A" if r["valid"] is None else r["valid"],
                    ]
                )

    # Save Markdown summary
    md_lines = [
        "# Kết quả thực nghiệm P04 -- Minesweeper Logic Solver",
        "",
        "## Cấu hình thực nghiệm đồng nhất",
        f"- **Python:** `{env_info['python_version']}`",
        f"- **Hệ điều hành:** `{env_info['platform']}`",
        f"- **Giới hạn thời gian:** `{timeout_sec}s` / thuật toán",
        f"- **Giới hạn bộ nhớ:** `{memory_limit_mb} MB`",
        f"- **Số bảng benchmark:** `{len(rows)}` (từ `4x4` đến `10x10`)",
        "",
        "## Bảng tổng hợp kết quả (DPLL vs Backtracking vs Local Rules)",
        "",
        "| Benchmark | Size | T | Algo | Status | SAFE | MINE | UNK | SAT Calls | Prop | Branches | Time (ms) | Peak RAM (KB) | Valid |",
        "|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for row in rows:
        t_str = str(row["total_mines"]) if row["total_mines"] is not None else "-"
        for algo in ("dpll", "backtracking", "local"):
            r = row["results"][algo]
            if r["status"] == "SAT":
                counts = f"{r['safe']} | {r['mine']} | {r['unknown']}"
            else:
                # UNSAT/TIMEOUT do not classify cells; 0/0/0 is misleading.
                counts = "— | — | —"
            md_lines.append(
                f"| `{row['name']}` | {row['size']} | {t_str} | `{algo}` | `{r['status']}` | "
                f"{counts} | {_na(r['sat_calls'])} | "
                f"{_na(r['propagations'])} | {r['branches']} | {r['time_ms']:.2f} | {r['peak_ram_kb']:.1f} | "
                f"{'N/A' if r['valid'] is None else r['valid']} |"
            )

    md_lines.extend(
        [
            "",
            "## Kiểm thử trạng thái biên (INVALID / TIMEOUT / OUT_OF_MEMORY)",
            "",
            f"- `invalid_board.json`: `{edge_checks.get('invalid_input', {}).get('status')}`",
            f"- `timeout_check` (`timeout=0.0s`): `{edge_checks.get('timeout_check', {}).get('status')}`",
            f"- `oom_check` (`memory_limit=0.0001MB`): `{edge_checks.get('oom_check', {}).get('status')}`",
        ]
    )
    (outputs_dir / "experiment_summary.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    # Generate SVG charts
    charts_dir = outputs_dir / "charts"
    _render_grouped_bar_svg(
        chart_text["runtime_title"],
        chart_text["runtime_y"],
        short_labels,
        [
            (chart_text["dpll"], "#2563eb", dpll_times),
            (chart_text["backtracking"], "#dc2626", bt_times),
            (chart_text["local"], "#16a34a", local_times),
        ],
        charts_dir / "runtime_comparison.svg",
    )
    _render_grouped_bar_svg(
        chart_text["inferred_title"],
        chart_text["inferred_y"],
        short_labels,
        [
            (chart_text["dpll_complete"], "#2563eb", dpll_inferred),
            (chart_text["local"], "#16a34a", local_inferred),
        ],
        charts_dir / "inferred_cells_comparison.svg",
        note=chart_text["inferred_note"],
    )
    _render_grouped_bar_svg(
        chart_text["branches_title"],
        chart_text["branches_y"],
        short_labels,
        [
            (chart_text["dpll"], "#2563eb", dpll_branches),
            (chart_text["backtracking"], "#dc2626", bt_branches),
        ],
        charts_dir / "branches_comparison.svg",
    )

    return summary


if __name__ == "__main__":
    result = run_benchmark_suite()
    print(f"Completed {result['environment']['num_benchmarks']} benchmarks.")
    print("Edge checks:", result["edge_checks"])
