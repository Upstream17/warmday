# Changelog

All notable changes to the **WarmDay** VS Code theme extension.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this
project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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
