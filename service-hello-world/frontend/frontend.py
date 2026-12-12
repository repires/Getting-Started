#!/usr/bin/env python3
"""Frontend: GET / -> backend message if reachable, else fallback (stdlib only)."""
import http.server, json, os, socketserver, urllib.error, urllib.request

PORT = int(os.environ.get("FRONTEND_PORT", "8080"))
BACKEND = os.environ.get("BACKEND_URL", "http://backend-hello-world:8000")

def backend_message():
    try:
        with urllib.request.urlopen(BACKEND + "/api/hello", timeout=2) as r:
            return json.loads(r.read())["message"]
    except Exception:
        return None

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        msg = backend_message() or "Hello from frontend! Backend unavailable."
        body = json.dumps({"service": "frontend-hello-world", "message": msg}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *a): pass

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), H) as s:
        print(f"frontend on {PORT}, backend={BACKEND}")
        s.serve_forever()
