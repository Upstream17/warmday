# Changelog

All notable changes to **warmday** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### 0.0.10 — the terminal you actually use is now readable (it was never the skin's fault)

**Report**: "我打开终端选中咱们的skin，发现根本看不清" — body text was unreadable in the
classic CLI. Measured from the screenshot: ink `#435155` on a `#1B1B1B` terminal = **2.29:1**,
with **zero** pixels of any dark-block colour on screen.

- **Root cause: the classic CLI has no light/dark selection at all.** `display.interface`
  defaults to `cli` (config default, and this machine's setting), which launches the
  `prompt_toolkit` REPL. Python reads the skin's `colors` block and applies only the fixed
  `_LIGHT_MODE_REMAP` table in `cli.py` — twelve hardcoded hexes, none of ours. The
  `light_colors` / `dark_colors` pair is resolved **only** by the Ink TUI
  (`skinIsLight` → `themeForSkin`). v0.0.9's dual-polarity work therefore did nothing for the
  surface this user was looking at — it was TUI-only by construction, not by accident.
- **Fix**: `colors` is now authored as the **dark** set (43 keys, still no `background:`),
  because that is what every polarity-blind surface renders, and Hermes's own CLI assumes a
  dark terminal (`_LIGHT_MODE_REMAP` only ever darkens bright colours for light terminals).
  `light_colors` is now the complete 43-key **light** overlay for the TUI. `dark_colors` was
  dropped — a dark host falls back to `colors`, which is already the dark set.
- **Result**: the CLI paints `#D6D9DF` on `#1B1B1B` = **5.77:1** (was 2.29:1); the TUI still
  flips to cream paper on a light terminal and back to the dark base on a dark one (2/2 probes
  against the app's real `skinIsLight` + `fromSkin`).
- **Accepted limit**: the classic CLI can only be right for ONE terminal polarity. On a light
  terminal it will now be unreadable there; `display.interface: tui` is the only way to get
  genuine adaptation, and that is a user-facing choice, not a palette fix.

### 0.0.9 — one theme called `warmday`, dual-polarity, no leftovers

**The requirement**: one name (`warmday`, no suffix), a desktop card that switches 明亮/暗色
in-app, a terminal that adapts to its own background, and no side-effect cards anywhere.

- **`warmday-dark.yaml` retired.** Two skins under one family was the entire reason `/skin`
  listed two WarmDay entries — and the light one never actually went dark, so the second entry
  was a manual switch, not a mode. Both copies (repo + `$HERMES_HOME/skins/`) are backed up in
  `%LOCALAPPDATA%\hermes\scratch\warmday-collapse-20260915\`.
- **The surviving skin is now genuinely dual-polarity**: `colors` = the light base and
  **deliberately no `background:`**, `dark_colors` = the full 44-key dark overlay. The TUI picks
  the block by the host terminal's background (`skinIsLight` → `detectLightMode`), so one entry
  serves a light *and* a dark terminal.
- **This fixes dead code, not just cosmetics.** With `background: "#FAF4E5"` authored,
  `skinIsLight()` always answered "light" from the skin's own canvas, so the resolver read
  `light_colors` (absent) and fell back to `colors` — the entire 43-line `dark_colors` block was
  unreachable on every surface, and the file's promise ("a dark terminal running the light skin
  matches the dark skin") was false. The built-in light skins (`daylight`, `warm-lightmode`)
  author no `background` for exactly this reason.
- **The desktop plugin is now an installer, not a theme contribution.** It writes a *user theme*
  named `warmday` (both palettes, 26 `DesktopThemeColors` keys each) into
  `hermes-desktop-user-themes-v1`, pins the active theme, and reloads once behind a one-shot
  marker. Reason: `listAllThemes()` resolves a name collision **user theme > backend skin >
  plugin contribution**. `display.skin = warmday` makes the backend announce a skin that converts
  into its own single-mode card, and only a user theme of the same name can hide it — which is
  precisely why v0.0.5 needed the distinct `warmday-dual` slug, and why that slug left two cards.
  A migration step re-pins installs still pointing at `warmday-dual` / `warmday-dark`, and never
  overrides a deliberate later pick such as `slate`.
- **Verified**: the engine loads the skin as one dual-polarity skin (43 light keys /
  `background` absent / 44 dark keys); `hermes skin list` shows a single `warmday`; three vitest
  probes against the app's real `skinIsLight` + `fromSkin` with the installed skin show the
  palette genuinely flipping between a dark and a light host; 20 installer checks pass
  (idempotent, no reload loop, key parity, every colour a 6-digit hex, no theme card registered).
  The desktop card itself needs one app restart to be observed.

### 0.0.7 — fix: the dark slot took the whole desktop window down

- **Fixed a renderer crash caused by v0.0.6's dark palette.** The v0.0.6 rewrite wrote the
  **YAML skin's** 43-token vocabulary (`ui_text` / `ui_accent` / `banner_*` /
  `status_bar_*` / `diff_*` / `syntax_*` / `completion_menu_*`) into the plugin's
  `darkColors` slot. Those are two different vocabularies: a desktop palette uses
  `DesktopThemeColors` names (`foreground` / `primary` / `card` / `muted` / `border` /
  `ring` / `midground` / `popover` / `userBubble` …).
- **Why it removed the whole UI and not just the theme**: in dark mode
  `getBaseColors()` returns `seed.darkColors` **wholesale**, so `applyTheme()` read
  `c.primary`, `c.midground`, `c.card`… as `undefined` and handed them to
  `mix()` / `parseColor()`, which calls `.trim()` — `TypeError: Cannot read properties of
  undefined (reading 'trim')` inside `ThemeProvider`, caught by the root error boundary →
  *“Something broke in the interface”*. It reproduced on every boot, so the window was
  unusable until the palette was fixed.
- **Dark palette re-authored with the correct 26 `DesktopThemeColors` keys** (cool
  near-black `#15171C` base, orange-red `#F0603A`, no green — the v0.0.6 intent, now in the
  right vocabulary). Contrast vs background: text 12.7:1 · muted 5.8 · accent 5.5 ·
  destructive 6.0; cards/popover stay lighter than the base.
- **Added a regression harness**
  (`scratch`-side `apply-theme-harness.mjs`, replaying `applyTheme()`'s reads through the
  real `apps/shared/src/color.ts` math) and a comment block in `plugin.js` stating the two
  vocabularies must never be mixed. Harness verdict: **the broken slot throws the exact
  renderer TypeError; both fixed slots pass.**

### 0.0.6 — dark v2 (cool night, burnt orange)

- Dropped v1's warm-charcoal + cream-ink dark palette: the user read the sepia/olive cast
  as 暗黄 “腐败”. v2 moves the warmth out of the base and into the accents — cool
  near-black `#15171C` base, neutral off-white text `#D6D9DF`, accents pulled from amber
  toward orange-red `#F0603A`, and **no green at all** (`ui_ok`/`diff_added` → cool blue
  `#5CA9D6`, icon/keyword → `#7FB0FF`). Same 44 skin tokens in `warmday-dark.yaml`, and the
  identical palette mirrored into `warmday.yaml` as `dark_colors`.
- ⚠️ This release also rewrote the plugin's `darkColors` with the wrong key vocabulary —
  see 0.0.7, which fixes it.

### 0.0.6 — dark v2: cool base, orange-red accents, no green

- User verdict on v0.0.4/v0.0.5 dark: the warm-charcoal base + cream ink + sage icons read
  as 暗黄 "腐败". Rebuilt on the opposite principle: **cool near-black base** `#15171C`
  (limited blue allowed on the dark side), **orange-red highlight** `#F0603A`, **neutral
  cool off-white text** `#D6D9DF` (12.7:1), and **zero green** — ok/added `#5CA9D6`,
  icons/keyword `#7FB0FF`, string `#E0B87A`, number `#FF8A5B`, error `#FF5C6C`.
- Applied to all three carriers: `hermes/warmday-dark.yaml`, `warmday.yaml`'s
  `dark_colors`, and the plugin's `darkColors` slot (which the interrupted first pass had
  written with skin-token keys instead of `DesktopThemeColors` — fixed and re-verified).

### 0.0.5 — one theme, two modes (desktop plugin)

- **Added `desktop-plugin/warmday-theme/plugin.js`**: contributes the `warmday` theme to
  the desktop's `themes` registry area with **both** `colors` (light) and `darkColors`
  (dark), so the Appearance panel shows ONE 暖日 WarmDay card whose 明亮/暗色/跟随系统
  switch really repaints. A YAML skin cannot do this — the converter writes a single
  palette into both slots, which is why the toggle was a no-op before.
- Installers now copy the plugin into `$HERMES_HOME/desktop-plugins/warmday-theme/`.
- The light palette contributed by the plugin is byte-identical to what the `warmday`
  skin already renders; the dark palette is `warmday-dark`'s canonical dark end.

### 0.0.4 — dark theme

- **Added `hermes/warmday-dark.yaml`** — "the same lamp, later hour": warm charcoal
  `#1B1A17` base, `#D5CEBE` text (11.1:1), orange highlight `#EE9900`, sage icons
  `#8FBFA0`, selections `#4A2A1E`. Neither pure black nor pure white anywhere; every
  surface warm-biased (R > G > B); no blue token in the file.
- **`warmday.yaml` now carries the identical dark palette as `dark_colors`**, so a dark
  terminal running the light skin matches the dark skin exactly.
- **Installers ship both skins** and activate the one you name:
  `bash hermes/install.sh [warmday|warmday-dark]`.
- Retroactive tags `v0.0.1` / `v0.0.2` / `v0.0.3`; README gained a Rollback section.

### 0.0.3 — orange restored as the main colour + project renamed

- **Reverted the accent to orange** after the user reported the desktop going green.
  `ui_accent` / `banner_accent` back to `#BF4615`, `ui_primary` to `#A63C10`. Confirmed
  cause: desktop plugins follow `--ui-accent`, so the clock ring in their own screenshot
  measured exactly the 墨绿 `#3F5548` this project had just introduced.
- **墨绿 is now icon-only**: `ui_tool` (the CLI/TUI tool-call marker) and
  `syntax_keyword`. It is no longer the accent, so it does not reach the desktop, whose
  converter has no separate icon slot.
- **Renamed the project to 暖日 WarmDay** (`warmday`): repo directory, skin file
  (`hermes/warmday.yaml`), `name:` field, `display.skin`, install scripts, docs. The
  orange highlight, cream paper and 墨绿 icon roles all survive the rename unchanged.

### 0.0.2 — de-blue + role experiment

- **Inverted the accent roles** to match the user's preference (橙色 highlight,
  墨绿色按键): `ui_accent` / `banner_accent` / `ui_primary` moved from orange to
  墨绿 `#3F5548` (sampled from the dark in-app button `#4D5A5D`, de-blued); orange
  `#BF4615` keeps every highlight slot (`ui_tool`, `input_rule`, `response_border`,
  `status_bar_strong/bad`) and now also fills selections and the current completion row.
- **Removed every blue token**: `syntax_keyword #0077AA→#3F5548`,
  `shell_dollar #0077AA→#8A5A2B`, `syntax_comment #708090→#6F7A70`,
  `banner_dim #61737F→#68736A`, `status_bar_dim #5F7273→#5F6B63`.
- Dark twin re-tuned to the same role split (light 墨绿 `#8FBFA0` structure,
  `#EE9900` highlight).

### Planned for 0.1.0

- VS Code theme extension (`vscode/package.json` + `themes/warmday-light.json`):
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

- `hermes/warmday.yaml` — 44-token Hermes skin: warm paper background `#FAF4E5`,
  slate ink `#435155`, burnt-orange accent `#BF4615` (94% of the source `#CB4B16` so the
  desktop's 4.5:1 accent guard passes it through untouched), plus a warm-charcoal
  `dark_colors` twin for CLI/TUI use in a dark terminal.
- `hermes/install.sh` + `hermes/install.ps1` — copy the skin into `$HERMES_HOME/skins/`
  and activate it with `hermes config set display.skin warmday`.
- `docs/palette.md` — provenance for all 44 tokens: user-supplied anchors, pixel-sampled
  syntax colors, the four AA-adjusted chrome values, and the Hermes → VS Code key map.
- Project scaffold: README / SPEC / STATUS / CHANGELOG, `.gitignore`, MIT `LICENSE`.

### Verified

- `skin_engine.load_skin('warmday')` → 44 color keys, 44 dark keys.
- `hermes skin list` → `* warmday  user`; `hermes config get display.skin` → `warmday`.
- Desktop pickup: `%APPDATA%\Hermes\Local Storage\leveldb\` contains
  `hermes-desktop-theme-v2 = "warmday"` alongside the resolved palette
  (`background #faf4e5`, `primary #bf4615`, `card #f5f0e1`).

## Reference

- Palette source: Google Antigravity light theme (user screenshot, 2026-09-15).
- Hermes skin engine: `hermes_cli/skin_engine.py`; desktop converter:
  `apps/desktop/src/themes/skin.ts`; canonical token list: `apps/shared/src/skin.ts`.
