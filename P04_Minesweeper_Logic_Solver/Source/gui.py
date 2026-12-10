"""Giao diện đồ hoạ đơn giản (Tkinter) để trực quan hoá bàn và kết quả suy diễn.

Chạy::

    python main.py gui
    python main.py gui --board tests/boards/b11_8x8_ngau_nhien.json

Chức năng:
  * chọn bàn từ bộ 16 bàn có sẵn hoặc mở tệp JSON bất kỳ;
  * bấm "Suy diễn" → mỗi ô chưa mở được tô màu SAFE (xanh) / MINE (đỏ) /
    UNKNOWN (xám) và hiện ký hiệu tương ứng;
  * hai tuỳ chọn giống dòng lệnh: "Dùng tổng mìn T" và "Hai truy vấn/ô"
    (chế độ hai tru vấn đúng nguyên văn đặc tả); panel Kết quả hiện cả số model
    đã được validator kiểm lại và số model sai;
  * bấm vào một ô để xem **chứng cứ**: truy vấn nào, UNSAT hay hai model đối
    chứng, căn cứ cục bộ;
  * "Nhật ký suy diễn" liệt kê từng bước; nút ◀ ▶ (hoặc phím ← →) phát lại,
    ô đang xét được khoanh vàng — dùng để demo trước lớp;
  * "Hiện bàn thật" hiện đáp án (nếu tệp có ``true_mines``) để đối chiếu.

Chỉ dùng thư viện chuẩn của Python (Tkinter), không cần cài thêm gì.
"""

from __future__ import annotations

import queue
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from .board import InvalidInput, Observation, load_observation
from .dpll import SolverOptions
from .entailment import MINE, SAFE, UNDETERMINED, classify
from .knowledge import build_kb
from .metrics import measure

FONT_UI = ("Segoe UI", 9)
FONT_SMALL = ("Segoe UI", 8)
FONT_CELL = ("Segoe UI Semibold", 12)
FONT_SYMBOL = ("Segoe UI", 13)

NUMBER_COLOR = {1: "#1a4fd6", 2: "#0b7a2f", 3: "#d40000", 4: "#6a0dad",
                5: "#8b0000", 6: "#008b8b", 7: "#222222", 8: "#666666"}

COLOR = {
    "open": "#e9ecef", "open_edge": "#adb5bd",
    "unknown": "#b8c4d0", "unknown_edge": "#6c7a89",
    "flag": "#f2c14e", "flag_edge": "#b58a12",
    "safe": "#b7e4c7", "safe_edge": "#2d6a4f",
    "mine": "#f7b3b3", "mine_edge": "#a4161a",
    "select": "#ff9f1c",
    "truth": "#c1121f",
}

VERDICT_TEXT = {SAFE: "an toàn", MINE: "có mìn", UNDETERMINED: "chưa kết luận"}


class MinesweeperGUI:
    """Cửa sổ chính của giao diện."""

    def __init__(self, root: tk.Tk, board_dir: Path | None = None,
                 board: str | None = None, auto_solve: bool = False) -> None:
        self.root = root
        self.board_dir = Path(board_dir) if board_dir else (
            Path(__file__).resolve().parents[1] / "tests" / "boards")
        self.obs: Observation | None = None
        self.kb = None
        self.result = None
        self.metrics = None
        self.steps: list[dict] = []
        self.step_index = -1
        self.selected: tuple[int, int] | None = None
        self.playing = False
        self.auto_solve = auto_solve    # tự suy diễn sau khi nạp bàn
        self._play_job: str | None = None
        self._resize_job: str | None = None
        self._cell = 44
        self._origin = (0, 0)

        root.title("P04 — Minesweeper Logic Solver")
        root.geometry("1220x780")
        root.minsize(1020, 660)
        self._build_ui()
        self._bind_keys()
        if board:
            self.load_path(Path(board))
        else:
            self._load_first_board()

    # ------------------------------------------------------------------ UI
    def _build_ui(self) -> None:
        style = ttk.Style()
        for theme in ("vista", "winnative", "clam"):
            if theme in style.theme_names():
                style.theme_use(theme)
                break
        style.configure("Solve.TButton", font=("Segoe UI Semibold", 9))

        bar = ttk.Frame(self.root, padding=(8, 6, 8, 0))
        bar.pack(fill="x")
        self.board_label = ttk.Label(bar, text="Bàn:", font=FONT_UI)
        self.board_label.pack(side="left")
        self.board_var = tk.StringVar()
        self.combo = ttk.Combobox(bar, textvariable=self.board_var, width=30,
                                  state="readonly", font=FONT_UI)  # height đặt sau
        self.combo.pack(side="left", padx=(4, 8))
        self.combo.bind("<<ComboboxSelected>>", self._on_combo)
        ttk.Button(bar, text="Mở tệp…", command=self.open_file).pack(side="left")

        self.use_total = tk.BooleanVar(value=True)
        ttk.Checkbutton(bar, text="Dùng tổng mìn T", variable=self.use_total,
                        command=self._on_total_changed).pack(side="left", padx=(16, 0))
        self.two_pass = tk.BooleanVar(value=False)
        ttk.Checkbutton(bar, text="Hai truy vấn/ô", variable=self.two_pass,
                        command=self._on_two_pass_changed).pack(side="left", padx=(12, 0))
        self.show_truth = tk.BooleanVar(value=False)
        ttk.Checkbutton(bar, text="Hiện bàn thật", variable=self.show_truth,
                        command=self._render).pack(side="left", padx=(12, 0))

        bar2 = ttk.Frame(self.root, padding=(8, 4, 8, 2))
        bar2.pack(fill="x")
        self.btn_solve = ttk.Button(bar2, text="Suy diễn  (Space)",
                                    style="Solve.TButton",
                                    command=self._solve_async)
        self.btn_solve.pack(side="left")
        self.btn_play = ttk.Button(bar2, text="▶ Tự chạy", command=self.toggle_play)
        self.btn_play.pack(side="left", padx=(14, 0))
        self.btn_first = ttk.Button(bar2, text="|◀", width=3,
                                    command=lambda: self.step_to(0))
        self.btn_prev = ttk.Button(bar2, text="◀", width=3,
                                   command=lambda: self.step_by(-1))
        self.btn_next = ttk.Button(bar2, text="▶", width=3,
                                   command=lambda: self.step_by(1))
        self.btn_last = ttk.Button(bar2, text="▶|", width=3,
                                   command=lambda: self.step_to(len(self.steps) - 1))
        for widget in (self.btn_prev, self.btn_next, self.btn_first, self.btn_last):
            widget.pack(side="left", padx=(4, 0))
        self.step_var = tk.StringVar(value="")
        ttk.Label(bar2, textvariable=self.step_var, font=FONT_SMALL).pack(
            side="left", padx=(12, 0))

        body = ttk.Frame(self.root, padding=(8, 4, 8, 4))
        body.pack(fill="both", expand=True)

        right = ttk.Frame(body, width=400)
        right.pack(side="right", fill="y", padx=(8, 0))
        right.pack_propagate(False)

        left = ttk.Frame(body)
        left.pack(side="left", fill="both", expand=True)
        self._build_legend(left)
        self.canvas = tk.Canvas(left, background="#f8f9fa",
                                highlightthickness=1, highlightbackground="#ced4da")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Button-1>", self._on_click)
        self.canvas.bind("<Configure>", self._on_resize)

        kb_box = ttk.LabelFrame(right, text=" Cơ sở tri thức ", padding=6)
        kb_box.pack(fill="x")
        self.kb_var = tk.StringVar(value="—")
        ttk.Label(kb_box, textvariable=self.kb_var, font=FONT_SMALL,
                  justify="left", wraplength=352).pack(anchor="w")

        res_box = ttk.LabelFrame(right, text=" Kết quả ", padding=6)
        res_box.pack(fill="x", pady=(6, 0))
        self.status_var = tk.StringVar(value="Chưa suy diễn")
        self.status_label = ttk.Label(res_box, textvariable=self.status_var,
                                      font=("Segoe UI Semibold", 10),
                                      wraplength=352)
        self.status_label.pack(anchor="w")
        self.counts_var = tk.StringVar(value="")
        ttk.Label(res_box, textvariable=self.counts_var, font=FONT_SMALL,
                  wraplength=352).pack(anchor="w")
        grid = ttk.Frame(res_box)
        grid.pack(fill="x", pady=(4, 0))
        self.stat_vars: dict[str, tk.StringVar] = {}
        for index, key in enumerate(("SAT calls", "Lan truyền", "Rẽ nhánh",
                                     "Mâu thuẫn", "Model kiểm", "Model sai",
                                     "Thời gian", "RAM đỉnh")):
            row, col = divmod(index, 2)
            ttk.Label(grid, text=key, font=FONT_SMALL, width=11).grid(
                row=row, column=col * 2, sticky="w")
            var = tk.StringVar(value="—")
            self.stat_vars[key] = var
            ttk.Label(grid, textvariable=var, font=FONT_SMALL, width=10).grid(
                row=row, column=col * 2 + 1, sticky="w")

        self.notebook = ttk.Notebook(right)
        self.notebook.pack(fill="both", expand=True, pady=(6, 0))

        evidence = ttk.Frame(self.notebook, padding=4)
        self.notebook.add(evidence, text="Chứng cứ")
        self.evidence_text = tk.Text(evidence, wrap="word", font=FONT_SMALL,
                                     relief="flat", background="#ffffff",
                                     padx=6, pady=6, width=1, height=6)
        self.evidence_text.pack(fill="both", expand=True)
        self.evidence_text.insert("1.0", "Bấm vào một ô trên bàn để xem chứng cứ.")
        self.evidence_text.configure(state="disabled")

        log = ttk.Frame(self.notebook, padding=4)
        self.notebook.add(log, text="Nhật ký suy diễn")
        self.log_list = tk.Listbox(log, font=FONT_SMALL, activestyle="none",
                                   selectmode="browse", exportselection=False,
                                   width=1, height=6)
        self.log_list.pack(fill="both", expand=True)
        self.log_list.bind("<<ListboxSelect>>", self._on_log_select)

        self.statusbar = ttk.Label(self.root, text="Sẵn sàng.", font=FONT_SMALL,
                                   anchor="w", padding=(10, 3))
        self.statusbar.pack(fill="x")

    def _build_legend(self, parent) -> None:
        legend = ttk.Frame(parent, padding=(2, 3))
        legend.pack(side="bottom", fill="x", before=None)
        items = [("#e9ecef", "đã mở"), (COLOR["unknown"], "chưa mở"),
                 (COLOR["flag"], "cờ F"), (COLOR["safe"], "SAFE (an toàn)"),
                 (COLOR["mine"], "MINE (có mìn)"), ("#dde1e6", "UNKNOWN (không đoán)")]
        for index, (color, label) in enumerate(items):
            box = tk.Frame(legend, width=12, height=12, background=color,
                           highlightthickness=1, highlightbackground="#6c757d")
            box.grid(row=0, column=index * 2, padx=(6, 3), pady=1)
            ttk.Label(legend, text=label, font=FONT_SMALL).grid(
                row=0, column=index * 2 + 1, padx=(0, 6))

    def _bind_keys(self) -> None:
        self.root.bind("<Left>", lambda e: self.step_by(-1))
        self.root.bind("<Right>", lambda e: self.step_by(1))
        self.root.bind("<space>", lambda e: self._solve_async())
        self.root.bind("<Control-o>", lambda e: self.open_file())

    # -------------------------------------------------------------- dữ liệu
    def _boards(self) -> list[Path]:
        if not self.board_dir.exists():
            return []
        return sorted(self.board_dir.glob("*.json"))

    def _load_first_board(self) -> None:
        boards = self._boards()
        names = [p.stem for p in boards]
        self.combo["values"] = names
        # Tk mặc định chỉ cao 10 dòng → phải nới cho thấy hết danh sách bàn
        self.combo.configure(height=max(10, min(len(names), 24)))
        self.board_label.configure(text=f"Bàn ({len(names)}):")
        if boards:
            self.load_path(boards[min(len(boards) - 1, 1)] if len(boards) > 1
                           else boards[0])
        else:
            self.statusbar.configure(text="Không thấy tests/boards/*.json")

    def _on_combo(self, _event=None) -> None:
        name = self.board_var.get()
        path = self.board_dir / f"{name}.json"
        if path.exists():
            self.load_path(path)

    def open_file(self) -> None:
        path = filedialog.askopenfilename(
            title="Chọn tệp JSON của bàn",
            initialdir=str(self.board_dir if self.board_dir.exists() else Path.cwd()),
            filetypes=[("JSON", "*.json"), ("Tất cả", "*.*")])
        if path:
            self.load_path(Path(path))

    def load_path(self, path: Path) -> None:
        try:
            obs = load_observation(path)
        except InvalidInput as exc:
            messagebox.showerror("Input không hợp lệ", str(exc))
            self.statusbar.configure(text=f"INVALID: {exc}")
            return
        self.obs = obs
        self.kb = None
        self.result = None
        self.metrics = None
        self.steps = []
        self.step_index = -1
        self.selected = None
        self.show_truth.set(False)
        if path.parent == self.board_dir:
            self.board_var.set(path.stem)
        else:
            self.board_var.set(path.name)
        self._fill_log()
        self._set_evidence_for(None)
        # Hiện thông tin CNF trước khi giải để thấy tác dụng của tuỳ chọn T.
        try:
            self.kb = build_kb(obs, use_total_mines=bool(self.use_total.get()))
        except Exception:                             # pragma: no cover
            self.kb = None
        self._update_panels()
        self._render()
        note = " · cảnh báo: " + obs.warnings[0] if obs.warnings else ""
        self.statusbar.configure(
            text=f"Đã nạp {path.name}: {obs.rows}×{obs.cols}, "
                 f"{len(obs.unknown_cells())} ô chưa mở, "
                 f"T = {obs.total_mines if obs.total_mines is not None else 'không rõ'}"
                 f"{note} — bấm Suy diễn (Space) để phân loại")
        if self.auto_solve:
            self._solve_async()

    # -------------------------------------------------------------- suy diễn
    def solve_now(self, use_total: bool | None = None,
                  two_pass: bool | None = None):
        """Chạy suy diễn đồng bộ (dùng cho kiểm thử).

        ``use_total``/``two_pass`` được truyền vào khi gọi từ luồng nền — biến Tk
        chỉ được đọc ở luồng giao diện.
        """
        if self.obs is None:
            return None
        obs = self.obs
        if use_total is None:
            use_total = bool(self.use_total.get())
        if two_pass is None:
            two_pass = bool(self.two_pass.get())
        kb = build_kb(obs, use_total_mines=bool(use_total))
        result, metrics = measure(
            lambda: classify(kb, SolverOptions(max_seconds=10.0),
                             total_budget_s=60.0, want_witness=True,
                             two_pass=bool(two_pass)))
        return kb, result, metrics

    def _on_two_pass_changed(self) -> None:
        """Đổi chế độ truy vấn: KB không đổi nên chỉ cần giải lại nếu đã có kết quả."""
        if self.result is not None:
            self._solve_async()
        else:
            self._update_panels()

    def _on_total_changed(self) -> None:
        """Đổi tuỳ chọn dùng T: dựng lại KB; chỉ giải lại nếu đã có kết quả."""
        if self.obs is None:
            return
        try:
            self.kb = build_kb(self.obs, use_total_mines=bool(self.use_total.get()))
        except Exception:                              # pragma: no cover
            self.kb = None
        if self.result is not None:
            self._solve_async()
            return
        self._update_panels()
        self._render()

    def _solve_async(self) -> None:
        if self.obs is None:
            return
        self.btn_solve.configure(state="disabled")
        self.statusbar.configure(text="Đang suy diễn…")
        use_total = bool(self.use_total.get())      # đọc biến Tk ở luồng giao diện
        two_pass = bool(self.two_pass.get())
        answers: queue.Queue = queue.Queue()
        self._queue = answers

        def work() -> None:
            try:
                answers.put(("ok", self.solve_now(use_total, two_pass)))
            except Exception as exc:                      # pragma: no cover
                answers.put(("err", exc))

        threading.Thread(target=work, daemon=True).start()
        self.root.after(60, self._poll_solve)

    def _poll_solve(self) -> None:
        """Chờ kết quả từ luồng nền (an toàn: mọi thao tác Tk ở luồng giao diện)."""
        try:
            kind, payload = self._queue.get_nowait()
        except queue.Empty:
            self.root.after(60, self._poll_solve)
            return
        if kind == "ok":
            self._solve_done(*payload)
        else:
            self._solve_failed(payload)

    def _solve_failed(self, exc: Exception) -> None:
        self.btn_solve.configure(state="normal")
        messagebox.showerror("Lỗi khi suy diễn", str(exc))
        self.statusbar.configure(text=f"Lỗi: {exc}")

    def _solve_done(self, kb, result, metrics) -> None:
        self.btn_solve.configure(state="normal")
        self.kb = kb
        self.result = result
        self.metrics = metrics
        self.steps = [{"r": r, "c": c, "verdict": verdict.status,
                       "evidence": verdict.evidence}
                      for (r, c), verdict in sorted(result.verdicts.items())]
        self.step_index = 0 if self.steps else -1
        self.selected = None
        self.step_var.set("")
        self._fill_log()
        self._update_panels()
        self._render()
        if self.steps:
            self.step_to(0)
        self.statusbar.configure(
            text=f"Xong: {result.status} · {result.count(SAFE)} SAFE, "
                 f"{result.count(MINE)} MINE, {result.count(UNDETERMINED)} UNKNOWN "
                 f"· {result.stats.get('sat_calls', 0)} tru vấn SAT "
                 f"· {metrics.elapsed_ms:.0f} ms")

    # --------------------------------------------------------------- panels
    def _update_panels(self) -> None:
        obs, kb, result = self.obs, self.kb, self.result
        if obs is None:
            self.kb_var.set("—")
            return
        if kb is None:
            unknown = len(obs.unknown_cells())
            self.kb_var.set(f"{obs.rows}×{obs.cols} · {unknown} ô chưa mở · "
                            f"T = {obs.total_mines if obs.total_mines is not None else 'không rõ'}")
        else:
            meta = kb.describe()
            self.kb_var.set(
                f"{obs.rows}×{obs.cols} · {len(obs.unknown_cells())} ô chưa mở\n"
                f"{meta['num_vars']} biến, {meta['num_clauses']} mệnh đề "
                f"({meta['aux_vars']} biến phụ)\n"
                f"{meta['clues']} ràng buộc số · "
                f"ExactlyK: {meta['exactlyk_subsets']} tập con + "
                f"{meta['exactlyk_sequential']} tuần tự\n"
                f"T = {obs.total_mines if obs.total_mines is not None else 'không rõ'}"
                f"{' (đang dùng)' if self.use_total.get() else ' (bỏ qua)'}")

        if result is None:
            self.status_var.set("Chưa suy diễn")
            self.status_label.configure(foreground="#343a40")
            self.counts_var.set("")
            for var in self.stat_vars.values():
                var.set("—")
            return

        label = {"SAT": "SAT — đã phân loại", "UNSAT": "UNSAT — dữ liệu mâu thuẫn",
                 "TIMEOUT": "TIMEOUT — hết ngân sách", "INVALID": "INVALID"}
        self.status_var.set(label.get(result.status, result.status))
        self.status_label.configure(
            foreground={"SAT": "#2d6a4f", "UNSAT": "#a4161a",
                        "TIMEOUT": "#b56a00"}.get(result.status, "#343a40"))
        self.counts_var.set(f"SAFE {result.count(SAFE)} · MINE {result.count(MINE)} "
                            f"· UNKNOWN {result.count(UNDETERMINED)}")
        stats = result.stats
        self.stat_vars["SAT calls"].set(str(stats.get("sat_calls", 0)))
        self.stat_vars["Lan truyền"].set(str(stats.get("propagations", 0)))
        self.stat_vars["Rẽ nhánh"].set(str(stats.get("branches", 0)))
        self.stat_vars["Mâu thuẫn"].set(str(stats.get("conflicts", 0)))
        self.stat_vars["Model kiểm"].set(str(stats.get("models_checked", 0)))
        self.stat_vars["Model sai"].set(str(stats.get("models_invalid", 0)))
        if self.metrics is not None:
            self.stat_vars["Thời gian"].set(f"{self.metrics.elapsed_ms:.0f} ms")
            self.stat_vars["RAM đỉnh"].set(f"{self.metrics.peak_ram_mb:.1f} MB")

    def _fill_log(self) -> None:
        self.log_list.delete(0, "end")
        for index, step in enumerate(self.steps, start=1):
            self.log_list.insert(
                "end", f"{index:2d}. ô ({step['r']},{step['c']}) → {step['verdict']}")

    def _set_evidence_for(self, cell: tuple[int, int] | None) -> None:
        text = self._evidence_text(cell) if cell else (
            "Bấm vào một ô trên bàn để xem chứng cứ.\n\n"
            "Màu: xanh = SAFE, đỏ = MINE, xám = UNKNOWN (không đoán).")
        self.evidence_text.configure(state="normal")
        self.evidence_text.delete("1.0", "end")
        self.evidence_text.insert("1.0", text)
        self.evidence_text.configure(state="disabled")

    def _evidence_text(self, cell: tuple[int, int]) -> str:
        r, c = cell
        lines = [f"Ô ({r}, {c}) — biến M_{r}_{c}"]
        if self.obs is not None:
            ch = self.obs.grid[r][c]
            if ch == "F":
                lines.append("Trạng thái: ô cờ 'F' — đã xác thực là mìn (không truy vấn).")
            elif ch != "?":
                nb = self.obs.neighbors(r, c)
                flags = sum(1 for p in nb if self.obs.grid[p[0]][p[1]] == "F")
                unk = sum(1 for p in nb if self.obs.grid[p[0]][p[1]] == "?")
                lines.append(f"Trạng thái: ô đã mở, số {ch} — {len(nb)} ô kề, "
                             f"{flags} cờ, {unk} ô chưa mở.")
                lines.append(f"Ràng buộc: đúng {int(ch) - flags} mìn trong {unk} ô chưa mở kề.")
            else:
                lines.append("Trạng thái: ô chưa mở.")
        if self.result is None:
            lines.append("\nChưa suy diễn — bấm “Suy diễn” (hoặc Space).")
            return "\n".join(lines)
        verdict = self.result.verdicts.get((r, c))
        if verdict is None:
            lines.append("\nKhông có trong danh sách truy vấn (ô đã mở hoặc ô cờ).")
            return "\n".join(lines)

        ev = verdict.evidence
        mode = ev.get("mode", "one_query")
        mode_text = ("hai truy vấn/ô (KB ∧ M, KB ∧ ¬M)" if mode == "two_pass"
                     else "một truy vấn/ô (dùng model mẫu)")
        lines.append(f"\nKết luận: {verdict.status} ({VERDICT_TEXT.get(verdict.status, '')})")
        lines.append(f"Chế độ: {mode_text}")
        lines.append(f"Phương pháp: {ev.get('method', '—')}")
        lines.append(f"Truy vấn: {ev.get('query', '—')}")
        lines.append(f"Kết quả: {ev.get('result', '—')}")
        for key, label in (("conflicts", "Mâu thuẫn"), ("decisions", "Quyết định"),
                           ("nodes", "Nút")):
            if key in ev:
                lines.append(f"{label}: {ev[key]}")
        if ev.get("explanation"):
            lines.append(f"\nGiải thích: {ev['explanation']}")
        rules = ev.get("local_rules") or []
        if rules:
            lines.append("\nCăn cứ cục bộ:")
            for rule in rules:
                lines.append(f"  • {rule}")
        witness = self.result.witnesses.get(f"{r},{c}")
        if witness:
            lines.append("\nHai model đối chứng (chỉ các ô chưa mở):")
            lines.append("  có mìn   : " + _fmt_model(witness["with_mine"]))
            lines.append("  không mìn: " + _fmt_model(witness["without_mine"]))
        return "\n".join(lines)

    # -------------------------------------------------------------- vẽ bàn
    def _render(self) -> None:
        self.canvas.delete("all")
        obs = self.obs
        if obs is None:
            return
        width = max(self.canvas.winfo_width(), 420)
        height = max(self.canvas.winfo_height(), 360)
        size = max(26, min(66, (width - 24) // obs.cols, (height - 40) // obs.rows))
        self._cell = size
        board_w, board_h = size * obs.cols, size * obs.rows
        ox = max(8, (width - board_w) // 2)
        oy = 10 if board_h <= height - 20 else max(4, (height - board_h) // 2)
        self._origin = (ox, oy)

        for r in range(obs.rows):
            for c in range(obs.cols):
                x0, y0 = ox + c * size, oy + r * size
                self._draw_cell(r, c, x0, y0, size)

    def _cell_style(self, r: int, c: int) -> tuple[str, str, str]:
        ch = self.obs.grid[r][c]
        if ch == "F":
            return COLOR["flag"], COLOR["flag_edge"], "F"
        if ch != "?":
            return COLOR["open"], COLOR["open_edge"], ch
        verdict = None
        if self.result is not None:
            v = self.result.verdicts.get((r, c))
            verdict = v.status if v else None
        if verdict == SAFE:
            return COLOR["safe"], COLOR["safe_edge"], "S"
        if verdict == MINE:
            return COLOR["mine"], COLOR["mine_edge"], "M"
        if verdict == UNDETERMINED:
            return "#dde1e6", COLOR["unknown_edge"], "?"
        if self.result is None:              # chưa suy diễn: hiện bàn gốc
            return COLOR["unknown"], COLOR["unknown_edge"], "?"
        return COLOR["unknown"], COLOR["unknown_edge"], ""

    def _draw_cell(self, r: int, c: int, x0: int, y0: int, size: int) -> None:
        fill, edge, text = self._cell_style(r, c)
        width = 2
        if self.selected == (r, c):
            width, edge = 3, COLOR["select"]
        if self.step_index >= 0 and self.step_index < len(self.steps):
            step = self.steps[self.step_index]
            if (step["r"], step["c"]) == (r, c):
                width, edge = 4, COLOR["select"]
        self.canvas.create_rectangle(x0 + 1, y0 + 1, x0 + size - 1, y0 + size - 1,
                                     fill=fill, outline=edge, width=width)

        ch = self.obs.grid[r][c]
        if text:
            color = COLOR["mine_edge"] if text == "M" else (
                COLOR["safe_edge"] if text == "S" else (
                    NUMBER_COLOR.get(int(ch), "#212529") if ch.isdigit() else "#212529"))
            font = FONT_CELL if ch.isdigit() else FONT_SYMBOL
            self.canvas.create_text(x0 + size / 2, y0 + size / 2, text=text,
                                    fill=color, font=font)

        if self.show_truth.get() and self.obs.true_mines and ch == "?":
            is_mine = (r, c) in self.obs.true_mines
            dot = COLOR["truth"] if is_mine else "#2d6a4f"
            radius = max(2.5, size / 12)
            cx, cy = x0 + size - radius - 4, y0 + radius + 4
            self.canvas.create_oval(cx - radius, cy - radius, cx + radius, cy + radius,
                                    fill=dot, outline=dot)

    def close(self) -> None:
        """Giải phóng biến Tk rồi đóng cửa sổ (tránh cảnh báo khi thoát)."""
        for job in ("_play_job", "_resize_job"):
            handle = getattr(self, job, None)
            if handle:
                try:
                    self.root.after_cancel(handle)
                except Exception:
                    pass
                setattr(self, job, None)
        for name in list(vars(self)):
            value = getattr(self, name, None)
            if isinstance(value, tk.Variable):
                try:
                    delattr(self, name)
                except Exception:
                    pass
        self.stat_vars.clear()
        try:
            self.root.destroy()
        except Exception:
            pass

    # ------------------------------------------------------------- tương tác
    def _on_resize(self, _event=None) -> None:
        """Vẽ lại khi cửa sổ đổi kích thước (gộp nhiều sự kiện liên tiếp)."""
        if self.obs is None:
            return
        if self._resize_job:
            self.root.after_cancel(self._resize_job)
        self._resize_job = self.root.after(60, self._render)

    def _on_click(self, event) -> None:
        if self.obs is None:
            return
        ox, oy = self._origin
        size = self._cell
        c = int((event.x - ox) // size)
        r = int((event.y - oy) // size)
        if not (0 <= r < self.obs.rows and 0 <= c < self.obs.cols):
            return
        self.selected = (r, c)
        self._set_evidence_for(self.selected)
        self._render()

    def _on_log_select(self, _event=None) -> None:
        selection = self.log_list.curselection()
        if selection:
            self.step_to(int(selection[0]))

    def step_by(self, delta: int) -> None:
        self.step_to(self.step_index + delta)

    def step_to(self, index: int) -> None:
        if not self.steps:
            return
        self.step_index = max(0, min(index, len(self.steps) - 1))
        step = self.steps[self.step_index]
        self.selected = (step["r"], step["c"])
        self._set_evidence_for(self.selected)
        self.log_list.selection_clear(0, "end")
        self.log_list.selection_set(self.step_index)
        self.log_list.see(self.step_index)
        self._render()
        self.step_var.set(f"Bước {self.step_index + 1}/{len(self.steps)}")
        self.statusbar.configure(
            text=f"Bước {self.step_index + 1}/{len(self.steps)}: "
                 f"ô ({step['r']},{step['c']}) → {step['verdict']}")

    def toggle_play(self) -> None:
        if self.playing:
            self.playing = False
            self.btn_play.configure(text="▶ Tự chạy")
            if self._play_job:
                self.root.after_cancel(self._play_job)
                self._play_job = None
            return
        if not self.steps:
            return
        self.playing = True
        self.btn_play.configure(text="⏸ Dừng")
        if self.step_index >= len(self.steps) - 1:
            self.step_to(0)
        self._auto_step()

    def _auto_step(self) -> None:
        if not self.playing:
            return
        if self.step_index >= len(self.steps) - 1:
            self.toggle_play()
            return
        self.step_by(1)
        self._play_job = self.root.after(550, self._auto_step)


def _fmt_model(model: dict[str, bool] | None) -> str:
    if not model:
        return "—"
    mines = [key for key, value in model.items() if value]
    if not mines:
        return "(không ô nào có mìn)"
    return ", ".join(f"({key})" for key in mines[:12]) + (
        f" … (+{len(mines) - 12})" if len(mines) > 12 else "")


def run(board_dir: str | Path | None = None, board: str | None = None) -> None:
    """Mở cửa sổ giao diện."""
    root = tk.Tk()
    MinesweeperGUI(root, Path(board_dir) if board_dir else None, board)
    root.mainloop()


if __name__ == "__main__":                                # pragma: no cover
    run()
