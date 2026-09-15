# Install the WarmDay skins into the Hermes home and activate one of them.
#
#   .\hermes\install.ps1                  # install both, activate the light skin
#   .\hermes\install.ps1 warmday-dark     # install both, activate the dark skin
#
# The repo copy is the source of truth; this script only copies it into place.
param([string]$SkinName = 'warmday')
$ErrorActionPreference = 'Stop'

if ($SkinName -notin @('warmday', 'warmday-dark')) {
  throw "usage: install.ps1 [warmday|warmday-dark]"
}

$repoDir = Split-Path -Parent $PSScriptRoot

# Resolve the Hermes home: $env:HERMES_HOME, else the Windows default, else ~\.hermes.
$h = $env:HERMES_HOME
if (-not $h) {
  $winDefault = Join-Path $env:LOCALAPPDATA 'hermes'
  $h = if (Test-Path $winDefault) { $winDefault } else { Join-Path $env:USERPROFILE '.hermes' }
}

$destDir = Join-Path $h 'skins'
New-Item -ItemType Directory -Force -Path $destDir | Out-Null

foreach ($s in @('warmday', 'warmday-dark')) {
  $src = Join-Path $repoDir "hermes\$s.yaml"
  if (-not (Test-Path $src)) { throw "missing $src" }
  Copy-Item $src (Join-Path $destDir "$s.yaml") -Force
  Write-Host "installed -> $(Join-Path $destDir "$s.yaml")"
}

# The desktop "one theme, two modes" plugin (themes registry area).
$pluginSrc = Join-Path $repoDir 'desktop-plugin\warmday-theme\plugin.js'
if (Test-Path $pluginSrc) {
  $pluginDir = Join-Path $h 'desktop-plugins\warmday-theme'
  New-Item -ItemType Directory -Force -Path $pluginDir | Out-Null
  Copy-Item $pluginSrc (Join-Path $pluginDir 'plugin.js') -Force
  Write-Host "installed -> $(Join-Path $pluginDir 'plugin.js')  (desktop: one WarmDay card, light+dark)"
}

if (Get-Command hermes -ErrorAction SilentlyContinue) {
  hermes config set display.skin $SkinName
  Write-Host '--- verify ---'
  hermes config get display.skin
  hermes skin list | Select-String -SimpleMatch 'warmday'
} else {
  Write-Warning "hermes CLI not on PATH - set display.skin: $SkinName in $(Join-Path $h 'config.yaml') manually"
}
