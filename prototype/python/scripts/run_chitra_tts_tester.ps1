$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$Root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$Python = Join-Path $Root ".venv-indicf5\Scripts\python.exe"
$App = Join-Path $Root "tester_app.py"
$Model = Join-Path $Root "models\IndicF5"

foreach ($Required in @($Python, $App)) {
    if (-not (Test-Path -LiteralPath $Required -PathType Leaf)) {
        throw "Required file missing: $Required. Run the root SETUP-CHITRA-TEST.ps1 entrypoint first."
    }
}

if (-not (Test-Path -LiteralPath (Join-Path $Model "config.json")) -or
    -not (Test-Path -LiteralPath (Join-Path $Model "model.safetensors"))) {
    Write-Warning "IndicF5 model weights are not complete. The GUI will still open, but Generate stays unavailable until setup/download succeeds."
}

Write-Host "Opening CHITRA tester. Prepare & Listen can create the reference WAV from inside the GUI."
& $Python $App
if ($LASTEXITCODE -ne 0) { throw "CHITRA TTS tester failed with exit code $LASTEXITCODE." }
