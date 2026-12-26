$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$ProjectRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$HfExe = Join-Path $ProjectRoot ".venv-indicf5\Scripts\hf.exe"
$VenvPython = Join-Path $ProjectRoot ".venv-indicf5\Scripts\python.exe"
$ModelDir = Join-Path $ProjectRoot "models\IndicF5"
$Manifest = Join-Path $ModelDir "CHITRA-MODEL-MANIFEST.json"
$ModelRevision = "fb652a96e508091045890dae5bb99fe511facbcf"
$ExpectedWeightBytes = 1402789408

if (-not (Test-Path -LiteralPath $HfExe -PathType Leaf)) {
    throw "The isolated HF CLI is missing. Run .\scripts\setup_indicf5_windows.ps1 first."
}
if (-not (Test-Path -LiteralPath $VenvPython -PathType Leaf)) {
    throw "The isolated Python executable is missing. Run .\scripts\setup_indicf5_windows.ps1 first."
}

# A previously verified model is reused only when every pinned local hash still matches.
if (Test-Path -LiteralPath $Manifest -PathType Leaf) {
    & $VenvPython -m chitra_tts.model_integrity verify $ModelDir --hashes
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Pinned IndicF5 files and SHA-256 manifest are already valid. No download needed."
        exit 0
    }
    throw "The existing local model failed integrity verification. It was not overwritten. Preserve/inspect that folder, then use a clean models\IndicF5 directory for a fresh pinned download."
}

Write-Host "Downloading ai4bharat/IndicF5 at pinned revision $ModelRevision."
Write-Host "This is a one-time model-file download, not a speech API call."
Write-Host "HF gated access may require your own account to review/accept the model conditions."
New-Item -ItemType Directory -Force -Path $ModelDir | Out-Null

$DownloadArgs = @(
    "download",
    "ai4bharat/IndicF5",
    "--revision", $ModelRevision,
    "--local-dir", $ModelDir
)
& $HfExe @DownloadArgs
if ($LASTEXITCODE -ne 0) {
    throw "Model download failed. Review the official model-card access conditions. If access is gated, accept them with your own account and authenticate locally using .\.venv-indicf5\Scripts\hf.exe auth login. Never paste a token into chat or Git."
}

foreach ($RequiredName in @("config.json", "model.py", "model.safetensors")) {
    $RequiredPath = Join-Path $ModelDir $RequiredName
    if (-not (Test-Path -LiteralPath $RequiredPath -PathType Leaf)) {
        throw "Pinned download is incomplete: required file is missing: $RequiredName"
    }
}

$WeightPath = Join-Path $ModelDir "model.safetensors"
$ActualWeightBytes = (Get-Item -LiteralPath $WeightPath).Length
if ($ActualWeightBytes -ne $ExpectedWeightBytes) {
    throw "Model weight size mismatch. Expected $ExpectedWeightBytes bytes; received $ActualWeightBytes. The incomplete folder was preserved for inspection."
}

Write-Host "Recording local SHA-256 values for the pinned config, custom model code and 1.31 GiB weights..."
& $VenvPython -m chitra_tts.model_integrity create $ModelDir
if ($LASTEXITCODE -ne 0) {
    throw "Could not create the local model integrity manifest. No inference should be attempted."
}

& $VenvPython -m chitra_tts.model_integrity verify $ModelDir --hashes
if ($LASTEXITCODE -ne 0) {
    throw "The downloaded model failed SHA-256 verification. The model directory was preserved; do not run inference."
}

Write-Host ""
Write-Host "PINNED INDICF5 DOWNLOAD AND LOCAL HASH VERIFICATION COMPLETE."
Write-Host "Model: ai4bharat/IndicF5"
Write-Host "Revision: $ModelRevision"
Write-Host "Weight bytes: $ActualWeightBytes"
Write-Host "Integrity manifest: $Manifest"
Write-Host "Subsequent synthesis uses local_files_only and offline environment flags."
