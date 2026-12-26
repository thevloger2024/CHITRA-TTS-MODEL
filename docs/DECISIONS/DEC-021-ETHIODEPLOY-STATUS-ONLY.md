# DEC-021 — EthioDeploy status-only control surface

**Date:** 2026-12-26  
**Project:** MARK 39 — CHITRA TTS MODEL  
**Status:** APPROVED FOR STATUS-ONLY IMPLEMENTATION

## Context

The owner's Windows computer reports Intel UHD Graphics and no detected NVIDIA GPU. Azure account creation is blocked by card verification. EthioDeploy offers a no-card Free plan for small Python web services, but its published free container resources are not suitable for a neural VITS model. More importantly, CHITRA's product contract prohibits hosted speech generation and requires local/offline inference.

## Decision

EthioDeploy may be used only for a minimal, public, status-only service. It is not a TTS backend and must not become a cloud inference or user-content service.

The allowed surface is limited to:
- `GET /healthz` — process health only.
- `GET /v1/status` and the equivalent `HEAD` checks — non-sensitive project scope and readiness metadata.

The service must:
- Always report `synthesis_available: false` and voice status as blocked.
- Reject write methods and expose no synthesis, streaming, upload, transcript or audio routes.
- Never read, persist, echo or log request bodies, client addresses or request targets.
- Have no model weights, ASSET-007 recordings, transcripts, embeddings, database, file uploads, secrets or third-party TTS dependency.
- Use only the Python standard library.

Actual speech generation remains an owner-controlled local/offline operation, and only after the permitted ASSET-007 model pack and its local runtime are valid. This decision does not approve a new model candidate, hosted TTS, cloud inference, voice-data transfer, or any change to MARK 38 VAANI S2S.

## Deployment boundary

The repository can prepare the source and instructions. The owner must personally sign in to EthioDeploy, authorize the GitHub App for this repository, and create the project. Do not request or store account passwords, OTPs or tokens in chat. A code PR or local test pass is not proof of a live hosted deployment.

## Verification

The status service is accepted only for a passed local test suite covering health/status responses, fail-closed model status, missing synthesis routes, rejected write methods, non-echo behavior, HEAD responses and port validation. Hosted deployment verification is a separate later evidence item.
