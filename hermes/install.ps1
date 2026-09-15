# Install 暖日 WarmDay into the Hermes home: ONE skin + the desktop theme installer.
#
#   .\hermes\install.ps1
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
$ErrorActionPreference = 'Stop'

$repoDir = Split-Path -Parent $PSScriptRoot

# Resolve the Hermes home: $env:HERMES_HOME, else the Windows default, else ~\.hermes.
$h = $env:HERMES_HOME
if (-not $h) {
  $winDefault = Join-Path $env:LOCALAPPDATA 'hermes'
  $h = if (Test-Path $winDefault) { $winDefault } else { Join-Path $env:USERPROFILE '.hermes' }
}

$skinSrc = Join-Path $repoDir 'hermes\warmday.yaml'
if (-not (Test-Path $skinSrc)) { throw "missing $skinSrc" }

$destDir = Join-Path $h 'skins'
New-Item -ItemType Directory -Force -Path $destDir | Out-Null
Copy-Item $skinSrc (Join-Path $destDir 'warmday.yaml') -Force
Write-Host "installed -> $(Join-Path $destDir 'warmday.yaml')"

# Retire the pre-v0.0.9 second skin if it is still installed.
$retired = Join-Path $destDir 'warmday-dark.yaml'
if (Test-Path $retired) {
  $retiredDir = Join-Path $h 'scratch\retired-skins'
  New-Item -ItemType Directory -Force -Path $retiredDir | Out-Null
  Move-Item $retired (Join-Path $retiredDir 'warmday-dark.yaml') -Force
  Write-Host "retired   -> $(Join-Path $retiredDir 'warmday-dark.yaml')"
}

# Desktop: the installer plugin (one WarmDay card, real light/dark switch).
$pluginSrc = Join-Path $repoDir 'desktop-plugin\warmday-theme\plugin.js'
if (Test-Path $pluginSrc) {
  $pluginDir = Join-Path $h 'desktop-plugins\warmday-theme'
  New-Item -ItemType Directory -Force -Path $pluginDir | Out-Null
  Copy-Item $pluginSrc (Join-Path $pluginDir 'plugin.js') -Force
  Write-Host "installed -> $(Join-Path $pluginDir 'plugin.js')  (desktop: installs the one WarmDay card)"
}

if (Get-Command hermes -ErrorAction SilentlyContinue) {
  hermes config set display.skin warmday
  Write-Host '--- verify ---'
  hermes config get display.skin
  hermes skin list | Select-String -SimpleMatch 'warmday'
} else {
  Write-Warning "hermes CLI not on PATH - set display.skin: warmday in $(Join-Path $h 'config.yaml') manually"
}
