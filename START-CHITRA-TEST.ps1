[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$ProjectRoot = $PSScriptRoot
$TesterScript = Join-Path $ProjectRoot "prototype\python\scripts\run_chitra_tts_tester.ps1"

if (-not (Test-Path -LiteralPath $TesterScript -PathType Leaf)) {
    throw "CHITRA tester launcher is missing: $TesterScript"
}

Write-Host ""
Write-Host "CHITRA TTS — ASSET-007 local tester"
Write-Host "The GUI can open before a reference clip is prepared."
Write-Host "Choose your private recording with Browse, then Prepare & Listen."
Write-Host "The exact words spoken in the reference clip are required."
Write-Host "The generated WAV stays in the local output folder."
Write-Host ""

& $TesterScript
if ($LASTEXITCODE -ne 0) {
    throw "CHITRA tester exited with code $LASTEXITCODE."
}
