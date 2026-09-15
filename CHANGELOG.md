# Changelog

All notable changes to **antigravity-theme** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned for 0.1.0

- VS Code theme extension (`vscode/package.json` + `themes/antigravity-light.json`):
  full workbench `colors` map + `tokenColors` TextMate scope map derived from
  `docs/palette.md`.
- Dark theme (blocked on SPEC.md §6 #1/#2).
- Hermes skin polish pass once the VS Code build proves the palette in a second client.

### Known to be deferred

From `SPEC.md` §5:

- Desktop backdrop/wallpaper image replacement (source-level patch, wiped by `hermes update`).
- Cross-machine theme sync.
- Any registry publication (Marketplace / Open VSX).

## [0.0.1] — 2026-09-15

### Added

- `hermes/antigravity.yaml` — 44-token Hermes skin: warm paper background `#FAF4E5`,
  slate ink `#435155`, burnt-orange accent `#BF4615` (94% of the source `#CB4B16` so the
  desktop's 4.5:1 accent guard passes it through untouched), plus a warm-charcoal
  `dark_colors` twin for CLI/TUI use in a dark terminal.
- `hermes/install.sh` + `hermes/install.ps1` — copy the skin into `$HERMES_HOME/skins/`
  and activate it with `hermes config set display.skin antigravity`.
- `docs/palette.md` — provenance for all 44 tokens: user-supplied anchors, pixel-sampled
  syntax colors, the four AA-adjusted chrome values, and the Hermes → VS Code key map.
- Project scaffold: README / SPEC / STATUS / CHANGELOG, `.gitignore`, MIT `LICENSE`.

### Verified

- `skin_engine.load_skin('antigravity')` → 44 color keys, 44 dark keys.
- `hermes skin list` → `* antigravity  user`; `hermes config get display.skin` → `antigravity`.
- Desktop pickup: `%APPDATA%\Hermes\Local Storage\leveldb\` contains
  `hermes-desktop-theme-v2 = "antigravity"` alongside the resolved palette
  (`background #faf4e5`, `primary #bf4615`, `card #f5f0e1`).

## Reference

- Palette source: Google Antigravity light theme (user screenshot, 2026-09-15).
- Hermes skin engine: `hermes_cli/skin_engine.py`; desktop converter:
  `apps/desktop/src/themes/skin.ts`; canonical token list: `apps/shared/src/skin.ts`.
