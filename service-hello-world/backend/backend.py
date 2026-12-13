#!/usr/bin/env python3
"""Backend: GET /api/hello -> {"message": ...} (stdlib only)."""
import http.server, json, os

PORT = int(os.environ.get("BACKEND_PORT", "8000"))

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] != "/api/hello":
            self.send_response(404); self.end_headers(); return
        body = json.dumps({"message": "Hello World from backend!"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *a): pass

if __name__ == "__main__":
    with http.server.ThreadingHTTPServer(("", PORT), H) as s:
        print(f"backend on {PORT}")
        s.serve_forever()
