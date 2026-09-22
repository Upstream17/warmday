# STATUS — warmday

> **Cross-session alignment doc.** Read on every session handover.
> Keep this **short, live, rewriteable**.

---

## Handoff — read this first (next session)

**State**: the VS Code extension is at **v0.1.4**, built, packaged, installed in VS Code and
Antigravity, committed and tagged. `git status` is clean.

1. **Publishing is the only thing left** in Phase 2 (see "Phase 2 publishing" below). It needs
   the user's own publisher accounts and an explicit go-ahead — nothing else blocks it.
2. **Open asks for the user** (do not decide these yourself):
   - register the Microsoft Marketplace publisher + Open VSX namespace, then `vsce publish` /
     `ovsx publish` (both, same `Upstream17.warmday` id)
   - push to a GitHub repo so the listing's `repository.url` resolves
   - dark `type` and dark `warn` are the same hex (`#E8A33D`, ΔE 0.0) — a real defect of the
     same class as the light one fixed in v0.1.4, but `warn` is a colour the user has not
     asked about, so it was left alone. Ask before moving it.
   - Hermes skin sync is deferred ("Hermes 同步可以不急").
3. **Do not re-investigate**: the CLI-vs-TUI polarity split, the `background:`-pins-polarity
   trap, and the `listAllThemes()` precedence lever are all documented below with
   file:line-level evidence. Re-deriving them is how a previous session burned a day.

---

## Current state

> **v0.1.4: VS Code theme extension. Light number colour moved from amber to purple,
> which retires the warning-colour collision v0.1.3 introduced.** `warmday-0.1.4.vsix`
> builds clean and is installed in VS Code and Antigravity. Hermes skin + desktop plugin
> unchanged from v0.0.10 (user: sync is not urgent).

### v0.1.4 — what changed

| Item | Before | After |
|---|---|---|
| Light `number` / `constant.numeric` | `#A35C00` at 4.68:1 — an amber that sat ΔE **3.8** from the light `warn` `#A56300` | **`#A932C7`** at **4.82:1** (H288 S0.75 V0.78) — ΔE **119.3** from `warn` |

User's words: "数字能换成偏红色，紫色的形式吗，你这个橄榄金不好看".

**Why purple and not red** — measured, not aesthetic. Next to the light `error` `#C0304F`, a
red collapses: `#8C2A38` (H351) measures ΔE **19.4** from it and `#8F2733` (H353) only
**17.8**, so a red number would read as an error squiggle. Purple has the headroom.

**Light theme's weakest role pair: 22.3 → 32.6** (`kw` vs `num`). The bottleneck moved rather
than closed — the number stops being the weak link and the plum keyword becomes it. Every
pair in both themes still clears ΔE 20. Dark unchanged at 26.2 (`string` vs `type`).

**Still open, same defect class**: dark `type` and dark `warn` are literally the same hex
(`#E8A33D`, ΔE **0.0**). Light's milder version: `type` vs `warn` ΔE **23.0**, `func` vs
`warn` ΔE **26.4**.

### v0.1.3 — what changed (superseded by v0.1.4)

| Item | Before | After |
|---|---|---|
| Light `number` / `constant.numeric` | `#EE9900` at **2.08:1** — the one syntax role below AA, kept as a documented fidelity deviation since v0.1.0 | `#A35C00` at **4.68:1** — the same amber at V 0.93 → 0.64, hue 39° → 34° |

User's words: "数字确实有点亮，可以暗化". That value sat ΔE 3.8 from the light `warn`
`#A56300`; v0.1.4 is what answered it.

### Corrections carried forward

- Four ΔE figures that v0.1.2 shipped in `vscode/README.md` were the wrong pair — the keyword
  row carried keyword-vs-comment (106.0) instead of keyword-vs-ink (59.1), and the type row
  carried type-vs-function (35.8) instead of type-vs-ink (44.3). All ΔE figures in the docs
  are now copied verbatim from the build output, and the README says so.
- The dark terminal ANSI green was documented as `#8FBFA0` but has been `#5FC98C` since
  v0.1.2. Fixed in `vscode/README.md`.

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
- **No hand-written swatch lists.** `assets/swatches-{light,dark}.png` are generated from the
  theme JSON itself (`tools/make-assets.py::theme_swatch`), so they cannot go stale when the
  palette moves — v0.1.1 had shipped swatches still advertising v0.1.0 hexes.
- **No retyped metrics.** The build prints a ΔE-vs-ink and a ΔE-vs-warn column per role so the
  README tables can be pasted. The v0.1.2 README's four wrong cells existed precisely because
  that matrix was never printed.
- **No hand-written captions either.** `tools/make-assets.py` reads the version from
  `package.json` and computes the preview caption's hexes and ratios from the theme JSON, so
  the caption and pane labels cannot drift. The v0.1.3 caption still described the amber
  number.

### v0.1.1 (superseded)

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
└── vscode/                              ← the publishable artifact
    ├── package.json                     publisher "Upstream17", themes x2, version 0.1.4
    ├── themes/warmday-{light,dark}.json ~500 workbench keys + 16 ANSI + 26 tokens
    ├── icon.png                         split canvas (cream / dark, two suns)
    ├── assets/swatches-{light,dark}.png
    ├── assets/preview.{html,png}        side-by-side rendered VS Code window (MOCK)
    ├── assets/compare-v0.1.0-to-v0.1.2.png, compare-v0.1.3-to-v0.1.4.png
    ├── tools/build-themes.py            ONE palette table -> both JSON + contrast + ΔE report
    ├── tools/make-assets.py             icon + swatches + preview from the same table
    ├── README.md                        install / build / contrast + ΔE tables
    └── CHANGELOG.md
```

### Verification

| Claim | Evidence |
|---|---|
| Manifest validates, image/icon rules pass | `npx @vscode/vsce package` → clean, no warnings |
| Installed in VS Code (default user-data) | `code --list-extensions` → `upstream17.warmday@0.1.4` |
| Installed in Antigravity | `~/.antigravity-ide/extensions/upstream17.warmday-0.1.4/` copied from VS Code's dir |
| Both polarities render | `assets/preview.png` — side-by-side MOCK editor, painted with the theme's own hexes. **It is a mock, not a VS Code screenshot** (see below) |
| Generator is auditable | `python vscode/tools/build-themes.py` re-emits both JSONs and prints the contrast + ΔE tables; every role pair ΔE ≥ 20 in both polarities |
| The number colour really changed in the artifact | pixel census of `assets/compare-v0.1.3-to-v0.1.4.png`: `#A35C00` 269 px in the left pane, `#A932C7` 278 px in the right pane |
| The user can see it | the `.vsix` is installed in their VS Code; only they can confirm the rendered result |

**Real VS Code screenshots are impossible in this environment.** `code --screenshot` is not a
VS Code option (exit 1, 0-byte file) and a CDP capture needs `--remote-debugging-port` with an
isolated `--user-data-dir`, which a running single-instance VS Code takes over. Everything
rendered here is a Playwright HTML mock painted with the theme JSON's own hexes. Always label
it a mock.

### Phase 2 publishing — what's left

Not yet done — these require the user's own accounts + explicit go-ahead:

| Step | What it needs | Effort |
|---|---|---|
| Microsoft Marketplace publisher | Free MS account + Azure DevOps org + Personal Access Token (`Marketplace ▸ Manage` scope, organization = `All accessible organizations`) | ~20 min, once |
| `vsce login Upstream17 && vsce publish` | The PAT above; no review gate for themes | seconds |
| Eclipse Foundation account + Open VSX namespace | Free, sign the publisher agreement | ~5 min |
| `ovsx publish warmday-0.1.4.vsix` | Same `publisher.name` (`Upstream17.warmday`) on both registries is required by Open VSX ("Preserving Identity") | seconds |
| GitHub repository | Push so the listing's `repository.url` and README links resolve. PATs retire 2026-12-01; Entra ID is the future-proof path. | minutes |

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

### Verification status (Hermes side, v0.0.10)

| Claim | Evidence |
|---|---|
| Engine loads the skin as 43 dark `colors` + 43 light `light_colors`, no `background` | `skin_engine.load_skin('warmday')` |
| The classic CLI is now readable | `colors.ui_text #D6D9DF` on the measured terminal `#1B1B1B` → 5.77:1 (was 2.29:1). Status-bar fill `#1B1E23` (1.07:1 vs the terminal — a deliberately quiet strip), accent `#F0603A` 3.44:1 |
| `/skin` shows exactly one WarmDay entry | `hermes skin list` → `* warmday user`; `display.skin = warmday` |
| The TUI still adapts after the re-author | 2/2 vitest probes against the app's real `skinIsLight`/`fromSkin`: light env → `#435155` ink + `#BF4615` accent; dark env → `#D6D9DF` + `#F0603A`; both render clean |
| Installer behaviour | 20/20 checks in `scratch/warmday-collapse-20260915/plugin-installer-harness.mjs` |
| Desktop card after the change | **NOT YET OBSERVED** — the installer fires on the next desktop app start |

## Blocked / waiting on

- **Explicitly gated**: any public upload (GitHub visibility, VS Code Marketplace, Open VSX).
  Needs the user's own publisher account and a go-ahead. The user holds both tokens
  personally and they must never appear in a transcript.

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
| A mock preview is mistaken for a real screenshot | A "verified" claim with no real rendering behind it | Every rendered asset is labelled a MOCK in this file and in the preview caption |

## Lesson notes for future sessions

- **Establish the surface before theming anything.** `display.interface: cli` (the config
  default) = classic `prompt_toolkit` REPL, which reads `colors` only and adapts through a
  fixed 12-hex remap table in `cli.py`. `tui` = Ink, which resolves the light/dark pair.
  `ps -W | grep -E "node|tsx"` — no Node process means no TUI.
- **Never author `background:` in a skin that should adapt** — it pins the polarity
  (`skinIsLight`) and silently makes the other block dead code.
- **Legibility is a contrast question; distinguishability is a ΔE question.** A colour pair can
  clear every contrast check and still be unreadable as *distinct tokens*. Print both.
- **Two colours can collide across categories, not just within one.** The v0.1.3 defect was a
  *number* (syntax) sitting ΔE 3.8 from `warn` (UI chrome). Check a new syntax colour against
  the UI colours too — `error`, `warn`, `ok` all render next to code.
- Repo = source of truth; `$HERMES_HOME/skins/warmday.yaml` = install target.
- The desktop enforces `ACCENT_MIN_CONTRAST = 4.5` in `apps/desktop/src/themes/skin.ts`.
- **Two vocabularies, never mix**: `DesktopThemeColors` (`foreground`/`primary`/`card`/`ring`/`userBubble`…) for desktop palettes vs the YAML skin's 43 tokens (`ui_text`/`ui_accent`/`banner_*`…). Pasting skin tokens into a desktop slot crashed the window in v0.0.7.
- Trigger words: 主题 / 皮肤 / skin / theme / warmday / 淡黄色 / 墨绿 / 暗色主题 / 双极性 / 看不清 / 数字颜色 / 关键字颜色.
- Memory anchor: search mem0 for "暖日 WarmDay 主题 淡黄 橙 墨绿".

---

## Session log

| Date | Phase | Done | Notes |
|---|---|---|---|
| 2026-09-15 | 1 | Palette sampled, skin authored + activated + verified | tags `v0.0.1`…`v0.0.8` |
| 2026-09-15 | 1.5 | Collapsed to ONE `warmday`; `warmday-dark.yaml` retired; plugin became a user-theme installer | engine load + 3 vitest probes + 20 harness checks |
| 2026-09-15 | 1.6 | **CLI readability fixed**: `colors` re-authored dark, complete `light_colors` added, `dark_colors` dropped; root cause = classic CLI never reads the polarity pair | measured 2.29:1 → 5.77:1; 2/2 TUI probes still pass; app tree left clean |
| 2026-09-22 | 2 | VS Code extension shipped: generator + 2 themes + icon + swatches + preview; `v0.1.0` tagged | 497 workbench keys ×2, 26 token rules, 16 ANSI |
| 2026-09-22 | 2 | `v0.1.1` — ΔE audit replaces the HSV heuristic; light keyword/ink collision fixed (11.5 → 42.7) | green keyword, later read as the wrong family |
| 2026-09-22 | 2 | `v0.1.2` — light keyword → plum `#9B3D8F`; both comments → real saturated green; swatches became JSON-derived | weakest light pair 23.2 → 34.8 |
| 2026-09-22 | 2 | `v0.1.3` — light number darkened `#EE9900` → `#A35C00` (2.08 → 4.68:1) | introduced a ΔE 3.8 collision with `warn` |
| 2026-09-22 | 2 | **`v0.1.4` — light number → purple `#A932C7` (4.82:1), ΔE 119.3 from `warn`; build now prints ΔE-vs-ink / ΔE-vs-warn; preview caption de-drifted** | weakest light pair 22.3 → 32.6; dark `type`/`warn` collision found and left open |
| _next_ | 2 | _publishing: Marketplace + Open VSX + GitHub_ | needs the user's accounts |
