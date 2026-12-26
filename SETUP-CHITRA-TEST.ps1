[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$ProjectRoot = $PSScriptRoot
$PythonRoot = Join-Path $ProjectRoot "prototype\python"
$SetupScript = Join-Path $PythonRoot "scripts\setup_indicf5_windows.ps1"
$DownloadScript = Join-Path $PythonRoot "scripts\download_indicf5_model.ps1"

if ($env:OS -ne "Windows_NT") {
    throw "CHITRA's current desktop tester setup is Windows-only."
}
if (-not (Test-Path -LiteralPath $SetupScript -PathType Leaf)) {
    throw "CHITRA setup script is missing: $SetupScript"
}
if (-not (Test-Path -LiteralPath $DownloadScript -PathType Leaf)) {
    throw "CHITRA model download script is missing: $DownloadScript"
}

$PyLauncher = Get-Command "py" -ErrorAction SilentlyContinue
if (-not $PyLauncher) {
    throw "Python Launcher py.exe is missing. Install Python 3.10 x64; keep existing Python versions."
}
$PythonVersion = & $PyLauncher.Source -3.10 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
if ($LASTEXITCODE -ne 0 -or $PythonVersion.Trim() -ne "3.10") {
    throw "Python 3.10 x64 is required. Install it side-by-side; do not replace your existing Python."
}
$PythonBits = & $PyLauncher.Source -3.10 -c "import struct; print(struct.calcsize('P') * 8)"
if ($LASTEXITCODE -ne 0 -or $PythonBits.Trim() -ne "64") {
    throw "64-bit Python 3.10 is required."
}
if (-not (Get-Command "git" -ErrorAction SilentlyContinue)) {
    throw "Git for Windows is missing. Install it before running the pinned upstream package setup."
}
foreach ($ToolName in @("ffmpeg", "ffprobe")) {
    if (-not (Get-Command $ToolName -ErrorAction SilentlyContinue)) {
        throw "$ToolName is missing from PATH. It is required to prepare and inspect the private reference clip."
    }
}
$DriveRoot = [System.IO.Path]::GetPathRoot($ProjectRoot)
$DriveInfo = New-Object -TypeName System.IO.DriveInfo -ArgumentList $DriveRoot
$MinimumFreeBytes = 8GB
if ($DriveInfo.AvailableFreeSpace -lt $MinimumFreeBytes) {
    $FreeGiB = [math]::Round($DriveInfo.AvailableFreeSpace / 1GB, 2)
    throw "Only $FreeGiB GiB is free on $DriveRoot. CHITRA setup requires at least 8 GiB free for the isolated runtime and model files."
}

Write-Host ""
Write-Host "==============================================="
Write-Host " CHITRA TTS — FIRST-TIME LOCAL SETUP"
Write-Host "==============================================="
Write-Host "Project folder: $ProjectRoot"
Write-Host "This creates an isolated Python 3.10 x64 environment."
Write-Host "It does not change your system Python installation."
Write-Host "Git, FFmpeg, FFprobe and at least 8 GiB free disk space were checked."
Write-Host "The pinned IndicF5 model download is about 1.31 GiB."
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
