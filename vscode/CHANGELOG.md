# Changelog

All notable changes to the **WarmDay** VS Code theme extension.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this
project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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
