[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$ProjectRoot = $PSScriptRoot
$PythonRoot = Join-Path $ProjectRoot "prototype\python"
$SetupScript = Join-Path $PythonRoot "scripts\setup_indicf5_windows.ps1"
$DownloadScript = Join-Path $PythonRoot "scripts\download_indicf5_model.ps1"

if (-not $IsWindows -and $env:OS -ne "Windows_NT") {
    throw "CHITRA's current desktop tester setup is Windows-only."
}
if (-not (Test-Path -LiteralPath $SetupScript -PathType Leaf)) {
    throw "CHITRA setup script is missing: $SetupScript"
}
if (-not (Test-Path -LiteralPath $DownloadScript -PathType Leaf)) {
    throw "CHITRA model download script is missing: $DownloadScript"
}

Write-Host ""
Write-Host "==============================================="
Write-Host " CHITRA TTS — FIRST-TIME LOCAL SETUP"
Write-Host "==============================================="
Write-Host "Project folder: $ProjectRoot"
Write-Host "This creates an isolated Python 3.10 environment."
Write-Host "It does not change your system Python installation."
Write-Host "The pinned public IndicF5 model download is about 1.4 GB."
Write-Host "Synthesis remains local; no hosted TTS service is used."
Write-Host ""

Write-Host "[1/2] Checking/installing the isolated Python environment..."
& $SetupScript
if ($LASTEXITCODE -ne 0) {
    throw "Python environment setup failed (exit code $LASTEXITCODE). Read the error above; no model download was started."
}

Write-Host ""
Write-Host "[2/2] Downloading the pinned model files once..."
& $DownloadScript
if ($LASTEXITCODE -ne 0) {
    throw "Model download failed (exit code $LASTEXITCODE). Review the model-access message above."
}

Write-Host ""
Write-Host "CHITRA SETUP COMPLETE."
Write-Host "Next file: START-CHITRA-TEST.ps1"
Write-Host "Private voice audio and its transcript must stay on this computer."
