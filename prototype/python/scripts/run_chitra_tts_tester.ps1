$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest
$Root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$Python = Join-Path $Root ".venv-indicf5\Scripts\python.exe"
$App = Join-Path $Root "tester_app.py"
$Model = Join-Path $Root "models\IndicF5"
$Reference = Join-Path $Root "private_voice\ASSET-007-reference-short.wav"
foreach ($Required in @($Python, $App, (Join-Path $Model "config.json"), (Join-Path $Model "model.safetensors"), $Reference)) {
    if (-not (Test-Path -LiteralPath $Required)) {
        throw "Required file missing: $Required. Run setup/model download and prepare the private reference first."
    }
}
& $Python $App
if ($LASTEXITCODE -ne 0) { throw "CHITRA TTS tester failed with exit code $LASTEXITCODE." }
