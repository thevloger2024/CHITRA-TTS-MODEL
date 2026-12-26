# CHITRA Local VITS Backend

Date: 2026-12-26  
Project: MARK 39 — CHITRA TTS MODEL  
State: **Adapter implemented; real model execution blocked pending an approved ASSET-007 pack**

## Scope

The Python package now includes a local Coqui TTS 0.22.0 VITS adapter behind the existing InferenceEngine. The adapter loads a supplied local checkpoint and config only. It does not select a hosted service, download a model or substitute another speaker.

The accepted model pack must be:
- VITS, trained from random initialization under the approved CHITRA recipe;
- Hindi only (hi-IN);
- Devanagari character input with use_phonemes=false;
- target voice identity ASSET-007;
- Coqui TTS runtime 0.22.0;
- mono PCM-16 WAV at the sample rate declared in the VITS config.

CHITRA's IPA/G2P output is diagnostic metadata. It is not the conditioning input to this character-based VITS recipe.

## Private model-pack layout

Keep this folder outside Git and under owner-controlled private storage:

~~~text
ASSET-007-vits/
├── config.json
├── best_model.pth
├── voice-permission.json
├── model-metadata.json
└── model-manifest.json
~~~

The config and checkpoint must come from a separately authorized ASSET-007 training/adaptation run. The gated Rasa female-neutral baseline is a different speaker and is not accepted as ASSET-007.

## Permission declaration

Copy prototype/python/templates/voice-permission.template.json into the private model folder as voice-permission.json:

~~~json
{
  "schema_version": 1,
  "voice_asset_id": "ASSET-007",
  "owner_attested": false,
  "training_use_authorized": false,
  "inference_use_authorized": false,
  "evidence_sha256": ""
}
~~~

Set the three permission flags to true only after the specific ASSET-007 source recording's provenance and training/inference permissions are evidenced. The SHA-256 value references private permission evidence; the evidence itself must not be committed. A software flag cannot independently prove consent or legal rights.

## Create the local manifest

After an approved ASSET-007 checkpoint exists and the permission declaration is complete, run:

~~~powershell
python scripts/create_local_vits_model_pack.py --model-dir "D:\private\chitra\ASSET-007-vits" --revision "asset007-vits-r1"
~~~

The script does not download, copy or upload model files. It checks the VITS character-input config and writes metadata plus SHA-256/size entries for the config, checkpoint, permission declaration and metadata.

## Runtime API

~~~python
from pathlib import Path
from chitra_tts import InferenceEngine, InferenceRequest
from chitra_tts.backends import CoquiVitsBackend

backend = CoquiVitsBackend(Path(r"D:\private\chitra\ASSET-007-vits"), device="cpu")
engine = InferenceEngine(backend)
engine.load()
result = engine.generate(InferenceRequest("नमस्ते। आज हम हिन्दी में बात करेंगे।"))
Path("output.wav").write_bytes(result.audio.data)
engine.close()
~~~

The optional runtime is pinned to Coqui TTS 0.22.0. Use an isolated compatible Python environment (documented for Python 3.10/3.11) and install a matching PyTorch/TorchAudio build locally. CUDA is opt-in; requesting it does not silently fall back to CPU.

## Supported and unsupported controls

- Speech rate uses VITS duration scaling.
- Comma/clause and sentence pauses are inserted as digital silence from the prosody plan.
- Pitch shift is rejected; no pitch-conditioned VITS training or DSP pitch shift is implemented.
- Non-neutral emotion is rejected; the initial approved recipe is neutral.
- Breathing markers are rejected; the backend does not fabricate breaths.
- This adapter does not implement streaming; no complete-WAV fallback is used for stream requests.

## Verification and blocker status

| Gate | State |
|---|---|
| Local provider implementation and lazy loader | Implemented |
| Hindi-only / ASSET-007 / VITS / runtime metadata gates | Implemented |
| Local permission and checksum validation | Implemented; contract tests added |
| Real Coqui package and trained checkpoint execution | Not verified; no target model supplied |
| ASSET-007 checkpoint and permission evidence | Not supplied; blocked |
| Natural voice, pronunciation and target-speaker similarity | Not tested; no target-speaker model/sample |
| Training readiness | Blocked; current private pilot is four segments / 34.29 seconds with unverified transcript drafts from one session |

Backend software is not a trained model. The system must continue to return unavailable until a complete, permitted ASSET-007 pack is installed locally and successfully loaded.


## Explicit limitations and verification boundary

The adapter's contract tests use a generated in-memory waveform and test-only files. They verify orchestration, manifest rejection and PCM WAV packaging; they do **not** execute the Coqui runtime or prove the trained voice sounds natural or matches ASSET-007. Real inference remains blocked until the owner supplies a complete ASSET-007 model pack and local Coqui TTS 0.22.0/PyTorch environment.

The VITS adapter uses Coqui's documented model duration scale for speed control and rejects pitch shift, non-neutral emotion and breathing markers rather than silently claiming those controls work.
## CI verification update — 2026-12-26

GitHub Actions run #88 compiled the package and tests on Python 3.10 and 3.12. All 9 tests in test_local_vits_backend.py passed in both matrix jobs, using a test-only fake synthesizer. The full suite ran 149 tests; 147 passed and two Rasa dataset-validator assertions failed on case-sensitive error-message wording. Overall CI is therefore FAIL pending that separate validation-message/test fix. This run does not import Coqui TTS, load real checkpoint weights or demonstrate natural speech.


## Command-line use

A convenience CLI is available at prototype/python/scripts/synthesize_hindi.py. Once the local pack and runtime have been prepared:

~~~powershell
python scripts/synthesize_hindi.py --model-dir "D:\private\chitra\ASSET-007-vits" --text-file "D:\private\chitra\input-hi.txt" --output "D:\private\chitra\output.wav" --device cpu --rate 1.0
~~~

Use --text for short direct input or --text-file for a UTF-8 transcript. Output is exclusive-create: an existing file is never overwritten. Only local model files are loaded; absent permissions, weights or runtime cause an error.


## Inference contract clarification — 2026-12-26

InferenceEngine and VoiceKit now share one canonical Hindi preparation call: input is normalized and phonemized once, then represented as `PreparedHindiRequest` for the backend. The optional generic stream contracts use the same prepared type. This Coqui VITS adapter remains complete-WAV only and defines no `stream()` or `astream()`; its reported streaming capabilities remain false, and low-latency stream requests fail closed. No real model pack or speech run was available for this source change.
