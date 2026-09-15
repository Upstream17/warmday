# STATUS — antigravity-theme

> **Cross-session alignment doc.** Read on every session handover.
> Keep this **short, live, rewriteable**.

---

## Current state

> **Phase 1 — palette + Hermes skin shipped. v0.0.2 in progress: role split + de-blue.**

- ✅ Palette v0.0.1 derived and documented: `docs/palette.md` (anchors user-given; syntax colors pixel-sampled; chrome values darkened for WCAG AA).
- ✅ Hermes skin written and **live on this machine**: `hermes/antigravity.yaml` (44 tokens) installed to `%LOCALAPPDATA%\hermes\skins\antigravity.yaml`, `display.skin = antigravity`.
- ✅ v0.0.2 role split applied per the user's preference (**橙色 highlight / 墨绿色按键**): 墨绿 `#3F5548` now drives structure (`ui_accent`, `syntax_keyword`), 橙 `#BF4615` keeps the highlight slots; every blue token removed.
- ✅ Live-app evidence from the user's own screenshot: chat `#F8F1E3`, sidebar `#F2EDDE`, clock ring exactly `#BF4615` — the skin is visibly rendering on their screen.
- ✅ Project scaffolded under `E:\HuJingwen\Project\Vibecoding\antigravity-theme` with the 4-doc schema, `.gitattributes`, `git init`.
- ❌ **Rename pending** (user asked for a non-Google name; waiting on the pick).
- ❌ VS Code theme extension: not started (`vscode/` holds only the README skeleton).
- ❌ Real dark theme: not started. Only a CLI/TUI `dark_colors` twin exists; default assumption is the warm-charcoal option (SPEC §6 #2 A) unless the user says otherwise.

## Next step (Phase 2)

1. Rename across dir / skin file / `display.skin` / extension id / all docs + install scripts (one `git mv` + one re-install), once the name is chosen.
2. Build the VS Code theme extension in `vscode/` per `SPEC.md` §3 and §6: a `package.json`
   with `contributes.themes` plus `themes/*.json` (workbench `colors` + `tokenColors`).
   There the role split is explicit: `button.background` = 墨绿, find/match/selection
   decorations = 橙.
3. `npx @vscode/vsce package` and install the `.vsix` locally (VS Code + Antigravity)
   before anything public happens.

Exit criteria: `.vsix` builds, installs in both clients, and editor + terminal + syntax tokens read correctly.

## Blocked / waiting on

- **User decision**: the project name (candidates proposed 2026-09-15: 暖日 WarmDay / 午后 Afternoon / 暖墨 WarmInk). Blocks the rename and therefore the extension id.
- **User decision (SPEC.md §6 #1/#2)**: dark-theme form — separate dark Hermes skin vs one artifact carrying both modes; warm charcoal vs deeper neutral. Default assumption: warm charcoal twin.
- **Later, explicitly gated**: any public upload (GitHub visibility, VS Code Marketplace, Open VSX). Needs the user's own publisher account and a go-ahead.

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
