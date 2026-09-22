# Palette — provenance and mapping

Every color in both artifacts comes from one of four sources. Nothing here was invented
without being labelled.

| Source | Meaning |
|---|---|
| **user** | Given by the user directly (Antigravity Appearance panel values). |
| **sampled** | Pixel-sampled from a user screenshot — the exact rendered ink of the most common non-background pixels. |
| **derived** | Computed by Hermes's own converter (`mix` / `ensureContrast`, `apps/desktop/src/themes/skin.ts`) at runtime. Listed so the result is predictable. |
| **adjusted** | Moved for accessibility or by explicit user instruction. The original is always shown. |

## 1. Anchors

| Role | Hex | Source | Contrast on `#FAF4E5` |
|---|---|---|---|
| Background | `#FAF4E5` | user | — |
| Foreground | `#435155` | user | 7.51:1 |
| Highlight (橙) | `#BF4615` | user `#CB4B16`, adjusted to 94% | 4.66:1 |
| Icon (墨绿) | `#3F5548` | sampled `#4D5A5D` / `#5F6B6C`, de-blued | 7.35:1 |

**Why the orange moved 6%.** `skinToDesktopTheme` ends with
`ensureContrast(accentSeed, sidebar, 4.5)`. With the orange as the accent seed, the raw
`#CB4B16` scored 4.13:1 on the derived sidebar `#F8F2E3`, so the guard blended it toward
black in 20% steps to `#A23C12` (~20% darker, plainly visible). `#BF4615` clears 4.58:1
and passes through **unchanged**.

**Why the green exists at all.** The user pointed at a dark in-app button and said *that*
is the 墨绿 they meant. The button's fill samples as `#4D5A5D` (tooltip) / `#5F6B6C`
(the circular button) — technically a blue-leaning slate teal. Because the user also said
"少用蓝色调", it was de-blued into a true 墨绿 `#3F5548` (7.35:1 on cream, 7.22:1 on the
sidebar, so it also clears the desktop's accent guard untouched).

## 2. Role split (final: orange is the main colour, 墨绿 is icon-only)

v0.0.2 briefly made 墨绿 the accent. The user saw the consequence immediately — desktop
plugins follow `--ui-accent`, so the 24-hour clock ring in their own plugin measured
exactly `#3F5548` — and asked for the orange "醒目" design back. Reverted in v0.0.3.
**墨绿 is now an icon colour only, and it does not reach the desktop at all** (the desktop
converter has no separate icon slot; `ui_accent` alone feeds buttons, rings, pills and the
user bubble).

| Role | Token | Hex |
|---|---|---|
| Buttons / focus rings / active pills / headings (desktop `primary`, `midground`, `composerRing`) | `ui_accent`, `banner_accent` | **橙 `#BF4615`** |
| Small structural labels | `ui_primary` | `#A63C10` |
| Tool markers / input rule / response border (the "icon" slots) | `ui_tool`, `input_rule`, `response_border` | `ui_tool` = **墨绿 `#3F5548`**, the other two stay 橙 `#BF4615` |
| Selections, current completion row | `selection_bg`, `completion_menu_current_bg` | 橙 tint `#F3DFCC` |
| Status emphasis / trouble | `status_bar_strong`, `status_bar_bad` | `#A63C10` / `#BF4615` |
| Code keyword | `syntax_keyword` | 墨绿 `#3F5548` |

**Lesson (worth keeping):** `ui_accent` is a load-bearing token — it is the *only* colour
the desktop derives buttons, focus rings, active pills **and** the user bubble from, and
every desktop plugin that styles itself off `--ui-accent` inherits it too. Changing it
changes the whole app's identity, not just one element. Change it once, look, then decide.

## 3. Syntax colors

| Token | Hex | Source | Note |
|---|---|---|---|
| `syntax_keyword` | `#3F5548` | adjusted | was the sampled blue `#0077AA`, de-blued |
| `syntax_string` | `#669900` | sampled | verbatim |
| `syntax_number` | `#EE9900` | sampled | verbatim (2.08:1 — code fidelity over AA) |
| `syntax_comment` | `#6F7A70` | sampled `#708090`, de-blued | 4.08:1 |

## 4. Chrome and status

| Role | Was | Now | Contrast on `#FAF4E5` |
|---|---|---|---|
| warn | `#EE9900` | `#A56300` | 2.08 → 4.36:1 |
| ok / good | `#669900` | `#578000` | 3.13 → 4.26:1 |
| error / destructive | `#DD4A68` | `#C0304F` | 3.64 → 5.07:1 |
| muted / secondary | `#708090` → `#61737F` | `#68736A` | 4.50:1 |
| status-bar dim | `#5F7273` | `#5F6B63` | 5.08:1 |
| shell prompt | `#0077AA` | `#8A5A2B` | 5.35:1 (warm brown, no blue) |
| label / heading ink | — | `#2F3B3C` | 10.56:1 |

**No blue token remains in the file.**

## 5. Derived by the desktop at runtime

Fed `background #FAF4E5`, `foreground #435155`, `ui_accent #3F5548`, `ui_border #E7E2D4`,
`banner_dim #68736A`, `ui_error #C0304F`, `completion_menu_bg #FFFBF2`:

| Token | Value | Note |
|---|---|---|
| `card` | `#F5F0E1` | mix 2.5% toward fg — slightly **darker** than bg (unlike Antigravity, where cards are lighter) |
| `muted` | `#F3EDDF` | mix 4% |
| `popover` | `#F1ECDE` | mix 5% |
| `sidebarBackground` | `#F8F2E3` | mix 1.2% |
| `border` | `#E7E2D4` | from `ui_border` |
| `input` | `#FFFBF2` | from `completion_menu_bg` |
| `primary` | `#BF4615` / ink `#FFFFFF` | 4.58:1 on the derived sidebar — passes the guard untouched |
| `midground`, `composerRing` | `#BF4615` | active pills, scrollbars, composer ring |
| `secondary` | `#F2DCC8` | mix 86% toward bg |
| `accent` (hover fills) | `#F3DFCC` | mix 88% toward bg |
| `userBubble` | `#F3DFCC` | mix 12% toward accent — warm orange tint again |
| `mutedForeground` | `#68736A` | from `banner_dim` |
| `destructive` | `#C0304F` | from `ui_error` |

Wall-clock evidence that the desktop consumed a build: `%APPDATA%\Hermes\Local Storage\leveldb\`
holds `hermes-desktop-theme-v2 = "<skin name>"` plus the resolved palette above.

## 6. Dark — `hermes/warmday-dark.yaml` (v2: cool night, burnt orange)

**v1 failed on the user's eyes**: warm charcoal `#1B1A17` + cream ink + sage-green icons
produced a sepia/olive cast that read as 暗黄 "腐败" — warm-dark with warm-cream text is a
trap. v2 keeps the warmth but moves it from the *base* to the *accents*:

- **Base is cool** — `#15171C`, a near-black with a faint blue cast. Limited blue **is**
  allowed on the dark side; a cool base is what makes warm accents read as light rather
  than as rot.
- **Warmth is the accent**, pulled from amber toward **orange-red** `#F0603A` — the same
  family as the light theme's accent.
- **Text is neutral cool off-white** `#D6D9DF` (12.7:1) — no cream, no yellow anywhere.
- **No green.** Success/added moved to a limited cool blue `#5CA9D6`; the icon and code
  keyword slots to a soft blue `#7FB0FF`. (The light theme keeps its 墨绿 — it works there.)

| Role | Token(s) | Hex | on `#15171C` |
|---|---|---|---|
| background | `background` | `#15171C` | — |
| panel / status bar / menu | `status_bar_bg`, `voice_status_bg`, `completion_menu_bg` | `#1B1E23` | — |
| body text | `ui_text`, `banner_text`, `prompt`, `status_bar_text` | `#D6D9DF` | 12.7:1 |
| headings / labels | `banner_title`, `ui_label` | `#E8EBF1` | 14.0:1 |
| muted / comment | `banner_dim`, `ui_thinking`, `syntax_comment` | `#8B93A0` / `#7E8794` | 5.8:1 / 4.9:1 |
| borders | `ui_border`, `banner_border`, `session_border` | `#2C313A` / `#3A4048` | 1.4:1 (quiet line) |
| **highlight / accent 橙红** | `ui_accent`, `banner_accent`, `input_rule`, `response_border`, `status_bar_strong` | `#F0603A` | 5.5:1 |
| small accent labels | `ui_primary`, `session_label`, `status_bar_bad` | `#FF7A55` | 7.5:1 |
| **icons / keyword (blue, was 墨绿)** | `ui_tool`, `syntax_keyword` | `#7FB0FF` | 8.2:1 |
| ok / added / status good | `ui_ok`, `diff_added`, `status_bar_good` | `#5CA9D6` | 6.9:1 |
| warn / string | `ui_warn`, `syntax_string` | `#E8A33D` / `#E0B87A` | 8.3:1 / 9.7:1 |
| error / removed | `ui_error`, `diff_removed`, `status_bar_critical` | `#FF5C6C` | 6.0:1 |
| number / type | `syntax_number` | `#FF8A5B` | 7.7:1 |
| selection | `selection_bg`, `completion_menu_current_bg` | `#3A2A22` | text on it 9.7:1 |

Derived surfaces (converter rules, dark branch): `card` `#1D1F24`, `muted` `#212328`,
`popover` `#24272C`, `input` `#282A30`, `sidebarBackground` `#191B20`, `secondary`
`#522B24`, `accent` `#3C2421`, `userBubble` `#3C2421`. The plugin's dark slot carries these
verbatim.

**Lesson worth keeping**: "warm dark theme" does not mean a warm base. Warm base + warm
light text collapses into sepia; keep the base cool/neutral and put warmth in the accent,
then stop adding hues.

## 7. Hermes token → VS Code key map (for the Phase 2 build)

| Hermes token | VS Code workbench key(s) |
|---|---|
| `background` | `editor.background`, `activityBar.background` |
| `sidebarBackground` (`#F8F2E3`) | `sideBar.background` |
| `ui_text` / `banner_text` | `editor.foreground`, `foreground` |
| `banner_dim` (`#68736A`) | `descriptionForeground`, `editorLineNumber.foreground` |
| **`ui_accent` 橙** | `button.background`, `button.hoverBackground`, `focusBorder`, `activityBarBadge.background`, `list.activeSelectionBackground` |
| **墨绿 `#3F5548` (icon only)** | symbol icons (`symbolIcon.*Foreground`), activity-bar icon (`activityBar.foreground`), `gitDecoration.addedResourceForeground`, `terminal.ansiGreen` — VS Code is where an icon-only green actually works |
| **橙 (highlight)** | `editor.findMatchBackground`, `editor.selectionHighlightBackground`, `list.highlightForeground`, `editorLink.activeForeground` |
| `ui_border` / `banner_border` | `panel.border`, `editorGroup.border`, `input.border` |
| `selection_bg` (`#F3DFCC`) | `editor.selectionBackground`, `list.hoverBackground` |
| `completion_menu_bg` | `editorWidget.background`, `input.background` |
| `status_bar_bg` / `status_bar_text` | `statusBar.background`, `statusBar.foreground` |
| `ui_ok` / `ui_warn` / `ui_error` | `testing.iconPassed`, `editorWarning.foreground`, `errorForeground`, `editorError.foreground` |
| `syntax_*` | `tokenColors` entries by TextMate scope (`.comment`, `.string`, `.constant.numeric`, `.keyword`, `.storage.type`) |
| — not yet set | `terminal.ansi*`, git decoration colors, bracket-pair colors, diff editor |

---

## 8. VS Code extension — the syntax palette (v0.1.3, 2026-09-22)

The first build (v0.1.0) shipped the Hermes syntax hexes straight through and **failed on
a real Python file**. Four defects emerged across v0.1.0 → v0.1.3, none of which any
contrast check could see:

| Defect | Measured | Cause |
|---|---|---|
| v0.1.0 Light: `def` read as a parameter | keyword `#3F5548` vs body ink `#435155` = **ΔE 11.5** | Same lightness (V 0.33), same saturation (S 0.21 / 0.26) — a hue difference alone at identical chroma is invisible at 13 px |
| v0.1.0 Dark: file was blue + orange + white | `type #5CA9D6` vs `kw #7FB0FF` = ΔE 21.9; `num #FF8A5B` vs `func #F0603A` = ΔE 17.3 | Two blues and two oranges: only two hue families in the whole theme |
| v0.1.1 Comments read as grey, not green (both polarities) | comment S = 0.21 light / 0.28 dark | Both were grey-greens — fine for a UI panel, weak for the colour a reader's eye scans first |
| v0.1.0–v0.1.2 Light numbers were too bright | `#EE9900` at **2.08:1** — the only syntax role below AA | The reference's own amber, kept verbatim as a fidelity-over-AA deviation until the user called it |

**Legibility is a contrast question; distinguishability is a ΔE question.** The build now
prints both, and `tools/build-themes.py` reports the weakest role pair on every run — a
contrast table alone would have shipped v0.1.0 as "verified".

### The revision

Hexes chosen by maximising the **minimum** pairwise ΔE across the seven syntax roles,
subject to each role clearing 4.5:1 on its own background. After v0.1.5 both themes sit at
**ΔE ≥ 32** on their weakest pair: light `kw` `#9B3D8F` vs `num` `#A932C7` at **32.6**, dark
`num` `#D291C8` vs `type` `#9C7BE8` at **33.8**. Note where the remaining bottlenecks are —
both inside the purple region (plum against purple, plum against violet). The amber cluster
that used to hold this spot is gone.

| Role | v0.1.0 | v0.1.1 | v0.1.2 | v0.1.3 | v0.1.4 | v0.1.5 (now) |
|---|---|---|---|---|---|---|
| variable / parameter / property | `#435155` | `#435155` | `#435155` | `#435155` | `#435155` | `#435155` (unchanged, user-given) |
| keyword / storage | `#3F5548` | `#1C7A4A` (green) | `#9B3D8F` (plum) | `#9B3D8F` | `#9B3D8F` | `#9B3D8F` (unchanged) |
| string / regexp | `#669900` | `#669900` | `#669900` | `#669900` | `#669900` | `#669900` (unchanged) |
| number / constant | `#EE9900` | `#EE9900` | `#EE9900` | `#A35C00` | `#A932C7` | `#A932C7` (unchanged) |
| function / method | `#BF4615` | `#BF4615` | `#BF4615` | `#BF4615` | `#BF4615` | `#BF4615` (unchanged) |
| type / class / interface | `#8A5A2B` | `#8A5A2B` | `#8A5A2B` | `#8A5A2B` | `#8A5A2B` | `#8A5A2B` (unchanged) |
| comment (italic) | `#6F7A70` | `#57755B` | `#337A55` | `#337A55` | `#337A55` | `#337A55` (unchanged) |

Dark theme:

| Role | v0.1.0 | v0.1.1 | v0.1.2 | v0.1.3 | v0.1.4 | v0.1.5 (now) |
|---|---|---|---|---|---|---|
| variable / parameter / property | `#D6D9DF` | `#D6D9DF` | `#D6D9DF` | `#D6D9DF` | `#D6D9DF` | `#D6D9DF` (unchanged) |
| keyword / storage | `#7FB0FF` | `#7FB0FF` | `#7FB0FF` | `#7FB0FF` | `#7FB0FF` | `#7FB0FF` (unchanged) |
| string / regexp | `#E0B87A` | `#E0B87A` | `#E0B87A` | `#E0B87A` | `#E0B87A` | `#E0B87A` (unchanged) |
| number / constant | `#FF8A5B` | `#D291C8` | `#D291C8` | `#D291C8` | `#D291C8` | `#D291C8` (unchanged) |
| function / method | `#F0603A` | `#F0603A` | `#F0603A` | `#F0603A` | `#F0603A` | `#F0603A` (unchanged) |
| type / class / interface | `#5CA9D6` | `#E8A33D` | `#E8A33D` | `#E8A33D` | `#E8A33D` | **`#9C7BE8`** (violet, 5.47:1, ΔE 113.8 from `warn`) |
| comment (italic) | `#7E8794` | `#8FBFA0` | `#5FC98C` | `#5FC98C` | `#5FC98C` | `#5FC98C` (vivid green) |

Weakest pairs: light `kw` vs `num` **32.6**, dark `num` vs `type` **33.8**; every
other pair is above those. Contrast: keyword 5.53:1, number 4.82:1, comment 4.72:1,
type 5.35:1 (light); 8.16 / 7.36 / 8.73 / 5.47 / 8.31:1 (dark).

**The light theme is now free of any colour below AA-large**, but it is not all-AA: `string`
3.13:1, `ok` 4.26:1 and `warn` 4.36:1 remain AA-large, all pre-existing sampled or adjusted
values.

**Two amber-vs-warning collisions were fixed in v0.1.4 / v0.1.5, and the audit now sees the
class.** At `#A35C00` the light number sat ΔE **3.8** from light `warn` `#A56300` (fixed:
`#A932C7`, ΔE 119.3). And dark `type` was literally the same hex as dark `warn` — `#E8A33D`,
ΔE **0.0** — because v0.1.1 reused "an existing project hex" without checking what else wore
it (fixed: `#9C7BE8`, ΔE 113.8). `warn` keeps the amber in both polarities: "warning = amber"
is the universal convention and the terminal's `ansi_yellow` follows it.

**The build's audit was the real defect.** It compared syntax roles only against each other,
so a token-vs-`warn` collision was mathematically invisible to it — which is how a ΔE 0.0
pair shipped for two releases. `tools/build-themes.py` now also prints, for each of `warn` /
`error` / `ok`, the closest syntax token and its ΔE, flagging anything under 20. Its first
run on the current palette found one pair **below** the floor: light `ok` `#578000` vs light
`string` `#669900` at **12.6**. That is pre-existing and both values are anchored (a sampled
colour and an adjusted one), so it is reported, not changed. Next tightest, all clearing the
floor: light `warn` vs `type` 23.0, dark `warn` vs `str` 26.2, dark `error` vs `func` 25.8,
dark `ok` vs `kw` 21.9.

Hexes new to this project (cumulative): `#1C7A4A` (v0.1.1, superseded), `#57755B` (v0.1.1,
superseded), `#D291C8` (v0.1.1, kept), `#9B3D8F` (v0.1.2, kept), `#337A55` (v0.1.2, kept),
`#5FC98C` (v0.1.2, kept), `#A35C00` (v0.1.3, superseded), `#A932C7` (v0.1.4, kept),
`#9C7BE8` (v0.1.5, kept). Every other value is either the user's own colour, a sampled value,
or an existing project hex that moved slot (`#E8A33D` was already `ui_warn` — which is exactly
why reusing it for dark `type` in v0.1.1 created a ΔE 0.0 collision).

### Why the keyword went green and back out

v0.1.1's `#1C7A4A` fixed the ΔE 11.5 collision — the keyword was distinguishable from the
parameter. But the user read it as the wrong colour family ("不如使用偏向紫色，粉色的
配色？我常用 Dark 默认的主题就是这个风格" — VS Code's own dark theme puts control keywords
on `#C586C0`). v0.1.2 moves it to `#9B3D8F`, which sits one hue degree away from the dark
theme's plum numeral `#D291C8` — the plum family now reads across both polarities.

### Notes carried forward

- The light theme's keyword slot was **always** meant to be green (`syntax_keyword:
  #3F5548`). v0.1.1 honoured that intent and got the saturation right; v0.1.2 is the user's
  call that "right green" is "still wrong family".
- `#3F5548` 墨绿 is still the light **workbench icon** colour (symbol icons, folder icons,
  git-untracked decoration, ANSI blue). Only the *token* keyword slot moved.
- "Comments stay green" is the user's call, applied to both polarities. The v0.1.2 colours
  are both on the brand 墨绿 hue (H149 light, H145 dark) at 2.2× the saturation.
- These changes are **VS Code-only**. `hermes/warmday.yaml` still carries the v0.0.10
  palette; syncing the skin is a separate, not-yet-approved change (see STATUS.md).
