# -*- coding: utf-8 -*-
"""Giao diện Minesweeper đơn giản để xem bộ giải suy diễn từng bước.

Nguyên tắc: mở lên thì bảng chỉ hiện đúng những gì đã quan sát. Không có suy
diễn nào chạy trước. Người dùng bấm "Suy diễn" thì bộ giải mới chạy, sau đó có
thể xem lại từng bước bằng "Bước trước", "Bước sau" hoặc "Phát lại".
"""

import json
import os
import tkinter as tk
from tkinter import font as tkfont
from tkinter import messagebox, ttk

from .board import BoardError, load_board_json
from .entailment import solve_board
from .knowledge import MINE, SAFE, UNKNOWN_LABEL

CELL = 46
GAP = 3

COLOR_OPENED = "#e3e3e3"
COLOR_UNKNOWN = "#b9b9b9"
COLOR_FLAG = "#c9c9c9"
COLOR_SAFE = "#9ed8a9"
COLOR_MINE = "#ef9a98"
COLOR_MAYBE = "#ffe08a"
COLOR_SELECT = "#2f6feb"

NUMBER_COLORS = {
    "1": "#1a3fbf", "2": "#1d7a2f", "3": "#c0272d", "4": "#3a2a8f",
    "5": "#7a2b17", "6": "#1c7a7a", "7": "#333333", "8": "#666666",
}

LABEL_SYMBOL = {SAFE: "✓", MINE: "✹", UNKNOWN_LABEL: "?"}


class MinesweeperApp:
    """Cửa sổ chính của giao diện."""

    def __init__(self, root: tk.Tk, case_dir: str) -> None:
        self.root = root
        self.case_dir = case_dir
        self.cases = []
        self.board = None
        self.report = None
        self.steps = []
        self.step_index = -1
        self.auto_job = None
        self.cells = {}
        self.selected = None
        self.case_keys = []

        root.title("P04 - Minesweeper Logic Solver")
        root.configure(bg="#f4f4f4")
        root.minsize(1040, 760)

        self.font_cell = tkfont.Font(family="Segoe UI", size=15, weight="bold")
        self.font_small = tkfont.Font(family="Segoe UI", size=9)
        self.font_body = tkfont.Font(family="Segoe UI", size=10)
        self.font_title = tkfont.Font(family="Segoe UI", size=13, weight="bold")
        self.font_mono = tkfont.Font(family="Consolas", size=9)

        self._build_layout()
        self._load_case_list()
        self._load_selected()

    # ------------------------------------------------------------------
    # Dựng giao diện
    # ------------------------------------------------------------------
    def _build_layout(self) -> None:
        top = tk.Frame(self.root, bg="#f4f4f4")
        top.pack(side="top", fill="x", padx=12, pady=(10, 4))

        tk.Label(top, text="Minesweeper Logic Solver", font=self.font_title,
                 bg="#f4f4f4").pack(side="left")

        self.case_box = ttk.Combobox(top, state="readonly", width=34,
                                     font=self.font_body)
        self.case_box.pack(side="left", padx=(16, 6))
        self.case_box.bind("<<ComboboxSelected>>", self._on_pick_case)
        tk.Button(top, text="Nạp bảng", command=self._load_selected,
                  font=self.font_body).pack(side="left")

        body = tk.Frame(self.root, bg="#f4f4f4")
        body.pack(fill="both", expand=True, padx=12, pady=6)

        left = tk.Frame(body, bg="#f4f4f4")
        left.pack(side="left", anchor="n")

        self.board_frame = tk.Frame(left, bg="#8a8a8a", bd=1, relief="solid")
        self.board_frame.pack(anchor="n")

        self.legend = tk.Frame(left, bg="#f4f4f4")
        self.legend.pack(anchor="w", pady=(8, 0))
        for text, color in (("an toàn", COLOR_SAFE), ("có mìn", COLOR_MINE),
                            ("chưa rõ", COLOR_MAYBE)):
            box = tk.Frame(self.legend, bg=color, width=14, height=14,
                           bd=1, relief="solid")
            box.pack(side="left", padx=(0, 3))
            box.pack_propagate(False)
            tk.Label(self.legend, text=text, bg="#f4f4f4",
                     font=self.font_small).pack(side="left", padx=(0, 12))

        self.controls = tk.Frame(left, bg="#f4f4f4")
        self.controls.pack(anchor="w", pady=(10, 0))

        self.btn_solve = tk.Button(
            self.controls, text="Suy diễn", width=12, font=self.font_title,
            bg="#2f6feb", fg="white", activebackground="#1f57c9",
            command=self._on_solve)
        self.btn_solve.pack(side="left", padx=(0, 8))

        self.btn_first = tk.Button(self.controls, text="Về đầu", width=8,
                                   font=self.font_body, command=self._on_first)
        self.btn_first.pack(side="left", padx=2)
        self.btn_prev = tk.Button(self.controls, text="Bước trước", width=10,
                                  font=self.font_body, command=self._on_prev)
        self.btn_prev.pack(side="left", padx=2)
        self.btn_next = tk.Button(self.controls, text="Bước sau", width=10,
                                  font=self.font_body, command=self._on_next)
        self.btn_next.pack(side="left", padx=2)
        self.btn_play = tk.Button(self.controls, text="Phát lại", width=9,
                                  font=self.font_body, command=self._on_play)
        self.btn_play.pack(side="left", padx=2)
        self.btn_all = tk.Button(self.controls, text="Hiện hết", width=9,
                                 font=self.font_body, command=self._on_show_all)
        self.btn_all.pack(side="left", padx=2)

        tk.Label(left, text="Số đo của lần chạy", font=self.font_body,
                 bg="#f4f4f4", anchor="w").pack(fill="x", pady=(14, 2))
        self.metrics = tk.Text(left, height=7, width=62, font=self.font_mono,
                               bg="white", bd=1, relief="solid", wrap="word")
        self.metrics.pack(fill="x")
        self.metrics.configure(state="disabled")

        right = tk.Frame(body, bg="#f4f4f4", width=430)
        right.pack(side="left", fill="both", expand=True, padx=(16, 0))
        right.pack_propagate(False)

        self.status_label = tk.Label(right, text="Chưa chạy", font=self.font_title,
                                     bg="#f4f4f4", anchor="w")
        self.status_label.pack(fill="x")
        self.note_label = tk.Label(right, text="", font=self.font_small,
                                   bg="#f4f4f4", fg="#555555", anchor="w",
                                   justify="left", wraplength=520)
        self.note_label.pack(fill="x", pady=(2, 6))

        chips = tk.Frame(right, bg="#f4f4f4")
        chips.pack(fill="x", pady=(0, 8))
        self.chip = {}
        for key, text, color in (("safe", "an toàn", COLOR_SAFE),
                                 ("mine", "có mìn", COLOR_MINE),
                                 ("unknown", "chưa rõ", COLOR_MAYBE)):
            box = tk.Frame(chips, bg=color, bd=1, relief="solid")
            box.pack(side="left", padx=(0, 6))
            value = tk.Label(box, text="0", font=self.font_title, bg=color,
                             width=3)
            value.pack(side="left")
            tk.Label(box, text=text, bg=color,
                     font=self.font_small).pack(side="left", padx=(0, 6))
            self.chip[key] = value

        # Khung chứng cứ neo ở đáy, danh sách bước lấp phần còn lại.
        tk.Label(right, text="Chứng cứ của ô đang chọn", font=self.font_body,
                 bg="#f4f4f4", anchor="w").pack(side="bottom", fill="x",
                                                pady=(8, 2))
        self.detail = tk.Text(right, height=4, font=self.font_small,
                              bg="white", bd=1, relief="solid", wrap="word")
        self.detail.pack(side="bottom", fill="x")
        self.detail.configure(state="disabled")

        tk.Label(right, text="Các bước suy diễn", font=self.font_body,
                 bg="#f4f4f4", anchor="w").pack(fill="x", pady=(8, 2))
        list_frame = tk.Frame(right, bg="#f4f4f4")
        list_frame.pack(fill="both", expand=True)
        scroll = tk.Scrollbar(list_frame)
        scroll.pack(side="right", fill="y")
        self.step_list = tk.Listbox(list_frame, font=self.font_mono,
                                    yscrollcommand=scroll.set, activestyle="none",
                                    exportselection=False, height=8)
        self.step_list.pack(side="left", fill="both", expand=True)
        scroll.config(command=self.step_list.yview)
        self.step_list.bind("<<ListboxSelect>>", self._on_step_select)

        self._update_controls()

    # ------------------------------------------------------------------
    # Nạp bảng
    # ------------------------------------------------------------------
    def _load_case_list(self) -> None:
        keys = []
        if os.path.isdir(self.case_dir):
            for name in sorted(os.listdir(self.case_dir)):
                if name.endswith(".json"):
                    keys.append(os.path.splitext(name)[0])
        self.case_keys = keys
        self.case_box["values"] = keys
        if keys:
            self.case_box.current(0)

    def _on_pick_case(self, _event=None) -> None:
        self._load_selected()

    def _load_selected(self) -> None:
        index = self.case_box.current()
        if index < 0 or not self.case_keys:
            self._set_status("Không có bảng nào", "Không tìm thấy tệp JSON trong "
                             "thư mục tests/boards.")
            return
        key = self.case_keys[index]
        path = os.path.join(self.case_dir, key + ".json")
        try:
            self.board = load_board_json(path)
        except BoardError as exc:
            messagebox.showerror("Bảng không hợp lệ", str(exc))
            return
        note = ""
        try:
            with open(path, "r", encoding="utf-8") as fh:
                note = json.load(fh).get("note", "")
        except (OSError, json.JSONDecodeError):
            note = ""
        self.note_label.configure(text=note)
        self.report = None
        self.steps = []
        self.step_index = -1
        self.selected = None
        self._stop_auto()
        self._draw_board()
        self._clear_panels()
        self._set_status("Chưa chạy", "Bấm Suy diễn để bộ giải bắt đầu. "
                         "Bảng đang chỉ hiện các ô đã quan sát.")
        self._update_controls()

    # ------------------------------------------------------------------
    # Bảng
    # ------------------------------------------------------------------
    def _draw_board(self) -> None:
        for child in self.board_frame.winfo_children():
            child.destroy()
        self.cells = {}
        if self.board is None:
            return
        for r in range(self.board.rows):
            for c in range(self.board.cols):
                label = tk.Label(self.board_frame, width=2, height=1,
                                 font=self.font_cell, bd=1, relief="raised",
                                 bg=COLOR_UNKNOWN, highlightthickness=2,
                                 highlightbackground="#8a8a8a")
                label.grid(row=r, column=c, padx=GAP, pady=GAP, ipadx=6, ipady=4)
                label.bind("<Button-1>", lambda e, rr=r, cc=c: self._on_cell_click(rr, cc))
                self.cells[(r, c)] = label
        self._paint_cells()

    def _labels_visible(self):
        """Nhãn đang hiện sau bước thứ step_index."""
        visible = {}
        for step in self.steps[:max(0, self.step_index)]:
            visible[step["cell"]] = step["label"]
        return visible

    def _paint_cells(self) -> None:
        if self.board is None:
            return
        visible = self._labels_visible()
        for (r, c), label in self.cells.items():
            ch = self.board.cells[r][c]
            if ch == "F":
                label.configure(text="⚑", bg=COLOR_FLAG, fg="#b03030",
                                relief="raised")
            elif ch != "?":
                label.configure(text=ch, bg=COLOR_OPENED,
                                fg=NUMBER_COLORS.get(ch, "black"), relief="sunken")
            else:
                lab = visible.get((r, c))
                if lab == SAFE:
                    label.configure(text=LABEL_SYMBOL[SAFE], bg=COLOR_SAFE,
                                    fg="#14532d", relief="sunken")
                elif lab == MINE:
                    label.configure(text=LABEL_SYMBOL[MINE], bg=COLOR_MINE,
                                    fg="#7f1d1d", relief="sunken")
                elif lab == UNKNOWN_LABEL:
                    label.configure(text=LABEL_SYMBOL[UNKNOWN_LABEL],
                                    bg=COLOR_MAYBE, fg="#6b4f00", relief="sunken")
                else:
                    label.configure(text="", bg=COLOR_UNKNOWN, fg="black",
                                    relief="raised")
            label.configure(highlightbackground=COLOR_SELECT
                            if self.selected == (r, c) else "#8a8a8a")

    # ------------------------------------------------------------------
    # Chạy
    # ------------------------------------------------------------------
    def _on_solve(self) -> None:
        if self.board is None:
            return
        self._set_status("Đang chạy", "Bộ giải đang dựng KB và gọi DPLL.")
        self.root.configure(cursor="watch")
        self.root.update_idletasks()
        try:
            report = solve_board(self.board, time_budget_s=10.0)
        except Exception as exc:  # noqa: BLE001 - hiển thị lỗi cho người dùng
            self.root.configure(cursor="")
            messagebox.showerror("Lỗi khi giải", str(exc))
            return
        self.root.configure(cursor="")
        self.report = report
        self.steps = self._build_steps(report)
        self.step_index = len(self.steps)
        self.selected = None
        self._paint_cells()
        self._fill_steps()
        self._fill_metrics(report)
        self._fill_chips(report)
        self._set_status("Kết quả: %s" % report.status,
                         report.reason or "Đã suy diễn xong. Dùng Bước trước để "
                         "xem lại từng bước.")
        self._set_detail("Bảng đã được suy diễn xong với %d ô an toàn, %d ô có mìn "
                         "và %d ô chưa kết luận. Bấm Bước sau hoặc chọn một dòng "
                         "trong danh sách để xem chứng cứ của từng ô."
                         % (report.count_safe(), report.count_mine(),
                            report.count_unknown()))
        self._update_controls()

    def _build_steps(self, report):
        steps = []
        for verdict in report.verdicts:
            steps.append({
                "cell": verdict.cell,
                "label": verdict.label,
                "evidence": verdict.evidence,
                "mine_query": verdict.mine_query,
                "safe_query": verdict.safe_query,
            })
        return steps

    def _fill_steps(self):
        self.step_list.delete(0, "end")
        for i, step in enumerate(self.steps, start=1):
            r, c = step["cell"]
            symbol = {SAFE: "an toàn", MINE: "có mìn",
                      UNKNOWN_LABEL: "chưa rõ"}[step["label"]]
            self.step_list.insert("end", "%2d. (%d,%d) %s" % (i, r, c, symbol))

    def _fill_metrics(self, report):
        text = []
        text.append("trạng thái %-8s biến %d   mệnh đề %d"
                    % (report.status, report.n_vars, report.n_clauses))
        text.append("  câu đố %d   sự kiện %d   tổng mìn %d"
                    % (report.n_clauses_from_clues,
                       report.n_clauses_from_units,
                       report.n_clauses_from_total))
        text.append("lượt gọi SAT %d   quyết định %d   quay lui %d"
                    % (report.sat_calls, report.stats.decisions,
                       report.stats.backtracks))
        text.append("lan truyền %d   xung đột %d   độ sâu lớn nhất %d"
                    % (report.stats.propagations, report.stats.conflicts,
                       report.stats.max_depth))
        text.append("thời gian %.1f ms   bộ nhớ đỉnh %.3f MB"
                    % (report.time_s * 1000.0, report.peak_ram_mb))
        self.metrics.configure(state="normal")
        self.metrics.delete("1.0", "end")
        self.metrics.insert("1.0", "\n".join(text))
        self.metrics.configure(state="disabled")

    def _fill_chips(self, report):
        self.chip["safe"].configure(text=str(report.count_safe()))
        self.chip["mine"].configure(text=str(report.count_mine()))
        self.chip["unknown"].configure(text=str(report.count_unknown()))

    def _clear_panels(self):
        self.metrics.configure(state="normal")
        self.metrics.delete("1.0", "end")
        self.metrics.insert("1.0", "Chưa có số đo. Bấm Suy diễn để chạy bộ giải.")
        self.metrics.configure(state="disabled")
        self.step_list.delete(0, "end")
        for key in ("safe", "mine", "unknown"):
            self.chip[key].configure(text="0")
        self._set_detail("")

    # ------------------------------------------------------------------
    # Điều khiển phát lại
    # ------------------------------------------------------------------
    def _on_first(self):
        self._stop_auto()
        self.step_index = 0
        self._after_step_change()

    def _on_prev(self):
        self._stop_auto()
        if self.step_index > 0:
            self.step_index -= 1
            self._after_step_change()

    def _on_next(self):
        self._stop_auto()
        if self.step_index < len(self.steps):
            self.step_index += 1
            self._after_step_change()

    def _on_show_all(self):
        self._stop_auto()
        self.step_index = len(self.steps)
        self._after_step_change()

    def _on_play(self):
        if not self.steps:
            return
        self._stop_auto()
        if self.step_index >= len(self.steps):
            self.step_index = 0
            self._after_step_change()
        self._auto_tick()

    def _auto_tick(self):
        if self.step_index >= len(self.steps):
            self.auto_job = None
            self._update_controls()
            return
        self.step_index += 1
        self._after_step_change()
        self.auto_job = self.root.after(550, self._auto_tick)

    def _stop_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self._update_controls()

    def _after_step_change(self):
        self._paint_cells()
        self._update_controls()
        if 0 < self.step_index <= len(self.steps):
            index = self.step_index - 1
            self.step_list.selection_clear(0, "end")
            self.step_list.selection_set(index)
            self.step_list.see(index)
            step = self.steps[index]
            self.selected = step["cell"]
            self._set_detail(self._step_text(step, index))
            self._paint_cells()
        else:
            self.selected = None
            self._set_detail("Chưa hiện bước nào. Bấm Bước sau để xem.")
            self._paint_cells()

    def _step_text(self, step, index):
        r, c = step["cell"]
        lines = ["Bước %d/%d: ô (%d,%d) kết luận %s."
                 % (index + 1, len(self.steps), r, c, step["label"])]
        lines.append("Truy vấn KB ∧ M: %s. Truy vấn KB ∧ ¬M: %s."
                     % (step["mine_query"], step["safe_query"]))
        lines.append(step["evidence"])
        return "\n".join(lines)

    def _on_step_select(self, _event=None):
        selection = self.step_list.curselection()
        if not selection:
            return
        self._stop_auto()
        self.step_index = selection[0] + 1
        self._after_step_change()

    def _on_cell_click(self, r, c):
        self.selected = (r, c)
        self._paint_cells()
        visible = self._labels_visible()
        lab = visible.get((r, c))
        ch = self.board.cells[r][c]
        if ch != "?":
            self._set_detail("Ô (%d,%d) đã quan sát, giá trị %s." % (r, c, ch))
            return
        if lab is None:
            self._set_detail("Ô (%d,%d) chưa được xét. Bấm Suy diễn hoặc Bước sau."
                             % (r, c))
            return
        for step in self.steps:
            if step["cell"] == (r, c):
                index = self.steps.index(step)
                self._set_detail(self._step_text(step, index))
                return

    def _set_detail(self, text):
        self.detail.configure(state="normal")
        self.detail.delete("1.0", "end")
        self.detail.insert("1.0", text)
        self.detail.configure(state="disabled")

    def _set_status(self, title, note):
        self.status_label.configure(text=title)
        self.note_label.configure(text=note)

    def _update_controls(self):
        has_steps = bool(self.steps)
        state_next = "normal" if has_steps and self.step_index < len(self.steps) else "disabled"
        state_prev = "normal" if has_steps and self.step_index > 0 else "disabled"
        self.btn_next.configure(state=state_next)
        self.btn_prev.configure(state=state_prev)
        self.btn_first.configure(state=state_prev)
        self.btn_play.configure(state="normal" if has_steps else "disabled")
        self.btn_all.configure(state=state_next)


def launch(case_dir: str) -> None:
    root = tk.Tk()
    root.geometry("1132x822")
    MinesweeperApp(root, case_dir)
    root.mainloop()
