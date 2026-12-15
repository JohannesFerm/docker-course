"""unicycle-sim: a tiny HTTP service that simulates a 2D unicycle robot."""
import json
import math
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = int(os.environ.get("PORT", "8000"))

INDEX = """<!doctype html><title>unicycle-sim</title>
<h1>unicycle-sim</h1>
<p>Simulates a 2D unicycle robot. Try:</p>
<ul>
<li><a href="/simulate?v=1&w=0.5&dt=0.1&steps=20">/simulate?v=1&amp;w=0.5&amp;dt=0.1&amp;steps=20</a></li>
<li><a href="/health">/health</a></li>
</ul>"""


def simulate(v, w, dt, steps, x=0.0, y=0.0, theta=0.0):
    path = [{"t": 0.0, "x": x, "y": y, "theta": theta}]
    for i in range(1, steps + 1):
        x += v * math.cos(theta) * dt
        y += v * math.sin(theta) * dt
        theta = (theta + w * dt + math.pi) % (2 * math.pi) - math.pi
        path.append({"t": round(i * dt, 6), "x": round(x, 6), "y": round(y, 6), "theta": round(theta, 6)})
    return path


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            return self._send(200, INDEX, "text/html; charset=utf-8")
        if url.path == "/health":
            return self._send(200, json.dumps({"status": "ok"}))
        if url.path == "/simulate":
            q = {k: v[0] for k, v in parse_qs(url.query).items()}
            try:
                v = float(q.get("v", 1.0))
                w = float(q.get("w", 0.0))
                dt = float(q.get("dt", 0.1))
                steps = int(q.get("steps", 10))
                if not (0 < dt <= 10 and 0 < steps <= 10000):
                    raise ValueError("dt must be in (0, 10] and steps in (0, 10000]")
            except ValueError as e:
                return self._send(400, json.dumps({"error": str(e)}))
            return self._send(200, json.dumps({"v": v, "w": w, "dt": dt, "path": simulate(v, w, dt, steps)}))
        self._send(404, json.dumps({"error": "not found"}))


if __name__ == "__main__":
    print(f"unicycle-sim listening on port {PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
