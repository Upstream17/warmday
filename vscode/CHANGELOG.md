# Changelog

All notable changes to the **WarmDay** VS Code theme extension.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this
project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.7] — 2026-12-06

Marketplace & README polish release.

### Changed

- Added clean, privacy-safe editor preview screenshots (`assets/preview-light.png` and `assets/preview-dark.png`) and updated swatch strips (`assets/swatches-light.png`, `assets/swatches-dark.png`) to match the v0.1.6 palette.
- Synced cleaned extension description, keywords, README, and MIT LICENSE for Marketplace / Open VSX publication.

## [0.1.6] — 2026-12-06

Light syntax refinement: separate `type`, uppercase constants, keywords, and numbers/booleans.

### Changed

- **Light `type` / class / interface: `#8A5A2B` → `#15856E`** (emerald-teal, `4.15:1`), separating types from burnt-orange functions (`#BF4615`, ΔE 94.4) without introducing heavy blue.
- **Light uppercase constants (`variable.readonly`, `property.readonly`, `constant.other`): `#A932C7` → `#B52B23`** (brick red, `5.74:1`), splitting constants off from booleans and numbers.
- **Light `kw` (keywords): `#9B3D8F` → `#A932C7`** (`4.82:1`), adopting the brighter purple.
- **Light `num` (numbers & `True`/`False`/`None`): `#A932C7` → `#9E5A00`** (caramel amber, `4.89:1`).
- Updated root `README.md` and `vscode/README.md` for public release.

## [0.1.5] — 2026-09-22

Dark `type` leaves amber for violet, breaking a collision where a type name and a warning
mark were literally the same colour.

### Changed

- **Dark `type` / class / interface: `#E8A33D` → `#9C7BE8`.** `#E8A33D` was already the dark
  `warn`, so one hex filled two unrelated slots and dark `type` vs `warn` measured ΔE **0.0**
  — a type name and a warning squiggle wore identical amber. `warn` keeps the amber
  ("warning = amber" is the universal convention, and the terminal's `ansi_yellow` follows
  it); `type` is what moves. New value H258 S0.47 V0.91 at **5.47:1**.

### Fixed

- **A syntax token can no longer share a colour with UI chrome unnoticed.** The build's
  separation audit only compared syntax roles against each other, so a token-vs-`warn`
  collision was invisible to it — this one survived two releases and was found by a user
  question. The report now prints, for each of `warn` / `error` / `ok`, the closest syntax
  token and its ΔE, flagging anything under 20.

### Measured effect

| | v0.1.4 | v0.1.5 |
|---|---|---|
| dark `type` contrast | 8.31:1 | **5.47:1** |
| dark `type` ΔE vs `warn` | **0.0** | **113.8** |
| dark `type` ΔE vs body ink | 67.5 | 65.8 |
| dark weakest role pair | 26.2 (`str` vs `type`) | **33.8** (`num` vs `type`) |

Both themes now sit at ΔE ≥ 32 on their weakest pair, and — worth noticing — both
bottlenecks are now inside the purple region: light plum keyword vs purple number (32.6),
dark plum number vs violet type (33.8). The amber cluster is gone.

### Found by the new check, not fixed

- **Light `ok` vs light `string` is ΔE 12.6** — below the 20 floor. Both are anchored values
  (`string #669900` is the user's sampled colour; `ok #578000` is an adjusted one), so this
  is reported rather than changed. Next tightest, both clearing the floor: light `warn` vs
  `type` 23.0, dark `warn` vs `str` 26.2.

### Also

- `tools/make-assets.py`'s preview caption now derives the dark line from the theme JSON
  (`numbers are #D291C8 and types #9C7BE8`). The hand-written version still said "types
  amber" one revision after that stopped being true.

### Files

- `warmday-0.1.5.vsix` — installed in VS Code and Antigravity
- `vscode/assets/compare-v0.1.4-to-v0.1.5.png` — the two-pane side-by-side

## [0.1.4] — 2026-09-22

Light number leaves amber for purple, which retires the warning-colour collision v0.1.3 introduced.

### Changed

- **Light `number` / `constant.numeric`: `#A35C00` → `#A932C7`.** The user rejected the
  amber/olive family outright ("你这个橄榄金不好看") and asked for red or purple. Red has no
  room here: next to the light `error` `#C0304F` a red collapses — `#8C2A38` (H351) measures
  ΔE **19.4** from it and `#8F2733` (H353) only **17.8**, so a red number would read as an
  error squiggle. Purple has the headroom: H288 S0.75 V0.78, **4.82:1**.

### Fixed

- **The v0.1.3 warning collision is gone.** At `#A35C00` the light number sat ΔE **3.8** from
  the light `warn` (`#A56300`) — a number and a warning squiggle wore the same colour. The
  purple number sits ΔE **119.3** from `warn`.

### Measured effect

| | v0.1.3 | v0.1.4 |
|---|---|---|
| light `number` contrast | 4.68:1 | **4.82:1** |
| light `number` ΔE vs `warn` | 3.8 | **119.3** |
| light `number` ΔE vs body ink | 66.5 | **88.0** |
| light weakest role pair | 22.3 (`num` vs `type`) | **32.6** (`kw` vs `num`) |

Every role pair in both themes still clears ΔE 20. The bottleneck moved rather than closed:
the light number stops being the weak link and the plum keyword becomes it.

### Known open item (not changed here)

- **Dark `type` and dark `warn` are the same hex** — `#E8A33D`, ΔE **0.0**. In the dark theme
  a type name and a warning squiggle wear the same amber: the same defect class as the light
  one fixed above, only total. Light has the milder version — `type` vs `warn` ΔE **23.0**,
  `func` vs `warn` ΔE **26.4**. Left alone because `warn` is a colour the user has not asked
  about.

### Also

- The build report now prints a **ΔE-vs-ink** and a **ΔE-vs-warn** column for every role, so
  the README tables can be pasted instead of retyped. The v0.1.2 README shipped four wrong ΔE
  cells precisely because that matrix was never printed anywhere.
- `tools/make-assets.py` now reads the version from `package.json` and computes the preview
  caption's hexes and ratios from the theme JSON, so the caption and the pane labels cannot
  drift. The v0.1.3 caption still described the amber number.
- Corrected a stale line in `README.md`: the dark terminal ANSI green was documented as
  `#8FBFA0`, but it has been `#5FC98C` since v0.1.2.

### Files

- `warmday-0.1.4.vsix` — installed in VS Code and Antigravity
- `vscode/assets/compare-v0.1.3-to-v0.1.4.png` — the two-pane side-by-side

## [0.1.3] — 2026-09-22

Light number colour darkened out of the AA deviation it had carried since v0.1.0.

### Changed

- **Light `number` / `constant.numeric`: `#EE9900` → `#A35C00`.** The reference's own
  amber had been kept verbatim as a documented fidelity-over-AA deviation at **2.08:1**.
  The user called it ("数字确实有点亮，可以暗化"). This is the same colour at
  V 0.93 → 0.64, hue 39° → 34° (a 5° drift), now **4.68:1 — it clears AA**.

### Side effect, stated rather than hidden

At that value the light number sits ΔE **3.8** from the light `warn` (`#A56300`) — a
number and a warning squiggle now wear nearly the same amber. `warn` was left alone: it
is a colour the user did not ask about, and moving it out of the amber family to restore
the separation would be a larger, unrequested change.

The alternative that fixes it is `#806C00` (olive, hue 51°): ΔE 22.9 from `warn`, worst
pair 24.9 instead of 22.3 — but it is a hue change rather than a darkening, so it was not
taken without asking. One word and it is a one-line change.

### Not fixed (still AA-large, all pre-existing)

Light `string` 3.13:1, `ok` 4.26:1, `warn` 4.36:1. All are sampled or previously adjusted
values that the user has not asked to move.

### Also

- The light theme now has **no** colour below AA-large.
- Light theme's weakest role pair is now `number` vs `type` at ΔE **22.3** (still above the
  20 floor); dark is unchanged at 26.2 (`string` vs `type`).
- Corrected four wrong ΔE cells that v0.1.2 shipped in `README.md` — the keyword row
  carried the keyword-vs-comment value (106.0) instead of keyword-vs-ink (59.1), and the
  type row carried type-vs-function (35.8) instead of type-vs-ink (44.3). All ΔE figures in
  the docs are now copied from the build output.

## [0.1.2] — 2026-09-22

Light keyword leaves the green family; both themes' comments are now real, saturated green.

### What changed, in the user's own words

- **Light keyword is no longer green.** v0.1.1 had moved it to a saturated green to fix a
  ΔE 11.5 collision with body ink — it was distinguishable, but the user read it as the
  wrong family ("不如使用偏向紫色，粉色的配色？我常用 Dark 默认的主题就是这个风格").
  Now `#9B3D8F` plum, sitting one hue degree away from the dark theme's plum numeral, so
  the plum family now reads across both polarities. dE **106** from the comment, **44.6**
  from the error crimson (a keyword must not resemble an error).
- **Comments are vivid green in both themes** ("这个 # 注释颜色，有点太过灰了，能不能
  鲜艳一点"). v0.1.1's `#57755B` light and `#8FBFA0` dark were grey-greens — fine for a
  UI panel, weak for the colour a reader's eye scans first. Both are now a deeper, properly
  saturated green on the same hue (H149 light, H145 dark) as the project's 墨绿 brand.
  - Light: `#57755B` → **`#337A55`** (H149 S0.58 V0.48, 4.72:1, italic)
  - Dark: `#8FBFA0` → **`#5FC98C`** (H145 S0.53 V0.79, 8.73:1, italic)
- **Dark terminal's ANSI green** follows the new comment green (`#5FC98C`) — the dark UI
  has no green for success / additions (those are a cool blue), but the terminal's green is
  a semantic slot, so it now names the same brand hue as the comment.

### Measured effect

| Pair | v0.1.0 | v0.1.1 | v0.1.2 |
|---|---|---|---|
| light `def` vs parameter | ΔE 11.5 | ΔE 42.7 | ΔE 106.0 |
| light weakest role pair | ΔE 11.5 | ΔE 23.2 (var vs comment) | **ΔE 34.8** (var vs comment) |
| dark `type` vs `keyword` | ΔE 21.9 | ΔE 59.7 | ΔE 59.7 (unchanged) |
| dark `num` vs `func` | ΔE 17.3 | ΔE 71.1 | ΔE 71.1 (unchanged) |
| dark weakest role pair | ΔE 17.3 | ΔE 26.2 (str vs type) | ΔE 26.2 (unchanged) |

Light's weakest pair has now risen to **34.8**, and the new bottleneck is func `#BF4615`
vs type `#8A5A2B` at 35.8 — two pre-existing user-given colours, i.e. nothing left to fix
without changing what you told me to keep.

### Process fix

The colour-strip swatches in `assets/swatches-{light,dark}.png` were hand-written lists,
and they silently went stale when the palette moved (v0.1.1 shipped swatches that still
advertised the v0.1.0 hexes). They are now generated from the theme JSON itself
(`tools/make-assets.py::theme_swatch`), reading the same keys that ship in the extension,
so they cannot drift again.

### Files

- `vscode/tools/build-themes.py` — palette table updated
- `vscode/tools/make-assets.py` — swatches now JSON-derived; preview shows v0.1.0 → v0.1.2
- `vscode/assets/compare-v0.1.0-to-v0.1.2.png` — the four-pane side-by-side
- `warmday-0.1.2.vsix` (57.3 KB) — installed in VS Code and Antigravity

### Not changed

- Hermes skin (`hermes/warmday.yaml`) and the desktop plugin — still v0.0.10 palette.
  Syncing the new syntax palette to the skin is a separate, not-yet-approved change.

## [0.1.1] — 2026-09-22

Syntax palette revision, driven by the user's own Python screenshot.

### Fixed

- **Light: `def` no longer looks like a parameter.** Keyword was 墨绿 `#3F5548`
  (H145 S0.26 V0.33) against body ink `#435155` (H193 S0.21 V0.33) — the same
  lightness and the same saturation, measuring only **ΔE 11.5**, so keywords and
  variable names read as one block of dark slate. Keyword is now `#1C7A4A`
  (H149 S0.77 V0.48): **ΔE 42.7** from the ink, still green (the palette's
  original intent for that slot), still 4.87:1 on cream.
- **Dark: two blues and two oranges collapsed the theme to two hues.** Sampled
  from the user's screenshot, a Python file rendered as blue + orange + white and
  nothing else. `type` moved from `#5CA9D6` blue to `#E8A33D` amber (ΔE from the
  keyword blue 21.9 → 59.7) and `num` moved from `#FF8A5B` orange to `#D291C8`
  plum (ΔE from the function orange 17.3 → 71.1).
- **Comments are green in both polarities**, per the user's call: light
  `#6F7A70` grey-green → `#57755B` muted green, dark `#7E8794` cool grey →
  `#8FBFA0` (the project's own dark-side sage). Both italic.

### Added

- A **CIE76 ΔE separation audit** in `tools/build-themes.py`, printed on every
  build next to the contrast table. Contrast asks "can I read it"; ΔE asks "can I
  tell it apart" — the v0.1.0 defects cleared every contrast check and were only
  visible as identical-looking tokens. The audit names the weakest role pair.
- Python-aware TextMate scopes (`support.function.builtin`, `meta.type.annotation`,
  `variable.annotation`, `variable.other.readwrite`, `constant.language.python`).
- `assets/preview.html` regenerated with a real Python sample (a heat-transfer
  module) and both polarities side by side.

### Changed

- Roles now measured (weakest pair per polarity): **Light** — every pair ΔE ≥ 20,
  weakest `var` vs `comment` at 23.2. **Dark** — every pair ΔE ≥ 20, weakest
  `string` vs `type` at 26.2.

## [0.1.0] — 2026-09-22

First release.

### Added

- **WarmDay Light** (`uiTheme: vs`) and **WarmDay Dark** (`uiTheme: vs-dark`) contributed
  by a single extension, so VS Code's Auto / Light / Dark switch resolves per setting.
- ~500 workbench colour keys per theme covering editor, side bar, activity bar, status bar,
  tabs, breadcrumbs, lists/trees, menus, quick input, inputs and dropdowns, checkboxes,
  badges, notifications, buttons, scrollbars, panel, peek view, settings, welcome page,
  git decorations, debug console, notebook, testing, charts, diff/merge editors,
  bracket-pair colourisation, sticky scroll, and all 16 terminal ANSI colours.
- TextMate `tokenColors` (26 rules) and `semanticTokenColors` for class, method, type,
  variable, keyword, string, number, comment and decorator roles.
- Generated from one palette table (`tools/build-themes.py`) so the JSON stays consistent
  with the Hermes skin and the contrast report is reproducible.

### Known deviations

- Light `constant.numeric` (`#EE9900`) is 2.08:1 on the cream background — the reference
  screenshot's own number colour, kept for fidelity rather than darkened.
- Light ANSI blue reuses the palette's de-blued 墨绿 (`#3F5548`); the light palette carries
  no blue by design. Dark ANSI green is a project sage (`#8FBFA0`), since the dark UI has
  no green of its own.
