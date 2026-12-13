#!/usr/bin/env python3
"""Greeting backend service for the distributed hello-world application.

Returns a JSON greeting. Deployable standalone or as the dependency
of the frontend service in this directory.
"""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

PORT = int(os.environ.get("PORT", "8080"))
DEFAULT_NAME = "World"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self._send(200, {"status": "ok", "service": "greeting"})
        elif parsed.path == "/greet":
            name = parse_qs(parsed.query).get("name", [DEFAULT_NAME])[0]
            self._send(200, {"message": f"Hello, {name}!"})
        else:
            self._send(404, {"error": "not found"})

    def _send(self, code, payload):
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):  # quiet
        pass


if __name__ == "__main__":
    print(f"Greeting service listening on port {PORT}")
    HTTPServer(("", PORT), Handler).serve_forever()
