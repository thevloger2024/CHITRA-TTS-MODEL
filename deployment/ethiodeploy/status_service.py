"""Privacy-preserving status-only HTTP service for EthioDeploy.

This service deliberately does not accept text/audio or perform TTS inference.
CHITRA speech generation remains local/offline on an owner-controlled device.
"""
from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit


def status_payload() -> dict[str, object]:
    """Return public, non-sensitive service and model-readiness metadata."""
    return {
        "project": "MARK 39 - CHITRA TTS MODEL",
        "service": "chitra-status-only",
        "service_status": "operational",
        "service_mode": "status-only",
        "product_language": "hi-IN",
        "input_script": "Devanagari",
        "inference_policy": "local/offline only",
        "synthesis_available": False,
        "voice_status": "blocked",
        "blocker": (
            "This hosted service is not an inference runtime. "
            "A permission-cleared ASSET-007 model pack must be loaded locally "
            "on an owner-controlled device before speech generation is available."
        ),
        "accepts_text_or_audio": False,
        "stores_user_content": False,
    }


class ChitraStatusHandler(BaseHTTPRequestHandler):
    """Expose only health/status GET and HEAD routes; reject all write methods."""

    server_version = "CHITRA-Status"
    sys_version = ""

    def _send_json(
        self,
        status_code: int,
        payload: dict[str, object],
        *,
        include_body: bool = True,
        allow: str | None = None,
    ) -> None:
        body = json.dumps(
            payload, ensure_ascii=False, separators=(",", ":")
        ).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Pragma", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Connection", "close")
        if allow:
            self.send_header("Allow", allow)
        self.end_headers()
        self.close_connection = True
        if include_body:
            self.wfile.write(body)

    def _route(self, *, include_body: bool) -> None:
        path = urlsplit(self.path).path
        if path == "/healthz":
            self._send_json(
                200,
                {"status": "ok", "service": "chitra-status-only"},
                include_body=include_body,
            )
            return
        if path == "/v1/status":
            self._send_json(
                200, status_payload(), include_body=include_body
            )
            return
        self._send_json(
            404,
            {"error": "not_found", "service_mode": "status-only"},
            include_body=include_body,
        )

    def do_GET(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler API
        self._route(include_body=True)

    def do_HEAD(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler API
        self._route(include_body=False)

    def _reject_write(self) -> None:
        self._send_json(
            405,
            {
                "error": "method_not_allowed",
                "service_mode": "status-only",
                "detail": "This service does not accept text, audio or write requests.",
            },
            allow="GET, HEAD",
        )

    do_POST = _reject_write
    do_PUT = _reject_write
    do_PATCH = _reject_write
    do_DELETE = _reject_write
    do_OPTIONS = _reject_write

    def log_message(self, format: str, *args: object) -> None:
        # Do not log client addresses, request targets, query strings or bodies.
        return


def build_server(port: int | None = None) -> ThreadingHTTPServer:
    """Build the HTTP server, binding to the platform-provided port."""
    if port is None:
        raw_port = os.environ.get("PORT", "8000")
        try:
            port = int(raw_port)
        except (TypeError, ValueError) as exc:
            raise ValueError("PORT must be an integer between 1 and 65535.") from exc
    if isinstance(port, bool) or not isinstance(port, int) or not 1 <= port <= 65535:
        raise ValueError("PORT must be an integer between 1 and 65535.")
    server = ThreadingHTTPServer(("0.0.0.0", port), ChitraStatusHandler)
    server.daemon_threads = True
    return server


def main() -> None:
    """Start the status-only service on 0.0.0.0:$PORT."""
    server = build_server()
    try:
        server.serve_forever(poll_interval=0.5)
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
