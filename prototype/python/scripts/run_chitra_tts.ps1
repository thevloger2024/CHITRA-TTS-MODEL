param(
    [string]$Text = "नमस्ते! मैं CHITRA हूँ। मैं आपकी सहायता के लिए तैयार हूँ।",
    [switch]$ConfirmSpeakerPermission,
    [switch]$ConfirmModelTerms
)

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

if (-not $ConfirmSpeakerPermission) {
    throw "Do not continue until the recorded speaker's permission for this intended use is confirmed. Re-run with -ConfirmSpeakerPermission only after checking the private provenance record."
}
if (-not $ConfirmModelTerms) {
    throw "Review the official IndicF5 model card and access terms, then re-run with -ConfirmModelTerms."
}

$ProjectRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$VenvPython = Join-Path $ProjectRoot ".venv-indicf5\Scripts\python.exe"
$DemoScript = Join-Path $ProjectRoot "examples\run_indicf5_local.py"
$ModelDir = Join-Path $ProjectRoot "models\IndicF5"
$ReferenceAudio = Join-Path $ProjectRoot "private_voice\ASSET-007-reference.wav"
$OutputAudio = Join-Path $ProjectRoot "output\CHITRA-ASSET-007-basic-test.wav"

foreach ($Required in @($VenvPython, $DemoScript, (Join-Path $ModelDir "config.json"), (Join-Path $ModelDir "model.safetensors"), $ReferenceAudio)) {
    if (-not (Test-Path -LiteralPath $Required)) {
        throw "Required local TTS file is missing: $Required. Run the setup/download/reference-preparation steps first."
    }
}

$DemoArgs = @(
    $DemoScript,
    "--model-dir", $ModelDir,
    "--reference-audio", $ReferenceAudio,
    "--output", $OutputAudio,
    "--text", $Text,
    "--device", "cpu",
    "--cpu-threads", "4",
    "--confirm-speaker-permission",
    "--confirm-model-terms"
)

& $VenvPython @DemoArgs
if ($LASTEXITCODE -ne 0) {
    throw "Local CHITRA ASSET-007 TTS demo failed with exit code $LASTEXITCODE."
}

Write-Host "Generated WAV: $OutputAudio"
