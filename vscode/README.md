# 暖日 WarmDay

> One warm palette in two moods — **cream paper** with a burnt-orange highlight, and a
> **cool lamplight** night built from the same accent family.

![WarmDay Light palette](./assets/swatches-light.png)

![WarmDay Dark palette](./assets/swatches-dark.png)

The palette was sampled from a screenshot of a Google Antigravity window. This extension is
an independent project and is **not affiliated with, endorsed by, or sponsored by Google.**

## The two themes

| | Background | Text | Accent | Icons |
|---|---|---|---|---|
| **WarmDay Light** | `#FAF4E5` cream | `#435155` ink (7.5:1) | `#BF4615` burnt orange | `#3F5548` 墨绿 |
| **WarmDay Dark** | `#15171C` cool near-black | `#D6D9DF` (12.7:1) | `#F0603A` orange-red | `#7FB0FF` blue |

Both are contributed by this one extension, so VS Code's **Auto / Light / Dark** switch
picks the right one for you — no second install.

## What's inside

- **~500 workbench colour keys** per theme: editor, side bar, activity bar, status bar,
  tabs, breadcrumbs, lists and trees, menus, quick input, inputs, dropdowns, checkboxes,
  badges, notifications, buttons, scrollbars, panel, peek view, settings, welcome page,
  git decorations, debug console, notebook, testing, charts, diff and merge editors,
  bracket-pair colourisation, and **all 16 terminal ANSI colours**.
- **TextMate `tokenColors`** for comments, strings, escapes, regexps, numbers, constants,
  keywords, storage, operators, functions, types/classes/interfaces, variables, properties,
  attributes, tags, decorators, Markdown, and diffs.
- **`semanticTokenColors`** so TypeScript/JavaScript class and method colouring stays on
  palette even without a language-server scope map.

## Light / dark

Pick either theme by name:

```
Preferences: Color Theme  →  WarmDay Light
Preferences: Color Theme  →  WarmDay Dark
```

Or set it in `settings.json`:

```json
{
  "workbench.colorTheme": "WarmDay Light"
}
```

To follow your OS light/dark setting automatically, install both and use
`"window.autoDetectColorScheme": true` with
`"workbench.preferredLightColorTheme": "WarmDay Light"` and
`"workbench.preferredDarkColorTheme": "WarmDay Dark"`.

## Install from a `.vsix`

Works in VS Code and in VS Code forks that accept a `.vsix` (Cursor, Windsurf, VSCodium,
Antigravity):

```bash
code --install-extension warmday-0.1.6.vsix
```

or **Extensions ▸ `…` ▸ Install from VSIX…**

## The syntax palette

Seven roles, each chosen so that **no two of them can be mistaken for one another**.
Contrast asks "can I read it"; colour difference asks "can I tell it apart" — and those are
different questions. The v0.1.0 build passed every contrast check while rendering `def` and
a parameter in what looked like the same colour, so the build now prints both tables.

| Role | Light | ΔE vs body ink | Dark | ΔE vs body ink |
|---|---|---|---|---|
| variable / parameter / property | `#435155` | — | `#D6D9DF` | — |
| keyword / storage | `#A932C7` | 88.0 | `#7FB0FF` | 43.8 |
| string / regexp | `#669900` | 75.9 | `#E0B87A` | 41.8 |
| number / boolean | `#9E5A00` | 64.9 | `#D291C8` | 40.9 |
| constant (uppercase) | `#B52B23` | 73.1 | `#D291C8` | 40.9 |
| function / method | `#BF4615` | 76.3 | `#F0603A` | 79.7 |
| type / class / interface | `#15856E` | 35.7 | `#9C7BE8` | 65.8 |
| comment (italic) | `#337A55` | 34.8 | `#5FC98C` | 52.6 |

Every number in this table is printed by `tools/build-themes.py` on each run — copy them
from the build output, never retype them by hand. The build prints a ΔE-vs-ink and a
ΔE-vs-warn column per role for exactly this reason.

**Every pair in both themes is ΔE ≥ 32** (CIE76). The weakest pairs are light `kw` vs `num`
(32.6) and dark `num` vs `type` (33.8). Worth noticing *where* the remaining tight spots
are: both are inside the purple region — light plum keyword against purple number, dark plum
number against violet type. The amber cluster that used to hold this spot is gone.

Four fixes worth naming, because they were the whole point of the v0.1.1 → v0.1.4 cycle:

- **Light keyword went green and back out.** v0.1.0 had it as `#3F5548`, the project's
  墨绿 — same lightness and saturation as the body ink (`#435155`), ΔE **11.5**, so `def`
  and a parameter rendered as one block. v0.1.1 fixed the collision by going to a
  saturated green (`#1C7A4A`), but you read it as the wrong family. v0.1.2 moves it
  to `#9B3D8F` plum — same hue degree as the dark theme's numeral — ΔE **106** from the
  comment, **44.6** from the error crimson.
- **Comments stay green — and are now properly saturated.** The light comment was
  `#57755B` (a grey-green, S 0.21) and the dark was `#8FBFA0` (S 0.28) — fine for a UI
  panel, weak for the colour a reader's eye scans first. Both are now a deeper, properly
  saturated green on the same hue (H149 light, H145 dark) as the project's 墨绿 brand.
  Light `#337A55`, dark `#5FC98C`.
- **The light number left amber for purple.** `#EE9900` was kept verbatim through v0.1.2
  as a fidelity-over-AA deviation at **2.08:1**; v0.1.3 darkened it to the amber `#A35C00`
  (4.68:1), and that amber sat ΔE **3.8** from the light `warn` colour, so a number and a
  warning squiggle wore the same colour. It is now `#A932C7` (H288 S0.75 V0.78, **4.82:1**),
  which puts ΔE **119.3** between a number and `warn`. Red was not available: next to the
  light `error` `#C0304F` a red collapses — `#8C2A38` measures ΔE **19.4** from it and
  `#8F2733` only **17.8** — so a red number would read as an error.
- **Dark had two blues and two oranges.** `type` was `#5CA9D6` next to the `#7FB0FF` keyword
  (ΔE 21.9) and `num` was `#FF8A5B` next to the `#F0603A` function (ΔE 17.3), so a Python
  file rendered as blue + orange + white. `num` is now plum `#D291C8`.

**A fifth fix, and the one that took longest to see: dark `type` was the dark `warn`.**
v0.1.1 moved dark `type` to `#E8A33D` — "an existing project hex", which was the mistake:
`#E8A33D` is also the dark `warn`. One hex, two unrelated slots, ΔE **0.0**, so a type name
and a warning squiggle were literally the same colour. v0.1.5 moves `type` to violet
`#9C7BE8` (5.47:1), ΔE **113.8** from `warn`. `warn` keeps the amber — "warning = amber" is
the universal convention and the terminal's `ansi_yellow` follows it. Violet rather than
teal because VS Code Dark+'s own type colour `#4EC9B0` measures ΔE **19.5** from this
theme's comment green, just under the floor, and pink collapses against the plum number
(ΔE 15.7–19.7). Cost, accepted: the dark theme now carries two purples — violet type and
plum number, ΔE 33.8 apart.

**The build now checks tokens against UI chrome, not just tokens against tokens.** That
0.0 collision survived two releases because the audit only compared syntax roles with each
other. The report prints the closest token for each of `warn` / `error` / `ok` and flags
anything under ΔE 20. First run on the current palette: light `warn` vs `type` 23.0, light
`error` vs `func` 35.9, **light `ok` vs `string` 12.6 — below the floor**; dark `warn` vs
`str` 26.2, dark `error` vs `func` 25.8, dark `ok` vs `kw` 21.9. The light `ok`/`string`
pair is pre-existing and both values are anchored (a sampled colour and an adjusted one),
so it is reported rather than changed.

## Contrast table

Everything clears 4.5:1 except three documented deviations, all in the light theme and all
pre-existing sampled or adjusted values.

| Role | Light | on `#FAF4E5` | Dark | on `#15171C` |
|---|---|---|---|---|
| Body text | `#435155` | 7.51:1 | `#D6D9DF` | 12.68:1 |
| Heading / strong | `#2F3B3C` | 10.56:1 | `#E8EBF1` | 15.01:1 |
| Muted | `#68736A` | 4.50:1 | `#8B93A0` | 5.79:1 |
| Comment | `#337A55` | 4.72:1 | `#5FC98C` | 8.73:1 |
| Accent | `#BF4615` | 4.66:1 | `#F0603A` | 5.50:1 |
| Keyword | `#A932C7` | 4.82:1 | `#7FB0FF` | 8.16:1 |
| String | `#669900` | 3.13:1 | `#E0B87A` | 9.65:1 |
| Number / Boolean | `#9E5A00` | 4.89:1 | `#D291C8` | 7.36:1 |
| Constant (uppercase) | `#B52B23` | 5.74:1 | `#D291C8` | 7.36:1 |
| Function | `#BF4615` | 4.66:1 | `#F0603A` | 5.50:1 |
| Type | `#15856E` | 4.15:1 | `#9C7BE8` | 5.47:1 |
| ok | `#578000` | 4.26:1 | `#5CA9D6` | 6.92:1 |
| warn | `#A56300` | 4.36:1 | `#E8A33D` | 8.31:1 |
| error | `#C0304F` | 5.07:1 | `#FF5C6C` | 5.98:1 |

### Contrast

Every syntax role clears 4.5:1 **except** the light theme's string colour, which is
sampled from the reference and kept: `string` 3.13:1. Two more light values sit in
AA-large territory — `ok` 4.26:1 and `warn` 4.36:1 — both pre-existing adjusted values.

The light number, which was the worst offender at **2.08:1** through v0.1.2, clears AA at
**4.82:1**; dark `type` clears it at **5.47:1**.

Neither is amber any more, and the reason is the same in both cases — an amber *token* was
wearing the amber *warning* colour. Light's number was ΔE **3.8** from light `warn` (now
**119.3**); dark's `type` was the *same hex* as dark `warn` (ΔE **0.0**, now **113.8**).
The build now prints the closest syntax token for each of `warn` / `error` / `ok`, so the
next one of these appears on a build rather than in a question.

Remaining tight spots between a token and a chrome colour: light `ok` vs `string` **12.6** —
below the floor, pre-existing and anchored, reported not changed; then light `warn` vs
`type` 23.0, dark `warn` vs `str` 26.2, dark `error` vs `func` 25.8, dark `ok` vs `kw` 21.9.

## Terminal colours

Two things worth knowing about the 16 ANSI slots, because this palette deliberately avoids
hue families in its UI:

- **Light theme, ANSI blue** is `#3F5548` — the 墨绿 icon colour. The light palette carries
  no blue by design (the reference's blue was de-blued throughout), so the blue slot reuses
  the colour it was de-blued into rather than reintroducing a hue the theme rejects. If you
  want a literal blue in the terminal, change `ansi_blue` / `ansi_bright_blue` in
  `tools/build-themes.py`.
- **Dark theme, ANSI green** is `#5FC98C` — the dark comment colour, which sits on the same
  brand hue (H145) as the light comment and the project's 墨绿. The dark UI itself has no
  green (success
  and "added" are a cool blue), but the terminal's green is a semantic slot that CLI tools
  rely on, so it keeps a real green.

## Building from source

```bash
pip install pillow                # only for the icon/swatch assets
python tools/build-themes.py      # palette table -> themes/*.json + a contrast report
python tools/make-assets.py       # -> icon.png, assets/*.png
npx @vscode/vsce package          # -> warmday-<version>.vsix
```

`tools/build-themes.py` holds the entire palette as one role table and the role → workbench
key map, so a colour is changed in exactly one place and the emitted contrast report is the
audit trail. The generated `themes/*.json` are committed.

## Source

The same palette ships as a Hermes Agent skin in the
[project repository](https://github.com/Upstream17/warmday) — one palette, two artifacts.

## License

MIT — see `LICENSE`. "Antigravity" is Google's product name, used here only to record where
the colours were sampled from.
