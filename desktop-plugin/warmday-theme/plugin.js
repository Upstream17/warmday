/**
 * 暖日 WarmDay — one theme, two modes.
 *
 * Why a plugin and not a skin: a Hermes *skin* is single-mode (the desktop
 * converter writes one palette into both slots), so the Appearance 明亮/暗色 switch
 * is a no-op for skins. A theme contributed to the `themes` registry area carries
 * BOTH palettes — one card, a real light/dark switch, in-app.
 *
 * Naming: slug `warmday-dual` on purpose — a contributed theme whose name matches a
 * backend-announced skin is shadowed by it and never lists.
 *
 * Dark palette is v2 (cool near-black base + orange-red accents, no green); light is
 * byte-identical to what the `warmday` skin renders.
 */

const LIGHT = {
  "background": "#FAF4E5",
  "foreground": "#435155",
  "card": "#F5F0E1",
  "cardForeground": "#435155",
  "muted": "#F3EDDF",
  "mutedForeground": "#68736A",
  "popover": "#F1ECDE",
  "popoverForeground": "#435155",
  "primary": "#BF4615",
  "primaryForeground": "#FFFFFF",
  "secondary": "#F2DCC8",
  "secondaryForeground": "#435155",
  "accent": "#F3DFCC",
  "accentForeground": "#435155",
  "border": "#E7E2D4",
  "input": "#FFFBF2",
  "ring": "#BF4615",
  "midground": "#BF4615",
  "midgroundForeground": "#FFFFFF",
  "composerRing": "#BF4615",
  "destructive": "#C0304F",
  "destructiveForeground": "#FFFFFF",
  "sidebarBackground": "#F8F2E3",
  "sidebarBorder": "#E7E2D4",
  "userBubble": "#F3DFCC",
  "userBubbleBorder": "#E7E2D4"
}

const DARK = {
  "background": "#15171C",
  "ui_accent": "#F0603A",
  "ui_primary": "#FF7A55",
  "banner_accent": "#F0603A",
  "banner_title": "#E8EBF1",
  "ui_text": "#D6D9DF",
  "banner_text": "#D6D9DF",
  "banner_dim": "#8B93A0",
  "ui_border": "#2C313A",
  "banner_border": "#2C313A",
  "ui_ok": "#5CA9D6",
  "ui_warn": "#E8A33D",
  "ui_error": "#FF5C6C",
  "ui_label": "#E8EBF1",
  "ui_tool": "#7FB0FF",
  "ui_thinking": "#8B93A0",
  "diff_added": "#5CA9D6",
  "diff_removed": "#FF5C6C",
  "diff_added_word": "#1E2C3A",
  "diff_removed_word": "#3A1F22",
  "syntax_string": "#E0B87A",
  "syntax_number": "#FF8A5B",
  "syntax_keyword": "#7FB0FF",
  "syntax_comment": "#7E8794",
  "prompt": "#D6D9DF",
  "input_rule": "#F0603A",
  "response_border": "#F0603A",
  "shell_dollar": "#E0B87A",
  "selection_bg": "#3A2A22",
  "session_label": "#FF7A55",
  "session_border": "#3A4048",
  "status_bar_bg": "#1B1E23",
  "status_bar_text": "#D6D9DF",
  "status_bar_strong": "#F0603A",
  "status_bar_dim": "#7E8794",
  "status_bar_good": "#5CA9D6",
  "status_bar_warn": "#E8A33D",
  "status_bar_bad": "#FF7A55",
  "status_bar_critical": "#FF5C6C",
  "voice_status_bg": "#1B1E23",
  "completion_menu_bg": "#1B1E23",
  "completion_menu_current_bg": "#3A2A22",
  "completion_menu_meta_bg": "#191B20",
  "completion_menu_meta_current_bg": "#2B2F36"
}

const theme = {
  name: 'warmday-dual',
  label: '暖日 WarmDay',
  description: '暖日 WarmDay — 米黄纸 / 冷夜 + 橘红，同一支橙',
  colors: LIGHT,
  darkColors: DARK
}

export default {
  id: 'warmday-theme',
  name: '暖日 WarmDay',
  description: 'Adds the WarmDay theme: one card, light + dark modes.',
  defaultEnabled: true,
  register(ctx) {
    ctx.register({ area: 'themes', id: 'warmday-dual', data: theme })
  }
}
