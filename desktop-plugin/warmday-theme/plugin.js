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
 *
 * KEEP THE KEY VOCABULARY: a desktop palette uses DesktopThemeColors names
 * (foreground / primary / card / muted / border / ring / midground / userBubble ...).
 * The YAML skin's 43 tokens (ui_text / ui_accent / banner_* / status_bar_* ...) are a
 * DIFFERENT vocabulary and must never be pasted into this slot: in dark mode
 * getBaseColors() returns darkColors wholesale, so a single missing key reaches
 * applyTheme() as undefined and mix()/parseColor() throws on `.trim()`, taking the
 * whole window down to the 'Something broke in the interface' error boundary.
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
  "foreground": "#D6D9DF",
  "card": "#1E2025",
  "cardForeground": "#D6D9DF",
  "muted": "#23252A",
  "mutedForeground": "#8B93A0",
  "popover": "#27292F",
  "popoverForeground": "#D6D9DF",
  "primary": "#F0603A",
  "primaryForeground": "#14161A",
  "secondary": "#4E2A24",
  "secondaryForeground": "#D6D9DF",
  "accent": "#362220",
  "accentForeground": "#D6D9DF",
  "border": "#3C3E43",
  "input": "#2C2E33",
  "ring": "#F0603A",
  "midground": "#F0603A",
  "midgroundForeground": "#14161A",
  "composerRing": "#F0603A",
  "destructive": "#FF5C6C",
  "destructiveForeground": "#14161A",
  "sidebarBackground": "#191B20",
  "sidebarBorder": "#3C3E43",
  "userBubble": "#452723",
  "userBubbleBorder": "#3C3E43"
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
