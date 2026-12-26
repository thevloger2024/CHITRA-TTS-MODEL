# Dependency and Toolchain Registry

| Component | Snapshot / constraint | Purpose | Approval state |
|---|---|---|---|
| Python | 3.10 x64 for the first upstream IndicF5 Windows path | Isolated desktop prototype | Setup preflight checks version and architecture; owner-PC execution not yet verified |
| IndicF5 source | ai4bharat/IndicF5 at source commit 13f7c4d627cc10111aea8fe9c0039462cacacdc7 | Model implementation | Pinned in setup helper; install not yet verified on the owner PC |
| IndicF5 model weights | ai4bharat/IndicF5 revision fb652a96e508091045890dae5bb99fe511facbcf | Local inference weights | Expected weight size 1,402,789,408 bytes; actual download remains pending |
| Model integrity | Python standard library hashlib/json; local `CHITRA-MODEL-MANIFEST.json` | Verify config, custom model code and weights before inference | Implemented; writes local hashes after pinned download; hash verification is in the backend load path |
| Transformers | Upstream compatibility bound <4.50 | Model loader | Resolved version captured by local environment freeze after setup |
| NumPy | Upstream compatibility bound <=1.26.4 | Audio/tensor processing | Resolved version captured by local environment freeze after setup |
| Hugging Face Hub CLI | >=0.34,<1.0 | One-time artifact acquisition | Setup/download only; never used for hosted inference; gated access may require local user acceptance |
| PyTorch / torchaudio / SoundFile | Required by the prototype/model dependency chain | Local inference and audio | Versions captured by local environment freeze; owner-PC import check pending |
| FFmpeg / FFprobe | Windows command-line tools on PATH | Private source clip probing and conversion | Root setup preflight checks both commands |
| Git for Windows | Git command available on PATH | Pinned upstream package install | Root setup preflight checks Git |
| Python standard library | wave, array, math, dataclasses, hashlib, json | Local PCM diagnostics, reference fingerprinting and model manifest verification | No extra runtime package introduced |
| GitHub Actions | Python compile + unittest matrix | Dependency-free source contract tests | Existing merged main baseline 44 tests per Python 3.10/3.12; reference/model integrity branch adds focused tests pending CI |

Indic-Speak requires a different modern Transformers stack and multi-GB weights, but is not selected because its current model card explicitly says it does not support voice cloning. No dependency for it is being added.

Keep setup isolated from existing machine Python. Do not upgrade/delete unrelated global Python installations. The setup script records `pip freeze` inside the ignored virtual environment; it does not upload environment data. Before release, review the resolved dependency freeze/SBOM and model-code compatibility.

## Android dependencies — planned, not yet selected
| Component | Intended purpose | Approval state |
|---|---|---|
| Kotlin + Android Gradle Plugin | Native Android source/build | PLANNED; pin compatible stable versions during implementation |
| Jetpack Compose | Native UI with mandatory Liquid Glass presentation | PLANNED |
| ONNX Runtime Mobile | Candidate local inference runtime, only if the complete pinned model exports correctly | NOT SELECTED / NOT VERIFIED |
| LiteRT | Alternative local inference runtime candidate | NOT SELECTED / NOT VERIFIED |
| ExecuTorch | Alternative local inference runtime candidate | NOT SELECTED / NOT VERIFIED |
| Android AudioTrack / Media3 | Local playback and lifecycle-safe audio | PLANNED; choose the smallest suitable component |
| Android Storage Access Framework | Explicit local reference/model-pack import and export | PLANNED |

No online model fetcher, Gemini API, hosted TTS, Firebase or analytics dependency is permitted in the app runtime. Do not add all candidate runtimes by default; select one only after complete graph compatibility is demonstrated.
