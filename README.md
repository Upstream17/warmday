# 暖日 WarmDay

> One warm palette in two moods — **cream paper** (`#FAF4E5`) with a burnt-orange highlight,
> and a **cool lamplight** dark mode (`#15171C`) built from the same accent family.

### WarmDay Light

![WarmDay Light preview](./vscode/assets/preview-light.png)

![WarmDay Light palette](./vscode/assets/swatches-light.png)

### WarmDay Dark

![WarmDay Dark preview](./vscode/assets/preview-dark.png)

![WarmDay Dark palette](./vscode/assets/swatches-dark.png)

## What's in this repository

- **VS Code theme extension (`vscode/`)** — Ships both **WarmDay Light** and **WarmDay Dark**
  in one extension, compatible with **VS Code** and VS Code forks (**Antigravity**,
  **Cursor**, **Windsurf**, **VSCodium**) via Marketplace, Open VSX, or a `.vsix` package.
- **Palette & docs (`docs/palette.md`)** — Color ratios, WCAG AA adjustments, and
  workbench key mappings.

## Install

### From Marketplace / Open VSX

Search for **`WarmDay`** (`Upstream17.warmday`) in the Extensions panel.

### From `.vsix` (GitHub Releases or local build)

Download `warmday-0.1.7.vsix` from [Releases](https://github.com/Upstream17/warmday/releases)
(or package locally with `vsce package` inside `vscode/`), then install:

```bash
code --install-extension warmday-0.1.7.vsix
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

## Palette overview

| Role | Light | Dark |
|---|---|---|
| Background | `#FAF4E5` cream | `#15171C` cool near-black |
| Foreground | `#435155` ink (7.5:1) | `#D6D9DF` (12.7:1) |
| Accent | `#BF4615` burnt orange | `#F0603A` orange-red |
| Comment | `#337A55` | `#5FC98C` |

## Documentation map

- **[`vscode/README.md`](vscode/README.md)** — VS Code extension details, syntax palette, contrast & ΔE report.
- **[`vscode/CHANGELOG.md`](vscode/CHANGELOG.md)** — VS Code extension changelog.
- **[`docs/palette.md`](docs/palette.md)** — color details and mappings.

## License

MIT — see [`LICENSE`](LICENSE).
