#!/usr/bin/env python3
"""The project's logo: a flat blue tile with a simple white remote, drawn here so it can be built again.

  python3 dev/gen/logo.py && python3 dev/gen/round_icons.py

Writes the square masters (app/shared/web/icon-512.png, icon-192.png, icon-180.png, icon-maskable.png,
docs/img/icon.png and the two apps' res/drawable/icon.png); round_icons.py then cuts the corners where the picture
is rounded and builds the Mac / Windows icons. Needs Pillow.
"""
import pathlib
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[2]
S = 1024                                                             # the master's side; every file is a copy of it
K = 4                                                                # drawn 4x, then shrunk: smooth edges
BLUE = (47, 95, 214)                                                 # the site's blue (docs/css/site.css --fill), one flat colour
WHITE = (255, 255, 255)


def mark(d, cx, cy, s, bg):
    """The remote, centred at (cx, cy), s = its height: a white body and one round button.

    [bg] fills the button's hole: the tile's own colour, so nothing is drawn over the blue."""
    w, h = s * 0.58, s
    x0, y0 = cx - w / 2, cy - h / 2
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), s * 0.17, fill=WHITE)
    r = s * 0.085
    by = y0 + h * 0.30
    d.ellipse((cx - r, by - r, cx + r, by + r), fill=bg)


def art(scale=1.0, tile=True):
    """The icon at S x S: [scale] shrinks the mark (a maskable icon keeps Android's safe zone), [tile] False for an
    icon whose background is see-through (unused today, kept for the shape of the drawing)."""
    n = S * K
    img = Image.new("RGBA", (n, n), BLUE + (255,) if tile else (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if not tile:
        d.rounded_rectangle((0, 0, n - 1, n - 1), n * 0.22, fill=BLUE + (255,))
    mark(d, n / 2, n / 2, n * 0.58 * scale, BLUE)
    return img.resize((S, S), Image.LANCZOS)


def write(img, path, size, mode="RGBA"):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    img.resize((size, size), Image.LANCZOS).convert(mode).save(p, optimize=True)
    print("wrote", path)


def main():
    base = art()
    write(base, "app/shared/web/icon-512.png", 512)
    write(base, "app/shared/web/icon-192.png", 192)
    write(base, "app/shared/web/icon-180.png", 180, "RGB")            # a left square: iPhone rounds it itself
    write(art(0.72), "app/shared/web/icon-maskable.png", 512, "RGB")  # Android cuts it to the launcher's shape: the mark keeps its safe zone
    write(base, "docs/img/icon.png", 96)
    write(base, "app/android/src/main/res/drawable/icon.png", 192)
    write(base, "app/tvsetup/src/main/res/drawable/icon.png", 192)
    art(0.5).resize((48, 48), Image.LANCZOS).save("/tmp/logo-48.png")  # a look at the smallest size, not a file of the repo


if __name__ == "__main__":
    main()
