import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

SERVICE = os.getenv("SERVICE_NAME", "config-service")
PORT = int(os.getenv("PORT", "8080"))


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/healthz":
            return self._send_json(200, {"status": "ok", "service": SERVICE})
        if self.path == "/readyz":
            return self._send_json(200, {"status": "ready", "service": SERVICE})
        return self._send_json(200, {"service": SERVICE, "path": self.path, "message": "skeleton"})

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
