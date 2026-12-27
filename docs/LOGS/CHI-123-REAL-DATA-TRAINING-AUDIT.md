# CHI-123 — Owner-provided Colab training execution audit

Date: 2026-12-27
Contributor: C3 — ChatGPT repository coordinator
Audited main baseline: 147544fd86b4da52f9210577a1c13657f4b85a16
Coordination record: GitHub issue #92

## Purpose and evidence boundary

This record reconciles the owner-provided, read-only Colab audit with the current repository source and CI state. The notebook output was supplied by the repository owner in the conversation. C3 did not access the owner's Google Drive, start or resume training, modify the Colab runtime, or copy any private artifact into Git.

All dataset files, WAVs, manifests, metrics, acoustic statistics, checkpoints, optimizer states and model weights remain in the owner's Google Drive runtime directory. This public repository contains documentation only for this audit.

## Data and acoustic-statistics evidence

- The CHI-122 loader previously reported 10,694 training manifest entries and 559 validation entries; the live acoustic-statistics command completed successfully for 10,694 training utterances.
- The verified acoustic_stats.json reports 5,466,850 frames, 22,050 Hz, 80 mel channels, split=train_only, and 80 mean plus 80 scale channels.
- The recorded split value indicates the acoustic statistics were computed from training data only. It does not by itself establish model quality or validation performance.

## Checkpoint integrity and payload

Private runtime location: /content/drive/MyDrive/chitra_training/run_01/checkpoints/step-0000500.pt

- Only one checkpoint file was present: step-0000500.pt, reported as 50.16 MiB.
- Checkpoint step: 500; epoch: 0; seed: 20261227; learning rate: 0.0002.
- SHA-256: 5320eb56d14a9b58d8478fe2e97424886bd3215e2d8c56c9ffa02c3948980d28.
- The computed SHA-256 matched the sidecar metadata; file size matched the recorded metadata size.
- A safe CPU load using torch.load(..., weights_only=True) passed.
- The checkpoint contains the text encoder, posterior encoder, flow, duration predictor, stochastic-duration module, vocoder and discriminator module states, plus both generator and discriminator optimizer states.
- The checkpoint metadata does not record batch_size. The owner-provided audit explicitly reported batch_size_recorded=NOT STORED.

## Training progress and runtime state

The metrics file contains train_step records every 25 steps through step 675. The latest observed record is:

| Metric | Step 500 | Step 675 |
|---|---:|---:|
| gen_total | 8.269138 | 8.324892 |
| disc_loss | 1.320312 | 1.328125 |
| kl_loss | 0.261821 | 0.226245 |
| mel_l1_loss | 0.355183 | 0.348392 |

These are logged optimization metrics only. They fluctuate and do not establish naturalness, pronunciation accuracy, speaker identity, perceptual quality or validation generalization.

At audit time, the process-status section was empty. The GPU report showed a Tesla T4 with 15,360 MiB total memory, 3 MiB used and 0% utilization. Therefore no training process was active at the time of this audit. This is a point-in-time observation, not a claim about earlier or later runtime state.

Only the step-500 checkpoint file existed. Metrics through step 675 do not contain model or optimizer weights. The 175 training steps after step 500 are therefore not represented in the saved checkpoint.

## Exact-resume limitation verified in current source

On the audited main source, ChitraTrainer.save_checkpoint() serializes model configuration, epoch, seed and learning rate, together with model modules and generator/discriminator optimizer states. It does not save the current batch index/cursor, batch size, or Python/PyTorch RNG states.

ChitraTrainer.resume_from() restores module and optimizer states plus step and epoch. ChitraTrainer.fit() then creates a new torch.Generator from the configured seed and iterates the epoch's batches from the beginning. As a result, the current resume implementation cannot continue exactly after the last logged step 675. Resuming the step-500 checkpoint re-enters the saved epoch from its beginning and can replay batches already seen; it cannot reconstruct the missing 175 steps.

Do not describe this as exact resume. Before continuing the same run, a separately claimed source/test task should add and test resumable batch-position and deterministic RNG/sampler state, preserve the effective training configuration including batch size, and cover interruption/resume equivalence. Until that change passes tests, the step-500 checkpoint is an integrity-verified recovery point, not an exact step-675 continuation point.

## GitHub CI state at the audited main commit

- CHITRA Python contract tests, run #305: PASS on Python 3.10 and 3.12.
- CHITRA neural component tests, run #34: PASS on Python 3.11 and 3.12.
- CHITRA full custom model and trainer tests, run #8: FAIL on Python 3.11 and 3.12. The failing test is test_synthetic_smoke_cli_runs_end_to_end at test_chitra_full_model_and_trainer.py:260. It parses all stdout as one JSON document, but the trainer now emits JSON train_step progress lines before the final JSON payload; json.loads raises JSONDecodeError: Extra data (line 2).

The full-model CI failure is a CLI stdout/JSON contract mismatch. It is not evidence that the private Colab training run failed. The test/CLI output contract must be reconciled in a separate scoped task; this CHI-123 change does not modify trainer code or tests.

## Model, voice and release boundary

- This is evidence of an experimental, from-scratch CHITRA training run using the Rasa Hindi female-neutral baseline subset and a private step-500 checkpoint. The Rasa baseline speaker is not ASSET-007.
- The experimental checkpoint is not an approved ASSET-007 model pack, not a completed training run, and not proof of synthesis readiness.
- No generated WAV, inference run, held-out listening review, pronunciation/quality assessment, speaker-similarity assessment, production runtime or Android inference was included in this audit.
- No private dataset content, transcript, WAV, manifest, checkpoint, weight, optimizer state, credential or token was committed to Git.

## Next actions

1. Keep the existing Drive checkpoint, sidecar, acoustic_stats.json and metrics.jsonl intact. Do not delete or overwrite them.
2. Before another long training run, create a separately claimed implementation/test task for exact resume semantics and checkpoint configuration/state coverage. Do not reuse the old resume command as an exact continuation.
3. Resolve the synthetic CLI stdout/JSON CI failure in a separate scoped task; do not mix that code change into this documentation-only PR.
4. After a safe training continuation/completion, run the model's synthesis path, save a local-only WAV, perform a held-out Hindi evaluation and a human listening review. Report the Rasa baseline separately from ASSET-007.
5. Keep all training artifacts and private data outside this repository and publish no model weights until the applicable owner, privacy, licence and release gates pass.

## CHI-123 change boundary

This task updates documentation, coordination and status records only. No Python source, tests, workflows, model code, data, audio or model artifacts are changed. The C2-reserved flow/objective and variable-length batching paths, C1-owned CHI-105 paths, and all other MARK repositories remain untouched.
