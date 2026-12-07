param(
    [switch]$AlsoClaude
)
$ErrorActionPreference = "Stop"
$src = Join-Path $PSScriptRoot "skill\researchagent-review"
$targets = @(Join-Path $HOME ".agents\skills\researchagent-review")
if ($AlsoClaude) {
    $targets += (Join-Path $HOME ".claude\skills\researchagent-review")
}
foreach ($dst in $targets) {
    $parent = Split-Path -Parent $dst
    if (-not (Test-Path $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
    if (Test-Path $dst) { Remove-Item -Recurse -Force $dst }
    Copy-Item -Recurse -Force $src $dst
    Write-Host "[OK] Installed ProfessorReview (researchagent-review v12.3) -> $dst" -ForegroundColor Green
}
