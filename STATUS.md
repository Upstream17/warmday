# STATUS — antigravity-theme

> **Cross-session alignment doc.** Read on every session handover.
> Keep this **short, live, rewriteable**.

---

## Current state

> **Phase 1 — Palette + Hermes skin shipped, VS Code build not started.**

- ✅ Palette derived and documented: `docs/palette.md` (anchors user-given; syntax colors pixel-sampled from the Antigravity screenshot; 4 chrome values darkened for WCAG AA; accent shipped at 94% so the desktop's 4.5:1 guard passes it through).
- ✅ Hermes skin written and **live on this machine**: `hermes/antigravity.yaml` (44 tokens) installed to `%LOCALAPPDATA%\hermes\skins\antigravity.yaml`, `display.skin = antigravity`.
- ✅ Verified three ways: engine loader reads 44 keys; `hermes skin list` shows it active; the desktop's Electron localStorage (`hermes-desktop-theme-v2`) contains the resolved palette.
- ✅ Project scaffolded under `E:\HuJingwen\Project\Vibecoding\antigravity-theme` with the 4-doc schema + `git init`.
- ❌ VS Code theme extension: not started (`vscode/` holds only the directory skeleton).
- ❌ Real dark theme: not started. Only a CLI/TUI `dark_colors` twin exists.

## Next step (Phase 2)

Build the VS Code theme extension in `vscode/` per `SPEC.md` §3 and §6: a `package.json`
with `contributes.themes` plus `themes/antigravity-light.json` (workbench `colors` +
`tokenColors` scope map). Then `npx @vscode/vsce package` and install the `.vsix`
locally to confirm before anything public happens.

Exit criteria: `.vsix` builds, installs into VS Code **and** Antigravity, and the editor
+ terminal + syntax tokens read correctly.

## Blocked / waiting on

- **User decision (SPEC.md §6 #1/#2)**: what the dark theme should be — a separate dark
  Hermes skin, or one artifact carrying both modes. Also whether the dark base should be
  the warm charcoal `#1B1A17` already drafted or a deeper neutral.
- **User decision (SPEC.md §6 #3)**: "墨绿色按键" — which element the user means. The
  palette currently has no dark-green button anywhere (buttons/primary are orange, and
  the only greens are `ui_ok #578000` and the code string `#669900`).
- **Later, explicitly gated**: any public upload (GitHub visibility, VS Code Marketplace,
  Open VSX). Needs the user's own publisher account and a go-ahead.

## Open risks

| Risk | If it materializes | Mitigation |
|---|---|---|
| Trademark: "Antigravity" is Google's product name | A public extension listing gets reported/removed, or looks like an official Google theme | Keep the local name; decide a neutral display name before publishing (SPEC §6 #3) |
| Drift between repo copy and installed skin | A color edited via `hermes skin set` silently diverges from git | Documented rule: edit the repo file, re-run `hermes/install.sh` |
| VS Code dark theme cannot be produced from one Hermes skin | Desktop ignores `dark_colors` (one palette in both slots) | Decide SPEC §6 #1 before writing the extension manifest |
| `hermes update` does not touch `$HERMES_HOME/skins/` but *does* rewrite the app source | Any desktop source patch (e.g. backdrop image) is lost | This project stays outside the app source tree on purpose |

## Lesson notes for future sessions

- Repo = source of truth. `$HERMES_HOME/skins/antigravity.yaml` = install target.
- The desktop enforces `ACCENT_MIN_CONTRAST = 4.5` in `apps/desktop/src/themes/skin.ts`;
  any accent below it is snapped toward black in 20% steps — check a new accent against
  the derived sidebar `#F8F2E3` before committing it.
- Trigger words: 主题 / 皮肤 / skin / theme / antigravity / 淡黄色 / 墨绿 / 暗色主题.
- Memory anchor: search mem0 for "Antigravity 主题 淡黄色 橙色".

---

## Session log

| Date | Phase | Done | Notes |
|---|---|---|---|
| 2026-09-15 | 1 | Palette sampled, Hermes skin authored + activated + verified | file management set up under `Vibecoding\antigravity-theme` |
| _next_ | 2 | _pending_ | vscode/ extension scaffold + dark mode decision |
