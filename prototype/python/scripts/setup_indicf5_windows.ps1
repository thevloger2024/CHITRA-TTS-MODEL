$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$ProjectRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$VenvRoot = Join-Path $ProjectRoot ".venv-indicf5"
$VenvPython = Join-Path $VenvRoot "Scripts\python.exe"

$PyLauncher = Get-Command "py" -ErrorAction SilentlyContinue
if (-not $PyLauncher) {
    throw "Python Launcher (py.exe) was not found. Install Python 3.10 x64 alongside Python 3.12; do not remove Python 3.12."
}

$PythonMinor = & $PyLauncher.Source -3.10 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
if ($LASTEXITCODE -ne 0 -or $PythonMinor.Trim() -ne "3.10") {
    throw "Python 3.10 was not found. IndicF5's official installation guide uses Python 3.10. Your existing Python 3.12 can remain installed."
}
$PythonBits = & $PyLauncher.Source -3.10 -c "import struct; print(struct.calcsize('P') * 8)"
if ($LASTEXITCODE -ne 0 -or $PythonBits.Trim() -ne "64") {
    throw "CHITRA requires 64-bit Python 3.10. Install Python 3.10 x64 alongside existing versions; do not replace them."
}

if (-not (Get-Command "git" -ErrorAction SilentlyContinue)) {
    throw "Git was not found. The official IndicF5 install command retrieves its package from the upstream Git repository."
}

if (-not (Test-Path $VenvPython)) {
    & $PyLauncher.Source -3.10 -m venv $VenvRoot
    if ($LASTEXITCODE -ne 0) { throw "Could not create the isolated Python 3.10 environment." }
}

& $VenvPython -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { throw "pip upgrade failed." }

$IndicF5SourceRevision = "13f7c4d627cc10111aea8fe9c0039462cacacdc7"
$IndicF5Source = "git+https://github.com/ai4bharat/IndicF5.git@" + $IndicF5SourceRevision
& $VenvPython -m pip install $IndicF5Source
if ($LASTEXITCODE -ne 0) { throw "Pinned IndicF5 package installation failed. Review the pip error before retrying." }

# Match the upstream requirements.txt compatibility bounds and keep hf CLI available.
& $VenvPython -m pip install "transformers<4.50" "numpy<=1.26.4" "huggingface_hub>=0.34,<1.0"
if ($LASTEXITCODE -ne 0) { throw "IndicF5 compatible dependency installation failed." }

& $VenvPython -m pip check
if ($LASTEXITCODE -ne 0) { throw "Python dependency conflicts remain; review pip check output before continuing." }

& $VenvPython -m pip install -e $ProjectRoot
if ($LASTEXITCODE -ne 0) { throw "CHITRA TTS prototype editable install failed." }

if (-not (Test-Path (Join-Path $VenvRoot "Scripts\hf.exe"))) {
    throw "The hf CLI executable is missing after installing huggingface_hub. Review the pip installation output."
}

& $VenvPython -c "import numpy, soundfile, torch, torchaudio, transformers; print('IndicF5 runtime imports: OK'); print('Python 3.10 x64'); print('torch', torch.__version__); print('torchaudio', torchaudio.__version__); print('transformers', transformers.__version__); print('CUDA available:', torch.cuda.is_available())"
if ($LASTEXITCODE -ne 0) { throw "One or more IndicF5 runtime imports failed." }

$FreezePath = Join-Path $VenvRoot "CHITRA-runtime-freeze.txt"
$FreezeOutput = & $VenvPython -m pip freeze
if ($LASTEXITCODE -ne 0) { throw "Could not capture the resolved local Python dependency versions." }
$FreezeOutput | Set-Content -LiteralPath $FreezePath -Encoding UTF8
if (-not (Test-Path -LiteralPath $FreezePath -PathType Leaf)) {
    throw "The local dependency freeze file was not created."
}

Write-Host ""
Write-Host "SETUP COMPLETE. Resolved packages recorded in the isolated environment. Model weights have NOT been downloaded yet."
Write-Host "Next: .\scripts\download_indicf5_model.ps1"
