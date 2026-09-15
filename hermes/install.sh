#!/usr/bin/env bash
# Install 暖日 WarmDay into the Hermes home: ONE skin + the desktop theme installer.
#
#   bash hermes/install.sh
#
# One skin, both polarities. `hermes/warmday.yaml` carries `colors` (light base)
# and `dark_colors` (dark overlay) and deliberately authors no `background`, so the
# CLI/TUI serves the block matching the terminal's own background. There is no
# `warmday-dark` any more — a second skin was what put two WarmDay entries in
# `/skin` while only ever rendering one polarity.
#
# The desktop plugin is an INSTALLER, not a theme contribution: it registers a user
# theme named `warmday`, the only source strong enough to hide the single-mode card
# the backend skin would otherwise occupy. Restart the desktop once after running
# this so the installer can write the theme and reload.
#
# The repo copy is the source of truth; this script only copies it into place.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Resolve the Hermes home: $HERMES_HOME, else the Windows default, else ~/.hermes.
H="${HERMES_HOME:-}"
if [ -z "$H" ]; then
  if [ -d "$HOME/AppData/Local/hermes" ]; then H="$HOME/AppData/Local/hermes"; else H="$HOME/.hermes"; fi
fi

SKIN_SRC="$REPO_DIR/hermes/warmday.yaml"
[ -f "$SKIN_SRC" ] || { echo "missing $SKIN_SRC" >&2; exit 1; }
mkdir -p "$H/skins"
cp "$SKIN_SRC" "$H/skins/warmday.yaml"
echo "installed -> $H/skins/warmday.yaml"

# Retire the pre-v0.0.9 second skin if it is still installed. Left in place it keeps
# showing up in `/skin` as a second, single-polarity entry.
if [ -f "$H/skins/warmday-dark.yaml" ]; then
  mkdir -p "$H/scratch/retired-skins"
  mv "$H/skins/warmday-dark.yaml" "$H/scratch/retired-skins/warmday-dark.yaml"
  echo "retired   -> $H/scratch/retired-skins/warmday-dark.yaml"
fi

# Desktop: the installer plugin (one WarmDay card, real light/dark switch).
PLUGIN_SRC="$REPO_DIR/desktop-plugin/warmday-theme/plugin.js"
if [ -f "$PLUGIN_SRC" ]; then
  PLUGIN_DIR="$H/desktop-plugins/warmday-theme"
  mkdir -p "$PLUGIN_DIR"
  cp "$PLUGIN_SRC" "$PLUGIN_DIR/plugin.js"
  echo "installed -> $PLUGIN_DIR/plugin.js  (desktop: installs the one WarmDay card)"
fi

if command -v hermes >/dev/null 2>&1; then
  hermes config set display.skin warmday
  echo "--- verify ---"
  hermes config get display.skin
  hermes skin list | grep -F warmday || true
else
  echo "hermes CLI not on PATH — set display.skin: warmday in $H/config.yaml manually" >&2
fi
