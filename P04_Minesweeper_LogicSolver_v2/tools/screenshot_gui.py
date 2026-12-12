# -*- coding: utf-8 -*-
"""Chụp ảnh giao diện để đưa vào báo cáo.

Chạy:
    python tools/screenshot_gui.py
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk

from Source.gui import MinesweeperApp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "outputs", "figures")
CASE_DIR = os.path.join(ROOT, "tests", "boards")


def _trim(image):
    """Cắt bỏ phần nền màn hình quanh cửa sổ."""
    rgb = image.convert("RGB")
    width, height = rgb.size
    pixels = rgb.load()

    def light(x, y):
        r, g, b = pixels[x, y]
        return r + g + b > 330

    step = 6
    rows = []
    for y in range(height):
        total = 0
        hits = 0
        for x in range(0, width, step):
            total += 1
            if light(x, y):
                hits += 1
        if hits > total * 0.6:
            rows.append(y)
    cols = []
    for x in range(width):
        total = 0
        hits = 0
        for y in range(0, height, step):
            total += 1
            if light(x, y):
                hits += 1
        if hits > total * 0.6:
            cols.append(x)
    if not rows or not cols:
        return image
    return image.crop((cols[0], rows[0], cols[-1] + 1, rows[-1] + 1))


def grab(root, path):
    """Chụp cửa sổ, tự cắt phần nền thừa.

    Tk đếm theo điểm ảnh lô-gíc còn ImageGrab chụp theo điểm ảnh vật lý, nên
    phải nhân với tỉ lệ màn hình, nếu không ảnh sẽ bị hụt bên phải và bên dưới.
    """
    from PIL import ImageGrab
    root.update_idletasks()
    root.update()
    time.sleep(0.35)

    screen = ImageGrab.grab()
    scale = screen.size[0] / float(root.winfo_screenwidth())

    x = root.winfo_rootx()
    y = root.winfo_rooty()
    w = root.winfo_width()
    h = root.winfo_height()
    pad = 26
    box = (int((x - pad) * scale), int((y - pad) * scale),
           int((x + w + pad) * scale), int((y + h + pad) * scale))
    image = ImageGrab.grab(bbox=box)
    image = _trim(image)
    image.save(path)
    print("đã lưu", path, image.size, "tỉ lệ", round(scale, 3))


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    root = tk.Tk()
    app = MinesweeperApp(root, CASE_DIR)
    root.geometry("1132x822+80+60")
    root.attributes("-topmost", True)
    root.update()

    # Chọn bảng 7x7 có nhiều ô chưa biết để nhìn rõ ba loại nhãn.
    keys = app.case_keys
    for name in ("b11_7x7_ngau_nhien", "b09_6x6_ngau_nhien"):
        if name in keys:
            app.case_box.current(keys.index(name))
            app._load_selected()
            break

    grab(root, os.path.join(OUT_DIR, "gui_1_chua_chay.png"))

    app.btn_solve.invoke()
    grab(root, os.path.join(OUT_DIR, "gui_2_ket_qua.png"))

    app._on_first()
    for _ in range(5):
        app._on_next()
    grab(root, os.path.join(OUT_DIR, "gui_3_dang_phat_lai.png"))

    root.destroy()


if __name__ == "__main__":
    main()
