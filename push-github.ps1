param(
    [Parameter(Mandatory = $true)]
    [string]$Token
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$remote = "https://canayazdr:$Token@github.com/canayazdr/V-DEOAI2.git"

Write-Host "Push basliyor..." -ForegroundColor Cyan

git -c credential.helper= push $remote main
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

git remote remove origin 2>$null
git remote add origin https://github.com/canayazdr/V-DEOAI2.git
git fetch origin
git branch -u origin/main main 2>$null

Write-Host "Basarili! https://github.com/canayazdr/V-DEOAI2" -ForegroundColor Green
