#!/usr/bin/env python3
import http.server
import json
import urllib.parse
import urllib.request
import os

PORT = int(os.environ.get("PORT", "8081"))
GREETING_URL = os.environ.get("GREETING_URL", "http://localhost:8080")

class FrontendHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        if parsed_url.path == '/health':
            body = json.dumps({"status": "ok"}).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        query = urllib.parse.parse_qs(parsed_url.query)
        name = query.get('name', ['World'])[0]

        try:
            response = urllib.request.urlopen(GREETING_URL + '?name=' + name)
            data = json.loads(response.read())
            greeting = data.get('message', 'Hello, World!')
        except Exception as e:
            greeting = f"Error: {str(e)}"

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Hello World Distributed App</title>
        </head>
        <body>
            <h1>Hello World Distributed App</h1>
            <form method="get">
                <label for="name">Your name:</label>
                <input type="text" id="name" name="name" value="{name}" required>
                <button type="submit">Greet</button>
            </form>
            <h2>{greeting}</h2>
        </body>
        </html>
        """.encode()
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.send_header('Content-Length', str(len(html)))
        self.end_headers()
        self.wfile.write(html)

    def log_message(self, fmt, *args):
        return

def run_server():
    server = http.server.HTTPServer(("0.0.0.0", PORT), FrontendHandler)
    print(f"Frontend service listening on port {PORT}")
    server.serve_forever()

if __name__ == '__main__':
    run_server()