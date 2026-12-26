# Security and Privacy Policy

## Private voice material
Never commit or upload the original ASSET-007 recording, decrypted/converted audio, exact private transcript, speaker embeddings, generated private speech samples, encrypted reference payloads or unlock keys. The public repository may contain only non-secret status, technical metadata and checksums explicitly approved for publication.

## Model artifacts and code
Download model code and weights only from the official, pinned upstream source after reviewing the exact revision, code, licence, access conditions and dependency chain. Do not run unreviewed remote model code. Record hashes and provenance. Do not put downloaded weights or runtime binaries into Git.

## Network boundary
The inference path must work with networking disabled. No hosted TTS, analytics, telemetry, remote logging or silent online fallback is permitted. Any network use for one-time artifact acquisition must be explicit, documented and separate from inference.

## Backend behavior
Reject missing, corrupt, mismatched or unapproved model/reference assets. Fail closed on rights or voice-identity mismatch. Never substitute system TTS or another speaker.

## Reporting
Do not include private voice material, tokens, keys, personal transcripts or generated speech in public issues. Report security defects through the repository owner's private channel.
