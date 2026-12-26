# CHITRA Development Task Ownership

This register assigns bounded work before implementation to prevent overlapping agent edits. Update status and PR/commit references as the task progresses. Completed entries remain as history.

## Completed task register

| Task ID | Responsibility | Assigned owner | Branch | Status | Reserved implementation paths | Recorded |
|---|---|---|---|---|---|---|
| CHI-079 | Fail-closed validation of the pinned Coqui TTS 0.22.0 character tokenizer against all approved Hindi VITS text splits and fixed smoke sentences | Independent AI/ML development engineer (ChatGPT session, acting under owner authorization) | `fix/chi079-token-count-and-blank-guard-20261226` | DONE — PR #62 merged (`e0e7e0a`); CI #157 and post-merge #158 passed, 210 tests on Python 3.10 and 3.12 | `prototype/python/chitra_tts/tokenizer_validation.py`; `prototype/python/tests/test_tokenizer_validation.py`; integration in `prototype/python/scripts/train_hindi_female_vits.py`; this task's documentation/log entries | 2026-12-26 |
| CHI-080 | Improve Hindi speech normalization for INR currency, standalone leading-zero identifiers, extra decimal precision, padded time/date values and a single negative sign | Merged changes (PR #63 and PR #72) | `improve/hindi-number-and-currency-pronunciation`; `fix/negative-inr-decimal-sign-20261226` | DONE — PR #63 merged as `3faa751`; PR #72 merged as `66f3126`; CI #161 and post-merge #163 passed 216 tests on Python 3.10 and 3.12 | `prototype/python/chitra_tts/language/normalization.py`; `prototype/python/tests/test_language_frontend.py`; `docs/LANGUAGE_FRONTEND.md` | 2026-12-26 |
| CHI-080 | Fix duplicate negative marker for INR decimals beyond paise and record the change in project history | Independent AI/ML development engineer (ChatGPT session, acting under owner authorization) | `fix/inr-negative-sign-and-project-history-20261226` | SOURCE DONE — merged via PR #72 (`66f3126`); CI #161 passed 216 tests on Python 3.10 and 3.12. Documentation traceability is in PR #68. | `prototype/python/chitra_tts/language/normalization.py`; `prototype/python/tests/test_language_frontend.py`; frontend guide, plan, architecture, requirements and project-history records | 2026-12-26 |
| CHI-080 | Improve Hindi speech normalization for INR currency, standalone leading-zero identifiers, extra decimal precision and padded time/date values | Merged contributor change (PR #63) | `improve/hindi-number-and-currency-pronunciation` | DONE — PR #63 merged as `3faa751`; CI #159 and post-merge #160 passed 214 tests on Python 3.10 and 3.12 | `prototype/python/chitra_tts/language/normalization.py`; `prototype/python/tests/test_language_frontend.py`; `docs/LANGUAGE_FRONTEND.md` | 2026-12-26 |
| CHI-081 | Fix double-negative wording for extended-precision negative INR amounts | Merged source correction (PR #72) | `fix/negative-inr-decimal-sign-20261226` | DONE — PR #72 merged as `66f3126`; main CI #163 passed 216 tests on Python 3.10 and 3.12 | `prototype/python/chitra_tts/language/normalization.py`; `prototype/python/tests/test_language_frontend.py`; associated requirement and append-only history docs | 2026-12-26 |
| CHI-082 | Harden the private ASSET-007 R5 ZIP preflight: path safety, checksum/inventory, transcript/word alignment, WAV duration, independent rights, split readiness and aggregate-only report | Independent AI/ML development engineer (ChatGPT session, acting under owner authorization) | `fix/asset007-r5-preflight-current-main-20261226` | IN PROGRESS — baseline PR #77 merged and actual archive initially audited BLOCKED; stricter source/tests added; follow-up CI pending; hardened code not yet rerun on private ZIP | `prototype/python/chitra_tts/asset007_archive.py`; `prototype/python/tests/test_asset007_archive.py`; `docs/VOICE/PRIVATE_DATASET_PREPARATION.md`; requirements and audit logs | 2026-12-26 |
| CHI-081 | Fix duplicate negative marker for INR decimals beyond paise and record its audit trail | Independent AI/ML development engineer (ChatGPT session, acting under owner authorization) | `docs/chi081-inr-precision-audit-20261226` | SOURCE DONE — fix merged via PR #72 (`66f3126`); CI #161 passed 216 tests on Python 3.10 and 3.12. Documentation PR #75 open. | `prototype/python/chitra_tts/language/normalization.py`; `prototype/python/tests/test_language_frontend.py`; frontend guide, plan, architecture, requirements, registries, project tree and append-only logs | 2026-12-26 |

### CHI-079 scope and boundaries

- Prevent Coqui `TTSTokenizer` from silently discarding out-of-vocabulary (OOV) characters while preparing the approved Hindi VITS baseline.
- Validate train, validation and held-out test transcript text, plus the trainer's fixed evaluation prompts, through the actual configured tokenizer before model construction/training.
- Fail closed with split/line diagnostics and no transcript contents in logs; preserve the existing Devanagari-only normalizer and trainer interfaces.
- Use no pretrained weights, external model, network inference, new runtime dependency or private dataset access.
- This is tokenizer/code-path validation only. It does not authorize or perform corpus import, training, checkpoint creation or speech synthesis.
- Do not modify files reserved by other active PRs: package metadata/CI (#41), inference request preparation (#39/#36), status-only deployment (#38), or current documentation lifecycle work (#43). Shared append-only logs should receive a separate clearly delimited entry.

No active implementation task remains in this register. Real Coqui/corpus validation, model training and real speech inference remain owner-environment gates.

## Ownership rules

1. Reserve paths before implementation; inspect current main and active PR file lists before extending this task.
2. One task owner may edit the reserved implementation paths until completion or explicit release.
3. Do not overwrite another active task's files or reassign an active task without recording the handoff.
4. Update this register with the final PR, commit, tests and status; never claim neural training or real speech from tokenizer tests.
