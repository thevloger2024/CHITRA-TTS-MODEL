# CHITRA on EthioDeploy — status-only service

**Project:** MARK 39 — CHITRA TTS MODEL  
**Service mode:** status-only; not a TTS inference service.

## Why this service is limited

CHITRA's speech-generation contract is local/offline only. This deployment is a small public health/status surface; it does not receive Hindi text, audio, transcripts, voice references or model files. It does not contain Coqui, PyTorch, VITS or any voice checkpoint.

The service always reports `synthesis_available: false`. It has no `/synthesize` route and no environment switch that can turn hosted speech generation on. Actual speech generation remains blocked until a permitted ASSET-007 model pack is loaded and validated on an owner-controlled local device.

## Routes

| Method | Path | Purpose |
|---|---|---|
| GET / HEAD | `/healthz` | Service-process health only |
| GET / HEAD | `/v1/status` | Project scope and honest synthesis-readiness status |
| Other paths | — | 404 |
| POST / PUT / PATCH / DELETE / OPTIONS | — | 405; request body is not read or stored |

Responses use `Cache-Control: no-store`. Request targets, client addresses and bodies are not written to application logs. No database, cookie, API key, upload area or user-content storage is used.

## Deploy through EthioDeploy

1. Merge the reviewed CHITRA deployment PR to `main`.
2. Sign in to EthioDeploy using the GitHub account that owns the CHITRA repository.
3. Install/authorize the EthioDeploy GitHub App for **only** `thevloger2024/CHITRA-TTS-MODEL`.
4. Create one project from that repository and use the `main` branch.
5. The repository-root `main.py` is the Python entry point. It uses only the Python standard library, binds to `0.0.0.0` and reads the platform-provided `PORT`; no Dockerfile, database, secret or environment variable is required.
6. After the deployment health check succeeds, visit `/healthz` and `/v1/status` on the project URL.

EthioDeploy's Python guide documents automatic `main.py` detection, the `0.0.0.0:$PORT` binding requirement and deploy-on-push behavior. Its Free plan currently includes one project, 256 MB RAM and 0.5 CPU; web apps sleep after 30 minutes idle and wake on the next request. Those resources are for this tiny status service only, not neural speech inference.

## Deployment handoff

Repository changes can be prepared in Git, but connecting the owner's EthioDeploy account, installing its GitHub App and creating the project require the owner to sign in and authorize those actions. Do not share passwords, one-time codes or account tokens in chat.

## Verification boundary

Local unit tests verify HTTP status routes, response headers, fail-closed status, and rejection of write/synthesis requests. They do not prove that an EthioDeploy account has been connected or that a hosted deployment is live. The service is not a backend for generating or streaming audio.
