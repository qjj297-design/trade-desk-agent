"""Trade Desk Agent demo server (stdlib only), runs on a Fly.io Sprite."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from agent import Quote

PAGE = """<!doctype html><title>Trade Desk Agent</title>
<h1>Trade Desk Agent</h1><p>Your foreign-trade agent on a Sprite.</p>
<p>Try /quote?quantity=5000&amp;unit_cost=2.40&amp;freight=1800&amp;duty=0.05&amp;margin=0.25</p>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/quote":
            q = parse_qs(parsed.query)
            quote = Quote(
                product=q.get("product", ["USB-C fast charger"])[0],
                quantity=int(q.get("quantity", [5000])[0]),
                unit_cost_usd=float(q.get("unit_cost", [2.40])[0]),
                freight_usd=float(q.get("freight", [1800])[0]),
                duty_rate=float(q.get("duty", [0.05])[0]),
                margin_rate=float(q.get("margin", [0.25])[0]),
                moq=int(q.get("moq", [3000])[0]),
            )
            body = json.dumps(quote.summary()).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
        else:
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
