#!/usr/bin/env python3
"""Generate the extension icon, README swatch strips, and editor preview PNGs.

Committed outputs:
  icon.png
  assets/swatches-light.png, assets/swatches-dark.png
  assets/preview-light.png, assets/preview-dark.png

Run when the palette or the mark changes:  python tools/make-assets.py
Needs Pillow (`pip install pillow`) and Edge/Chrome for headless PNG rendering.
"""

from __future__ import annotations

import html
import json
import os
import shutil
import subprocess
import tempfile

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
    y = int(S * 0.755)
    d.rectangle((int(S * 0.09), y, half - int(S * 0.045), y + int(S * 0.035)),
                fill="#3F5548")
    d.rectangle((half + int(S * 0.045), y, int(S * 0.91), y + int(S * 0.035)),
                fill="#7FB0FF")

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
# Generic, privacy-free Python sample for README theme previews
# ---------------------------------------------------------------------------

PY_SAMPLE = '''"""Simple weather summary utilities for WarmDay theme preview."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence

DEFAULT_CITY = "Kyoto"
MAX_FORECAST_DAYS = 7
COMFORT_TEMP_C = 22.5


@dataclass(frozen=True)
class Forecast:
    city: str
    temp_c: float
    sunny: bool = True

    def label(self) -> str:
        mood = "clear sky" if self.sunny else "overcast"
        return f"{self.city}: {self.temp_c:.1f} C ({mood})"


def summarize_week(
    days: Sequence[Forecast],
    alerts: Mapping[str, str] | None = None,
) -> dict[str, float | int]:
    # Filter entries within the forecast window
    window = days[:MAX_FORECAST_DAYS]
    avg_temp = sum(d.temp_c for d in window) / max(1, len(window))
    sunny_days = sum(1 for d in window if d.sunny)
    return {"avg_temp": round(avg_temp, 2), "sunny_days": sunny_days}
'''

PY_KEYWORDS = set("""and as assert async await break class continue def del elif else except
finally for from global if import in is lambda nonlocal not or pass raise return try while
with yield""".split())

PY_LITERALS = {"True", "False", "None"}
PY_BUILTIN_TYPES = {"str", "int", "float", "bool", "dict", "list", "tuple", "set"}

SCOPE_ROLE = {
    "Comment": "comment",
    "String": "str",
    "Number, boolean": "num",
    "Constant": "const",
    "Keyword, storage": "kw",
    "Function": "func",
    "Type, class, interface": "type",
    "Variable and parameter": "fg",
    "Operator": "muted",
    "Decorator, annotation": "decorator",
}


def theme_palette(path: str) -> dict[str, str]:
    """Read workbench + syntax colours straight from a generated theme JSON."""
    d = json.load(open(path, encoding="utf-8"))
    c = d["colors"]
    pal = {
        "bg": c["editor.background"],
        "sidebar_bg": c["sideBar.background"],
        "activity_bg": c["activityBar.background"],
        "tab_bg": c["editorGroupHeader.tabsBackground"],
        "status_bg": c["statusBar.background"],
        "status_fg": c["statusBar.foreground"],
        "line_hl": c.get("editor.lineHighlightBackground", c["sideBar.background"]),
        "sel_bg": c.get("list.activeSelectionBackground", c["sideBar.background"]),
        "fg": c["editor.foreground"],
        "fg_strong": c.get("sideBarTitle.foreground", c["editor.foreground"]),
        "line": c["editorLineNumber.foreground"],
        "line_active": c.get("editorLineNumber.activeForeground", c["editor.foreground"]),
        "border": c["editorGroup.border"],
        "accent": c["button.background"],
        "accent_fg": c.get("button.foreground", "#FFFFFF"),
        "muted": c["descriptionForeground"],
        "icon": c.get("symbolIcon.folderForeground", c["editor.foreground"]),
        "ok": c["gitDecoration.addedResourceForeground"],
        "warn": c["editorWarning.foreground"],
        "error": c["editorError.foreground"],
    }
    for t in d["tokenColors"]:
        role = SCOPE_ROLE.get(t["name"])
        if role:
            pal[role] = t["settings"]["foreground"]
    pal.setdefault("const", pal["num"])
    pal.setdefault("decorator", pal["warn"])
    return pal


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


def theme_swatch(path: str) -> list[tuple[str, str]]:
    """(label, hex) pairs for the swatch strip, read from the theme JSON."""
    d = json.load(open(path, encoding="utf-8"))
    c = d["colors"]
    pal = theme_palette(path)
    pairs = [(label, c[key]) for label, key in SWATCH_KEYS[:7]]
    pairs += [
        ("keyword", pal["kw"]),
        ("string", pal["str"]),
        ("number", pal["num"]),
    ]
    if pal["const"] != pal["num"]:
        pairs.append(("constant", pal["const"]))
    pairs += [
        ("function", pal["func"]),
        ("type", pal["type"]),
        ("comment", pal["comment"]),
    ]
    pairs += [(label, c[key]) for label, key in SWATCH_KEYS[7:]]
    return pairs


def tokenize_py(src: str) -> list[tuple[str, str]]:
    """Tiny Python tokenizer -> [(text, kind)]."""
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
        if c == "@" and (i == 0 or src[i - 1] in "\n "):
            j = i + 1
            while j < n and (src[j].isalnum() or src[j] in "_."):
                j += 1
            flush()
            out.append((src[i:j], "decorator"))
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
            elif word in PY_LITERALS:
                kind = "num"
            elif word in PY_BUILTIN_TYPES:
                kind = "type"
            elif k < n and src[k] == "(":
                kind = "func"
            elif word.isupper() and len(word) > 1:
                kind = "const"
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
        "comment": pal["comment"],
        "str": pal["str"],
        "num": pal["num"],
        "const": pal["const"],
        "kw": pal["kw"],
        "func": pal["func"],
        "type": pal["type"],
        "decorator": pal["decorator"],
        "var": pal["fg"],
        "plain": pal["fg"],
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


def _version() -> str:
    with open(os.path.join(EXT, "package.json"), encoding="utf-8") as fh:
        return json.load(fh)["version"]


def _find_browser() -> str | None:
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        shutil.which("msedge"),
        shutil.which("chrome"),
        shutil.which("google-chrome"),
    ]
    for c in candidates:
        if c and os.path.isfile(c):
            return c
    return None


def make_theme_preview(theme_path: str, out_png: str, title: str) -> None:
    """Render a standalone, crisp 2x editor screenshot for one theme polarity."""
    pal = theme_palette(theme_path)
    lines = highlight(PY_SAMPLE.strip("\n"), pal)
    active_ln = 13

    rows = []
    for i, code in enumerate(lines, 1):
        cls = "ln-row active" if i == active_ln else "ln-row"
        rows.append(
            f'<div class="{cls}"><span class="ln">{i:2d}</span>'
            f'<span class="code">{code or "&nbsp;"}</span></div>'
        )
    body = "".join(rows)

    doc = f'''<!doctype html><meta charset="utf-8"><title>{html.escape(title)}</title>
<style>
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0; width: 960px; height: 708px; overflow: hidden;
    background: {pal['bg']};
    font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
  }}
  .window {{
    display: flex; flex-direction: column; width: 960px; height: 708px;
    background: {pal['bg']}; color: {pal['fg']};
    border: 1px solid {pal['border']};
  }}
  .titlebar {{
    height: 32px; background: {pal['tab_bg']}; border-bottom: 1px solid {pal['border']};
    display: flex; align-items: center; justify-content: space-between;
    padding: 0 14px; font-size: 12px; color: {pal['muted']};
  }}
  .dots {{ display: flex; gap: 7px; }}
  .dot {{ width: 10px; height: 10px; border-radius: 50%; background: {pal['border']}; }}
  .title-text {{ font-weight: 600; color: {pal['fg']}; letter-spacing: 0.2px; }}
  .badge {{ font-size: 11px; color: {pal['muted']}; }}
  .main {{ display: flex; flex: 1; min-height: 0; }}
  .sidebar {{
    width: 190px; background: {pal['sidebar_bg']};
    border-right: 1px solid {pal['border']};
    padding: 10px 0; font-size: 12px;
  }}
  .side-hdr {{
    padding: 2px 14px 8px; font-size: 10.5px; font-weight: 700;
    letter-spacing: 0.8px; color: {pal['muted']}; text-transform: uppercase;
  }}
  .tree-item {{
    padding: 4px 14px; color: {pal['fg']}; display: flex; align-items: center; gap: 7px;
  }}
  .tree-item.indent {{ padding-left: 26px; }}
  .tree-item.active {{
    background: {pal['sel_bg']}; color: {pal['fg_strong']}; font-weight: 600;
  }}
  .tree-item.mod {{ color: {pal['warn']}; }}
  .tree-item.add {{ color: {pal['ok']}; }}
  .dot-ic {{ width: 7px; height: 7px; border-radius: 2px; background: {pal['icon']}; opacity: .85; }}
  .editor-wrap {{ display: flex; flex-direction: column; flex: 1; min-width: 0; }}
  .tabs {{
    height: 33px; display: flex; background: {pal['tab_bg']};
    border-bottom: 1px solid {pal['border']};
  }}
  .tab {{
    padding: 0 14px; display: flex; align-items: center; font-size: 12px;
    color: {pal['muted']}; border-right: 1px solid {pal['border']};
  }}
  .tab.active {{
    background: {pal['bg']}; color: {pal['fg_strong']};
    border-top: 2px solid {pal['accent']}; font-weight: 600;
  }}
  .editor {{
    flex: 1; padding: 10px 0;
    font-family: "Cascadia Mono", Consolas, monospace;
    font-size: 12.5px; line-height: 1.52;
  }}
  .ln-row {{ display: flex; padding: 0 16px 0 8px; }}
  .ln-row.active {{ background: {pal['line_hl']}; }}
  .ln {{
    width: 30px; text-align: right; margin-right: 16px;
    color: {pal['line']}; user-select: none;
  }}
  .ln-row.active .ln {{ color: {pal['line_active']}; font-weight: 600; }}
  .code {{ white-space: pre; }}
  .status {{
    height: 24px; background: {pal['status_bg']}; color: {pal['status_fg']};
    border-top: 1px solid {pal['border']};
    display: flex; align-items: center; gap: 12px; padding: 0 12px;
    font-size: 11px;
  }}
  .pill {{
    background: {pal['accent']}; color: {pal['accent_fg']};
    padding: 1px 7px; border-radius: 4px; font-weight: 600; font-size: 10.5px;
  }}
  .grow {{ flex: 1; }}
</style>
<div class="window">
  <div class="titlebar">
    <div class="dots"><span class="dot"></span><span class="dot"></span><span class="dot"></span></div>
    <div class="title-text">{html.escape(title)}</div>
    <div class="badge">v{_version()}</div>
  </div>
  <div class="main">
    <aside class="sidebar">
      <div class="side-hdr">Explorer</div>
      <div class="tree-item"><span class="dot-ic"></span>warmday-demo</div>
      <div class="tree-item indent active">weather.py</div>
      <div class="tree-item indent mod">models.py</div>
      <div class="tree-item indent add">utils.py</div>
      <div class="tree-item indent">README.md</div>
    </aside>
    <div class="editor-wrap">
      <nav class="tabs">
        <div class="tab active">weather.py</div>
        <div class="tab">models.py</div>
        <div class="tab">utils.py</div>
      </nav>
      <div class="editor">{body}</div>
    </div>
  </div>
  <div class="status">
    <span class="pill">{html.escape(title)}</span>
    <span>main</span>
    <span class="grow"></span>
    <span>Ln {active_ln}, Col 7</span>
    <span>UTF-8</span>
    <span>Python</span>
  </div>
</div>
'''
    browser = _find_browser()
    if not browser:
        raise RuntimeError("No Chromium/Edge executable found for rendering preview PNGs")

    with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False) as tf:
        tf.write(doc)
        tmp_html = tf.name
    try:
        file_url = "file:///" + tmp_html.replace("\\", "/")
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            "--window-size=960,708",
            f"--screenshot={out_png}",
            file_url,
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        if os.path.exists(tmp_html):
            os.remove(tmp_html)
    print("wrote", os.path.relpath(out_png, EXT).replace(os.sep, "/"))


def main() -> None:
    os.makedirs(os.path.join(EXT, "assets"), exist_ok=True)
    make_icon(os.path.join(EXT, "icon.png"))

    light_json = os.path.join(EXT, "themes", "warmday-light.json")
    dark_json = os.path.join(EXT, "themes", "warmday-dark.json")
    make_swatch(os.path.join(EXT, "assets", "swatches-light.png"), "#FAF4E5",
                theme_swatch(light_json))
    make_swatch(os.path.join(EXT, "assets", "swatches-dark.png"), "#15171C",
                theme_swatch(dark_json))
    make_theme_preview(light_json, os.path.join(EXT, "assets", "preview-light.png"),
                       "WarmDay Light")
    make_theme_preview(dark_json, os.path.join(EXT, "assets", "preview-dark.png"),
                       "WarmDay Dark")


if __name__ == "__main__":
    main()
