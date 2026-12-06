# 暖日 WarmDay

> One warm palette in two moods — **cream paper** (`#FAF4E5`) with a burnt-orange highlight,
> and a **cool lamplight** dark mode (`#15171C`) built from the same accent family.

## What's in this repository

- **VS Code theme extension (`vscode/`)** — **Recommended / primary target**. Ships both
  **WarmDay Light** and **WarmDay Dark** in one extension, compatible with **VS Code** and
  VS Code forks (**Antigravity**, **Cursor**, **Windsurf**, **VSCodium**) via Marketplace,
  Open VSX, or a `.vsix` package.
- **Hermes skin & desktop plugin (`hermes/`, `desktop-plugin/`)** — Optional legacy target
  for Hermes Agent (single dual-polarity skin `hermes/warmday.yaml` + desktop installer
  plugin).
- **Palette & docs (`docs/palette.md`)** — Color provenance, WCAG AA adjustments, and
  workbench key mappings.

## Install — VS Code & forks (Antigravity, Cursor, Windsurf, VSCodium)

### From `.vsix` (GitHub Releases or local build)

Download `warmday-0.1.6.vsix` from [Releases](https://github.com/Upstream17/warmday/releases)
(or package locally with `vsce package` inside `vscode/`), then install:

```bash
code --install-extension warmday-0.1.6.vsix
```

Or in the editor: **Extensions ▸ `…` ▸ Install from VSIX…**

### Build from source

```bash
cd vscode
python tools/build-themes.py      # palette -> themes/*.json + contrast & ΔE report
python tools/make-assets.py       # -> icon.png, assets/*.png
npx @vscode/vsce package          # -> warmday-<version>.vsix
```

See [`vscode/README.md`](vscode/README.md) for the full syntax palette, contrast table, and
terminal ANSI colors.

## Install — Hermes Agent (optional)

> Kept for Hermes Agent v0.21.0+ users. Note: the VS Code extension above is the actively
> maintained target; Hermes skin colors reflect `v0.0.10`.

`hermes/warmday.yaml` is a single dual-polarity skin (dark base `colors` + `light_colors`
overlay, with no fixed `background:` so CLI/TUI adapts to your terminal):

```bash
git clone https://github.com/Upstream17/warmday.git
cd warmday
bash hermes/install.sh
# Windows PowerShell: .\hermes\install.ps1
```

The installer copies `hermes/warmday.yaml` into `$HERMES_HOME/skins/` (and
`desktop-plugin/warmday-theme/plugin.js` into `$HERMES_HOME/desktop-plugins/`), then runs
`hermes config set display.skin warmday`.

Revert with `hermes config set display.skin default`.

## Where the colors come from

Sampled from a Google Antigravity light theme screenshot (2026-09-15), then refined for
WCAG AA contrast and CIE76 ΔE token separation:

| Role | Light | Dark |
|---|---|---|
| Background | `#FAF4E5` cream | `#15171C` cool near-black |
| Foreground | `#435155` ink (7.5:1) | `#D6D9DF` (12.7:1) |
| Accent | `#BF4615` burnt orange | `#F0603A` orange-red |
| Comment | `#337A55` | `#5FC98C` |

## Documentation map

- **[`vscode/README.md`](vscode/README.md)** — VS Code extension details, syntax palette, contrast & ΔE report.
- **[`STATUS.md`](STATUS.md)** — project status, decision history, and verification notes.
- **[`SPEC.md`](SPEC.md)** — architecture and layout contract.
- **[`CHANGELOG.md`](CHANGELOG.md)** — version history.
- **[`docs/palette.md`](docs/palette.md)** — color provenance and mappings.

## License

MIT — see [`LICENSE`](LICENSE). The name "Antigravity" is Google's product name; the palette
is inspired by it and this project is not affiliated with Google.
