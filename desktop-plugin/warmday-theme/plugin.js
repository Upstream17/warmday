/**
 * 暖日 WarmDay — desktop theme INSTALLER (not a theme contribution).
 *
 * Goal: the desktop shows exactly ONE WarmDay card that switches 明亮/暗色 in-app,
 * with no second, single-mode card left lying next to it.
 *
 * Why an installer instead of `ctx.register({ area: 'themes' })` — two facts read
 * out of the app source:
 *
 *  1. A Hermes *skin* can never give the desktop a working light/dark switch:
 *     `skinToDesktopTheme` (apps/desktop/src/themes/skin.ts) fills `colors` AND
 *     `darkColors` from the skin's one palette. The switch needs a theme that
 *     carries both palettes — i.e. a user theme or a contribution.
 *
 *  2. But a CONTRIBUTION is the weakest of the three sources. `listAllThemes()`
 *     (apps/desktop/src/themes/user-themes.ts) drops a contributed theme as soon
 *     as a user theme OR a backend skin claims the same name:
 *
 *         built-ins  →  contributed (hidden if user/backend has the name)
 *                    →  backend skins (hidden if a user theme has the name)
 *                    →  user themes          ← strongest
 *
 *     `display.skin = warmday` makes the backend announce a skin named `warmday`,
 *     which is converted into its own single-mode card. Only a USER theme named
 *     `warmday` hides that card — which is exactly why we install one here rather
 *     than contributing a card of our own (v0.0.5's `warmday-dual` slug existed
 *     only because a contribution cannot win that collision).
 *
 * Mechanism: write the theme into `hermes-desktop-user-themes-v1`, point the active
 * theme at it, and reload once — `$userThemes` is read at module init, so a theme
 * written this boot can only resolve on the next one. Guarded by a marker so a
 * failed write can never reload-loop.
 *
 * KEEP THE KEY VOCABULARY: these are `DesktopThemeColors` names (foreground /
 * primary / card / muted / border / ring / midground / userBubble …). The YAML
 * skin's 44 tokens (ui_text / ui_accent / banner_* / status_bar_* …) are a
 * DIFFERENT vocabulary and must never be pasted into this slot: in dark mode
 * getBaseColors() returns darkColors wholesale, so one missing key reaches
 * applyTheme() as undefined and mix()/parseColor() throws on `.trim()`, taking the
 * whole window down to the "Something broke in the interface" boundary (v0.0.7).
 */

const USER_THEMES_KEY = 'hermes-desktop-user-themes-v1'
const ACTIVE_KEY = 'hermes-desktop-theme-v2'
const RELOAD_MARKER_KEY = 'hermes-desktop-warmday-installer-v1'

// Names an older install may still be pinned to. `warmday-dual` was this plugin's
// contribution, `warmday-dark` was a second YAML skin; both are retired, so a pin
// to either resolves to nothing and the app silently falls back to a built-in.
// Migrate those, but never override a deliberate choice made afterwards.
const RETIRED_ACTIVE_NAMES = ['warmday-dual', 'warmday-dark']

/** Light — byte-identical to what the `warmday` skin's light `colors` block renders. */
const LIGHT = {
  background: '#FAF4E5',
  foreground: '#435155',
  card: '#F5F0E1',
  cardForeground: '#435155',
  muted: '#F3EDDF',
  mutedForeground: '#68736A',
  popover: '#F1ECDE',
  popoverForeground: '#435155',
  primary: '#BF4615',
  primaryForeground: '#FFFFFF',
  secondary: '#F2DCC8',
  secondaryForeground: '#435155',
  accent: '#F3DFCC',
  accentForeground: '#435155',
  border: '#E7E2D4',
  input: '#FFFBF2',
  ring: '#BF4615',
  midground: '#BF4615',
  midgroundForeground: '#FFFFFF',
  composerRing: '#BF4615',
  destructive: '#C0304F',
  destructiveForeground: '#FFFFFF',
  sidebarBackground: '#F8F2E3',
  sidebarBorder: '#E7E2D4',
  userBubble: '#F3DFCC',
  userBubbleBorder: '#E7E2D4'
}

/** Dark v2 — cool near-black base, orange-red accents, no green. */
const DARK = {
  background: '#15171C',
  foreground: '#D6D9DF',
  card: '#1D1F24',
  cardForeground: '#D6D9DF',
  muted: '#212328',
  mutedForeground: '#8B93A0',
  popover: '#24272C',
  popoverForeground: '#D6D9DF',
  primary: '#F0603A',
  primaryForeground: '#141519',
  secondary: '#522B24',
  secondaryForeground: '#D6D9DF',
  accent: '#3C2421',
  accentForeground: '#D6D9DF',
  border: '#2C313A',
  input: '#282A30',
  ring: '#F0603A',
  midground: '#F0603A',
  midgroundForeground: '#141519',
  composerRing: '#F0603A',
  destructive: '#FF5C6C',
  destructiveForeground: '#141519',
  sidebarBackground: '#191B20',
  sidebarBorder: '#2C313A',
  userBubble: '#3C2421',
  userBubbleBorder: '#2C313A'
}

/** One card, two palettes. The name MUST stay `warmday` — it is what hides the
 *  backend skin card of the same name (see the header). */
const THEME = {
  name: 'warmday',
  label: '暖日 WarmDay',
  description: '暖日 WarmDay — 米黄纸 / 冷夜 + 橘红，同一支橙',
  colors: LIGHT,
  darkColors: DARK
}

const readRecord = (key) => {
  try {
    const raw = window.localStorage.getItem(key)
    const parsed = raw ? JSON.parse(raw) : null

    return parsed && typeof parsed === 'object' && !Array.isArray(parsed) ? parsed : {}
  } catch {
    return {}
  }
}

const writeRecord = (key, value) => {
  try {
    window.localStorage.setItem(key, JSON.stringify(value))
    return true
  } catch {
    return false
  }
}

export default {
  id: 'warmday-theme',
  name: '暖日 WarmDay',
  description: 'Installs the WarmDay desktop theme — one card, light + dark modes.',
  defaultEnabled: true,
  register() {
    if (typeof window === 'undefined' || !window.localStorage) {
      return
    }

    const store = window.localStorage

    const installed = readRecord(USER_THEMES_KEY)
    const needsInstall = JSON.stringify(installed[THEME.name]) !== JSON.stringify(THEME)

    if (needsInstall) {
      writeRecord(USER_THEMES_KEY, { ...installed, [THEME.name]: THEME })
    }

    const active = store.getItem(ACTIVE_KEY)
    const needsPin = active === null || active === '' || RETIRED_ACTIVE_NAMES.includes(active)

    if (needsPin) {
      try {
        store.setItem(ACTIVE_KEY, THEME.name)
      } catch {
        // Best-effort, as everywhere else in the persistence layer.
      }
    }

    if (!needsInstall && !needsPin) {
      return // already installed and already active — nothing to do
    }

    // A theme written this boot cannot resolve until the next one, and a silently
    // failed write must never reload-loop, hence the one-shot marker.
    if (store.getItem(RELOAD_MARKER_KEY) === THEME.name) {
      return
    }

    try {
      store.setItem(RELOAD_MARKER_KEY, THEME.name)
    } catch {
      return
    }

    window.location.reload()
  }
}
