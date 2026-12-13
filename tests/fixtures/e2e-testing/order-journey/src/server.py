import argparse
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from src.notification_adapter import publish_order_created
from src.order_service import create_order
from src.order_store import append_order


class OrderHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self._send_json(200, {"status": "ready"})
        else:
            self._send_json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/orders":
            self._send_json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length))
            order = create_order(payload)
            append_order(order, os.environ["ORDERS_FILE"])
            publish_order_created(order, os.environ["NOTIFICATIONS_FILE"])
        except (KeyError, ValueError, TypeError, json.JSONDecodeError):
            self._send_json(400, {"error": "invalid order"})
            return
        self._send_json(201, {"order": order})

    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, _format, *_args):
        pass


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=0)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), OrderHandler) as server:
        Path(os.environ["PORT_FILE"]).write_text(str(server.server_address[1]), encoding="utf-8")
        server.serve_forever()


if __name__ == "__main__":
    main()
