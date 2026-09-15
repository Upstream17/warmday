# SPEC — Antigravity Theme

> Technical specification for the Antigravity Theme project.
>
> **Audience**: a fresh agent session that has never seen this project. Read
> `STATUS.md` first for context and current state, then this file for the contract.

---

## §0. Three lines for the next session

1. **Goal**: ship one warm-paper palette as (a) a Hermes skin that themes CLI + TUI +
   desktop and (b) a VS Code theme extension that any VS Code-family client can install.
2. **Reference**: the Hermes skin engine (`hermes_cli/skin_engine.py`), the desktop's
   skin converter (`apps/desktop/src/themes/skin.ts`), and the canonical token list in
   `apps/shared/src/skin.ts` — all inside `%LOCALAPPDATA%\hermes\hermes-agent`.
3. **Match the baseline shape**: this project uses the standard Vibecoding 4-doc schema
   (README / SPEC / STATUS / CHANGELOG) plus `install.sh` + `install.ps1`; the only
   deviation is the dual deliverable (`hermes/` and `vscode/` sub-trees) instead of a
   single plugin directory.

---

## §1. Architecture (data flow)

```
docs/palette.md                     ← provenance: sampled hexes + AA adjustments
        │
        ├── hermes/antigravity.yaml   ← 44 skin tokens (single source)
        │        │
        │        └─ install.sh / install.ps1
        │                │  copy
        │                ▼
        │        $HERMES_HOME/skins/antigravity.yaml
        │                │  config.yaml: display.skin = antigravity
        │                ▼
        │        gateway (skin watcher) ──JSON-RPC──┬── CLI   (prompt_toolkit / Rich)
        │                                           ├── TUI   (Ink, fromSkin)
        │                                           └── Desktop (skinToDesktopTheme → CSS vars)
        │
        └── vscode/package.json + themes/*.json   ← NOT YET BUILT (see STATUS.md)
                 │  vsce package
                 ▼
             antigravity-theme-<version>.vsix
                 │  install
                 ▼
             VS Code / Antigravity / Cursor / VSCodium / Windsurf
```

Direction note: Hermes ships a **one-way importer** for VS Code themes
(`apps/desktop/src/themes/vscode.ts`, VS Code JSON → Hermes theme). There is no
exporter, so this project produces each artifact from the shared palette table rather
than converting between them.

---

## §2. File layout

### 2.1 Source of truth (this repo)

```
antigravity-theme/
├── README.md                     # public 1-pager
├── SPEC.md                       # this file
├── STATUS.md                     # live handover baton
├── CHANGELOG.md                  # version log
├── LICENSE                       # MIT
├── docs/palette.md               # every color + provenance + AA notes + VS Code mapping
├── hermes/
│   ├── antigravity.yaml          # the Hermes skin (44 tokens, light + dark twin)
│   ├── install.sh                # copy to $HERMES_HOME/skins/ + activate
│   └── install.ps1               # PowerShell equivalent
└── vscode/
    ├── package.json              # extension manifest (contributes.themes)
    └── themes/*.json             # workbench colors + tokenColors — NOT YET BUILT
```

### 2.2 Installed location (target)

| Artifact | Target | Activated by |
|---|---|---|
| Hermes skin | `$HERMES_HOME/skins/antigravity.yaml` (Windows: `%LOCALAPPDATA%\hermes\skins\`) | `hermes config set display.skin antigravity` |
| VS Code theme | `<extensions-dir>/<publisher>.antigravity-theme-<version>/` via `.vsix` | Extensions panel → pick the theme |

---

## §3. The palette contract

- **Role split** (user's stated preference — 橙色 highlight, 墨绿色按键):
  **墨绿 `#3F5548` drives structure** (`ui_accent` → desktop primary/secondary
  buttons, focus rings, active pills, headings; `syntax_keyword`).
  **橙 `#BF4615` drives highlight** (`ui_tool`, `input_rule`, `response_border`,
  `selection_bg`, `completion_menu_current_bg`, `status_bar_strong/bad`).
- **Light** (primary identity): background `#FAF4E5`, foreground `#435155`,
  borders `#E7E2D4`, sidebar `#F8F2E3`. The accent is 墨绿 `#3F5548` — 7.22:1 on
  the derived sidebar, so the desktop's 4.5:1 guard passes it through untouched.
  (The original accent was 橙 `#CB4B16`; it survives as the highlight color, at
  `#BF4615` = 94% of the source hex on cream.)
- **No blue anywhere** ("少用蓝色调"): `syntax_keyword #0077AA→#3F5548`,
  `shell_dollar #0077AA→#8A5A2B`, `syntax_comment #708090→#6F7A70`,
  `banner_dim #61737F→#68736A`, `status_bar_dim #5F7273→#5F6B63`.
- **Dark** (pending, see §6): the current build carries a `dark_colors` twin for
  **CLI/TUI use in a dark terminal** — warm charcoal `#1B1A17` with light 墨绿
  `#8FBFA0` structure and `#EE9900` highlight. The desktop ignores it
  (`skinToDesktopTheme` writes one palette into both `colors` and `darkColors`), so
  a proper desktop dark theme needs either a second skin YAML or a desktop-side user
  theme with real light/dark slots.
- **Syntax**: 墨绿 `#3F5548` keyword, `#669900` string, `#EE9900` number/type,
  `#6F7A70` comment — the string/number colors are verbatim samples from the source
  screenshot; the keyword slot was the blue that got de-blued.
- **Chrome/status** text is darkened where the sampled value fails AA on cream:
  warn `#EE9900→#A56300`, ok `#669900→#578000`, error `#DD4A68→#C0304F`,
  muted `#708090→#68736A`.

---

## §4. Verification checklist

Hermes skin:
1. `python -c "from hermes_cli import skin_engine as s; print(len(s.load_skin('antigravity').colors))"` → 44
2. `hermes skin list` shows `* antigravity  user`
3. `hermes config get display.skin` → `antigravity`
4. Desktop actually received it: the Electron localStorage leveldb
   (`%APPDATA%\Hermes\Local Storage\leveldb\`) contains key
   `hermes-desktop-theme-v2 = "antigravity"` plus the resolved palette
   (`background #faf4e5`, `primary #bf4615`).

VS Code theme (once built):
1. `npx @vscode/vsce package` exits 0 and emits a `.vsix`
2. Install the `.vsix`, reload, select the theme
3. Visual check in the editor + integrated terminal + a `.py`/`.ts` file for token colors

---

## §5. Out of scope

- Shipping a wallpaper/backdrop image. The desktop's decorative layer is a single
  hard-coded JPG (`apps/desktop/public/ds-assets/filler-bg0.jpg`) wired in
  `Backdrop.tsx`; replacing it is a source-level patch that `hermes update` overwrites.
- Server-side sync of themes between machines. Backup/migration = this repo plus the
  one `display.skin` line in `config.yaml`.
- Publishing to any registry (VS Code Marketplace / Open VSX) — requires the owner's
  publisher account and explicit approval; not part of the build.

---

## §6. Open decisions (blocking v0.2.0)

| # | Decision | Options |
|---|---|---|
| 1 | Where does the **dark** palette actually live? | (a) second Hermes skin `antigravity-dark.yaml` + a dark `variant` in the VS Code theme; (b) one VS Code extension with light+dark themes (VS Code-native) and two Hermes skins |
| 2 | Dark palette character | warm charcoal twin (`#1B1A17`, already drafted for CLI) vs a deeper neutral dark |
| 3 | Public naming | keep "Antigravity" (Google's product name — trademark risk on a public registry) vs a neutral display name with an "inspired by" note |
