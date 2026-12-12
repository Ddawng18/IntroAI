# -*- coding: utf-8 -*-
"""Chạy thực nghiệm trên bộ test và vẽ biểu đồ cho báo cáo.

Chạy:
    python tools/run_experiments.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from Source.runner import (DEFAULT_CASE_DIR, DEFAULT_OUT_DIR, run_all, totals,
                           write_outputs)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.path.join(ROOT, "outputs", "figures")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "text.color": "black",
    "axes.labelcolor": "black",
    "axes.edgecolor": "black",
    "xtick.color": "black",
    "ytick.color": "black",
    "axes.facecolor": "none",
    "figure.facecolor": "none",
    "savefig.facecolor": "none",
})


def short(name):
    return name.split("_")[0]


def save(fig, name):
    path = os.path.join(FIG_DIR, name)
    fig.savefig(path, dpi=200, transparent=True, bbox_inches="tight")
    plt.close(fig)
    print("đã lưu", path)


def fig_time(results):
    solved = [r for r in results if r["status"] == "SAT"]
    fig, ax = plt.subplots(figsize=(5.4, 3.4))
    names = [short(r["case"]) for r in solved]
    values = [float(r["time_s"]) * 1000.0 for r in solved]
    colors = ["#e8a5a3" if r.get("total_mines") is not None else "#8fb8e8"
              for r in solved]
    ax.barh(names, values, color=colors, edgecolor="black", linewidth=0.5)
    ax.set_xlabel("thời gian (ms)")
    ax.set_title("Thời gian suy diễn từng bảng")
    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.25)
    save(fig, "fig1_thoi_gian.png")


def fig_sat_calls(results):
    fig, ax = plt.subplots(figsize=(5.2, 2.8))
    solved = [r for r in results if r["status"] == "SAT"]
    xs = [short(r["case"]) for r in solved]
    calls = [r["sat_calls"] for r in solved]
    ax.bar(xs, calls, color="#8fb8e8", edgecolor="black", linewidth=0.6)
    ax.set_ylabel("lượt gọi SAT")
    ax.set_title("Số lượt gọi SAT cho mỗi bảng")
    plt.setp(ax.get_xticklabels(), rotation=60, ha="right", fontsize=7)
    ax.grid(axis="y", alpha=0.25)
    save(fig, "fig2_sat_calls.png")


def fig_methods(results):
    fig, ax = plt.subplots(figsize=(5.2, 2.8))
    solved = [r for r in results if r["status"] == "SAT"]
    xs = [short(r["case"]) for r in solved]
    width = 0.38
    dpll = [r["safe"] + r["mine"] for r in solved]
    local = [r["local_safe"] + r["local_mine"] for r in solved]
    ax.bar([i - width / 2 for i in range(len(xs))], dpll, width,
           label="DPLL", color="#7fb98a", edgecolor="black", linewidth=0.6)
    ax.bar([i + width / 2 for i in range(len(xs))], local, width,
           label="luật cục bộ", color="#e8c07f", edgecolor="black", linewidth=0.6)
    ax.set_xticks(range(len(xs)))
    ax.set_xticklabels(xs)
    ax.set_ylabel("số ô kết luận được")
    ax.set_title("DPLL so với luật cục bộ")
    ax.legend(frameon=False)
    plt.setp(ax.get_xticklabels(), rotation=60, ha="right", fontsize=7)
    ax.grid(axis="y", alpha=0.25)
    save(fig, "fig3_dpll_vs_local.png")


def fig_clauses(results):
    fig, ax = plt.subplots(figsize=(5.2, 2.8))
    solved = [r for r in results if r["status"] == "SAT"]
    xs = [short(r["case"]) for r in solved]
    clues = [r["clauses_from_clues"] for r in solved]
    units = [r["clauses_from_units"] for r in solved]
    total = [r["clauses_from_total"] for r in solved]
    ax.bar(xs, clues, label="ràng buộc câu đố", color="#8fb8e8",
           edgecolor="black", linewidth=0.5)
    ax.bar(xs, units, bottom=clues, label="sự kiện ô đã biết", color="#c9c9c9",
           edgecolor="black", linewidth=0.5)
    bottom2 = [a + b for a, b in zip(clues, units)]
    ax.bar(xs, total, bottom=bottom2, label="ràng buộc tổng mìn",
           color="#e8a5a3", edgecolor="black", linewidth=0.5)
    ax.set_ylabel("số mệnh đề")
    ax.set_title("Cơ cấu mệnh đề của cơ sở tri thức")
    ax.legend(frameon=False, fontsize=7)
    plt.setp(ax.get_xticklabels(), rotation=60, ha="right", fontsize=7)
    ax.grid(axis="y", alpha=0.25)
    save(fig, "fig4_menh_de.png")


def main():
    os.makedirs(FIG_DIR, exist_ok=True)
    results = run_all(DEFAULT_CASE_DIR, time_budget_s=20.0)
    written = write_outputs(results, DEFAULT_OUT_DIR)
    for kind, path in written.items():
        print("đã ghi", kind, path)

    fig_time(results)
    fig_sat_calls(results)
    fig_methods(results)
    fig_clauses(results)

    total = totals(results)
    print("")
    print("Số bảng: %d" % total["cases"])
    print("Tổng mệnh đề: %d" % total["clauses"])
    print("Tổng lượt gọi SAT: %d" % total["sat_calls"])
    print("Tổng quyết định: %d" % total["decisions"])
    print("Tổng lan truyền: %d" % total["propagations"])
    print("Tổng thời gian: %.3f giây" % total["time_s"])
    print("Kết luận: %d an toàn, %d có mìn, %d chưa rõ"
          % (total["safe"], total["mine"], total["unknown"]))
    print("Luật cục bộ: %d an toàn, %d có mìn"
          % (total["local_safe"], total["local_mine"]))


if __name__ == "__main__":
    main()
