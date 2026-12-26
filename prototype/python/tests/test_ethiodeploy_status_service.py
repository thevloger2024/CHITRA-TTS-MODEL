"""Tests for the public status-only deployment surface."""
from __future__ import annotations

import http.client
import json
import sys
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from deployment.ethiodeploy.status_service import (  # noqa: E402
    ChitraStatusHandler,
    build_server,
)


class EthioDeployStatusServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = ThreadingHTTPServer(
            ("127.0.0.1", 0), ChitraStatusHandler
        )
        cls.server.daemon_threads = True
        cls.thread = threading.Thread(
            target=cls.server.serve_forever, daemon=True
        )
        cls.thread.start()
        cls.port = cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def request(self, method: str, path: str, body: bytes | None = None):
        connection = http.client.HTTPConnection(
            "127.0.0.1", self.port, timeout=2
        )
        try:
            headers = {"Connection": "close"}
            if body is not None:
                headers["Content-Type"] = "application/json"
            connection.request(method, path, body=body, headers=headers)
            response = connection.getresponse()
            return response.status, response.getheaders(), response.read()
        finally:
            connection.close()

    def test_health_route_reports_service_health_only(self) -> None:
        status, headers, body = self.request("GET", "/healthz")
        self.assertEqual(status, 200)
        self.assertIn("no-store", dict(headers).get("Cache-Control", ""))
        self.assertEqual(
            json.loads(body),
            {"status": "ok", "service": "chitra-status-only"},
        )

    def test_status_route_is_explicitly_not_synthesis_ready(self) -> None:
        status, _, body = self.request("GET", "/v1/status")
        payload = json.loads(body)
        self.assertEqual(status, 200)
        self.assertEqual(payload["service_mode"], "status-only")
        self.assertEqual(payload["product_language"], "hi-IN")
        self.assertFalse(payload["synthesis_available"])
        self.assertFalse(payload["accepts_text_or_audio"])
        self.assertFalse(payload["stores_user_content"])
        self.assertEqual(payload["voice_status"], "blocked")

    def test_no_synthesis_route_exists(self) -> None:
        status, _, body = self.request("GET", "/v1/synthesize")
        self.assertEqual(status, 404)
        self.assertEqual(json.loads(body)["error"], "not_found")

    def test_write_request_is_rejected_without_echoing_body(self) -> None:
        secret_text = "यह निजी पाठ है"
        status, headers, body = self.request(
            "POST",
            "/v1/synthesize",
            json.dumps({"text": secret_text}, ensure_ascii=False).encode("utf-8"),
        )
        self.assertEqual(status, 405)
        self.assertEqual(dict(headers).get("Allow"), "GET, HEAD")
        self.assertNotIn(secret_text.encode("utf-8"), body)

    def test_head_route_has_no_response_body(self) -> None:
        status, _, body = self.request("HEAD", "/healthz")
        self.assertEqual(status, 200)
        self.assertEqual(body, b"")

    def test_unknown_route_does_not_echo_request_target(self) -> None:
        status, _, body = self.request(
            "GET", "/private-user-text?value=do-not-echo"
        )
        self.assertEqual(status, 404)
        self.assertNotIn(b"do-not-echo", body)

    def test_build_server_rejects_invalid_ports(self) -> None:
        for port in (0, 65536, True, "not-a-port"):
            with self.subTest(port=port):
                with self.assertRaises(ValueError):
                    build_server(port=port)


if __name__ == "__main__":
    unittest.main()
