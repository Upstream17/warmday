#!/usr/bin/env python3
"""Build the WarmDay VS Code themes from ONE documented palette table.

Why a generator instead of hand-written JSON: two polarities x ~210 workbench keys
is ~420 assignments that must stay consistent with `docs/palette.md` and with
`hermes/warmday.yaml`. Generating them from one role table means a colour is
changed in exactly one place, and the emitted contrast table is the audit trail.

Palette sources (authoritative, in priority order):
  1. `hermes/warmday.yaml`      — the shipped Hermes skin (light_colors / colors)
  2. `docs/palette.md`          — provenance + the derived desktop surfaces
  3. `SPEC.md`                  — STALE for the accent role; see the note below

Run:  python tools/build-themes.py
Out:  themes/warmday-light.json, themes/warmday-dark.json, and a contrast report
      on stdout.
"""

from __future__ import annotations

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
THEMES = os.path.join(os.path.dirname(HERE), "themes")

# ---------------------------------------------------------------------------
# 1. The palette table — one entry per role, both polarities
# ---------------------------------------------------------------------------
# Every hex below is user-supplied, sampled from the reference screenshot,
# derived by Hermes's own converter, or adjusted for AA in this project — i.e.
# it already exists in docs/palette.md. No new colour is invented here.
#
# NOTE ON SPEC.md §3: it says 墨绿 #3F5548 drives structure (ui_accent). That
# documents v0.0.2 and was reverted in v0.0.3 — palette.md §2 and the shipped
# `hermes/warmday.yaml` both have 橙 #BF4615 as ui_accent and 墨绿 as the icon
# slot only. The YAML is the tiebreaker.

PALETTE = {
    "light": {
        # surfaces
        "bg": "#FAF4E5",          # user — cream paper
        "bg_alt": "#F5F0E1",      # derived — card (mix 2.5% toward fg)
        "bg_soft": "#F3EDDF",     # derived — muted (mix 4%)
        "sidebar_bg": "#F8F2E3",  # derived — mix 1.2%
        "panel_bg": "#F2EAD6",    # status_bar_bg
        "popover_bg": "#F1ECDE",  # derived — mix 5%
        "input_bg": "#FFFBF2",    # completion_menu_bg
        "menu_meta_bg": "#F7F0DF",  # completion_menu_meta_bg
        # ink
        "fg": "#435155",          # user — 7.51:1
        "fg_strong": "#2F3B3C",   # adjusted — 10.56:1
        "muted_fg": "#68736A",    # adjusted (de-blued) — 4.50:1
        "dim_fg": "#5F6B63",      # status_bar_dim — 5.08:1
        "border": "#E7E2D4",
        "border_soft": "#CBBFA4",  # session_border
        # accent — 橙 is the MAIN colour (palette.md §2)
        "accent": "#BF4615",          # user #CB4B16 adjusted to 94% — 4.66:1
        "accent_strong": "#A63C10",   # ui_primary
        "accent_bg": "#F3DFCC",       # selection_bg / userBubble
        "accent_bg2": "#F2DCC8",      # secondary
        "icon": "#3F5548",            # 墨绿 — icon-only slot
        # states
        "ok": "#578000",          # adjusted — 4.26:1
        "warn": "#A56300",        # adjusted — 4.36:1
        "error": "#C0304F",       # adjusted — 5.07:1
        # syntax
        #  NOTE (v0.1.2) — the keyword leaves the green family entirely, on the
        #  user's call: "不如使用偏向紫色，粉色的配色？我常用 Dark 默认的主题
        #  就是这个风格" (VS Code's own dark theme puts control keywords on
        #  #C586C0). v0.1.1's green keyword had fixed the dE 11.5 collision
        #  against the body ink, but the user still read it as the wrong family.
        #   * `kw` -> #9B3D8F. H308 S0.61 V0.61, 5.53:1 on the paper. dE 44.6
        #     from the error crimson (a keyword must not resemble an error) and
        #     dE 106 from the comment. Its hue 308 is within one degree of the
        #     dark theme's plum numeral #D291C8 (H309), so the plum family now
        #     reads across BOTH polarities.
        #   * `comment` -> #337A55. With the keyword out of the green family the
        #     comment no longer had to be a grey-green: H149 S0.58 V0.48 is the
        #     SAME hue as the project's 墨绿 #3F5548 (H145) at 2.2x the
        #     saturation — the identical "keep the hue, raise the saturation"
        #     move the keyword needed in v0.1.1, now applied to the comment.
        #     4.72:1, italic. The user's "comments read green" call still holds.
        #  Effect: the light theme's weakest pair goes 23.2 -> 34.8, and the new
        #  bottleneck is func #BF4615 vs type #8A5A2B at 35.8 — two pre-existing
        #  user-given colours, i.e. nothing left to fix.
        #   * `num` -> #A35C00. The user's own #EE9900 was kept verbatim through
        #     v0.1.2 as a fidelity-over-AA deviation at 2.08:1; the user called
        #     it ("数字确实有点亮，可以暗化"). This is that same amber at
        #     V 0.93 -> 0.64 (H39 -> H34, a 5-degree drift) which clears AA at
        #     4.68:1. The number is therefore no longer the light theme's worst
        #     offender — but the light theme is NOT all-AA: string #669900 (3.13),
        #     ok #578000 (4.26) and warn #A56300 (4.36) still sit in AA-large
        #     territory and are all pre-existing sampled/adjusted values.
        #     SIDE EFFECT, deliberate and reported: at this value the number sits
        #     dE 3.8 from the light `warn` #A56300 — i.e. a number and a warning
        #     squiggle now wear the same amber. The olive alternative #806C00
        #     (H51) separates them at dE 22.9 and scores a better worst pair
        #     (24.9 vs 22.3), but it is a hue change rather than a darkening, so
        #     it was not taken without asking.
        #  (v0.1.1 had moved `kw` to #1C7A4A and `comment` to #57755B.)
        #  New hexes for this artifact: #9B3D8F, #337A55, #A35C00.
        #
        #  v0.1.4 — `num` leaves amber for purple: #A35C00 -> #A932C7.
        #  The user rejected the olive-gold family outright ("你这个橄榄金不好看")
        #  and asked for red/purple. True red is not available at this hue budget:
        #  near the light `error` #C0304F a red collapses — #8C2A38 (H351) measures
        #  dE 19.4 from it, #8F2733 (H353) only 17.8, so a red number would read as
        #  an error squiggle. Purple has the room (H288 S0.75 V0.78, 4.82:1) and is
        #  the only family that also puts real distance between a number and `warn`:
        #  dE 3.8 -> 119. That retires the v0.1.3 side effect where a number and a
        #  warning squiggle wore the same amber.
        #  Accepted cost: 4.82:1 is the lowest of the seven syntax roles, and the
        #  light theme's bottleneck MOVES — weakest pair goes from 22.3 (num vs type)
        #  to 32.6 (kw vs num), i.e. the number stops being the weak link and the
        #  plum keyword becomes it. Net: every pair still clears dE 20.
        "str": "#669900",         # sampled, verbatim
        "num": "#9E5A00",         # caramel amber (4.89:1) — numbers & True/False/None
        "const": "#B52B23",       # brick red (5.74:1) — uppercase constants (variable.readonly / constant.other)
        "kw": "#A932C7",          # brighter purple (4.82:1) — moved from num to kw
        "comment": "#337A55",     # vivid deep green — H149 = the 墨绿 hue, italic
        "func": "#BF4615",        # accent — functions carry the brand colour
        "type": "#15856E",        # emerald-teal (H168, 4.15:1) — brighter Dark+ #4EC9B0 hue on cream paper
        "shell": "#8A5A2B",
        # diff
        "diff_add_line": "#E4EEDA",
        "diff_del_line": "#F7E0E4",
        "diff_add_word": "#DCE9C0",
        "diff_del_word": "#F7D6DB",
        # ansi (see the footnote in docs/palette.md — terminal-only slots; the
        # light UI itself carries no blue by design, so ANSI blue reuses the
        # de-blued 墨绿 slot it was originally derived from)
        "ansi_black": "#2F3B3C",
        "ansi_red": "#C0304F",
        "ansi_green": "#578000",
        "ansi_yellow": "#A56300",
        "ansi_blue": "#3F5548",
        "ansi_magenta": "#A63C10",
        "ansi_cyan": "#5F6B63",
        "ansi_white": "#E7E2D4",
        "ansi_bright_black": "#6F7A70",
        "ansi_bright_red": "#DD4A68",   # the pre-adjustment error hex
        "ansi_bright_green": "#669900",
        "ansi_bright_yellow": "#EE9900",
        "ansi_bright_blue": "#3F5548",
        "ansi_bright_magenta": "#A63C10",
        "ansi_bright_cyan": "#68736A",
        "ansi_bright_white": "#2F3B3C",
    },
    "dark": {
        # surfaces
        "bg": "#15171C",          # cool near-black base (palette.md §6 v2)
        "bg_alt": "#1D1F24",      # derived — card
        "bg_soft": "#212328",     # derived — muted
        "sidebar_bg": "#191B20",  # derived
        "panel_bg": "#1B1E23",    # status_bar_bg / menu
        "popover_bg": "#24272C",  # derived
        "input_bg": "#282A30",    # derived
        "menu_meta_bg": "#191B20",
        # ink
        "fg": "#D6D9DF",          # 12.7:1
        "fg_strong": "#E8EBF1",   # 14.0:1
        "muted_fg": "#8B93A0",    # 5.8:1
        "dim_fg": "#7E8794",      # 4.9:1
        "border": "#2C313A",
        "border_soft": "#3A4048",
        # accent — 橙红 (same family as the light accent)
        "accent": "#F0603A",          # 5.5:1
        "accent_strong": "#FF7A55",   # ui_primary — 7.5:1
        "accent_bg": "#3A2A22",       # selection_bg
        "accent_bg2": "#522B24",      # secondary
        "icon": "#7FB0FF",            # dark-side icon slot is blue, not 墨绿
        # states
        "ok": "#5CA9D6",
        "warn": "#E8A33D",
        "error": "#FF5C6C",
        # syntax
        #  NOTE (v0.1.2): `comment` -> #5FC98C, a genuinely vivid green. The
        #  user's note was that the sage #8FBFA0 read "太过灰" — correctly: S0.28
        #  is a muted grey-green, acceptable for a UI panel but weak for the one
        #  colour a reader's eye scans first. H145 S0.53 V0.79 at 8.73:1 sits on
        #  the same hue as the light theme's new comment #337A55 (H149) and the
        #  project's 墨绿 (H145), so both polarities now name the same brand
        #  green. dE 53.4 from the string tan.
        #  (v0.1.1 was the hue-spread fix: the theme carried only TWO families —
        #  kw #7FB0FF and type #5CA9D6 both blue at dE 21.9; func #F0603A and
        #  num #FF8A5B both orange at dE 17.3. `num` -> #D291C8 plum, dE 84.5
        #  from func. The file went from blue + orange + white to six families.)
        #
        #  v0.1.5 — `type` leaves amber for violet: #E8A33D -> #9C7BE8.
        #  v0.1.1 had moved `type` to #E8A33D, "an EXISTING project hex" — and
        #  THAT was the mistake: #E8A33D is also the dark `warn`. The same hex
        #  filled two unrelated slots, so dark `type` vs `warn` measured dE 0.0
        #  and a type name looked exactly like a warning squiggle. `warn` keeps
        #  the amber ("warning = amber" is the universal convention, and the
        #  terminal's ansi_yellow follows it); `type` is what moves.
        #  Violet because every other family was worse HERE: pink/magenta
        #  collapses against the plum number (dE 15.7-19.7) and teal — including
        #  VS Code Dark+'s own type colour #4EC9B0 — lands dE 19.5 from the
        #  comment green, just under the 20 floor. #9C7BE8 (H258 S0.47 V0.91)
        #  is 5.47:1 and clears every other role by >= 33.8 — which becomes the
        #  dark theme's new weakest pair (num vs type), up from 26.2.
        #  Accepted cost: the dark theme now carries two purples — violet `type`
        #  and plum `num`, dE 33.8 apart. Separated, but the same broad family.
        "str": "#E0B87A",
        "num": "#D291C8",          # plum — was #FF8A5B (dE 17.3 from func)
        "const": "#D291C8",        # plum — keep dark constants aligned with num
        "kw": "#7FB0FF",
        "comment": "#5FC98C",      # vivid green — H145, italic; was #8FBFA0
        "func": "#F0603A",
        "type": "#9C7BE8",         # v0.1.5 violet — was #E8A33D (== dark `warn`)
        "shell": "#E0B87A",
        # diff
        "diff_add_line": "#1A2430",
        "diff_del_line": "#2E1C20",
        "diff_add_word": "#1E2C3A",
        "diff_del_word": "#3A1F22",
        # ansi
        "ansi_black": "#1B1E23",
        "ansi_red": "#FF5C6C",
        "ansi_green": "#5FC98C",   # terminal-only; follows the new comment green
        "ansi_yellow": "#E8A33D",
        "ansi_blue": "#7FB0FF",
        "ansi_magenta": "#FF7A55",
        "ansi_cyan": "#5CA9D6",
        "ansi_white": "#D6D9DF",
        "ansi_bright_black": "#3A4048",
        "ansi_bright_red": "#FF5C6C",
        "ansi_bright_green": "#A8CBAF",
        "ansi_bright_yellow": "#E0B87A",
        "ansi_bright_blue": "#9CC4FF",
        "ansi_bright_magenta": "#FFA183",
        "ansi_bright_cyan": "#7FC2E4",
        "ansi_bright_white": "#E8EBF1",
    },
}

# foreground used on top of an accent-filled control (buttons, badges)
ACCENT_FG = {"light": "#FFFFFF", "dark": "#1B1E23"}

# ---------------------------------------------------------------------------
# 2. Transparency helpers — VS Code wants alpha where a fill must not hide text
# ---------------------------------------------------------------------------


def a(hex6: str, pct: int) -> str:
    """`#rrggbb` + opacity in percent -> `#rrggbbaa`."""
    return f"{hex6}{round(pct * 255 / 100):02x}"


# ---------------------------------------------------------------------------
# 3. Role -> workbench key map
# ---------------------------------------------------------------------------
# Ordered roughly as the VS Code theme docs group them so the emitted JSON is
# diffable. One key appearing twice is a bug: the builder asserts on it.

KEYMAP: list[tuple[str, object]] = [
    # --- global ---------------------------------------------------------
    ("foreground", "fg"),
    ("descriptionForeground", "muted_fg"),
    ("errorForeground", "error"),
    ("disabledForeground", lambda p: a(p["muted_fg"], 55)),
    ("widget.shadow", lambda p: a("#000000", 18 if p is PALETTE["light"] else 45)),
    ("sash.hoverBorder", "accent"),
    ("toolbar.hoverBackground", lambda p: a(p["fg"], 8)),
    ("toolbar.activeBackground", lambda p: a(p["fg"], 14)),
    ("selection.background", lambda p: a(p["accent"], 30)),

    # --- title bar / activity bar / side bar ----------------------------
    ("titleBar.activeBackground", "bg_alt"),
    ("titleBar.activeForeground", "fg"),
    ("titleBar.inactiveBackground", "bg_alt"),
    ("titleBar.inactiveForeground", "muted_fg"),
    ("titleBar.border", "border"),
    ("activityBar.background", "bg_alt"),
    ("activityBar.foreground", "fg_strong"),
    ("activityBar.inactiveForeground", "muted_fg"),
    ("activityBar.border", "border"),
    ("activityBar.activeBorder", "accent"),
    ("activityBar.activeBackground", lambda p: a(p["accent"], 14)),
    ("activityBar.activeFocusBorder", "accent"),
    ("activityBarBadge.background", "accent"),
    ("activityBarBadge.foreground", lambda p: ACCENT_FG["light" if p is PALETTE["light"] else "dark"]),
    ("sideBar.background", "sidebar_bg"),
    ("sideBar.foreground", "fg"),
    ("sideBar.border", "border"),
    ("sideBar.dropBackground", lambda p: a(p["accent"], 16)),
    ("sideBarTitle.foreground", "fg_strong"),
    ("sideBarSectionHeader.background", "sidebar_bg"),
    ("sideBarSectionHeader.foreground", "fg_strong"),
    ("sideBarSectionHeader.border", "border"),

    # --- status bar ------------------------------------------------------
    ("statusBar.background", "panel_bg"),
    ("statusBar.foreground", "fg"),
    ("statusBar.border", "border"),
    ("statusBar.noFolderBackground", "panel_bg"),
    ("statusBar.noFolderForeground", "muted_fg"),
    ("statusBar.debuggingBackground", "warn"),
    ("statusBar.debuggingForeground", lambda p: ACCENT_FG["light" if p is PALETTE["light"] else "dark"]),
    ("statusBarItem.remoteBackground", "accent"),
    ("statusBarItem.remoteForeground", lambda p: ACCENT_FG["light" if p is PALETTE["light"] else "dark"]),
    ("statusBarItem.hoverBackground", lambda p: a(p["fg"], 10)),
    ("statusBarItem.activeBackground", lambda p: a(p["fg"], 16)),
    ("statusBarItem.errorBackground", lambda p: a(p["error"], 90)),
    ("statusBarItem.errorForeground", lambda p: ACCENT_FG["light" if p is PALETTE["light"] else "dark"]),
    ("statusBarItem.warningBackground", lambda p: a(p["warn"], 90)),
    ("statusBarItem.warningForeground", lambda p: ACCENT_FG["light" if p is PALETTE["light"] else "dark"]),
    ("statusBarItem.prominentBackground", "accent"),
    ("statusBarItem.prominentForeground", lambda p: ACCENT_FG["light" if p is PALETTE["light"] else "dark"]),
    ("statusBarItem.prominentHoverBackground", "accent_strong"),

    # --- editor group / tabs --------------------------------------------
    ("editorGroup.border", "border"),
    ("editorGroup.dropBackground", lambda p: a(p["accent"], 18)),
    ("editorGroup.emptyBackground", "bg"),
    ("editorGroupHeader.tabsBackground", "panel_bg"),
    ("editorGroupHeader.tabsBorder", "border"),
    ("editorGroupHeader.noTabsBackground", "bg"),
    ("editorGroupHeader.border", "border"),
    ("tab.activeBackground", "bg"),
    ("tab.activeForeground", "fg_strong"),
    ("tab.inactiveBackground", "panel_bg"),
    ("tab.inactiveForeground", "muted_fg"),
    ("tab.border", "border"),
    ("tab.activeBorder", "bg"),
    ("tab.activeBorderTop", "accent"),
    ("tab.unfocusedActiveBorder", "bg"),
    ("tab.unfocusedActiveBorderTop", "border_soft"),
    ("tab.hoverBackground", lambda p: a(p["fg"], 8)),
    ("tab.hoverForeground", "fg_strong"),
    ("tab.unfocusedHoverBackground", lambda p: a(p["fg"], 5)),
    ("tab.activeModifiedBorder", "accent"),
    ("tab.inactiveModifiedBorder", "border_soft"),
    ("tab.unfocusedActiveModifiedBorder", "border_soft"),
    ("tab.lastPinnedBorder", "border_soft"),
    ("breadcrumb.background", "bg"),
    ("breadcrumb.foreground", "muted_fg"),
    ("breadcrumb.focusForeground", "fg_strong"),
    ("breadcrumb.activeSelectionForeground", "accent"),
    ("breadcrumbPicker.background", "popover_bg"),

    # --- editor surface ---------------------------------------------------
    ("editor.background", "bg"),
    ("editor.foreground", "fg"),
    ("editorLineNumber.foreground", "muted_fg"),
    ("editorLineNumber.activeForeground", "fg_strong"),
    ("editorLineNumber.dimmedForeground", "border_soft"),
    ("editorCursor.foreground", "accent"),
    ("editorCursor.background", "bg"),
    ("editor.selectionBackground", "accent_bg"),
    ("editor.selectionForeground", "fg_strong"),
    ("editor.inactiveSelectionBackground", lambda p: a(p["accent"], 18)),
    ("editor.selectionHighlightBackground", lambda p: a(p["accent"], 22)),
    ("editor.selectionHighlightBorder", lambda p: a(p["accent"], 0)),
    ("editor.wordHighlightBackground", lambda p: a(p["accent"], 20)),
    ("editor.wordHighlightStrongBackground", lambda p: a(p["accent"], 30)),
    ("editor.findMatchBackground", lambda p: a(p["accent"], 42)),
    ("editor.findMatchHighlightBackground", lambda p: a(p["accent"], 24)),
    ("editor.findRangeHighlightBackground", lambda p: a(p["accent"], 14)),
    ("editor.hoverHighlightBackground", lambda p: a(p["accent"], 18)),
    ("editor.lineHighlightBackground", lambda p: a(p["accent"], 10)),
    ("editor.lineHighlightBorder", lambda p: a(p["accent"], 0)),
    ("editorLink.activeForeground", "accent"),
    ("editor.rangeHighlightBackground", lambda p: a(p["accent"], 12)),
    ("editorWhitespace.foreground", "border_soft"),
    ("editorIndentGuide.background1", "border"),
    ("editorIndentGuide.activeBackground1", "border_soft"),
    ("editorRuler.foreground", "border"),
    ("editorCodeLens.foreground", "muted_fg"),
    ("editorLightBulb.foreground", "warn"),
    ("editorLightBulbAutoFix.foreground", "ok"),
    ("editorBracketMatch.background", lambda p: a(p["accent"], 20)),
    ("editorBracketMatch.border", "accent"),
    ("editorBracketHighlight.foreground1", "accent"),
    ("editorBracketHighlight.foreground2", "icon"),
    ("editorBracketHighlight.foreground3", "type"),
    ("editorBracketHighlight.foreground4", "str"),
    ("editorBracketHighlight.foreground5", "warn"),
    ("editorBracketHighlight.foreground6", "error"),
    ("editorBracketHighlight.unexpectedBracket.foreground", "error"),
    ("editorBracketPairGuide.activeBackground1", "border_soft"),
    ("editorBracketPairGuide.background1", "border"),
    ("editorUnnecessaryCode.opacity", lambda p: "#00000075" if p is PALETTE["light"] else "#FFFFFF70"),
    ("editorUnnecessaryCode.border", "border_soft"),
    ("editorGhostText.foreground", lambda p: a(p["muted_fg"], 70)),
    ("editorGutter.background", "bg"),
    ("editorGutter.addedBackground", "ok"),
    ("editorGutter.modifiedBackground", "warn"),
    ("editorGutter.deletedBackground", "error"),
    ("editorGutter.commentRangeForeground", "muted_fg"),
    ("editorGutter.foldingControlForeground", "muted_fg"),
    ("editorHoverWidget.background", "popover_bg"),
    ("editorHoverWidget.foreground", "fg"),
    ("editorHoverWidget.border", "border"),
    ("editorHoverWidget.highlightForeground", "accent"),
    ("editorHoverWidget.statusBarBackground", "panel_bg"),
    ("editorWidget.background", "popover_bg"),
    ("editorWidget.foreground", "fg"),
    ("editorWidget.border", "border"),
    ("editorWidget.shadow", lambda p: a("#000000", 18 if p is PALETTE["light"] else 45)),
    ("editorSuggestWidget.background", "popover_bg"),
    ("editorSuggestWidget.border", "border"),
    ("editorSuggestWidget.foreground", "fg"),
    ("editorSuggestWidget.selectedBackground", "accent_bg"),
    ("editorSuggestWidget.selectedForeground", "fg_strong"),
    ("editorSuggestWidget.highlightForeground", "accent"),
    ("editorSuggestWidget.focusHighlightForeground", "accent_strong"),
    ("editorSuggestWidgetStatus.foreground", "muted_fg"),
    ("editorOverviewRuler.border", "border"),
    ("editorOverviewRuler.findMatchForeground", lambda p: a(p["accent"], 70)),
    ("editorOverviewRuler.modifiedForeground", lambda p: a(p["warn"], 80)),
    ("editorOverviewRuler.addedForeground", lambda p: a(p["ok"], 80)),
    ("editorOverviewRuler.deletedForeground", lambda p: a(p["error"], 80)),
    ("editorOverviewRuler.errorForeground", "error"),
    ("editorOverviewRuler.warningForeground", "warn"),
    ("editorOverviewRuler.infoForeground", "accent"),
    ("editorOverviewRuler.bracketMatchForeground", lambda p: a(p["accent"], 60)),
    ("editorError.foreground", "error"),
    ("editorError.border", lambda p: a(p["error"], 0)),
    ("editorWarning.foreground", "warn"),
    ("editorWarning.border", lambda p: a(p["warn"], 0)),
    ("editorInfo.foreground", "accent"),
    ("editorInfo.border", lambda p: a(p["accent"], 0)),
    ("editorHint.foreground", "ok"),
    ("editorHint.border", lambda p: a(p["ok"], 0)),
    ("problemsErrorIcon.foreground", "error"),
    ("problemsWarningIcon.foreground", "warn"),
    ("problemsInfoIcon.foreground", "accent"),
    ("editorMarkerNavigation.background", "popover_bg"),
    ("editorMarkerNavigationError.background", "error"),
    ("editorMarkerNavigationWarning.background", "warn"),
    ("editorMarkerNavigationInfo.background", "accent"),
    ("editorOnTypeRename.background", lambda p: a(p["accent"], 18)),
    ("editorInlayHint.background", lambda p: a(p["fg"], 10)),
    ("editorInlayHint.foreground", "muted_fg"),
    ("editorInlayHint.typeForeground", "type"),
    ("editorInlayHint.parameterForeground", "muted_fg"),

    # --- minimap ----------------------------------------------------------
    ("minimap.background", "bg"),
    ("minimap.selectionHighlight", lambda p: a(p["accent"], 32)),
    ("minimap.findMatchHighlight", lambda p: a(p["accent"], 45)),
    ("minimap.errorHighlight", lambda p: a(p["error"], 70)),
    ("minimap.warningHighlight", lambda p: a(p["warn"], 70)),
    ("minimapGutter.addedBackground", "ok"),
    ("minimapGutter.modifiedBackground", "warn"),
    ("minimapGutter.deletedBackground", "error"),

    # --- lists / trees ----------------------------------------------------
    ("list.activeSelectionBackground", "accent_bg"),
    ("list.activeSelectionForeground", "fg_strong"),
    ("list.activeSelectionIconForeground", "accent"),
    ("list.inactiveSelectionBackground", lambda p: a(p["accent"], 40)),
    ("list.inactiveSelectionForeground", "fg"),
    ("list.inactiveSelectionIconForeground", "muted_fg"),
    ("list.hoverBackground", lambda p: a(p["accent"], 22)),
    ("list.hoverForeground", "fg_strong"),
    ("list.focusBackground", "accent_bg"),
    ("list.focusForeground", "fg_strong"),
    ("list.focusOutline", "accent"),
    ("list.focusAndSelectionOutline", "accent"),
    ("list.highlightForeground", "accent"),
    ("list.invalidItemForeground", "error"),
    ("list.errorForeground", "error"),
    ("list.warningForeground", "warn"),
    ("list.deemphasizedForeground", "muted_fg"),
    ("list.dropBackground", lambda p: a(p["accent"], 22)),
    ("list.filterMatchBackground", lambda p: a(p["accent"], 30)),
    ("listFilterWidget.background", "popover_bg"),
    ("listFilterWidget.outline", "accent"),
    ("listFilterWidget.noMatchesOutline", "error"),
    ("listFilterWidget.shadow", lambda p: a("#000000", 18 if p is PALETTE["light"] else 45)),
    ("tree.indentGuidesStroke", "border_soft"),
    ("tree.inactiveIndentGuidesStroke", "border"),
    ("tree.tableColumnsBorder", "border"),
    ("tree.tableOddRowsBackground", lambda p: a(p["fg"], 5)),

    # --- menus / quick input ---------------------------------------------
    ("menu.background", "popover_bg"),
    ("menu.foreground", "fg"),
    ("menu.border", "border"),
    ("menu.selectionBackground", "accent_bg"),
    ("menu.selectionForeground", "fg_strong"),
    ("menu.selectionBorder", "accent"),
    ("menu.separatorBackground", "border"),
    ("menu.separatorForeground", "muted_fg"),
    ("menubar.selectionBackground", lambda p: a(p["accent"], 24)),
    ("menubar.selectionForeground", "fg_strong"),
    ("menubar.selectionBorder", "accent"),
    ("quickInput.background", "popover_bg"),
    ("quickInput.foreground", "fg"),
    ("quickInputList.focusBackground", "accent_bg"),
    ("quickInputList.focusForeground", "fg_strong"),
    ("quickInputList.focusIconForeground", "accent"),
    ("quickInputTitle.background", "panel_bg"),
    ("pickerGroup.foreground", "accent"),
    ("pickerGroup.border", "border"),
    ("keybindingLabel.background", lambda p: a(p["fg"], 10)),
    ("keybindingLabel.foreground", "fg"),
    ("keybindingLabel.border", "border_soft"),
    ("keybindingLabel.bottomBorder", "border_soft"),

    # --- input / dropdown / checkbox -------------------------------------
    ("input.background", "input_bg"),
    ("input.foreground", "fg"),
    ("input.border", "border"),
    ("input.placeholderForeground", lambda p: a(p["muted_fg"], 80)),
    ("inputOption.activeBackground", lambda p: a(p["accent"], 28)),
    ("inputOption.activeForeground", "fg_strong"),
    ("inputOption.activeBorder", "accent"),
    ("inputOption.hoverBackground", lambda p: a(p["fg"], 10)),
    ("inputValidation.infoBackground", "popover_bg"),
    ("inputValidation.infoBorder", "accent"),
    ("inputValidation.infoForeground", "fg"),
    ("inputValidation.warningBackground", "popover_bg"),
    ("inputValidation.warningBorder", "warn"),
    ("inputValidation.warningForeground", "fg"),
    ("inputValidation.errorBackground", "popover_bg"),
    ("inputValidation.errorBorder", "error"),
    ("inputValidation.errorForeground", "fg"),
    ("dropdown.background", "input_bg"),
    ("dropdown.foreground", "fg"),
    ("dropdown.border", "border"),
    ("dropdown.listBackground", "popover_bg"),
    ("checkbox.background", "input_bg"),
    ("checkbox.foreground", "accent"),
    ("checkbox.border", "border_soft"),
    ("checkbox.selectBackground", "popover_bg"),
    ("checkbox.selectBorder", "border_soft"),
    ("radio.activeForeground", "accent"),
    ("radio.inactiveForeground", "muted_fg"),
    ("badge.background", "accent"),
    ("badge.foreground", lambda p: ACCENT_FG["light" if p is PALETTE["light"] else "dark"]),
    ("progressBar.background", "accent"),
    ("notificationCenter.border", "border"),
    ("notificationCenterHeader.background", "panel_bg"),
    ("notificationCenterHeader.foreground", "fg_strong"),
    ("notifications.background", "popover_bg"),
    ("notifications.foreground", "fg"),
    ("notifications.border", "border"),
    ("notificationsErrorIcon.foreground", "error"),
    ("notificationsWarningIcon.foreground", "warn"),
    ("notificationsInfoIcon.foreground", "accent"),
    ("notificationToast.border", "border"),
    ("notificationLink.foreground", "accent"),
    ("editorWidget.resizeBorder", "accent"),
    ("extensionButton.prominentBackground", "accent"),
    ("extensionButton.prominentForeground", lambda p: ACCENT_FG["light" if p is PALETTE["light"] else "dark"]),
    ("extensionButton.prominentHoverBackground", "accent_strong"),
    ("extensionBadge.remoteBackground", "accent"),
    ("extensionBadge.remoteForeground", lambda p: ACCENT_FG["light" if p is PALETTE["light"] else "dark"]),
    ("banner.background", "accent_bg"),
    ("banner.foreground", "fg_strong"),
    ("banner.iconForeground", "accent"),
    ("button.background", "accent"),
    ("button.foreground", lambda p: ACCENT_FG["light" if p is PALETTE["light"] else "dark"]),
    ("button.hoverBackground", "accent_strong"),
    ("button.border", "accent"),
    ("button.secondaryBackground", "accent_bg"),
    ("button.secondaryForeground", "accent_strong"),
    ("button.secondaryHoverBackground", "accent_bg2"),
    ("button.separator", lambda p: a(p["accent"], 40)),

    # --- scrollbars -------------------------------------------------------
    ("scrollbar.shadow", lambda p: a("#000000", 12 if p is PALETTE["light"] else 35)),
    ("scrollbarSlider.background", lambda p: a(p["fg"], 16)),
    ("scrollbarSlider.hoverBackground", lambda p: a(p["fg"], 26)),
    ("scrollbarSlider.activeBackground", lambda p: a(p["fg"], 36)),

    # --- panel / terminal ------------------------------------------------
    ("panel.background", "bg"),
    ("panel.border", "border"),
    ("panel.dropBorder", "accent"),
    ("panelTitle.activeBorder", "accent"),
    ("panelTitle.activeForeground", "fg_strong"),
    ("panelTitle.inactiveForeground", "muted_fg"),
    ("panelSection.border", "border"),
    ("panelSectionHeader.background", "panel_bg"),
    ("panelSectionHeader.foreground", "fg_strong"),
    ("panelSectionHeader.border", "border"),
    ("terminal.background", "bg"),
    ("terminal.foreground", "fg"),
    ("terminal.border", "border"),
    ("terminal.selectionBackground", "accent_bg"),
    ("terminal.selectionForeground", "fg_strong"),
    ("terminal.inactiveSelectionBackground", lambda p: a(p["accent"], 18)),
    ("terminalCursor.foreground", "accent"),
    ("terminalCursor.background", "bg"),
    ("terminal.findMatchBackground", lambda p: a(p["accent"], 42)),
    ("terminal.findMatchHighlightBackground", lambda p: a(p["accent"], 24)),
    ("terminal.dropBackground", lambda p: a(p["accent"], 18)),
    ("terminal.tab.activeBorder", "accent"),
    ("terminalCommandDecoration.defaultBackground", "border_soft"),
    ("terminalCommandDecoration.successBackground", "ok"),
    ("terminalCommandDecoration.errorBackground", "error"),
    ("terminalStickyScroll.background", "panel_bg"),
    ("terminalStickyScrollHover.background", "accent_bg"),

    # --- diff / merge -----------------------------------------------------
    ("diffEditor.insertedLineBackground", "diff_add_line"),
    ("diffEditor.removedLineBackground", "diff_del_line"),
    ("diffEditor.insertedTextBackground", "diff_add_word"),
    ("diffEditor.removedTextBackground", "diff_del_word"),
    ("diffEditor.border", "border"),
    ("diffEditor.diagonalFill", lambda p: a(p["fg"], 12)),
    ("diffEditorOverview.insertedForeground", lambda p: a(p["ok"], 80)),
    ("diffEditorOverview.removedForeground", lambda p: a(p["error"], 80)),
    ("merge.currentHeaderBackground", lambda p: a(p["ok"], 30)),
    ("merge.currentContentBackground", lambda p: a(p["ok"], 15)),
    ("merge.incomingHeaderBackground", lambda p: a(p["accent"], 30)),
    ("merge.incomingContentBackground", lambda p: a(p["accent"], 15)),
    ("merge.border", "border"),
    ("merge.commonHeaderBackground", lambda p: a(p["fg"], 12)),
    ("merge.commonContentBackground", lambda p: a(p["fg"], 6)),

    # --- peek / settings / welcome ----------------------------------------
    ("peekView.border", "accent"),
    ("peekViewEditor.background", "bg_soft"),
    ("peekViewEditor.matchHighlightBackground", lambda p: a(p["accent"], 35)),
    ("peekViewResult.background", "sidebar_bg"),
    ("peekViewResult.fileForeground", "fg"),
    ("peekViewResult.lineForeground", "muted_fg"),
    ("peekViewResult.matchHighlightBackground", lambda p: a(p["accent"], 35)),
    ("peekViewResult.selectionBackground", "accent_bg"),
    ("peekViewResult.selectionForeground", "fg_strong"),
    ("peekViewTitle.background", "popover_bg"),
    ("peekViewTitleDescription.foreground", "muted_fg"),
    ("peekViewTitleLabel.foreground", "fg_strong"),
    ("settings.headerForeground", "fg_strong"),
    ("settings.modifiedItemIndicator", "accent"),
    ("settings.dropdownBackground", "input_bg"),
    ("settings.dropdownForeground", "fg"),
    ("settings.dropdownBorder", "border"),
    ("settings.checkboxBackground", "input_bg"),
    ("settings.checkboxForeground", "accent"),
    ("settings.checkboxBorder", "border_soft"),
    ("settings.textInputBackground", "input_bg"),
    ("settings.textInputForeground", "fg"),
    ("settings.textInputBorder", "border"),
    ("settings.numberInputBackground", "input_bg"),
    ("settings.numberInputForeground", "fg"),
    ("settings.numberInputBorder", "border"),
    ("settings.focusedRowBackground", lambda p: a(p["accent"], 16)),
    ("settings.focusedRowBorder", "accent"),
    ("settings.rowHoverBackground", lambda p: a(p["fg"], 8)),
    ("welcomePage.background", "bg"),
    ("welcomePage.progress.background", "border"),
    ("welcomePage.progress.foreground", "accent"),
    ("welcomePage.tileBackground", "bg_alt"),
    ("welcomePage.tileHoverBackground", "accent_bg"),
    ("welcomePage.tileBorder", "border"),
    ("walkThrough.embeddedEditorBackground", "bg_soft"),

    # --- git decorations --------------------------------------------------
    ("gitDecoration.addedResourceForeground", "ok"),
    ("gitDecoration.modifiedResourceForeground", "warn"),
    ("gitDecoration.deletedResourceForeground", "error"),
    ("gitDecoration.renamedResourceForeground", "accent"),
    ("gitDecoration.untrackedResourceForeground", "icon"),
    ("gitDecoration.ignoredResourceForeground", lambda p: a(p["muted_fg"], 70)),
    ("gitDecoration.conflictingResourceForeground", "error"),
    ("gitDecoration.stageModifiedResourceForeground", "warn"),
    ("gitDecoration.stageDeletedResourceForeground", "error"),
    ("gitDecoration.submoduleResourceForeground", "muted_fg"),

    # --- symbols ----------------------------------------------------------
    ("symbolIcon.arrayForeground", "fg"),
    ("symbolIcon.booleanForeground", "num"),
    ("symbolIcon.classForeground", "type"),
    ("symbolIcon.colorForeground", "accent"),
    ("symbolIcon.constantForeground", "num"),
    ("symbolIcon.constructorForeground", "func"),
    ("symbolIcon.enumeratorForeground", "type"),
    ("symbolIcon.enumeratorMemberForeground", "num"),
    ("symbolIcon.eventForeground", "warn"),
    ("symbolIcon.fieldForeground", "fg"),
    ("symbolIcon.fileForeground", "fg"),
    ("symbolIcon.folderForeground", "icon"),
    ("symbolIcon.functionForeground", "func"),
    ("symbolIcon.interfaceForeground", "type"),
    ("symbolIcon.keyForeground", "fg"),
    ("symbolIcon.keywordForeground", "kw"),
    ("symbolIcon.methodForeground", "func"),
    ("symbolIcon.moduleForeground", "type"),
    ("symbolIcon.namespaceForeground", "type"),
    ("symbolIcon.nullForeground", "muted_fg"),
    ("symbolIcon.numberForeground", "num"),
    ("symbolIcon.objectForeground", "type"),
    ("symbolIcon.operatorForeground", "muted_fg"),
    ("symbolIcon.packageForeground", "type"),
    ("symbolIcon.propertyForeground", "fg"),
    ("symbolIcon.referenceForeground", "muted_fg"),
    ("symbolIcon.snippetForeground", "accent"),
    ("symbolIcon.stringForeground", "str"),
    ("symbolIcon.structForeground", "type"),
    ("symbolIcon.textForeground", "fg"),
    ("symbolIcon.typeParameterForeground", "type"),
    ("symbolIcon.unitForeground", "num"),
    ("symbolIcon.variableForeground", "fg"),

    # --- testing / charts / notebook / misc --------------------------------
    ("testing.iconPassed", "ok"),
    ("testing.iconFailed", "error"),
    ("testing.iconErrored", "error"),
    ("testing.iconQueued", "muted_fg"),
    ("testing.iconUnset", "muted_fg"),
    ("testing.iconSkipped", "warn"),
    ("testing.runAction", "ok"),
    ("testing.peekBorder", "accent"),
    ("testing.peekHeaderBackground", "accent_bg"),
    ("testing.message.error.decorationForeground", "error"),
    ("testing.message.error.lineBackground", lambda p: a(p["error"], 15)),
    ("testing.message.info.decorationForeground", "accent"),
    ("testing.message.info.lineBackground", lambda p: a(p["accent"], 15)),
    ("charts.foreground", "fg"),
    ("charts.lines", "muted_fg"),
    ("charts.red", "error"),
    ("charts.blue", "icon"),
    ("charts.yellow", "warn"),
    ("charts.orange", "accent"),
    ("charts.green", "ok"),
    ("charts.purple", "num"),
    ("notebook.cellBorderColor", "border"),
    ("notebook.cellEditorBackground", "bg"),
    ("notebook.focusedCellBorder", "accent"),
    ("notebook.selectedCellBackground", "accent_bg"),
    ("notebook.selectedCellBorder", "accent"),
    ("notebook.cellStatusBarItemHoverBackground", lambda p: a(p["fg"], 12)),
    ("notebook.outputContainerBackgroundColor", "bg_alt"),
    ("notebookEditorOverviewRuler.runningCellForeground", "accent"),
    ("debugToolBar.background", "popover_bg"),
    ("debugToolBar.border", "border"),
    ("debugIcon.breakpointForeground", "error"),
    ("debugIcon.breakpointDisabledForeground", "muted_fg"),
    ("debugIcon.startForeground", "ok"),
    ("debugConsole.errorForeground", "error"),
    ("debugConsole.infoForeground", "accent"),
    ("debugConsole.warningForeground", "warn"),
    ("debugConsole.sourceForeground", "fg"),
    ("debugConsoleInputIcon.foreground", "accent"),
    ("debugTokenExpression.name", "fg"),
    ("debugTokenExpression.value", "str"),
    ("debugTokenExpression.string", "str"),
    ("debugTokenExpression.boolean", "num"),
    ("debugTokenExpression.number", "num"),
    ("debugTokenExpression.error", "error"),
    ("inlineChat.background", "popover_bg"),
    ("inlineChat.border", "border"),
    ("inlineChat.foreground", "fg"),
    ("inlineChatInput.background", "input_bg"),
    ("inlineChatInput.border", "border"),
    ("inlineChatInput.focusBorder", "accent"),
    ("ports.iconRunningProcessForeground", "accent"),
    ("editorCommentsWidget.replyInputBackground", "input_bg"),
    ("editorCommentsWidget.resolvedBorder", "ok"),
    ("editorCommentsWidget.unresolvedBorder", "accent"),
    ("multiDiffEditor.background", "bg"),
    ("multiDiffEditor.border", "border"),
    ("multiDiffEditor.headerBackground", "panel_bg"),
    ("chat.requestBackground", "popover_bg"),
    ("chat.slashCommandBackground", "accent_bg"),
    ("chat.slashCommandForeground", "accent_strong"),
    ("chat.editedFileForeground", "warn"),
    ("chat.requestBorder", "border"),
    ("editorStickyScroll.background", "bg_alt"),
    ("editorStickyScrollHover.background", "accent_bg"),
    ("editorStickyScroll.border", "border"),
    ("editorStickyScroll.shadow", lambda p: a("#000000", 12 if p is PALETTE["light"] else 35)),
]

# terminal ansi* keys are generated from the ansi_* roles, keyed by name
ANSI = [
    ("Black", "ansi_black"),
    ("Red", "ansi_red"),
    ("Green", "ansi_green"),
    ("Yellow", "ansi_yellow"),
    ("Blue", "ansi_blue"),
    ("Magenta", "ansi_magenta"),
    ("Cyan", "ansi_cyan"),
    ("White", "ansi_white"),
    ("BrightBlack", "ansi_bright_black"),
    ("BrightRed", "ansi_bright_red"),
    ("BrightGreen", "ansi_bright_green"),
    ("BrightYellow", "ansi_bright_yellow"),
    ("BrightBlue", "ansi_bright_blue"),
    ("BrightMagenta", "ansi_bright_magenta"),
    ("BrightCyan", "ansi_bright_cyan"),
    ("BrightWhite", "ansi_bright_white"),
]

# ---------------------------------------------------------------------------
# 4. TextMate token colours
# ---------------------------------------------------------------------------

TOKEN_COLORS = [
    {"name": "Comment", "scope": ["comment", "punctuation.definition.comment"],
     "role": "comment", "fontStyle": "italic"},
    {"name": "String", "scope": ["string", "string.quoted", "punctuation.definition.string"],
     "role": "str"},
    {"name": "String escape", "scope": ["constant.character.escape", "constant.character.entity"],
     "role": "accent_strong"},
    {"name": "Regular expression", "scope": ["string.regexp"], "role": "str"},
    {"name": "Number, boolean", "scope": ["constant.numeric", "constant.language",
                                          "constant.language.boolean",
                                          "constant.language.python"],
     "role": "num"},
    {"name": "Constant", "scope": ["constant.other", "variable.other.constant"],
     "role": "const"},
    {"name": "Keyword, storage", "scope": ["keyword", "storage", "storage.type",
                                          "storage.modifier", "keyword.control",
                                          "keyword.operator.new", "punctuation.definition.keyword",
                                          "storage.type.function"],
     "role": "kw"},
    {"name": "Operator", "scope": ["keyword.operator", "punctuation.separator",
                                   "punctuation.terminator"],
     "role": "muted_fg"},
    {"name": "Function", "scope": ["entity.name.function", "support.function",
                                   "support.function.builtin", "meta.function-call",
                                   "meta.function-call.generic"],
     "role": "func"},
    {"name": "Type, class, interface", "scope": ["entity.name.type", "entity.name.class",
                                                 "support.class", "support.type",
                                                 "support.type.exception",
                                                 "entity.name.struct", "entity.name.enum",
                                                 "entity.name.namespace", "entity.name.module",
                                                 "storage.type.annotation",
                                                 "meta.type.annotation", "variable.annotation"],
     "role": "type"},
    {"name": "Variable and parameter", "scope": ["variable", "variable.parameter",
                                                 "variable.other", "variable.other.readwrite",
                                                 "entity.name.variable", "meta.definition.variable",
                                                 "meta.function.parameters"],
     "role": "fg"},
    {"name": "Property, field", "scope": ["variable.other.property", "variable.other.object.property",
                                          "entity.name.tag.yaml", "support.type.property-name"],
     "role": "fg"},
    {"name": "Attribute", "scope": ["entity.other.attribute-name", "meta.attribute"],
     "role": "type"},
    {"name": "Tag", "scope": ["entity.name.tag", "punctuation.definition.tag"],
     "role": "accent"},
    {"name": "Decorator, annotation", "scope": ["meta.decorator", "punctuation.decorator",
                                                "entity.name.function.decorator"],
     "role": "warn"},
    {"name": "Markdown heading", "scope": ["markup.heading", "entity.name.section"],
     "role": "accent", "fontStyle": "bold"},
    {"name": "Markdown bold", "scope": ["markup.bold"], "role": "fg_strong", "fontStyle": "bold"},
    {"name": "Markdown italic", "scope": ["markup.italic"], "role": "fg", "fontStyle": "italic"},
    {"name": "Markdown link", "scope": ["markup.underline.link", "string.other.link"],
     "role": "accent"},
    {"name": "Markdown inline code", "scope": ["markup.inline.raw", "markup.fenced_code"],
     "role": "str"},
    {"name": "Markdown quote", "scope": ["markup.quote"], "role": "comment", "fontStyle": "italic"},
    {"name": "Markdown list", "scope": ["markup.list"], "role": "accent"},
    {"name": "Diff inserted", "scope": ["markup.inserted", "meta.diff.header.to-file"],
     "role": "ok"},
    {"name": "Diff deleted", "scope": ["markup.deleted", "meta.diff.header.from-file"],
     "role": "error"},
    {"name": "Diff changed", "scope": ["markup.changed"], "role": "warn"},
    {"name": "Invalid", "scope": ["invalid", "invalid.illegal"], "role": "error",
     "fontStyle": "underline"},
    {"name": "Deprecated", "scope": ["invalid.deprecated"], "role": "warn", "fontStyle": "italic"},
]


# ---------------------------------------------------------------------------
# 5. WCAG helpers (for the report only — nothing is auto-adjusted)
# ---------------------------------------------------------------------------


def _lin(c: float) -> float:
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex6: str) -> float:
    r, g, b = (int(hex6[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def ratio(fg: str, bg: str) -> float:
    a_, b_ = luminance(fg), luminance(bg)
    hi, lo = max(a_, b_), min(a_, b_)
    return (hi + 0.05) / (lo + 0.05)


def _hsv(hex6: str) -> tuple[float, float, float]:
    """(hue 0-360, saturation 0-1, value 0-1)."""
    r, g, b = (int(hex6[i:i + 2], 16) / 255 for i in (1, 3, 5))
    mx, mn = max(r, g, b), min(r, g, b)
    d = mx - mn
    if d == 0:
        hue = 0.0
    elif mx == r:
        hue = 60 * (((g - b) / d) % 6)
    elif mx == g:
        hue = 60 * ((b - r) / d + 2)
    else:
        hue = 60 * ((r - g) / d + 4)
    return hue, (d / mx if mx else 0.0), mx


def _lab(hex6: str) -> tuple[float, float, float]:
    """sRGB -> CIE L*a*b* (D65)."""
    def f(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (f(int(hex6[i:i + 2], 16) / 255) for i in (1, 3, 5))
    x = r * 0.4124 + g * 0.3576 + b * 0.1805
    y = r * 0.2126 + g * 0.7152 + b * 0.0722
    z = r * 0.0193 + g * 0.1192 + b * 0.9505

    def g_(t: float) -> float:
        return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116

    fx, fy, fz = g_(x / 0.95047), g_(y / 1.0), g_(z / 1.08883)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def _de(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    """CIE76 colour difference. < ~20 means two tokens can read as one colour."""
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5


# ---------------------------------------------------------------------------
# 6. Builder
# ---------------------------------------------------------------------------


def resolve(pal: dict, spec) -> str:
    return spec(pal) if callable(spec) else pal[spec]


def build(kind: str, label: str, ui_theme: str) -> dict:
    pal = PALETTE[kind]
    colors: dict[str, str] = {}
    for key, spec in KEYMAP:
        assert key not in colors, f"duplicate workbench key: {key}"
        colors[key] = resolve(pal, spec)
    for suffix, role in ANSI:
        key = f"terminal.ansi{suffix}"
        assert key not in colors, f"duplicate workbench key: {key}"
        colors[key] = pal[role]

    token_colors = []
    for t in TOKEN_COLORS:
        entry = {"name": t["name"], "scope": t["scope"],
                 "settings": {"foreground": pal[t["role"]]}}
        if t.get("fontStyle"):
            entry["settings"]["fontStyle"] = t["fontStyle"]
        token_colors.append(entry)

    # semantic token colours (VS Code's newer layer; keeps TS/JS class & method
    # colouring on-palette for themes without a language server scope map)
    semantic = {
        "class": pal["type"], "class.builtin": pal["type"], "class.defaultLibrary": pal["type"],
        "enum": pal["type"], "enumMember": pal["num"], "interface": pal["type"],
        "struct": pal["type"], "type": pal["type"], "typeParameter": pal["type"],
        "namespace": pal["type"], "module": pal["type"],
        "function": pal["func"], "function.builtin": pal["func"],
        "method": pal["func"], "macro": pal["func"],
        "variable": pal["fg"], "parameter": pal["fg"], "property": pal["fg"],
        "variable.readonly": pal["const"], "property.readonly": pal["const"],
        "keyword": pal["kw"], "modifier": pal["kw"], "operator": pal["muted_fg"],
        "comment": pal["comment"], "string": pal["str"],
        "number": pal["num"], "regexp": pal["str"], "decorator": pal["warn"],
        "*.deprecated": pal["warn"],
    }

    return {
        "$schema": "vscode://schemas/color-theme",
        "name": label,
        "type": kind,
        "semanticHighlighting": True,
        "colors": colors,
        "tokenColors": token_colors,
        "semanticTokenColors": semantic,
    }


def report(kind: str) -> None:
    pal = PALETTE[kind]
    print(f"\n=== {kind.upper()} — contrast on editor.background {pal['bg']} ===")
    pairs = [
        ("body text", "fg"), ("heading / strong", "fg_strong"),
        ("muted (dim text)", "muted_fg"), ("comment", "comment"),
        ("accent (brand / buttons)", "accent"), ("accent on accent_bg", None),
        ("keyword", "kw"), ("string", "str"), ("number", "num"),
        ("function", "func"), ("type", "type"),
        ("ok", "ok"), ("warn", "warn"), ("error", "error"),
    ]
    for label, role in pairs:
        if role is None:
            continue
        r = ratio(pal[role], pal["bg"])
        flag = "OK " if r >= 4.5 else ("AA-large" if r >= 3.0 else "LOW")
        print(f"  {label:26s} {pal[role]}  {r:5.2f}:1  {flag}")
    # text on filled accent surfaces
    afg = ACCENT_FG[kind]
    print(f"  {'label on accent fill':26s} {afg} on {pal['accent']}  "
          f"{ratio(afg, pal['accent']):5.2f}:1")
    print(f"  {'text on status bar':26s} {pal['fg']} on {pal['panel_bg']}  "
          f"{ratio(pal['fg'], pal['panel_bg']):5.2f}:1")
    print(f"  {'text on accent_bg':26s} {pal['fg_strong']} on {pal['accent_bg']}  "
          f"{ratio(pal['fg_strong'], pal['accent_bg']):5.2f}:1")

    # ---- syntax separation audit ----------------------------------------
    # v0.1.0 shipped with `def` (kw) and a parameter (fg) at the SAME lightness
    # and the SAME saturation — dE 11.5 — so they rendered as one block of dark
    # slate; and the dark theme had two blues (dE 21.9) and two oranges (dE 17.3).
    # All of it was invisible in a contrast table, because every hex cleared AA.
    # Legibility is a CONTRAST question; distinguishability is a HUE CHROMATICITY
    # question. This prints both.
    print(f"  --- syntax separation (CIE76 dE between every role pair) ---")
    roles = [("var", "fg"), ("kw", "kw"), ("str", "str"), ("num", "num"),
             ("func", "func"), ("type", "type"), ("comment", "comment")]
    labs = {name: _lab(pal[role]) for name, role in roles}
    for name, role in roles:
        h, s, v = _hsv(pal[role])
        # dE-vs-ink and dE-vs-warn are printed because the docs quote them; they
        # used to be retyped by hand from a matrix nobody printed, which shipped
        # four wrong cells in the v0.1.2 README. Paste, never retype.
        d_ink = _de(labs[name], labs["var"])
        d_warn = _de(labs[name], _lab(pal["warn"]))
        print(f"    {name:8s} {pal[role]}  H{h:5.0f} S{s:.2f} V{v:.2f}"
              f"   dE vs ink {d_ink:5.1f}   vs warn {d_warn:5.1f}")
    worst = (999.0, None)
    warn = []
    for i, (na, _) in enumerate(roles):
        for nb, _ in roles[i + 1:]:
            d = _de(labs[na], labs[nb])
            if d < worst[0]:
                worst = (d, (na, nb))
            if d < 20.0:
                warn.append(f"    WEAK  {na:8s} vs {nb:8s}  dE {d:5.1f}")
    print("\n".join(warn) if warn else "    every role pair is dE >= 20")
    print(f"    weakest pair: {worst[1][0]} vs {worst[1][1]}  dE {worst[0]:.1f} "
          f"(the number that decides whether two tokens are separable)")

    # v0.1.5 — a syntax role can collide with UI CHROME, not only with another
    # syntax role, and the matrix above cannot see it. Dark `type` and dark
    # `warn` were the SAME hex (#E8A33D, dE 0.0) for two releases and it took a
    # user question to surface it. `warn` is not decoration: it paints the warning
    # squiggle, the modified-file name in the explorer, the unsaved-change gutter
    # bar, the level-5 bracket and the Problems marker — so a token wearing it
    # reads as a diagnostic. Print the closest token per chrome colour every run.
    print("  --- syntax vs UI chrome (a token must not look like a warning) ---")
    for uname, urole in (("warn", "warn"), ("error", "error"), ("ok", "ok")):
        ul = _lab(pal[urole])
        near = sorted((_de(labs[n], ul), n) for n, _ in roles)
        d, who = near[0]
        mark = "   <-- WEAK" if d < 20.0 else ""
        print(f"    {uname:6s} {pal[urole]}  closest token {who:8s} dE {d:5.1f}{mark}")




def main() -> None:
    os.makedirs(THEMES, exist_ok=True)
    jobs = [
        ("light", "WarmDay Light", "light", "warmday-light.json"),
        ("dark", "WarmDay Dark", "dark", "warmday-dark.json"),
    ]
    for kind, label, ui_theme, fname in jobs:
        theme = build(kind, label, ui_theme)
        path = os.path.join(THEMES, fname)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(theme, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        n_colors = len(theme["colors"])
        print(f"wrote {os.path.relpath(path).replace(os.sep, '/')}  "
              f"({n_colors} workbench colours, {len(theme['tokenColors'])} token rules)")
        report(kind)
    print("\ndone.")


if __name__ == "__main__":
    main()
