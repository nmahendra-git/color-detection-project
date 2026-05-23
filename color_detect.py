import cv2
import numpy as np
import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

# ---------------------------------------------------------------------------
# Color dataset (140 named CSS / common colors)
# ---------------------------------------------------------------------------
COLORS = [
    ("Red",           255,   0,   0), ("Crimson",        220,  20,  60),
    ("Firebrick",     178,  34,  34), ("Dark Red",        139,   0,   0),
    ("Tomato",        255,  99,  71), ("Coral",          255, 127,  80),
    ("Orange Red",    255,  69,   0), ("Dark Orange",    255, 140,   0),
    ("Orange",        255, 165,   0), ("Gold",           255, 215,   0),
    ("Yellow",        255, 255,   0), ("Yellow Green",   154, 205,  50),
    ("Olive",         128, 128,   0), ("Green Yellow",   173, 255,  47),
    ("Lime",            0, 255,   0), ("Lime Green",      50, 205,  50),
    ("Green",           0, 128,   0), ("Forest Green",   34, 139,  34),
    ("Dark Green",      0, 100,   0), ("Spring Green",    0, 255, 127),
    ("Medium Spring",   0, 250, 154), ("Teal",            0, 128, 128),
    ("Dark Cyan",       0, 139, 139), ("Cyan",            0, 255, 255),
    ("Light Cyan",    224, 255, 255), ("Sky Blue",       135, 206, 235),
    ("Deep Sky Blue",   0, 191, 255), ("Dodger Blue",    30, 144, 255),
    ("Cornflower",    100, 149, 237), ("Steel Blue",      70, 130, 180),
    ("Royal Blue",     65, 105, 225), ("Blue",             0,   0, 255),
    ("Medium Blue",     0,   0, 205), ("Dark Blue",        0,   0, 139),
    ("Navy",            0,   0, 128), ("Midnight Blue",   25,  25, 112),
    ("Indigo",         75,   0, 130), ("Blue Violet",    138,  43, 226),
    ("Dark Violet",   148,   0, 211), ("Dark Orchid",    153,  50, 204),
    ("Purple",        128,   0, 128), ("Medium Purple",  147, 112, 219),
    ("Magenta",       255,   0, 255), ("Violet",         238, 130, 238),
    ("Plum",          221, 160, 221), ("Orchid",         218, 112, 214),
    ("Deep Pink",     255,  20, 147), ("Hot Pink",       255, 105, 180),
    ("Light Pink",    255, 182, 193), ("Pink",           255, 192, 203),
    ("Lavender",      230, 230, 250), ("Thistle",        216, 191, 216),
    ("White",         255, 255, 255), ("White Smoke",    245, 245, 245),
    ("Ghost White",   248, 248, 255), ("Floral White",   255, 250, 240),
    ("Snow",          255, 250, 250), ("Honeydew",       240, 255, 240),
    ("Azure",         240, 255, 255), ("Alice Blue",     240, 248, 255),
    ("Lavender Blush",255, 240, 245), ("Seashell",       255, 245, 238),
    ("Light Yellow",  255, 255, 224), ("Light Cyan",     224, 255, 255),
    ("Beige",         245, 245, 220), ("Old Lace",       253, 245, 230),
    ("Ivory",         255, 255, 240), ("Linen",          250, 240, 230),
    ("Misty Rose",    255, 228, 225), ("Light Gray",     211, 211, 211),
    ("Silver",        192, 192, 192), ("Dark Gray",      169, 169, 169),
    ("Gray",          128, 128, 128), ("Dim Gray",       105, 105, 105),
    ("Slate Gray",    112, 128, 144), ("Dark Slate Gray",47,  79,  79),
    ("Black",           0,   0,   0), ("Tan",            210, 180, 140),
    ("Wheat",         245, 222, 179), ("Bisque",         255, 228, 196),
    ("Sandy Brown",   244, 164,  96), ("Burlywood",      222, 184, 135),
    ("Khaki",         240, 230, 140), ("Dark Khaki",     189, 183, 107),
    ("Moccasin",      255, 228, 181), ("Peach Puff",     255, 218, 185),
    ("Navajo White",  255, 222, 173), ("Chocolate",      210, 105,  30),
    ("Sienna",        160,  82,  45), ("Brown",          165,  42,  42),
    ("Saddle Brown",  139,  69,  19), ("Maroon",         128,   0,   0),
    ("Peru",          205, 133,  63), ("Goldenrod",      218, 165,  32),
    ("Dark Goldenrod",184, 134,  11), ("Pale Goldenrod", 238, 232, 170),
    ("Light Steel Blue",176,196,222), ("Powder Blue",   176, 224, 230),
    ("Cadet Blue",     95, 158, 160), ("Medium Aqua",   102, 205, 170),
    ("Aquamarine",    127, 255, 212), ("Pale Green",     152, 251, 152),
    ("Light Green",   144, 238, 144), ("Dark Sea Green", 143, 188, 143),
    ("Medium Sea",     60, 179, 113), ("Sea Green",       46, 139,  87),
    ("Olive Drab",    107, 142,  35), ("Dark Olive",     85, 107,  47),
    ("Chartreuse",    127, 255,   0), ("Lawn Green",     124, 252,   0),
    ("Medium Slate",  123, 104, 238), ("Slate Blue",     106,  90, 205),
    ("Dark Slate Blue",72,  61, 139), ("Light Slate",   119, 136, 153),
    ("Light Blue",    173, 216, 230), ("Pale Turquoise", 175, 238, 238),
    ("Turquoise",      64, 224, 208), ("Medium Turquoise",72,209,204),
    ("Dark Turquoise",  0, 206, 209), ("Light Sea Green",32,178,170),
    ("Medium Orchid", 186,  85, 211), ("Rose Gold",      183, 110, 121),
    ("Salmon",        250, 128, 114), ("Light Salmon",   255, 160, 122),
    ("Dark Salmon",   233, 150, 122), ("Rosy Brown",     188, 143, 143),
    ("Indian Red",    205,  92,  92), ("Pale Violet Red",219,112,147),
    ("Medium Red",    205,  51,  51), ("Amber",          255, 191,   0),
]

df_colors = pd.DataFrame(COLORS, columns=["color_name", "R", "G", "B"])


def get_color_name(r, g, b):
    """Find the nearest named color using minimum distance in RGB space."""
    distances = np.sqrt(
        (df_colors["R"] - r) ** 2 +
        (df_colors["G"] - g) ** 2 +
        (df_colors["B"] - b) ** 2
    )
    idx = distances.idxmin()
    return df_colors.loc[idx, "color_name"]


def rgb_to_hex(r, g, b):
    return f"#{r:02X}{g:02X}{b:02X}"


def rgb_to_hsl(r, g, b):
    r_, g_, b_ = r / 255, g / 255, b / 255
    cmax, cmin = max(r_, g_, b_), min(r_, g_, b_)
    delta = cmax - cmin
    l = (cmax + cmin) / 2
    s = 0 if delta == 0 else delta / (1 - abs(2 * l - 1))
    if delta == 0:
        h = 0
    elif cmax == r_:
        h = 60 * (((g_ - b_) / delta) % 6)
    elif cmax == g_:
        h = 60 * (((b_ - r_) / delta) + 2)
    else:
        h = 60 * (((r_ - g_) / delta) + 4)
    return int(h), int(s * 100), int(l * 100)


# ---------------------------------------------------------------------------
# GUI Application
# ---------------------------------------------------------------------------
class ColorDetectorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Color Detector")
        self.root.geometry("900x640")
        self.root.configure(bg="#1a1a2e")
        self.root.resizable(True, True)

        self.cv_image = None       # original BGR image (numpy array)
        self.display_image = None  # PIL image for display
        self.tk_image = None
        self.scale_x = 1.0
        self.scale_y = 1.0

        self._build_ui()

    # ------------------------------------------------------------------
    # UI construction
    # ------------------------------------------------------------------
    def _build_ui(self):
        # ── Top bar ──────────────────────────────────────────────────
        top = tk.Frame(self.root, bg="#16213e", pady=10)
        top.pack(fill="x")

        tk.Label(top, text="🎨  Color Detector",
                 font=("Helvetica", 18, "bold"),
                 fg="#e94560", bg="#16213e").pack(side="left", padx=16)

        tk.Button(top, text="📂  Open Image",
                  command=self.open_image,
                  bg="#e94560", fg="white",
                  font=("Helvetica", 11, "bold"),
                  relief="flat", padx=12, pady=6,
                  cursor="hand2").pack(side="right", padx=16)

        # ── Main area ────────────────────────────────────────────────
        main = tk.Frame(self.root, bg="#1a1a2e")
        main.pack(fill="both", expand=True, padx=12, pady=8)

        # Left: canvas
        left = tk.Frame(main, bg="#1a1a2e")
        left.pack(side="left", fill="both", expand=True)

        tk.Label(left, text="Click anywhere on the image to detect a color",
                 font=("Helvetica", 9), fg="#8888aa", bg="#1a1a2e"
                 ).pack(anchor="w", pady=(0, 4))

        canvas_frame = tk.Frame(left, bg="#0f3460", bd=2, relief="flat")
        canvas_frame.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(canvas_frame, bg="#0f0f23",
                                cursor="crosshair", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Motion>", self.on_hover)

        self.placeholder = self.canvas.create_text(
            300, 220,
            text="Open an image to get started",
            fill="#444466", font=("Helvetica", 14))

        # Right: info panel
        right = tk.Frame(main, bg="#16213e", width=230,
                         bd=0, relief="flat")
        right.pack(side="right", fill="y", padx=(10, 0))
        right.pack_propagate(False)

        tk.Label(right, text="Color Info",
                 font=("Helvetica", 13, "bold"),
                 fg="#e94560", bg="#16213e").pack(pady=(14, 6))

        # Color swatch
        self.swatch = tk.Label(right, bg="#1a1a2e",
                               width=18, height=4, relief="flat")
        self.swatch.pack(pady=6, padx=16, fill="x")

        # Info fields
        fields = [
            ("Name",  "name_var"),
            ("HEX",   "hex_var"),
            ("RGB",   "rgb_var"),
            ("HSL",   "hsl_var"),
        ]
        self.vars = {}
        for label, varname in fields:
            row = tk.Frame(right, bg="#16213e")
            row.pack(fill="x", padx=14, pady=3)
            tk.Label(row, text=label + ":", width=5, anchor="w",
                     font=("Helvetica", 10),
                     fg="#8888aa", bg="#16213e").pack(side="left")
            var = tk.StringVar(value="—")
            self.vars[varname] = var
            tk.Label(row, textvariable=var, anchor="w",
                     font=("Helvetica", 10, "bold"),
                     fg="#e2e2f0", bg="#16213e",
                     wraplength=140).pack(side="left", padx=4)

        # Copy button
        tk.Button(right, text="Copy HEX",
                  command=self.copy_hex,
                  bg="#0f3460", fg="#e2e2f0",
                  font=("Helvetica", 10),
                  relief="flat", pady=5,
                  cursor="hand2").pack(pady=(10, 4), padx=16, fill="x")

        # History
        tk.Label(right, text="History",
                 font=("Helvetica", 11, "bold"),
                 fg="#e94560", bg="#16213e").pack(pady=(14, 4))

        self.history_frame = tk.Frame(right, bg="#16213e")
        self.history_frame.pack(padx=10, fill="x")

        self.history = []   # list of (hex, r, g, b)
        self.history_dots = []

        # ── Status bar ───────────────────────────────────────────────
        self.status_var = tk.StringVar(value="Ready — open an image to begin")
        tk.Label(self.root, textvariable=self.status_var,
                 font=("Helvetica", 9), fg="#666688",
                 bg="#1a1a2e", anchor="w", pady=4
                 ).pack(fill="x", padx=14)

    # ------------------------------------------------------------------
    # Image loading
    # ------------------------------------------------------------------
    def open_image(self):
        path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.webp *.tiff"),
                       ("All files", "*.*")]
        )
        if not path:
            return
        self.cv_image = cv2.imread(path)
        if self.cv_image is None:
            messagebox.showerror("Error", "Could not open image.")
            return

        self._display_image()
        self.status_var.set(f"Loaded: {os.path.basename(path)}  "
                            f"({self.cv_image.shape[1]}×{self.cv_image.shape[0]} px)")
        self.canvas.delete(self.placeholder)

    def _display_image(self):
        self.canvas.update_idletasks()
        cw = self.canvas.winfo_width() or 640
        ch = self.canvas.winfo_height() or 420

        h, w = self.cv_image.shape[:2]
        ratio = min(cw / w, ch / h)
        nw, nh = int(w * ratio), int(h * ratio)
        self.scale_x = w / nw
        self.scale_y = h / nh

        rgb = cv2.cvtColor(self.cv_image, cv2.COLOR_BGR2RGB)
        pil = Image.fromarray(rgb).resize((nw, nh), Image.LANCZOS)
        self.tk_image = ImageTk.PhotoImage(pil)

        self.canvas.delete("img")
        self.canvas.create_image(cw // 2, ch // 2,
                                 anchor="center",
                                 image=self.tk_image, tags="img")
        # store offset for click mapping
        self._img_x0 = cw // 2 - nw // 2
        self._img_y0 = ch // 2 - nh // 2

    # ------------------------------------------------------------------
    # Mouse events
    # ------------------------------------------------------------------
    def _canvas_to_pixel(self, cx, cy):
        px = int((cx - self._img_x0) * self.scale_x)
        py = int((cy - self._img_y0) * self.scale_y)
        h, w = self.cv_image.shape[:2]
        px = max(0, min(px, w - 1))
        py = max(0, min(py, h - 1))
        return px, py

    def on_hover(self, event):
        if self.cv_image is None:
            return
        px, py = self._canvas_to_pixel(event.x, event.y)
        b, g, r = self.cv_image[py, px]
        self.status_var.set(
            f"Pixel ({px}, {py})  →  RGB({r}, {g}, {b})  |  "
            f"HEX {rgb_to_hex(r, g, b)}")

    def on_click(self, event):
        if self.cv_image is None:
            return
        px, py = self._canvas_to_pixel(event.x, event.y)
        b, g, r = self.cv_image[py, px]
        self._update_panel(int(r), int(g), int(b))

    # ------------------------------------------------------------------
    # Panel update
    # ------------------------------------------------------------------
    def _update_panel(self, r, g, b):
        name = get_color_name(r, g, b)
        hex_ = rgb_to_hex(r, g, b)
        h, s, l = rgb_to_hsl(r, g, b)

        self.vars["name_var"].set(name)
        self.vars["hex_var"].set(hex_)
        self.vars["rgb_var"].set(f"rgb({r}, {g}, {b})")
        self.vars["hsl_var"].set(f"hsl({h}°, {s}%, {l}%)")
        self.swatch.configure(bg=hex_)

        self._add_history(hex_, r, g, b)

    def _add_history(self, hex_, r, g, b):
        # avoid duplicates
        existing = [h[0] for h in self.history]
        if hex_ in existing:
            return
        self.history.insert(0, (hex_, r, g, b))
        if len(self.history) > 12:
            self.history.pop()

        # rebuild dots
        for w in self.history_dots:
            w.destroy()
        self.history_dots.clear()

        for i, (hx, _, _, _) in enumerate(self.history):
            dot = tk.Label(self.history_frame, bg=hx,
                           width=3, height=1,
                           relief="flat", cursor="hand2")
            dot.grid(row=i // 4, column=i % 4, padx=3, pady=3)
            dot.bind("<Button-1>", lambda e, c=hx: self._pick_history(c))
            dot.bind("<Enter>", lambda e, d=dot, hc=hx:
                     d.configure(relief="raised"))
            dot.bind("<Leave>", lambda e, d=dot:
                     d.configure(relief="flat"))
            self.history_dots.append(dot)

    def _pick_history(self, hex_):
        r = int(hex_[1:3], 16)
        g = int(hex_[3:5], 16)
        b = int(hex_[5:7], 16)
        self._update_panel(r, g, b)

    # ------------------------------------------------------------------
    # Copy HEX
    # ------------------------------------------------------------------
    def copy_hex(self):
        val = self.vars["hex_var"].get()
        if val and val != "—":
            self.root.clipboard_clear()
            self.root.clipboard_append(val)
            self.status_var.set(f"Copied {val} to clipboard!")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ColorDetectorApp(root)
    root.mainloop()