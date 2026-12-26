param(
    [string]$Destination = (Join-Path $env:USERPROFILE ".workbuddy/skills"),
    [switch]$Force
)
$ErrorActionPreference = 'Stop'
$source = $PSScriptRoot
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss-fffffff'
$backupRoot = Join-Path $env:USERPROFILE ".workbuddy/skill-backups/skill-movie-$stamp"
$Destination = [IO.Path]::GetFullPath($ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Destination))
$sep = [IO.Path]::DirectorySeparatorChar
$srcPrefix = $source.TrimEnd($sep) + $sep
$targetPrefix = $Destination.TrimEnd($sep) + $sep
if ($targetPrefix.StartsWith($srcPrefix, [StringComparison]::OrdinalIgnoreCase) -or
    $srcPrefix.StartsWith($targetPrefix, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Choose an install directory outside the source tree.'
}
New-Item -ItemType Directory -Path $Destination -Force | Out-Null
if ((Get-Item -LiteralPath $Destination).Attributes -band [IO.FileAttributes]::ReparsePoint) {
    throw 'Choose a direct install directory, not a link.'
}
$installed = 0; $skipped = 0; $updated = 0
foreach ($d in Get-ChildItem -LiteralPath $source -Directory) {
    if (-not (Test-Path (Join-Path $d.FullName 'SKILL.md'))) { continue }
    $target = Join-Path $Destination $d.Name
    if (Test-Path -LiteralPath $target) {
        if (-not $Force) { Write-Host "Skip existing: $($d.Name)"; $skipped++; continue }
        $existing = Get-Item -LiteralPath $target -Force
        if (-not $existing.PSIsContainer -or ($existing.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
            throw "Refusing to replace file or link: $target"
        }
        New-Item -ItemType Directory -Path $backupRoot -Force | Out-Null
        $backup = Join-Path $backupRoot $d.Name
        if (Test-Path -LiteralPath $backup) { throw "Backup already exists: $backup" }
        Copy-Item -LiteralPath $target -Destination $backup -Recurse -Force
        Remove-Item -LiteralPath $target -Recurse -Force
        $updated++
    }
    Copy-Item -LiteralPath $d.FullName -Destination $target -Recurse -Force
    $installed++
    Write-Host "Installed: $($d.Name)"
}
Write-Host "Installed: $installed; updated: $updated; skipped: $skipped"
Write-Host "Entrypoint: director-workflow-70"
