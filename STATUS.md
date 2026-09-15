# STATUS — warmday

> **Cross-session alignment doc.** Read on every session handover.
> Keep this **short, live, rewriteable**.

---

## Current state

> **Phase 1 done (v0.0.4): light + dark Hermes skins shipped. Phase 2 (VS Code extension) next.**

- ✅ Palette v0.0.1 derived and documented: `docs/palette.md` (anchors user-given; syntax colors pixel-sampled; chrome values darkened for WCAG AA).
- ✅ Hermes skin written and **live on this machine**: `hermes/warmday.yaml` (44 tokens) installed to `%LOCALAPPDATA%\hermes\skins\warmday.yaml`, `display.skin = warmday`.
- ✅ v0.0.2 de-blued every token. v0.0.3 **reverted the accent to orange** after the user saw the desktop go green (plugins follow `--ui-accent`; the clock ring measured `#3F5548` in their screenshot). 墨绿 is now an **icon-only** colour: `ui_tool` + `syntax_keyword`.
- ✅ Live-app evidence from the user's own screenshot: chat `#F8F1E3`, sidebar `#F2EDDE`, clock ring exactly `#BF4615` — the skin is visibly rendering on their screen.
- ✅ Project scaffolded under `E:\HuJingwen\Project\Vibecoding\warmday` with the 4-doc schema, `.gitattributes`, `git init`.
- ✅ Renamed to **暖日 WarmDay** (slug `warmday`) — repo dir, skin file, `display.skin`, docs and install scripts, in one move with git history preserved.
- ❌ VS Code theme extension: not started (`vscode/` holds only the README skeleton).
- ✅ **Desktop dual-mode theme shipped** as a plugin contribution (`desktop-plugin/warmday-theme/plugin.js`, contributed through the `themes` registry area) — ONE Appearance card carrying both palettes, so the in-app 明亮/暗色 switch works. Verified by loading the module in Node and running `register()` against a stub ctx (19 required keys present in both slots, slots distinct).
- ✅ **Dark theme v2 shipped** (v0.0.6): the v1 warm-charcoal base read as 暗黄 "腐败" to the user, so the base went **cool** (`#15171C`) and the warmth moved into an **orange-red** accent (`#F0603A`); text is neutral cool off-white (`#D6D9DF`, 12.7:1); **no green anywhere** — success/icon/keyword slots are limited cool blues (`#5CA9D6` / `#7FB0FF`). Same palette in `hermes/warmday-dark.yaml`, `warmday.yaml`'s `dark_colors`, and the plugin's dark slot.
- ✅ **Git rollback surface**: tags `v0.0.1` bootstrap · `v0.0.2` de-blue · `v0.0.3` orange restored · `v0.0.4` dark; README documents the rollback sequence (the only manual step is re-running `install.sh`, since live skins sit outside the repo).

- ✅ **v0.0.6 dark v2**: warm-charcoal + cream read as 暗黄 “腐败” to the user, so the warmth moved out of the base into the accents — cool near-black `#15171C`, off-white `#D6D9DF`, orange-red `#F0603A`, no green.
- ⚠️ **Incident (fixed in v0.0.7): the desktop window died on dark mode.** v0.0.6's rewrite pasted the YAML skin's token names (`ui_text` / `ui_accent` / `banner_*`) into the plugin's `darkColors` slot instead of the 26 `DesktopThemeColors` keys. Dark mode returns `darkColors` wholesale, so `applyTheme()` fed `undefined` into `parseColor().trim()` → root error boundary, *“Something broke in the interface”*, on every boot. Fixed by re-authoring the dark slot in the correct vocabulary, plus a regression harness that replays `applyTheme()`'s reads through the real color math (broken slot throws the same TypeError; fixed slots pass).
- ✅ **The two vocabularies are not interchangeable** — desktop `DesktopThemeColors` (`foreground`/`primary`/`card`/`ring`/`midground`/`userBubble`…) vs skin YAML's 43 tokens. Any future dark-slot edit must keep 26 keys and stay key-parity with the light slot.

## Next step (Phase 2)

1. Build the VS Code theme extension in `vscode/` per `SPEC.md` §3 and §6: a `package.json`
   with `contributes.themes` plus `themes/*.json` (workbench `colors` + `tokenColors`).
   There the role split is explicit: `button.background` = 墨绿, find/match/selection
   decorations = 橙.
3. `npx @vscode/vsce package` and install the `.vsix` locally (VS Code + Antigravity)
   before anything public happens.

Exit criteria: `.vsix` builds, installs in both clients, and editor + terminal + syntax tokens read correctly.

## Blocked / waiting on

- **Later, explicitly gated**: any public upload (GitHub visibility, VS Code Marketplace, Open VSX). Needs the user's own publisher account and a go-ahead.

## Open risks

| Risk | If it materializes | Mitigation |
|---|---|---|
| Provenance wording: the palette came from a screenshot of Google's Antigravity app | A public listing could read as Google-endorsed | Our own name (暖日 WarmDay); "Antigravity" appears only in the provenance note and the LICENSE disclaimer |
| Drift between repo copy and installed skin | A color edited via `hermes skin set` silently diverges from git | Documented rule: edit the repo file, re-run `hermes/install.sh` |
| VS Code dark theme cannot be produced from one Hermes skin | Desktop ignores `dark_colors` (one palette in both slots) | Decide SPEC §6 #1 before writing the extension manifest |
| `hermes update` does not touch `$HERMES_HOME/skins/` but *does* rewrite the app source | Any desktop source patch (e.g. backdrop image) is lost | This project stays outside the app source tree on purpose |

## Lesson notes for future sessions

- Repo = source of truth. `$HERMES_HOME/skins/warmday.yaml` = install target.
- The desktop enforces `ACCENT_MIN_CONTRAST = 4.5` in `apps/desktop/src/themes/skin.ts`;
  any accent below it is snapped toward black in 20% steps — check a new accent against
  the derived sidebar `#F8F2E3` before committing it.
- Trigger words: 主题 / 皮肤 / skin / theme / warmday / 淡黄色 / 墨绿 / 暗色主题.
- Memory anchor: search mem0 for "暖日 WarmDay 主题 淡黄 橙 墨绿".

---

## Session log

| Date | Phase | Done | Notes |
|---|---|---|---|
| 2026-09-15 | 1 | Palette sampled, Hermes skin authored + activated + verified | file management set up under `Vibecoding\warmday` |
| _next_ | 2 | _pending_ | vscode/ extension scaffold + dark mode decision |
