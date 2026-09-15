# WarmDay

> One warm palette in two moods — light (cream paper, orange highlight) and dark
> (charcoal lamplight, the same orange) — as two Hermes skins, and next a VS Code theme
> extension carrying both.

| | |
|---|---|
| **English** | _(this file)_ |
| **中文** | _Not yet provided — internationalization deferred to v0.2.0_ |

## What you get

- **One theme, two modes, switched in-app** — `desktop-plugin/warmday-theme/plugin.js`
  contributes a single Appearance card (暖日 WarmDay) carrying **both** the light and the
  dark palette, so the panel's 明亮 / 暗色 / 跟随系统 switch works on it. This is the
  desktop's supported door for a dual-mode theme: a YAML *skin* is single-mode (the
  converter writes one palette into both of its slots), so the toggle is a no-op there.
- **Two Hermes skins for the terminal** — `hermes/warmday.yaml` (light) and
  `hermes/warmday-dark.yaml` (dark), 44 tokens each. One file repaints the CLI **and** the
  TUI (and the desktop, for skins that do not need a second mode).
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
| Accent / highlight | `#CB4B16` | user-specified (shipped as `#BF4615`, see below) |
| Icon (墨绿) | `#3F5548` | sampled from a dark in-app button, de-blued |
| keyword / string / number / comment | `#0077AA` / `#669900` / `#EE9900` / `#708090` | pixel-sampled from the screenshot's code block |

The accent ships one notch darker (`#BF4615`, 94% of the source hex): Hermes's desktop
token converter enforces 4.5:1 contrast for the accent against the sidebar, and the raw
`#CB4B16` scores 4.13:1 — feeding it in gets snapped to `#A23C12`, ~20% darker. The
VS Code build has no such guard and can use the raw hex.

## Install — Hermes skin

```bash
git clone https://github.com/<owner>/warmday.git
cd warmday
bash hermes/install.sh                 # light (default); installs both skins
bash hermes/install.sh warmday-dark    # dark
# Windows PowerShell: .\hermes\install.ps1 warmday-dark
```

The script copies **both** skins into `$HERMES_HOME/skins/` and runs
`hermes config set display.skin <name>`. The gateway repaints every surface within about
a second — no restart.

## Light / dark

> Desktop: pick the **暖日 WarmDay** card and use the 明亮/暗色 switch above the grid.
> Terminal: `hermes config set display.skin warmday` or `warmday-dark` (the two switches
> are independent — see the Appearance-grid section below).

| | background | text | highlight | icons |
|---|---|---|---|---|
| **`warmday`** | `#FAF4E5` cream | `#435155` ink (7.5:1) | `#BF4615` orange | `#3F5548` 墨绿 |
| **`warmday-dark`** | `#1B1A17` charcoal | `#D5CEBE` warm off-white (11.1:1) | `#EE9900` orange | `#8FBFA0` sage |

Switch any time: `hermes config set display.skin warmday-dark` (or `/skin` in a chat).
The dark end obeys three rules — no pure black, no pure white, no blue token — and every
surface keeps a warm bias (R > G > B), so it reads as lamplight rather than lights-off.
The light skin also carries the dark palette as its `dark_colors`, so a dark terminal
running the light skin looks identical to the dark skin.

## Verify

```bash
hermes skin list                 # * warmday  user  Warm day — cream paper, burnt-orange highlight, 墨绿 icons
hermes config get display.skin   # warmday
```

Revert with `hermes config set display.skin default`.

## Why a skin may not show up in the desktop's Appearance grid

The desktop **does not scan `$HERMES_HOME/skins/`**. Its theme list is: built-in themes +
themes imported from the VS Code marketplace + **every skin the backend has announced**
(`gateway.ready` / `skin.changed`, written into the `hermes-desktop-backend-themes-v1`
localStorage cache and merged by `listAllThemes`). A skin that has never been activated is
invisible there, even though `hermes skin list` shows it.

So, to get a skin into that grid:

1. Activate it once — `hermes config set display.skin warmday-dark` (or `/skin warmday-dark`).
   The app registers it (and usually repaints within a second).
2. If it does not appear, reload the desktop window (Ctrl+R) or reopen the app: on connect
   it re-announces the active skin, and the cache keeps every name it has ever registered —
   so both skins stay selectable from then on.

**Two independent switches, and they can drift:**

| What you touch | Effect |
|---|---|
| Appearance panel → click a skin card | **Desktop only.** Nothing is written back to `config.yaml`, so the CLI/TUI keep the old skin. |
| `hermes config set display.skin <name>` / `/skin <name>` | The backend switch. Repaints every surface (CLI, TUI, desktop) and is what the desktop announces. |

Pick the theme in the panel for the app, and use the command when you want the terminal to
match. `hermes config get display.skin` is the source of truth for the backend side;
`hermes-desktop-theme-v2` in the app's localStorage is the desktop's own pick.

## Housekeeping: the stale "skin" cards in Appearance

The trash icon in the Appearance grid only exists for **user-installed** themes (it calls
`removeUserTheme` and renders under an `isUserTheme` guard). Themes the **backend announced**
— one card per skin name that has ever been active, cached under the localStorage key
`hermes-desktop-backend-themes-v1` — have no delete affordance at all, so an old skin leaves
a permanent card behind.

DevTools is enabled on this install (`disable-f12.json` = `{"on": false}`), so purge them
from the console:

```js
const K = 'hermes-desktop-backend-themes-v1'
const all = JSON.parse(localStorage.getItem(K) || '{}')
;['antigravity', 'warmday', 'warmday-dark'].forEach(n => delete all[n])   // names to drop
localStorage.setItem(K, JSON.stringify(all))
location.reload()
```

Two facts that decide what stays clean (`backend-sync.ts`):

- `ingestBackendSkin` **adds** entries and never prunes, so the card for whatever skin is
  *currently* active comes back on the next connect (an app restart re-announces it). A skin
  that no longer exists anywhere never returns.
- Built-in skin names are deliberately **not** registered (`if (name !== 'default' &&
  !BUILTIN_THEMES[name])`), so a terminal on a built-in skin produces no extra card at all.

Net: keep the terminal on a built-in (`hermes config set display.skin default`) → zero extra
cards; keep it on `warmday` / `warmday-dark` → exactly one extra card, mirroring your
terminal. The contributed **暖日 WarmDay** card cannot be deleted from the UI either — it is
regenerated by the plugin on every load (delete `desktop-plugin/` + reinstall to remove it).

## Rollback

Every version is a tagged commit, so any past state is one command away:

```bash
git tag -l          # v0.0.1 bootstrap · v0.0.2 de-blue · v0.0.3 orange restored · v0.0.4 dark
git show v0.0.3 --stat

git checkout v0.0.3 -- .     # pull an old palette into the working tree
git revert <sha>             # undo one commit, recorded as a new commit
git checkout v0.0.3          # read-only look at an old state (git switch main to return)
```

**One manual step:** the live skins sit outside the repo (`$HERMES_HOME/skins/`), so after
checking out an older commit re-run the installer:

```bash
git checkout v0.0.3 -- . && bash hermes/install.sh
```

## Editing rule (read this before changing a color)

The repo copy is the source of truth; `$HERMES_HOME/skins/warmday.yaml` is an
install target. `hermes skin set <key> <hex>` edits the **installed** file, so it will
drift from the repo. Change the color in `hermes/warmday.yaml`, then re-run the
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
