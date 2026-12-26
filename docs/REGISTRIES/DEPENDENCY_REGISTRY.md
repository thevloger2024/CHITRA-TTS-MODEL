# Dependency and Toolchain Registry

## Active dependencies and tools

| Component | Constraint / purpose | Approval state |
|---|---|---|
| Python | >=3.10 for dependency-free contracts, utilities and tests | Active; CI matrix runs Python 3.10 and 3.12 |
| Python standard library | dataclasses, typing, hashlib, json, pathlib, wave, array, tempfile, unittest | Active; no model runtime required |
| FFmpeg | Optional local reference-audio conversion to mono 24 kHz PCM WAV | Utility only; user-managed local install |
| FFprobe | Optional local reference-source metadata/duration checks | Utility only; user-managed local install |
| GitHub Actions | Python compile + dependency-free unit-test matrix | Active; current removal batch requires CI verification |

## Retired candidate-specific dependencies

The previous IndicF5 integration used a model-specific stack including Transformers, NumPy, PyTorch, torchaudio, SoundFile and Hugging Face Hub CLI. That setup/download workflow and its code were removed from active CHITRA source by DEC-011. These packages are not active CHITRA dependencies and must not be added back as incidental requirements.

No network model fetcher, Gemini API, hosted TTS, Firebase, analytics or cloud-inference dependency is permitted in the app runtime.

## Android dependencies — planned, not selected

| Component | Intended purpose | Approval state |
|---|---|---|
| Kotlin + Android Gradle Plugin | Native Android source/build | PLANNED; pin compatible stable versions during implementation |
| Jetpack Compose | Native UI with mandatory Liquid Glass presentation | PLANNED |
| ONNX Runtime Mobile | Candidate local inference runtime only if a future complete model exports correctly | NOT SELECTED |
| LiteRT | Alternative local inference runtime candidate | NOT SELECTED |
| ExecuTorch | Alternative local inference runtime candidate | NOT SELECTED |
| Android AudioTrack / Media3 | Local playback and lifecycle-safe audio | PLANNED; choose the smallest suitable component |
| Android Storage Access Framework | Explicit local reference import/export | PLANNED |

Do not add all candidate Android runtimes by default. Select one only after a future model is approved and complete graph compatibility is demonstrated.

## Language frontend dependencies added 2026-12-26

| Component | Snapshot / constraint | Purpose | Approval state |
|---|---|---|---|
| Python standard library: unicodedata, re, dataclasses, typing | No added package; Python 3.10+ | Unicode NFC, script routing, locale-aware text expansion, sentence segmentation and lightweight frontend contracts | IMPLEMENTED in prototype; CI verification pending |
| CHITRA language frontend | prototype/python/chitra_tts/language | Hindi Devanagari starter G2P, explicit English IPA lexicon, custom local lexicon registration | IMPLEMENTED as partial M5; native-language review and broader coverage pending |

No cloud language API, hosted pronunciation endpoint, online dictionary or runtime download is permitted or required.

## Additional language frontend packs — 2026-12-26

| Component | Runtime dependency | Scope | State |
|---|---|---|---|
| Romanized Hindi converter | Python standard library only | Common spelling lexicon + longest-match fallback, preserving ambiguous tokens | IMPLEMENTED; CI pending |
| Hindi lexicon-first G2P | Python standard library only | Common schwa/conjunct/nukta/nasal overrides + conservative final-schwa rule | PARTIAL; native-speaker review pending |
| Marathi starter pack | Python standard library only | Shared Devanagari IPA map + small Marathi lexicon | PARTIAL; locale-specific G2P pending |
| Bengali starter pack | Python standard library only | Bengali grapheme-to-IPA inventory | PARTIAL; lexical/dialect rules pending |
| Tamil starter pack | Python standard library only | Tamil grapheme-to-IPA inventory | PARTIAL; context-sensitive allophones pending |

No external transliteration/G2P API or runtime model was added. AI4Bharat IndicXlit is documented as external research only, not a CHITRA dependency.

## Language frontend v2 CI verification — 2026-12-26

- Python standard-library-only language frontend: TESTED on Python 3.10 and 3.12, GitHub Actions run #42 (70/70 unit tests each, compileall PASS).
- This evidence verifies code behavior only; native language quality, held-out accuracy and speech-synthesis integration remain unverified.
- No hosted transliteration/G2P service, external package, runtime model or model download is used.
