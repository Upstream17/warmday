# Antigravity Theme

> One warm-paper palette, three surfaces: a Hermes skin (CLI + TUI + desktop) and a
> VS Code theme extension (VS Code, Antigravity, Cursor, VSCodium, Windsurf).

| | |
|---|---|
| **English** | _(this file)_ |
| **中文** | _Not yet provided — internationalization deferred to v0.2.0_ |

## What you get

- **Hermes skin** — `hermes/antigravity.yaml`, 44 tokens, one file that repaints the
  CLI, the TUI and the desktop app at once (the Hermes skin engine pushes a single
  palette to every surface).
- **VS Code theme extension** — `vscode/` (light + dark), installable as a `.vsix`
  into VS Code and into VS Code forks such as Google Antigravity.
- **Documented palette** — `docs/palette.md` records where every color came from,
  which values were adjusted for WCAG AA, and how each maps to a VS Code workbench key.

## Where the colors come from

Sampled from a Google Antigravity light theme (user screenshot, 2026-09-15):

| Role | Hex | Source |
|---|---|---|
| Background | `#FAF4E5` | user-specified |
| Foreground | `#435155` | user-specified |
| Accent | `#CB4B16` | user-specified (shipped as `#BF4615`, see below) |
| keyword / string / number / comment | `#0077AA` / `#669900` / `#EE9900` / `#708090` | pixel-sampled from the screenshot's code block |

The accent ships one notch darker (`#BF4615`, 94% of the source hex): Hermes's desktop
token converter enforces 4.5:1 contrast for the accent against the sidebar, and the raw
`#CB4B16` scores 4.13:1 — feeding it in gets snapped to `#A23C12`, ~20% darker. The
VS Code build has no such guard and can use the raw hex.

## Install — Hermes skin

```bash
git clone https://github.com/<owner>/antigravity-theme.git
cd antigravity-theme
bash hermes/install.sh          # Windows PowerShell: .\hermes\install.ps1
```

The script copies `hermes/antigravity.yaml` into `$HERMES_HOME/skins/` and runs
`hermes config set display.skin antigravity`. The gateway repaints every surface
within about a second.

## Verify

```bash
hermes skin list                 # * antigravity  user  Antigravity — warm paper, slate ink, burnt orange
hermes config get display.skin   # antigravity
```

Revert with `hermes config set display.skin default`.

## Editing rule (read this before changing a color)

The repo copy is the source of truth; `$HERMES_HOME/skins/antigravity.yaml` is an
install target. `hermes skin set <key> <hex>` edits the **installed** file, so it will
drift from the repo. Change the color in `hermes/antigravity.yaml`, then re-run the
install script.

## Requirements

- Hermes Agent v0.21.0+ (skin engine with `light_colors` / `dark_colors` pairing).
- For the VS Code build: VS Code 1.80+ or any VS Code fork that accepts `.vsix`.

## Documentation map

- **`STATUS.md`** — current state, next step, open decisions. Read on every session handover.
- **`SPEC.md`** — the contract: architecture, file layout, install targets, boundaries.
- **`CHANGELOG.md`** — version log, Keep-a-Changelog format.
- **`docs/palette.md`** — provenance and mapping for every color.

## License

MIT — see `LICENSE`. The name "Antigravity" is Google's product name; the palette is
inspired by it and this project is not affiliated with Google.
