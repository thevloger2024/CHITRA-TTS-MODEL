# CHITRA Development Task Ownership

This register assigns bounded work before implementation to prevent overlapping agent edits. Update status and PR/commit references as the task progresses. Completed entries remain as history.

## Active task

| Task ID | Responsibility | Assigned owner | Branch | Status | Reserved implementation paths | Recorded |
|---|---|---|---|---|---|---|
| CHI-079 | Fail-closed validation of the pinned Coqui TTS 0.22.0 character tokenizer against all approved Hindi VITS text splits and fixed smoke sentences | Independent AI/ML development engineer (ChatGPT session, acting under owner authorization) | `feat/chi079-tokenizer-preflight-final-20261226` | READY FOR PR | `prototype/python/chitra_tts/tokenizer_validation.py`; `prototype/python/tests/test_tokenizer_validation.py`; integration in `prototype/python/scripts/train_hindi_female_vits.py`; this task's documentation/log entries | 2026-12-26 |

### CHI-079 scope and boundaries

- Prevent Coqui `TTSTokenizer` from silently discarding out-of-vocabulary (OOV) characters while preparing the approved Hindi VITS baseline.
- Validate train, validation and held-out test transcript text, plus the trainer's fixed evaluation prompts, through the actual configured tokenizer before model construction/training.
- Fail closed with split/line diagnostics and no transcript contents in logs; preserve the existing Devanagari-only normalizer and trainer interfaces.
- Use no pretrained weights, external model, network inference, new runtime dependency or private dataset access.
- This is tokenizer/code-path validation only. It does not authorize or perform corpus import, training, checkpoint creation or speech synthesis.
- Do not modify files reserved by other active PRs: package metadata/CI (#41), inference request preparation (#39/#36), status-only deployment (#38), or current documentation lifecycle work (#43). Shared append-only logs should receive a separate clearly delimited entry.

## Ownership rules

1. Reserve paths before implementation; inspect current main and active PR file lists before extending this task.
2. One task owner may edit the reserved implementation paths until completion or explicit release.
3. Do not overwrite another active task's files or reassign an active task without recording the handoff.
4. Update this register with the final PR, commit, tests and status; never claim neural training or real speech from tokenizer tests.


## CHI-079 implementation handoff — 2026-12-26

- Verified the current `main` base at `c368c42ba5c673c71ca8afce75a2678d1a22056d` and compared the later tokenizer source branch against it.
- The old closed PR #56 merged an earlier snapshot; its later tokenizer source commits were still five commits ahead of main and therefore needed a fresh review PR.
- The verified source branch is `feat/chi079-tokenizer-preflight-final-20261226`, based on `feat/tokenizer-oov-preflight-current-20261226` and synchronized to the current main base.
- Reserved implementation paths are complete in this branch: tokenizer validator, VITS training integration and fake-Coqui regression tests. Documentation and CI are being finalized in the fresh PR.
- No Rasa import, Coqui/PyTorch training run, checkpoint or real speech generation was performed.
