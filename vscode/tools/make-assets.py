#!/usr/bin/env python3
"""Generate the extension icon and the README swatch strips.

Committed outputs: icon.png, assets/swatches-light.png, assets/swatches-dark.png.
Run only when the palette or the mark changes:  python tools/make-assets.py

Needs Pillow (`pip install pillow`). Supersampled 4x then downscaled so the
rounded corners and circles are antialiased.
"""

from __future__ import annotations

import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
EXT = os.path.dirname(HERE)
SS = 4  # supersample factor


def rounded_mask(size: int, radius: int) -> Image.Image:
    m = Image.new("L", (size * SS, size * SS), 0)
    ImageDraw.Draw(m).rounded_rectangle(
        (0, 0, size * SS - 1, size * SS - 1), radius=radius * SS, fill=255
    )
    return m


def sun(d: ImageDraw.ImageDraw, cx: float, cy: float, r: float, fill: str,
        ray: str, rays: int = 8) -> None:
    """A sun: filled disc plus evenly spaced rays."""
    import math

    for i in range(rays):
        ang = math.tau * i / rays
        x0, y0 = cx + math.cos(ang) * r * 1.35, cy + math.sin(ang) * r * 1.35
        x1, y1 = cx + math.cos(ang) * r * 1.85, cy + math.sin(ang) * r * 1.85
        d.line((x0, y0, x1, y1), fill=ray, width=max(1, int(r * 0.22)))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)


def make_icon(path: str, size: int = 128) -> None:
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    half = S // 2
    # light half
    d.rectangle((0, 0, half, S), fill="#FAF4E5")
    # dark half
    d.rectangle((half, 0, S, S), fill="#15171C")
    # horizon line across both halves (墨绿 on light, blue on dark)
    y = int(S * 0.755)
    d.rectangle((int(S * 0.09), y, half - int(S * 0.045), y + int(S * 0.035)),
                fill="#3F5548")
    d.rectangle((half + int(S * 0.045), y, int(S * 0.91), y + int(S * 0.035)),
                fill="#7FB0FF")

    # one sun per half, each drawn on its own half-sized layer so it cannot bleed
    for x_off, fill in ((0, "#BF4615"), (half, "#F0603A")):
        layer = Image.new("RGBA", (half, S), (0, 0, 0, 0))
        sun(ImageDraw.Draw(layer), half * 0.5, S * 0.46, half * 0.23, fill, fill)
        img.paste(layer, (x_off, 0), layer)

    # keep only inside the rounded rect
    img = Image.composite(img, Image.new("RGBA", (S, S), (0, 0, 0, 0)),
                          rounded_mask(size, 20))
    img.resize((size, size), Image.LANCZOS).save(path)
    print("wrote", os.path.relpath(path, EXT).replace(os.sep, "/"))


def make_swatch(path: str, base: str, roles: list[tuple[str, str]]) -> None:
    """A wide strip: one rounded block per role, on the theme's own background."""
    bw, bh, pad = 96, 96, 10
    S = SS
    w = pad + len(roles) * (bw + pad)
    h = pad * 2 + bh
    img = Image.new("RGBA", (w * S, h * S), base)
    d = ImageDraw.Draw(img)
    for i, (_name, hexv) in enumerate(roles):
        x0 = (pad + i * (bw + pad)) * S
        d.rounded_rectangle((x0, pad * S, x0 + bw * S, (pad + bh) * S),
                            radius=14 * S, fill=hexv)
    img.resize((w, h), Image.LANCZOS).save(path)
    print("wrote", os.path.relpath(path, EXT).replace(os.sep, "/"))


def main() -> None:
    os.makedirs(os.path.join(EXT, "assets"), exist_ok=True)
    make_icon(os.path.join(EXT, "icon.png"))

    make_swatch(
        os.path.join(EXT, "assets", "swatches-light.png"), "#FAF4E5",
        [("background", "#FAF4E5"), ("card", "#F5F0E1"), ("border", "#E7E2D4"),
         ("foreground", "#435155"), ("muted", "#68736A"), ("accent", "#BF4615"),
         ("icon 墨绿", "#3F5548"), ("selection", "#F3DFCC"), ("string", "#669900"),
         ("number", "#EE9900"), ("ok", "#578000"), ("warn", "#A56300"),
         ("error", "#C0304F")],
    )
    make_swatch(
        os.path.join(EXT, "assets", "swatches-dark.png"), "#15171C",
        [("background", "#15171C"), ("card", "#1D1F24"), ("border", "#2C313A"),
         ("foreground", "#D6D9DF"), ("muted", "#8B93A0"), ("accent", "#F0603A"),
         ("icon blue", "#7FB0FF"), ("selection", "#3A2A22"), ("string", "#E0B87A"),
         ("number", "#FF8A5B"), ("ok", "#5CA9D6"), ("warn", "#E8A33D"),
         ("error", "#FF5C6C")],
    )


if __name__ == "__main__":
    main()
