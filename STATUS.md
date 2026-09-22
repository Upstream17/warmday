# STATUS — warmday

> **Cross-session alignment doc.** Read on every session handover.
> Keep this **short, live, rewriteable**.

---

## Handoff — read this first (next session)

**State**: all work is on disk in this repo and installed into `$HERMES_HOME`, but **nothing is
committed** — `git status` shows modified `CHANGELOG.md` / `STATUS.md` /
`desktop-plugin/warmday-theme/plugin.js` / `hermes/install.{sh,ps1}` / `hermes/warmday.yaml` and a
deleted `hermes/warmday-dark.yaml`.

1. **Start Phase 2** (below): build `vscode/` — that is the publishable artifact and the whole
   point of the project. Everything Hermes-side is done and verified.
2. **Open asks for the user** (do not decide these yourself):
   - commit + tag `v0.0.9` / `v0.0.10`? (repo convention is one tag per version)
   - `display.interface: cli → tui`? (only way to get real light-terminal adaptation; the classic
     CLI is now authored dark, which is correct for this machine)
   - restart the desktop app once so the installer plugin writes the desktop card.
3. **Do not re-investigate**: the CLI-vs-TUI polarity split, the `background:`-pins-polarity trap,
   and the `listAllThemes()` precedence lever are all documented below with file:line-level
   evidence. Re-deriving them is how the last session burned a day.

---

## Current state

> **v0.1.3: VS Code theme extension. Light number colour darkened out of the AA
> deviation it had carried since v0.1.0.** `warmday-0.1.3.vsix` (58.8 KB) builds clean and
> is installed in VS Code and Antigravity. Hermes skin + desktop plugin unchanged from
> v0.0.10 (user: sync is not urgent).

### v0.1.3 — what changed

| Item | Before | After |
|---|---|---|
| Light `number` / `constant.numeric` | `#EE9900` at **2.08:1** — the one syntax role below AA, kept as a documented fidelity deviation since v0.1.0 | **`#A35C00`** at **4.68:1** — the same amber at V 0.93 → 0.64, hue 39° → 34° |

User's words: "数字确实有点亮，可以暗化".

**Reported side effect, not hidden**: the new number sits ΔE **3.8** from the light `warn`
`#A56300`, so a number and a warning squiggle now wear nearly the same amber. `warn` was
left alone (it is not a colour the user asked to move). The alternative `#806C00` (olive,
hue 51°) separates them (ΔE 22.9) and scores a better worst pair (24.9 vs 22.3) — it is a
one-line change if that coupling ever matters.

**Light theme's weakest role pair: 34.8 → 22.3** (`number` vs `type`; still above the 20
floor). Dark unchanged at 26.2 (`string` vs `type`).

### Corrections in this release

Four ΔE figures that v0.1.2 shipped in `vscode/README.md` were the wrong pair — the
keyword row carried keyword-vs-comment (106.0) instead of keyword-vs-ink (59.1), and the
type row carried type-vs-function (35.8) instead of type-vs-ink (44.3). All ΔE figures in
the docs are now copied verbatim from the build output, and the README says so.

### v0.1.2 — what changed and why (in the user's words)

| v0.1.1 issue (user's words) | Fix |
|---|---|
| "不如使用偏向紫色，粉色的配色？我常用 Dark 默认的主题就是这个风格" — keyword was still in the wrong family, even after the v0.1.1 fix | Light keyword → **`#9B3D8F`** (plum, sits one hue degree from the dark theme's plum numeral — plum now reads across both polarities). ΔE **106** from the comment, **44.6** from the error crimson |
| "这个 # 注释颜色，有点太过灰了，能不能鲜艳一点" — both polarities' comments were grey-greens, not real greens | Light comment → **`#337A55`** (H149 S0.58 V0.48, 4.72:1); dark comment → **`#5FC98C`** (H145 S0.53 V0.79, 8.73:1). Both sit on the brand 墨绿 hue |

**Effect on the weakest role pair**: light 23.2 → **34.8**, dark 26.2 (unchanged —
amber/tan are project colours).

### Process fixes carried forward

- **ΔE check, not just contrast.** `tools/build-themes.py` prints a CIE76 ΔE separation
  table and names the weakest role pair on every build. Contrast alone would have shipped
  v0.1.0 as "verified".
- **No hand-written swatch lists.** `assets/swatches-{light,dark}.png` are now generated
  from the theme JSON itself (`tools/make-assets.py::theme_swatch`), so they cannot go
  stale when the palette moves — v0.1.1 had shipped swatches still advertising v0.1.0 hexes.

### v0.1.1 (now superseded by v0.1.2)

The intermediate build that fixed the v0.1.0 defects by going green: keyword `#3F5548` →
`#1C7A4A`, comment `#6F7A70` → `#57755B`, dark `type` `#5CA9D6` → `#E8A33D`, dark `num`
`#FF8A5B` → `#D291C8`. Distinguished the tokens (ΔE 42.7 on the light keyword), but the
user read the green keyword as the wrong colour family. v0.1.2 keeps v0.1.1's dark
revisions and replaces the green keyword + the grey-greens.

### What's in the repo

```
warmday/
├── hermes/                              ← unchanged from v0.0.10
│   ├── warmday.yaml
│   ├── install.sh / install.ps1
├── desktop-plugin/warmday-theme/        ← unchanged from v0.0.10
│
└── vscode/                              ← NEW (this version)
    ├── package.json                     publisher "Upstream17", themes x2
    ├── themes/warmday-{light,dark}.json ~500 workbench keys + 16 ANSI + 26 tokens
    ├── icon.png                         split canvas (cream / dark, two suns)
    ├── assets/swatches-{light,dark}.png
    ├── assets/preview.{html,png}        side-by-side rendered VS Code window
    ├── tools/build-themes.py            ONE palette table -> both JSON + contrast report
    ├── tools/make-assets.py             icon + swatches from the same table
    ├── README.md                        install / build / contrast table
    └── CHANGELOG.md
```

### Verification

| Claim | Evidence |
|---|---|
| Manifest validates, image/icon rules pass | `vsce package` → 11 files, 50.02 KB, no warnings |
| Installed in VS Code (default user-data) | `code --list-extensions` → `upstream17.warmday@0.1.0` |
| Installed in Antigravity | `~/.antigravity-ide/extensions/upstream17.warmday-0.1.0/` copied from VS Code's dir |
| Both polarities render correctly | `assets/preview.png` — side-by-side mock editor: cream paper + 橙 + 墨绿 on left, cool night + 橙红 + blue on right; tokens visibly distinct in both; layout intact |
| Generator is auditable | `python vscode/tools/build-themes.py` re-emits both JSONs and prints the contrast table (all roles ≥ 4.5:1 except the two documented deviations: light numbers 2.08:1 and light comments 4.08:1) |

### Phase 2 publishing — what's left

Not yet done — these require the user's own accounts + explicit go-ahead:

| Step | What it needs | Effort |
|---|---|---|
| Microsoft Marketplace publisher | Free MS account + Azure DevOps org + Personal Access Token (`Marketplace ▸ Manage` scope, organization = `All accessible organizations`) | ~20 min, once |
| `vsce login Upstream17 && vsce publish` | The PAT above; no review gate for themes | seconds |
| Eclipse Foundation account + Open VSX namespace | Free, sign the publisher agreement | ~5 min |
| `ovsx publish warmday-0.1.0.vsix` | Same `publisher.name` (`Upstream17.warmday`) on both registries is required by Open VSX ("Preserving Identity") | seconds |
| GitHub repository | Push `v0.1.0` so the listing's `repository.url` and README links resolve. PATs retire 2026-12-01; Entra ID is the future-proof path. | minutes |

`warmday` is not yet taken on either registry (verified 2026-09-15, gallery API +
`https://open-vsx.org/api/-/search?query=warmday`). `v0.0.10` Hermes state is
unchanged.

### The shape (user requirement: "统一叫 warmday，不要后缀，保留双极性")

```
hermes/warmday.yaml                    ← colors (DARK base) + light_colors (LIGHT overlay)
desktop-plugin/warmday-theme/          ← ONE installer (the desktop card, both modes)
```

**Two Hermes surfaces, and they behave differently — this is the thing that cost a day:**

| | classic CLI (`prompt_toolkit`) | TUI (Ink) |
|---|---|---|
| which palette | **only `colors`**, always | `light_colors` on a light terminal, `colors` otherwise |
| adapts to the terminal? | **no mechanism at all** (`display.interface: cli` is the config default) | yes, via `skinIsLight` → host polarity |
| fills (status bar, menu) | painted raw from `colors` | flipped to match the host polarity |

- ✅ **`colors` is authored DARK.** It is the polarity-blind surface's palette, and the
  classic CLI is what this machine actually runs (`display.interface: cli`). Before this,
  `colors` was the light set and the CLI painted `#435155` ink on a `#1B1B1B` terminal =
  **2.29:1** — the "根本看不清" report. Now: `#D6D9DF` on `#1B1B1B` = **5.77:1**.
- ✅ **`light_colors` is the complete 43-key light overlay**, so the TUI still adapts:
  light terminal → cream paper, dark → the dark base. `dark_colors` is gone: a dark host
  falls back to `colors`, which is already the dark set.
- ✅ **Still no `background:` anywhere.** `skinIsLight()` reads the skin's *own* authored
  background first, so authoring one pins the polarity and makes the other block
  unreachable dead code (that was v0.0.9's bug). Omitting it also preserves terminal
  transparency (this machine's profile is `#000000` + `useAcrylic: true, opacity: 70`).
- ✅ **Desktop** — the plugin is an **installer**, not a contribution: it writes a *user
  theme* named `warmday` (26 `DesktopThemeColors` keys + the dark twin) and pins the active
  theme. Only a user theme can hide the single-mode card the backend skin occupies —
  `listAllThemes()` precedence is user > backend skin > plugin contribution.
- ❌ `warmday-dark.yaml` is retired (backed up under
  `%LOCALAPPDATA%\hermes\scratch\warmday-collapse-20260915\`).

### Verification status

| Claim | Evidence |
|---|---|
| Engine loads the skin as 43 dark `colors` + 43 light `light_colors`, no `background` | `skin_engine.load_skin('warmday')` |
| The classic CLI is now readable | `colors.ui_text #D6D9DF` on the measured terminal `#1B1B1B` → 5.77:1 (was 2.29:1). Status-bar fill `#1B1E23` (1.07:1 vs the terminal — a deliberately quiet strip), accent `#F0603A` 3.44:1 |
| `/skin` shows exactly one WarmDay entry | `hermes skin list` → `* warmday user`; `display.skin = warmday` |
| The TUI still adapts after the re-author | 2/2 vitest probes against the app's real `skinIsLight`/`fromSkin`: light env → `#435155` ink + `#BF4615` accent; dark env → `#D6D9DF` + `#F0603A`; both render clean |
| Installer behaviour | 20/20 checks in `scratch/warmday-collapse-20260915/plugin-installer-harness.mjs` |
| Desktop card after the change | **NOT YET OBSERVED** — the installer fires on the next desktop app start |

## Next step (Phase 2)

1. Build the VS Code theme extension in `vscode/` per `SPEC.md` §3/§6: `package.json` with
   `contributes.themes` + `themes/*.json` (workbench `colors` + `tokenColors` + `terminal.ansi*`).
   Both polarities in ONE extension (`uiTheme: vs` / `vs-dark`) — VS Code knows which variant
   is active, so the whole CLI-vs-TUI polarity mess does not exist there.
2. `npx @vscode/vsce package`, install the `.vsix` in VS Code + Antigravity, check editor +
   integrated terminal + `.py`/`.ts` tokens.
3. Doc sweep: `SPEC.md` §1/§3/§6, `README.md`, `docs/palette.md` §5/§7 and `vscode/README.md`
   still describe the two-skin (`warmday` + `warmday-dark`) setup.

## Blocked / waiting on

- **Later, explicitly gated**: any public upload (GitHub visibility, VS Code Marketplace, Open VSX). Needs the user's own publisher account and a go-ahead.

### Publishing recon (verified 2026-09-15, docs + live registry queries)

- **One registry is not "everyone".** The MS Marketplace serves VS Code / vscode.dev / Codespaces; Cursor, Windsurf, VSCodium and Antigravity pull from **Open VSX** (Eclipse Foundation). Publish to **both**; Open VSX wants the same namespace + extension name.
- **PAT deadline**: Azure DevOps **global PATs retire 2026-12-01**; after that, Entra ID (`vsce publish --azure-credential`). A PAT still works today.
- **PAT gotchas**: Organization = *All accessible organizations*; scopes must include **Marketplace → Manage**.
- **`vsce` rules**: icon must be a **PNG** (SVG rejected); README/CHANGELOG image URLs must be `https`; `keywords` capped at 30.
- **Name check** (live Marketplace gallery API query): `warmday` → **0 extensions**. Free.
- **Publisher ID is permanent** (it becomes `<publisher>.warmday`; renaming breaks updates for existing installs).
- Theme extensions are JSON only — first-publish review is automated, usually hours.

## Open risks

| Risk | If it materializes | Mitigation |
|---|---|---|
| Provenance wording: the palette came from a screenshot of Google's Antigravity app | A public listing could read as Google-endorsed | Our own name (暖日 WarmDay); "Antigravity" appears only in provenance notes and the LICENSE disclaimer |
| Drift between repo copy and installed skin | A colour edited via `hermes skin set` silently diverges from git | Documented rule: edit the repo file, re-run `hermes/install.sh` |
| The desktop card lives in `localStorage`, not on disk | A wiped profile loses it, and the desktop falls back to a single-mode skin card | The installer plugin re-creates it on every app start (idempotent) |
| `vscodeThemeSlug()` prefixes `vsc-` | A theme installed from the Marketplace *inside the desktop* lands as `vsc-warmday` and would NOT shadow the backend skin card (two cards again) | The desktop card comes from the installer; the published extension targets VS Code-family clients, not the Hermes desktop |
| The classic CLI cannot adapt to a light terminal | Light text on a light terminal there | Accepted structural limit of that surface; `display.interface: tui` is the way to get real adaptation |

## Lesson notes for future sessions

- **Establish the surface before theming anything.** `display.interface: cli` (the config
  default) = classic `prompt_toolkit` REPL, which reads `colors` only and adapts through a
  fixed 12-hex remap table in `cli.py`. `tui` = Ink, which resolves the light/dark pair.
  `ps -W | grep -E "node|tsx"` — no Node process means no TUI.
- **Never author `background:` in a skin that should adapt** — it pins the polarity
  (`skinIsLight`) and silently makes the other block dead code.
- Repo = source of truth; `$HERMES_HOME/skins/warmday.yaml` = install target.
- The desktop enforces `ACCENT_MIN_CONTRAST = 4.5` in `apps/desktop/src/themes/skin.ts`.
- **Two vocabularies, never mix**: `DesktopThemeColors` (`foreground`/`primary`/`card`/`ring`/`userBubble`…) for desktop palettes vs the YAML skin's 43 tokens (`ui_text`/`ui_accent`/`banner_*`…). Pasting skin tokens into a desktop slot crashed the window in v0.0.7.
- Trigger words: 主题 / 皮肤 / skin / theme / warmday / 淡黄色 / 墨绿 / 暗色主题 / 双极性 / 看不清.
- Memory anchor: search mem0 for "暖日 WarmDay 主题 淡黄 橙 墨绿".

---

## Session log

| Date | Phase | Done | Notes |
|---|---|---|---|
| 2026-09-15 | 1 | Palette sampled, skin authored + activated + verified | tags `v0.0.1`…`v0.0.8` |
| 2026-09-15 | 1.5 | Collapsed to ONE `warmday`; `warmday-dark.yaml` retired; plugin became a user-theme installer | engine load + 3 vitest probes + 20 harness checks |
| 2026-09-15 | 1.6 | **CLI readability fixed**: `colors` re-authored dark, complete `light_colors` added, `dark_colors` dropped; root cause = classic CLI never reads the polarity pair | measured 2.29:1 → 5.77:1; 2/2 TUI probes still pass; app tree left clean |
| _next_ | 2 | _pending_ | `vscode/` extension + doc sweep |
