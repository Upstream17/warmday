# Install the Antigravity skin into the Hermes home and activate it.
#
# Repo copy is the source of truth; this script only copies it into place.
# Re-run after editing hermes\antigravity.yaml.
$ErrorActionPreference = 'Stop'

$repoDir = Split-Path -Parent $PSScriptRoot
$skinSrc = Join-Path $repoDir 'hermes\antigravity.yaml'
$skinName = 'antigravity'

if (-not (Test-Path $skinSrc)) { throw "missing $skinSrc" }

# Resolve the Hermes home: $env:HERMES_HOME, else the Windows default, else ~\.hermes.
$h = $env:HERMES_HOME
if (-not $h) {
  $winDefault = Join-Path $env:LOCALAPPDATA 'hermes'
  $h = if (Test-Path $winDefault) { $winDefault } else { Join-Path $env:USERPROFILE '.hermes' }
}

$destDir = Join-Path $h 'skins'
New-Item -ItemType Directory -Force -Path $destDir | Out-Null
$dest = Join-Path $destDir "$skinName.yaml"
Copy-Item $skinSrc $dest -Force
Write-Host "installed -> $dest"

if (Get-Command hermes -ErrorAction SilentlyContinue) {
  hermes config set display.skin $skinName
  Write-Host '--- verify ---'
  hermes config get display.skin
  hermes skin list | Select-String -SimpleMatch $skinName
} else {
  Write-Warning "hermes CLI not on PATH - set display.skin: $skinName in $(Join-Path $h 'config.yaml') manually"
}
