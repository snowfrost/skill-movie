param(
    [string]$Destination = (Join-Path $env:USERPROFILE ".workbuddy/skills"),
    [switch]$Force
)
$ErrorActionPreference = 'Stop'
$source = $PSScriptRoot
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$backupRoot = Join-Path $env:USERPROFILE ".workbuddy/skill-backups/skill-movie-$stamp"
New-Item -ItemType Directory -Path $Destination -Force | Out-Null
$installed = 0; $skipped = 0; $updated = 0
foreach ($d in Get-ChildItem -LiteralPath $source -Directory) {
    if (-not (Test-Path (Join-Path $d.FullName 'SKILL.md'))) { continue }
    $target = Join-Path $Destination $d.Name
    if (Test-Path -LiteralPath $target) {
        if (-not $Force) { Write-Host "Skip existing: $($d.Name)"; $skipped++; continue }
        New-Item -ItemType Directory -Path $backupRoot -Force | Out-Null
        Copy-Item -LiteralPath $target -Destination (Join-Path $backupRoot $d.Name) -Recurse -Force
        Remove-Item -LiteralPath $target -Recurse -Force
        $updated++
    }
    Copy-Item -LiteralPath $d.FullName -Destination $target -Recurse -Force
    $installed++
    Write-Host "Installed: $($d.Name)"
}
Write-Host "Installed: $installed; updated: $updated; skipped: $skipped"
Write-Host "Entrypoint: director-workflow-70"
