#!/usr/bin/env bash
# Install the WarmDay skins into the Hermes home and activate one of them.
#
#   bash hermes/install.sh              # install both, activate the light skin
#   bash hermes/install.sh warmday-dark # install both, activate the dark skin
#
# The repo copy is the source of truth; this script only copies it into place.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKIN_NAME="${1:-warmday}"
case "$SKIN_NAME" in
  warmday|warmday-dark) ;;
  *) echo "usage: install.sh [warmday|warmday-dark]" >&2; exit 2 ;;
esac

# Resolve the Hermes home: $HERMES_HOME, else the Windows default, else ~/.hermes.
H="${HERMES_HOME:-}"
if [ -z "$H" ]; then
  if [ -d "$HOME/AppData/Local/hermes" ]; then H="$HOME/AppData/Local/hermes"; else H="$HOME/.hermes"; fi
fi
DEST_DIR="$H/skins"
mkdir -p "$DEST_DIR"

for s in warmday warmday-dark; do
  [ -f "$REPO_DIR/hermes/$s.yaml" ] || { echo "missing $REPO_DIR/hermes/$s.yaml" >&2; exit 1; }
  cp "$REPO_DIR/hermes/$s.yaml" "$DEST_DIR/$s.yaml"
  echo "installed -> $DEST_DIR/$s.yaml"
done

# The desktop "one theme, two modes" plugin (contributed through the `themes`
# registry area — a YAML skin is single-mode, so the light/dark switch needs this).
PLUGIN_SRC="$REPO_DIR/desktop-plugin/warmday-theme/plugin.js"
if [ -f "$PLUGIN_SRC" ]; then
  PLUGIN_DIR="$H/desktop-plugins/warmday-theme"
  mkdir -p "$PLUGIN_DIR"
  cp "$PLUGIN_SRC" "$PLUGIN_DIR/plugin.js"
  echo "installed -> $PLUGIN_DIR/plugin.js  (desktop: one WarmDay card, light+dark)"
fi

if command -v hermes >/dev/null 2>&1; then
  hermes config set display.skin "$SKIN_NAME"
  echo "--- verify ---"
  hermes config get display.skin
  hermes skin list | grep -F warmday || true
else
  echo "hermes CLI not on PATH — set display.skin: $SKIN_NAME in $H/config.yaml manually" >&2
fi
