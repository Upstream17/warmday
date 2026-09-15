# VS Code theme extension (Phase 2 — not built yet)

This directory becomes the canonical, cross-client artifact: a standard VS Code theme
extension, so the palette works in VS Code **and** every VS Code fork that accepts a
`.vsix` (Google Antigravity, Cursor, VSCodium, Windsurf).

## What lands here

```
vscode/
├── package.json                     # extension manifest, contributes.themes[]
└── themes/
    ├── antigravity-light.json       # uiTheme: "vs"   — workbench colors + tokenColors
    └── antigravity-dark.json        # uiTheme: "vs-dark" — pending the dark-mode decision
```

## Why a VS Code extension is the right canonical form

- VS Code themes are the lingua franca of the VS Code family; one `.vsix` covers every
  fork. Hermes skins are Hermes-only.
- Hermes already **imports** VS Code themes (`apps/desktop/src/themes/vscode.ts`), so a
  VS Code theme authored here can also be imported back into Hermes — the reverse
  direction is the one that needs hand-mapping.

## Build + install locally

```bash
cd vscode
npx @vscode/vsce package          # → antigravity-theme-<version>.vsix
```

Then: Extensions panel → `…` → **Install from VSIX** (VS Code, or Antigravity).

## Inputs

Everything needed is already in `../docs/palette.md`:

- §1 anchors, §2 syntax colors, §3 AA-adjusted chrome values
- §4 the derived surface tokens (card / sidebar / input / selection)
- §6 the Hermes-token → VS Code-key map — start there, then fill the gaps
  (`terminal.ansi*`, git decoration colors, bracket-pair colors, diff editor)
