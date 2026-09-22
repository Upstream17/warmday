#!/usr/bin/env python3
"""Generate the extension icon, the README swatch strips, and the preview page.

Committed outputs:
  icon.png
  assets/swatches-light.png, assets/swatches-dark.png
  assets/preview.html            (self-contained; renders the 2x2 comparison)

Run only when the palette or the mark changes:  python tools/make-assets.py
Needs Pillow (`pip install pillow`). Supersampled 4x then downscaled so the
rounded corners and circles are antialiased.

The preview is a MOCK editor, not a VS Code screenshot: VS Code's CLI has no
--screenshot flag and a CDP capture needs an isolated --user-data-dir. The mock
paints each scope with the hex the theme actually assigns to that scope, so the
COLOURS are the theme's; the grammar->scope mapping is this file's simplified
tokenizer, so token PLACEMENT may differ slightly from VS Code's real grammar.
"""

from __future__ import annotations

import html
import json
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
EXT = os.path.dirname(HERE)
SS = 4  # supersample factor

# ---------------------------------------------------------------------------
# icon + swatches
# ---------------------------------------------------------------------------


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
    d.rectangle((0, 0, half, S), fill="#FAF4E5")          # light half
    d.rectangle((half, 0, S, S), fill="#15171C")          # dark half
    # horizon line (墨绿 on light, blue on dark)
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


# ---------------------------------------------------------------------------
# preview page: before / after, light / dark, on one Python file
# ---------------------------------------------------------------------------

PY_SAMPLE = '''"""单相/两相流道换热系数与水力特性计算。"""
from __future__ import annotations

import math
from functools import lru_cache

from .geometry import Geometry, K_ALL
from .properties import h2_sat, h2_state, water_state

BOILING_ENDPOINT_BLEND_QUALITY = 0.08
MIN_REYNOLDS = 250.0
HTC_RULES = {"median", "mean", "conservative"}


class StreamState:
    """流态与物性快照。"""

    def __init__(self, phase: str, quality: float = 0.0) -> None:
        self.phase = phase
        self.quality = quality


@lru_cache(maxsize=128)
def htc_for_stream(
    stream: int,
    P: float,
    h: float,
    mdot: float,
    layers: int,
    geom: Geometry,
    q_flux: float,
    htc_rule: str = "median",
) -> dict[str, float | str]:
    """单相/两相流道换热系数与水力特性计算。"""
    state = water_state(P, h) if stream < 0 else h2_state(P, h)
    n_channels = max(1, layers * geom.channels_per_layer)
    G = mdot / (n_channels * geom.area_channel)      # 质量流速 kg/(m^2 s)

    if stream >= 0 and state["phase"] == "two_phase":
        family = boiling_htc_family(P, h, G, geom.dh, q_flux)
        htc = float(family[htc_rule])
        _, _, beta = fin_area_ratios(geom, htc)
    else:
        htc = single_phase_htc(P, G, geom.dh, state["rho"], state["cp"])
        beta = 1.0

    assert htc > 0.0, f"非物理换热系数 {htc:.3f} W/(m^2 K)"
    return {"htc": htc, "beta": beta, "Re": G * geom.dh / state["mu"]}
'''

PY_KEYWORDS = set("""and as assert async await break class continue def del elif else except
finally for from global if import in is lambda nonlocal not or pass raise return try while
with yield None True False""".split())

# the palette as shipped in v0.1.0, kept only so the preview can show the fix
BEFORE = {
    "light": {"fg": "#435155", "kw": "#3F5548", "str": "#669900", "num": "#EE9900",
              "func": "#BF4615", "type": "#8A5A2B", "comment": "#6F7A70",
              "bg": "#FAF4E5", "line": "#68736A", "border": "#E7E2D4",
              "tab": "#F2EAD6", "accent": "#BF4615"},
    "dark": {"fg": "#D6D9DF", "kw": "#7FB0FF", "str": "#E0B87A", "num": "#FF8A5B",
             "func": "#F0603A", "type": "#5CA9D6", "comment": "#7E8794",
             "bg": "#15171C", "line": "#8B93A0", "border": "#2C313A",
             "tab": "#1B1E23", "accent": "#F0603A"},
}

# which scope each theme's JSON tokenColors entry paints
SCOPE_ROLE = {
    "Comment": "comment", "String": "str", "Number, constant": "num",
    "Keyword, storage": "kw", "Function": "func",
    "Type, class, interface": "type", "Variable and parameter": "fg",
    "Operator": "muted",
}


def theme_syntax(path: str, kind: str) -> dict[str, str]:
    """Pull the syntax roles straight out of the generated theme JSON."""
    d = json.load(open(path, encoding="utf-8"))
    pal = dict(BEFORE[kind])
    pal["bg"] = d["colors"]["editor.background"]
    pal["line"] = d["colors"]["editorLineNumber.foreground"]
    pal["border"] = d["colors"]["editorGroup.border"]
    pal["tab"] = d["colors"]["editorGroupHeader.tabsBackground"]
    pal["accent"] = d["colors"]["button.background"]
    pal["muted"] = d["colors"]["descriptionForeground"]
    for t in d["tokenColors"]:
        role = SCOPE_ROLE.get(t["name"])
        if role:
            pal[role] = t["settings"]["foreground"]
    return pal


# v0.1.2: the swatch strips used to be hand-written lists, and they silently went
# stale when the palette moved (v0.1.1 shipped swatches still advertising the
# v0.1.0 hexes). Build them from the generated JSON instead — same source as the
# themes themselves, so they cannot drift again.
SWATCH_KEYS = [
    ("background", "editor.background"),
    ("card", "sideBar.background"),
    ("border", "panel.border"),
    ("foreground", "editor.foreground"),
    ("muted", "descriptionForeground"),
    ("accent", "button.background"),
    ("selection", "editor.selectionBackground"),
    ("ok", "gitDecoration.addedResourceForeground"),
    ("warn", "editorWarning.foreground"),
    ("error", "editorError.foreground"),
    ("icon", "symbolIcon.folderForeground"),
]


def theme_swatch(path: str, kind: str) -> list[tuple[str, str]]:
    """(label, hex) pairs for the swatch strip, read from the theme JSON."""
    d = json.load(open(path, encoding="utf-8"))
    c = d["colors"]
    pal = theme_syntax(path, kind)
    pairs = [(label, c[key]) for label, key in SWATCH_KEYS[:7]]
    pairs += [("keyword", pal["kw"]), ("string", pal["str"]), ("number", pal["num"]),
              ("function", pal["func"]), ("type", pal["type"]), ("comment", pal["comment"])]
    pairs += [(label, c[key]) for label, key in SWATCH_KEYS[7:]]
    return pairs


def tokenize_py(src: str) -> list[tuple[str, str]]:
    """Tiny Python tokenizer -> [(text, kind)]. kind: plain/comment/str/num/kw/func/type/var."""
    out: list[tuple[str, str]] = []
    buf = ""
    i, n = 0, len(src)

    def flush() -> None:
        nonlocal buf
        if buf:
            out.append((buf, "plain"))
            buf = ""

    while i < n:
        c = src[i]
        if c == "#":
            flush()
            j = src.find("\n", i)
            j = n if j == -1 else j
            out.append((src[i:j], "comment"))
            i = j
            continue
        if src.startswith('"""', i) or src.startswith("'''", i):
            q = src[i:i + 3]
            j = src.find(q, i + 3)
            j = n if j == -1 else j + 3
            flush()
            out.append((src[i:j], "str"))
            i = j
            continue
        if c in "\"'":
            j = i + 1
            while j < n:
                if src[j] == "\\":
                    j += 2
                    continue
                if src[j] == c:
                    j += 1
                    break
                if src[j] == "\n":
                    break
                j += 1
            flush()
            out.append((src[i:j], "str"))
            i = j
            continue
        if c.isalpha() or c == "_":
            j = i
            while j < n and (src[j].isalnum() or src[j] == "_"):
                j += 1
            word = src[i:j]
            k = j
            while k < n and src[k] == " ":
                k += 1
            if word in PY_KEYWORDS:
                kind = "kw"
            elif k < n and src[k] == "(":
                kind = "func"
            elif word.isupper() and len(word) > 1:
                kind = "num"
            elif word[:1].isupper():
                kind = "type"
            else:
                kind = "var"
            flush()
            out.append((word, kind))
            i = j
            continue
        if c.isdigit():
            j = i
            while j < n and (src[j].isdigit() or src[j] in ".eE_"):
                j += 1
            flush()
            out.append((src[i:j], "num"))
            i = j
            continue
        buf += c
        i += 1
    flush()
    return out


def highlight(src: str, pal: dict[str, str]) -> list[str]:
    """Render the sample to HTML lines using the palette's hexes."""
    colour = {
        "comment": pal["comment"], "str": pal["str"], "num": pal["num"],
        "kw": pal["kw"], "func": pal["func"], "type": pal["type"],
        "var": pal["fg"], "plain": pal["fg"],
    }
    lines: list[str] = []
    cur: list[str] = []
    for text, kind in tokenize_py(src):
        style = f"color:{colour[kind]}"
        if kind == "comment":
            style += ";font-style:italic"
        parts = text.split("\n")
        for idx, part in enumerate(parts):
            if idx:
                lines.append("".join(cur))
                cur = []
            if part:
                cur.append(f'<span style="{style}">{html.escape(part)}</span>')
    lines.append("".join(cur))
    return lines


def editor_pane(title: str, pal: dict[str, str], lines: list[str], note: str) -> str:
    body = "".join(
        f'<div class="ln-row"><span class="ln">{i:3d}</span>'
        f'<span class="code">{c or "&nbsp;"}</span></div>'
        for i, c in enumerate(lines, 1)
    )
    return f'''
<section style="--bg:{pal['bg']};--fg:{pal['fg']};--line:{pal['line']};
                --border:{pal['border']};--tab:{pal['tab']};--accent:{pal['accent']}">
  <div class="pane-title">{title}<span class="note">{note}</span></div>
  <nav class="tabs">
    <div class="tab active">htc_stream.py</div>
    <div class="tab">geometry.py</div>
    <div class="tab">properties.py</div>
  </nav>
  <div class="editor">{body}</div>
  <div class="status"><span class="pill">WarmDay</span><span>Python</span>
    <span class="grow"></span><span>Ln 31, Col 5</span><span>UTF-8</span></div>
</section>'''


def _contrast(hexv: str, bg: str) -> float:
    def lum(x: str) -> float:
        ch = [int(x[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        ch = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in ch]
        return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]
    a, b = lum(hexv), lum(bg)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def _version() -> str:
    """Read the version from package.json so the preview caption cannot drift."""
    with open(os.path.join(EXT, "package.json"), encoding="utf-8") as fh:
        return json.load(fh)["version"]


def make_preview(path: str) -> None:
    light_new = theme_syntax(os.path.join(EXT, "themes", "warmday-light.json"), "light")
    dark_new = theme_syntax(os.path.join(EXT, "themes", "warmday-dark.json"), "dark")
    now = f"v{_version()} (now)"
    cells = [
        ("WarmDay Light", "v0.1.0 (what you first saw)", BEFORE["light"]),
        ("WarmDay Light", now, light_new),
        ("WarmDay Dark", "v0.1.0 (what you first saw)", BEFORE["dark"]),
        ("WarmDay Dark", now, dark_new),
    ]
    # Derived, never typed: hexes from the theme files, ratios computed.
    lo, ln = BEFORE["light"]["num"], light_new["num"]
    num_line = f"numbers go {lo} → {ln} ({_contrast(lo, '#FAF4E5'):.2f}:1 → {_contrast(ln, '#FAF4E5'):.2f}:1)"
    dnum, dtype = dark_new["num"], dark_new["type"]
    dark_line = f"numbers are {dnum} and types {dtype}"
    panes = "".join(
        editor_pane(f"{name} · {tag}", pal, highlight(PY_SAMPLE, pal), tag)
        for name, tag, pal in cells
    )
    doc = f'''<!doctype html><meta charset="utf-8"><title>WarmDay syntax revision</title>
<style>
  body {{ margin:0; background:#1a1a1a; font-family:"Segoe UI",-apple-system,sans-serif; }}
  .grid {{ display:grid; grid-template-columns:1fr 1fr; gap:18px; padding:18px; }}
  section {{ background:var(--bg); color:var(--fg); border-radius:10px;
             overflow:hidden; border:1px solid var(--border); }}
  .pane-title {{ padding:8px 14px; font-size:12px; font-weight:600;
                 color:var(--fg); background:var(--tab);
                 border-bottom:1px solid var(--border);
                 display:flex; justify-content:space-between; align-items:center; }}
  .pane-title .note {{ font-weight:400; opacity:.65; font-size:11px; }}
  nav.tabs {{ display:flex; background:var(--tab);
              border-bottom:1px solid var(--border); }}
  nav.tabs .tab {{ padding:5px 12px; font-size:11px; color:var(--fg); opacity:.6;
                   border-right:1px solid var(--border); }}
  nav.tabs .tab.active {{ background:var(--bg); opacity:1;
                          border-top:2px solid var(--accent); }}
  .editor {{ padding:8px 12px; font-family:"Cascadia Mono",Consolas,monospace;
             font-size:11.5px; line-height:1.5; }}
  .ln-row {{ display:flex; gap:12px; }}
  .ln {{ color:var(--line); width:26px; text-align:right; flex:0 0 26px;
         user-select:none; opacity:.8; }}
  .code {{ white-space:pre; }}
  .status {{ display:flex; gap:10px; align-items:center; padding:4px 12px;
             font-size:10.5px; background:var(--tab); color:var(--fg);
             border-top:1px solid var(--border); }}
  .status .pill {{ background:var(--accent); color:#fff; padding:0 6px;
                   border-radius:6px; font-weight:600; }}
  .status .grow {{ flex:1; }}
  h1 {{ color:#ddd; font-size:14px; font-weight:600; margin:18px 18px 0; }}
  p.cap {{ color:#999; font-size:11.5px; margin:6px 18px 0; line-height:1.6; }}
</style>
<h1>WarmDay — syntax palette revision (same Python file, both polarities)</h1>
<p class="cap">Mock editor, not a VS Code screenshot: each scope is painted with the
hex the theme assigns to it, so the colours are the theme's. Compare the left column
against the right. Light: <code>def</code> is plum instead of green, comments are a
real saturated green, and {num_line}. Dark: {dark_line}, and
comments are no longer a grey sage. (v0.1.1, not shown, was the intermediate step that
fixed the light keyword/ink collision with a green keyword — the user read it as the
wrong colour family, which is what v0.1.2 answers. v0.1.4 moved the light number off
amber because an amber number and the amber warning colour were dE 3.8 apart. v0.1.5
moved the dark type off amber because it was the SAME hex as the dark warning colour,
dE 0.0.)</p>
<div class="grid">{panes}</div>
'''
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(doc)
    print("wrote", os.path.relpath(path, EXT).replace(os.sep, "/"))


def main() -> None:
    os.makedirs(os.path.join(EXT, "assets"), exist_ok=True)
    make_icon(os.path.join(EXT, "icon.png"))

    light_json = os.path.join(EXT, "themes", "warmday-light.json")
    dark_json = os.path.join(EXT, "themes", "warmday-dark.json")
    make_swatch(os.path.join(EXT, "assets", "swatches-light.png"), "#FAF4E5",
                theme_swatch(light_json, "light"))
    make_swatch(os.path.join(EXT, "assets", "swatches-dark.png"), "#15171C",
                theme_swatch(dark_json, "dark"))
    make_preview(os.path.join(EXT, "assets", "preview.html"))


if __name__ == "__main__":
    main()
