#!/usr/bin/env bash
# Install the Antigravity skin into the Hermes home and activate it.
#
# Repo copy is the source of truth; this script only copies it into place.
# Re-run after editing hermes/antigravity.yaml.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKIN_SRC="$REPO_DIR/hermes/antigravity.yaml"
SKIN_NAME="antigravity"

[ -f "$SKIN_SRC" ] || { echo "missing $SKIN_SRC" >&2; exit 1; }

# Resolve the Hermes home: $HERMES_HOME, else the Windows default, else ~/.hermes.
H="${HERMES_HOME:-}"
if [ -z "$H" ]; then
  if [ -d "$HOME/AppData/Local/hermes" ]; then H="$HOME/AppData/Local/hermes"; else H="$HOME/.hermes"; fi
fi
DEST_DIR="$H/skins"
mkdir -p "$DEST_DIR"
cp "$SKIN_SRC" "$DEST_DIR/$SKIN_NAME.yaml"
echo "installed -> $DEST_DIR/$SKIN_NAME.yaml"

if command -v hermes >/dev/null 2>&1; then
  hermes config set "display.skin" "$SKIN_NAME"
  echo "--- verify ---"
  hermes config get display.skin
  hermes skin list | grep -F "$SKIN_NAME" || true
else
  echo "hermes CLI not on PATH — set display.skin: $SKIN_NAME in $H/config.yaml manually" >&2
fi
