#!/usr/bin/env python3
"""Hello world HTTP server using stdlib."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import os

BIND_ADDRESS = '0.0.0.0'
PORT = int(os.environ.get('PORT', '8000'))


class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.end_headers()
        msg = f'<html><body><h1>Hello World from {self.client_address[0]}</h1></body></html>'
        self.wfile.write(msg.encode())

    def log_message(self, format, *args):
        pass


def main():
    server = HTTPServer((BIND_ADDRESS, PORT), HelloHandler)
    print(f'Serving on {BIND_ADDRESS}:{PORT}')
    server.serve_forever()


if __name__ == '__main__':
    main()