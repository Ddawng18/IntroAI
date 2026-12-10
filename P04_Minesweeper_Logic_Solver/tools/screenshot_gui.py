"""Chụp ảnh giao diện để kiểm tra trực quan và dùng cho báo cáo.

    python tools/screenshot_gui.py                       # mặc định b11 (8×8)
    python tools/screenshot_gui.py --board b13_10x10_ngau_nhien --truth
"""

from __future__ import annotations

import argparse
import sys
import tkinter as tk
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from Source.console import setup_console           # noqa: E402
from Source.gui import MinesweeperGUI              # noqa: E402

setup_console()

FIG = ROOT / "outputs" / "figures"


def _dpi_scale() -> float:
    """Tỉ lệ DPI thật của màn hình (1.0, 1.25, 1.5 …).

    Tiến trình Python là DPI-unaware nên các API Win32 trả toạ độ đã chia cho hệ
    số này, còn ``ImageGrab`` lại chụp theo pixel vật lý → phải nhân lại.
    """
    try:
        import ctypes

        factor = ctypes.windll.shcore.GetScaleFactorForDevice(0)
        if factor:
            return factor / 100.0
    except Exception:
        pass
    try:
        import ctypes

        return ctypes.windll.user32.GetDpiForSystem() / 96.0
    except Exception:
        return 1.0


def _client_bbox(app: MinesweeperGUI) -> tuple[int, int, int, int]:
    """Toạ độ pixel **vật lý** của vùng client."""
    try:
        import ctypes
        from ctypes import wintypes

        hwnd = app.root.winfo_id()
        user32 = ctypes.windll.user32
        point = wintypes.POINT(0, 0)
        user32.ClientToScreen(hwnd, ctypes.byref(point))
        rect = wintypes.RECT()
        user32.GetClientRect(hwnd, ctypes.byref(rect))
        scale = _dpi_scale()
        return (int(point.x * scale), int(point.y * scale),
                int((point.x + rect.right) * scale),
                int((point.y + rect.bottom) * scale))
    except Exception:
        scale = _dpi_scale()
        x = int(round(app.root.winfo_rootx() * scale))
        y = int(round(app.root.winfo_rooty() * scale))
        w = int(round(app.root.winfo_width() * scale))
        h = int(round(app.root.winfo_height() * scale))
        return (x, y, x + w, y + h)


def capture(app: MinesweeperGUI, out: Path, settle: int = 6,
            max_width: int = 1240) -> Path:
    from PIL import ImageGrab

    app.root.lift()
    app.root.attributes("-topmost", True)
    for _ in range(settle):
        app.root.update_idletasks()
        app.root.update()
    bbox = _client_bbox(app)
    image = ImageGrab.grab(bbox=bbox)
    if image.width > max_width:                     # thu nhỏ cho vừa báo cáo
        ratio = max_width / image.width
        image = image.resize((max_width, int(image.height * ratio)),
                             resample=1)             # 1 = Image.LANCZOS
    image.save(out)
    print(f"đã lưu {out} ({image.width}×{image.height}, bbox={bbox})")
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--board", default="b11_8x8_ngau_nhien")
    parser.add_argument("--truth", action="store_true",
                        help="bật 'Hiện bàn thật' trước khi chụp")
    parser.add_argument("--step", type=int, default=2, help="dừng ở bước thứ mấy")
    parser.add_argument("--raw", action="store_true",
                        help="chỉ nạp bàn, không suy diễn (trạng thái ban đầu)")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    FIG.mkdir(parents=True, exist_ok=True)
    root = tk.Tk()
    root.geometry("1220x780+60+40")
    app = MinesweeperGUI(root, auto_solve=False)
    path = ROOT / "tests" / "boards" / f"{args.board}.json"
    app.load_path(path)
    if args.raw:
        out = Path(args.out) if args.out else FIG / "gui_ban_goc.png"
        capture(app, out)
        app.close()
        return 0
    kb, result, metrics = app.solve_now()
    app._solve_done(kb, result, metrics)
    app.step_to(args.step)
    if args.truth:
        app.show_truth.set(True)
        app._render()
    out = Path(args.out) if args.out else (
        FIG / ("gui_ban_that.png" if args.truth else "gui_ket_qua.png"))
    capture(app, out)
    root.destroy()
    return 0


if __name__ == "__main__":
    sys.exit(main())
