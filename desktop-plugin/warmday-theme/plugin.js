/**
 * 暖日 WarmDay — one theme, two modes.
 *
 * Why a plugin and not a skin: a Hermes *skin* (YAML) is single-mode — the desktop
 * converter writes one palette into both `colors` and `darkColors`, so the
 * Appearance 明亮/暗色/跟随系统 switch is a no-op for skins. A theme contributed to
 * the `themes` registry area carries BOTH palettes, which is what makes one card in
 * the Appearance grid switch between a real light and a real dark look, in-app.
 *
 * Naming: the slug is `warmday-dual` on purpose — a contributed theme whose name
 * matches a backend-announced skin (`warmday`) is shadowed by it and never lists.
 *
 * Values: the light palette is exactly what the `warmday` skin already renders (so
 * contributing it changes nothing visually); the dark palette is `warmday-dark`'s
 * canonical dark end (warm charcoal #1B1A17, orange #EE9900 highlight, no blue).
 * Surfaces follow the desktop converter's own mix() rules so the hand-authored
 * values match what the app would have derived.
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
  "background": "#1B1A17",
  "foreground": "#D5CEBE",
  "card": "#22211E",
  "cardForeground": "#D5CEBE",
  "muted": "#262521",
  "mutedForeground": "#A39C8C",
  "popover": "#2A2824",
  "popoverForeground": "#D5CEBE",
  "primary": "#EE9900",
  "primaryForeground": "#1B1A17",
  "secondary": "#563E11",
  "secondaryForeground": "#D5CEBE",
  "accent": "#413113",
  "accentForeground": "#D5CEBE",
  "border": "#3A362C",
  "input": "#2E2C28",
  "ring": "#EE9900",
  "midground": "#EE9900",
  "midgroundForeground": "#1B1A17",
  "composerRing": "#EE9900",
  "destructive": "#E06275",
  "destructiveForeground": "#FFFFFF",
  "sidebarBackground": "#1F1E1A",
  "sidebarBorder": "#3A362C",
  "userBubble": "#413113",
  "userBubbleBorder": "#3A362C"
}

const theme = {
  // NOT `warmday`: the backend-announced skin of that exact name shadows a
  // contributed theme of the same name in listAllThemes(), so the card would
  // never appear. Distinct slug, same human label.
  name: 'warmday-dual',
  label: '暖日 WarmDay',
  description: '暖日 WarmDay — 米黄纸 / 暖木炭，同一支橙',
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
