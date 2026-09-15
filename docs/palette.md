# Palette — provenance and mapping

Every color in both artifacts comes from one of four sources. Nothing here was invented
without being labelled.

| Source | Meaning |
|---|---|
| **user** | Given by the user directly (Antigravity Appearance panel values). |
| **sampled** | Pixel-sampled from the user's Antigravity screenshot (2026-09-15) — the exact rendered ink color of the most common non-background pixels in the code block. |
| **derived** | Computed by Hermes's own converter (`mix` / `ensureContrast` in `apps/desktop/src/themes/skin.ts`) at runtime — listed so the result is predictable. |
| **adjusted** | Sampled/user value moved for accessibility. The original is always shown. |

## 1. Anchors (user)

| Role | Hex | Contrast on `#FAF4E5` |
|---|---|---|
| Background | `#FAF4E5` | — |
| Foreground | `#435155` | 7.51:1 |
| Accent, as given | `#CB4B16` | 4.20:1 |
| Accent, as shipped | `#BF4615` | 4.66:1 |

**Why the accent moved 6%.** `skinToDesktopTheme` ends with
`ensureContrast(accentSeed, sidebar, 4.5)` — the accent labels the sidebar in small
uppercase text. Sidebar resolves to `#F8F2E3`; `#CB4B16` scores 4.13:1 there, so the
guard blends it toward black in 20% steps and lands on `#A23C12` (~20% darker, clearly
visible). `#BF4615` is 94% of the original and scores 4.58:1, so it passes through
**unchanged** and all three surfaces wear the same orange. VS Code has no such guard and
can use the raw `#CB4B16`.

## 2. Syntax colors (sampled, kept verbatim)

| Token | Hex | Where it showed up |
|---|---|---|
| `syntax_keyword` | `#0077AA` | `const` |
| `syntax_string` | `#669900` | the template literal |
| `syntax_number` | `#EE9900` | the `string` type annotation |
| `syntax_comment` | `#708090` | `// Greet a user by name` |
| — (function name, no Hermes token) | `#DD4A68` | `greet` / `return` |
| divider / border | `#E7E2D4` | section rules, code-block frame |

Comments are dim by design (3.69:1) and syntax colors are not AA-corrected — code color
fidelity matters more than text contrast there.

## 3. Chrome and status (adjusted for AA)

The user-facing text roles were moved one notch because the sampled value is unusable as
small text on cream:

| Role | Sampled | Shipped | Contrast on `#FAF4E5` |
|---|---|---|---|
| warn | `#EE9900` | `#A56300` | 2.08 → 4.36:1 |
| ok / good | `#669900` | `#578000` | 3.13 → 4.26:1 |
| error / destructive | `#DD4A68` | `#C0304F` | 3.64 → 5.07:1 |
| muted / secondary text | `#708090` | `#61737F` | 3.69 → 4.48:1 |
| label / heading ink | — | `#2F3B3C` | 10.56:1 |
| small accent label | — | `#A63C10` | 5.84:1 |

## 4. Derived by the desktop at runtime

Fed `background #FAF4E5`, `foreground #435155`, accent `#BF4615`, border `#E7E2D4`,
muted `#61737F`, destructive `#C0304F`, input `#FFFBF2`, the converter produces:

| Token | Value | Note |
|---|---|---|
| `background` | `#FAF4E5` | seed |
| `card` | `#F5F0E1` | mix 2.5% toward fg — **slightly darker than bg**, unlike Antigravity where cards are lighter |
| `muted` | `#F3EDDF` | mix 4% |
| `popover` | `#F1ECDE` | mix 5% |
| `sidebarBackground` | `#F8F2E3` | mix 1.2% |
| `border` | `#E7E2D4` | from `ui_border` |
| `input` | `#FFFBF2` | from `completion_menu_bg` |
| `primary` / `ring` / `midground` / `composerRing` | `#BF4615` | `primaryForeground` = `#FFFFFF` |
| `secondary` | `#F2DCC8` | mix 86% toward bg |
| `accent` | `#F3DFCC` | mix 88% toward bg (hover fills) |
| `userBubble` | `#F3DFCC` | mix 12% toward accent |
| `destructive` | `#C0304F` | from `ui_error` |
| `mutedForeground` | `#61737F` | from `banner_dim` |

Wall-clock evidence that the desktop consumed this: `%APPDATA%\Hermes\Local Storage\leveldb\`
holds `hermes-desktop-theme-v2 = "antigravity"` + the resolved palette above.

## 5. Dark twin (CLI/TUI only, current build)

Hermes picks `dark_colors` when it detects a dark terminal. The desktop ignores it — one
palette goes into both of its slots — so this is **not** the desktop dark theme the user
asked for (see `SPEC.md` §6).

| Role | Hex | Contrast on `#1B1A17` |
|---|---|---|
| background | `#1B1A17` | — |
| text | `#D8D2C6` | 11.56:1 |
| accent | `#EE9900` | 7.62:1 |
| muted | `#8A9490` | 5.57:1 |
| keyword | `#3B94B8` | 5.07:1 |
| green / ok | `#A5C24F` | 8.64:1 |
| red / error | `#DD4A68` | 4.35:1 |

## 6. Hermes token → VS Code key map (for the Phase 2 build)

| Hermes token | VS Code workbench key(s) |
|---|---|
| `background` | `editor.background`, `sideBar.background` (or `#F8F2E3`), `activityBar.background` |
| `ui_text` / `banner_text` | `editor.foreground`, `foreground` |
| `banner_dim` | `descriptionForeground`, `editorLineNumber.foreground`, `sideBarSectionHeader.foreground` |
| `ui_accent` | `focusBorder`, `button.background`, `list.activeSelectionBackground`, `statusBar.background` |
| `ui_border` / `banner_border` | `panel.border`, `editorGroup.border`, `input.border` |
| `selection_bg` | `editor.selectionBackground`, `list.hoverBackground` |
| `input_rule` / `completion_menu_bg` | `input.background`, `editorWidget.background` |
| `status_bar_bg` / `status_bar_text` | `statusBar.background`, `statusBar.foreground` |
| `ui_ok` / `ui_warn` / `ui_error` | `testing.iconPassed`, `editorWarning.foreground`, `errorForeground`, `editorError.foreground` |
| `syntax_*` | `tokenColors` entries by TextMate scope (`.comment`, `.string`, `.constant.numeric`, `.keyword`, `.storage.type`) |
| `terminal` palette (not yet set) | `terminal.ansi*` — still to be authored |
