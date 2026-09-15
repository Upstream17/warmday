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

## 6. Dark — `hermes/warmday-dark.yaml` (the canonical dark palette)

A skin is single-mode: the desktop writes one palette into both of its slots and renders
`.dark` from the background luminance, so the dark theme ships as its **own skin**, not as
`dark_colors`. `warmday.yaml` carries this exact palette as its `dark_colors`, so a dark
terminal running the light skin matches the dark skin byte for byte.

Design rules (护眼 + 温暖 — "the same lamp, later hour"):

- **No pure black and no pure white anywhere.** Base `#1B1A17` warm charcoal; body text
  `#D5CEBE` at 11.1:1 rather than `#FFF` at 15:1 — the stark end is what makes long night
  sessions sting.
- **Every surface is warm-biased** (R > G > B on base, panels, borders), so it reads as
  lamplight rather than a screen.
- **Zero blue tokens** — nothing cool exists in the file, so the palette has no blue-light
  source at all.
- **The highlight stays orange, lit for the dark end**: `#EE9900` (7.6:1). The light
  theme's `#BF4615` goes muddy on charcoal.

| Role | Token(s) | Hex | Contrast on `#1B1A17` |
|---|---|---|---|
| background | `background` | `#1B1A17` | — |
| panel / status bar / menu | `status_bar_bg`, `voice_status_bg`, `completion_menu_bg` | `#23211D` | — |
| body text | `ui_text`, `banner_text`, `prompt`, `status_bar_text` | `#D5CEBE` | 11.11:1 |
| headings / labels | `banner_title`, `ui_label` | `#E8DFCB` | 13.13:1 |
| muted | `banner_dim`, `ui_thinking`, `status_bar_dim` | `#A39C8C` / `#8E8779` | 6.37:1 / 5.27:1 on panel |
| borders | `ui_border`, `banner_border`, `session_border` | `#3A362C` / `#4A463C` | 1.45:1 (line, deliberately quiet) |
| **highlight / accent 橙** | `ui_accent`, `banner_accent`, `input_rule`, `response_border`, `session_label`, `status_bar_strong`, `status_bar_warn` | `#EE9900` | 7.62:1 |
| small accent labels | `ui_primary` | `#E09A3C` | 7.34:1 |
| **icon 墨绿** | `ui_tool`, `syntax_keyword` | `#8FBFA0` | 8.39:1 |
| ok | `ui_ok`, `status_bar_good`, `diff_added`, `syntax_string` | `#A5C24F` | 8.64:1 |
| error | `ui_error`, `diff_removed`, `status_bar_critical` | `#E06275` | 5.12:1 — brightened from the light theme's `#C0304F`, which only reaches 4.35:1 on charcoal |
| selection | `selection_bg`, `completion_menu_current_bg` | `#4A2A1E` | text on it 8.67:1 |
| comment | `syntax_comment` | `#93A096` | 6.39:1 |
| number / type | `syntax_number` | `#EE9900` | 7.62:1 |
| shell prompt | `shell_dollar` | `#C89A5E` | 6.83:1 |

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
