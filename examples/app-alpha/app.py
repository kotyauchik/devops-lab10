import os
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("APP_PORT", 8000))
MSG = os.environ.get("APP_MSG", "ALPHA SERVICE v1.0")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(f"<h1>Сервис: {MSG}</h1><p>Порт контейнера: {PORT}</p>".encode("utf-8"))

HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
