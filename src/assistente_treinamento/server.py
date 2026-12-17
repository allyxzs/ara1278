"""Local HTTP server (stdlib only), 127.0.0.1:12780."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, DEMO
from .web import PAGE

def handle(method, path, body=b""):
    if method == "GET" and path == "/":
        return 200, "text/html; charset=utf-8", PAGE.encode()
    if method == "GET" and path == "/api/health":
        return 200, "application/json", b'{"ok":true,"agente":"ara1278","porta":12780}'
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", json.dumps(analyze(DEMO)).encode()
    if method == "POST" and path == "/api/automate":
        try:
            result = analyze(json.loads(body)["learners"])
        except Exception as exc:
            return 400, "application/json", json.dumps({"error": str(exc)}).encode()
        return 200, "application/json", json.dumps(result).encode()
    return 404, "application/json", b'{"error":"not found"}'

class Handler(BaseHTTPRequestHandler):
    def _reply(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else b""
        code, ctype, payload = handle(method, self.path, body)
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)
    def do_GET(self):
        self._reply("GET")
    def do_POST(self):
        self._reply("POST")
    def log_message(self, *args):
        pass

def serve():
    print("ARA 1278 at http://127.0.0.1:12780")
    HTTPServer(("127.0.0.1", 12780), Handler).serve_forever()
