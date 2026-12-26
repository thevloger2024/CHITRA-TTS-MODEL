# Dependency and Toolchain Registry

| Component | Snapshot / constraint | Purpose | Approval state |
|---|---|---|---|
| Python | 3.10 x64 for the first upstream IndicF5 Windows path | Isolated desktop prototype | Candidate requirement; installation on owner PC not verified |
| IndicF5 source | ai4bharat/IndicF5 at source commit 13f7c4d627cc10111aea8fe9c0039462cacacdc7 | Model implementation | Pinned in setup helper; verify source before installation |
| IndicF5 model weights | ai4bharat/IndicF5 revision fb652a96e508091045890dae5bb99fe511facbcf | Local inference weights | Not downloaded in this work session or bundled in Git |
| Transformers | Upstream compatibility bound recorded as <4.50 | Model loader | Recheck exact resolved version and security advisories before installation |
| NumPy | Upstream compatibility bound recorded as <=1.26.4 | Audio/tensor processing | Recheck exact resolved version |
| Hugging Face Hub CLI | Recorded bound >=0.34,<1.0 | One-time artifact acquisition | Setup-only; never used for hosted inference |
| PyTorch / torchaudio / SoundFile | Required by the prototype/model dependency chain | Local inference and audio | Exact resolved versions and checksums not yet recorded |
| Python standard library | wave, array, math, dataclasses | Local PCM WAV diagnostics | No additional package introduced |
| GitHub Actions | Python compile + unittest matrix | Dependency-free source contract tests | Latest merged main run 51912714183 PASS: 33 tests per Python 3.10 and 3.12 job; new audio diagnostics tests are pending in this branch |

Indic-Speak requires a different modern Transformers stack and multi-GB weights, but is not selected because its current model card explicitly says it does not support voice cloning. No dependency for it is being added.

Keep setup isolated from existing machine Python. Do not upgrade/delete unrelated global Python installations. Before release, record the complete resolved dependency lock/SBOM and verify model-code compatibility.
