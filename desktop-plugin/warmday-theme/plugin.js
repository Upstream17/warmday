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
  "card": "#1D1F24",
  "cardForeground": "#D6D9DF",
  "muted": "#212328",
  "mutedForeground": "#8B93A0",
  "popover": "#24272C",
  "popoverForeground": "#D6D9DF",
  "primary": "#F0603A",
  "primaryForeground": "#141519",
  "secondary": "#522B24",
  "secondaryForeground": "#D6D9DF",
  "accent": "#3C2421",
  "accentForeground": "#D6D9DF",
  "border": "#2C313A",
  "input": "#282A30",
  "ring": "#F0603A",
  "midground": "#F0603A",
  "midgroundForeground": "#141519",
  "composerRing": "#F0603A",
  "destructive": "#FF5C6C",
  "destructiveForeground": "#141519",
  "sidebarBackground": "#191B20",
  "sidebarBorder": "#2C313A",
  "userBubble": "#3C2421",
  "userBubbleBorder": "#2C313A"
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
    // ── one-shot housekeeping (delete this block once the cards are gone) ───
    // Skin cards the backend announced earlier ("Antigravity", the two WarmDay
    // skins) are cached in localStorage under `hermes-desktop-backend-themes-v1`,
    // and the Appearance grid renders NO delete affordance for that population —
    // the 🗑 exists only for user-installed themes. The renderer is the only
    // place with access to that key, and a plugin body *is* renderer code.
    //
    // The theme list is seeded from that key at module init, so pruning the key
    // alone leaves the already-mounted grid stale: set the marker first, prune,
    // then reload the window once so the list re-seeds from the pruned cache.
    // The marker makes it exactly once — no reload loop, ever.
    try {
      const DONE = 'warmday.staleSkinCardsPruned'
      if (!localStorage.getItem(DONE)) {
        const K = 'hermes-desktop-backend-themes-v1'
        const cached = JSON.parse(localStorage.getItem(K) || '{}')
        const stale = ['antigravity', 'warmday', 'warmday-dark']
        for (const name of stale) delete cached[name]
        localStorage.setItem(K, JSON.stringify(cached))
        localStorage.setItem(DONE, new Date().toISOString())
        window.setTimeout(() => window.location.reload(), 250)
      }
    } catch (err) {
      // localStorage unavailable (locked down / private) — nothing to prune.
    }

    ctx.register({ area: 'themes', id: 'warmday-dual', data: theme })
  }
}
