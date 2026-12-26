#!/usr/bin/env python3
"""Retired standalone spatial API; use ``app.main:app`` instead."""
if __name__ == "__main__":
    raise SystemExit(
        "This spatial API entrypoint is retired. Run the canonical FastAPI app instead."
    )

import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

from app.spatial_api import SpatialDB
from app.api.copilot import router as copilot_router
from app.api.orchestrator import router as orchestrator_router
from app.api.chat import router as chat_router
from app.api.ws import router as ws_router

DB_PATH = os.environ.get("HDP_GEO_DB", "geo.db")
API_KEY = os.environ.get("HDP_API_KEY")  # unset = no auth (dev only — set this in production)
ALLOWED_ORIGIN = os.environ.get("HDP_ALLOWED_ORIGIN")  # unset = no CORS headers sent
PORT = int(os.environ.get("HDP_GEO_PORT", "8001"))

CAMERA_REPORT_RE = re.compile(r"^/api/v1/map/cameras/(\d+)/report$")

TABLE_BY_ROUTE = {
    "traffic": "traffic",
    "cameras": "cameras",
    "hospitals": "hospitals",
    "fuel": "fuel_stations",
    "tourism": "pois",
}


def _bbox_from_query(qs: dict):
    try:
        return dict(
            north=float(qs["north"][0]),
            south=float(qs["south"][0]),
            east=float(qs["east"][0]),
            west=float(qs["west"][0]),
        )
    except (KeyError, ValueError, IndexError):
        return None


class Handler(BaseHTTPRequestHandler):
    server_version = "HDPGeoAPI/0.1"

    def _send_json(self, status: int, payload) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        if ALLOWED_ORIGIN:
            self.send_header("Access-Control-Allow-Origin", ALLOWED_ORIGIN)
            self.send_header("Access-Control-Allow-Headers", "X-API-Key, Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def _check_auth(self) -> bool:
        if not API_KEY:
            return True
        return self.headers.get("X-API-Key") == API_KEY

    def do_OPTIONS(self):
        self.send_response(204)
        if ALLOWED_ORIGIN:
            self.send_header("Access-Control-Allow-Origin", ALLOWED_ORIGIN)
            self.send_header("Access-Control-Allow-Headers", "X-API-Key, Content-Type")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.end_headers()

    def do_GET(self):
        if not self._check_auth():
            self._send_json(401, {"error": "unauthorized"})
            return

        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)
        parts = parsed.path.strip("/").split("/")  # api/v1/map/<route>

        if len(parts) == 4 and parts[:3] == ["api", "v1", "map"] and parts[3] in TABLE_BY_ROUTE:
            table = TABLE_BY_ROUTE[parts[3]]
            bbox = _bbox_from_query(qs)
            with SpatialDB(DB_PATH) as db:
                if bbox:
                    rows = db.query_bbox(table, **bbox)
                else:
                    # No bbox given -> full (limited) list, useful for dev/testing
                    rows = db.query_bbox(table, north=90, south=-90, east=180, west=-180)
            self._send_json(200, rows)
            return

        if parsed.path == "/api/v1/map/nearby":
            table = qs.get("table", [""])[0]
            if table not in TABLE_BY_ROUTE.values():
                self._send_json(400, {"error": f"unknown table '{table}'"})
                return
            try:
                lat = float(qs["lat"][0])
                lng = float(qs["lng"][0])
            except (KeyError, ValueError, IndexError):
                self._send_json(400, {"error": "lat/lng required"})
                return
            radius_km = float(qs.get("radius_km", ["5"])[0])
            k = qs.get("k", [None])[0]
            with SpatialDB(DB_PATH) as db:
                if k:
                    rows = db.query_nearest(table, lat, lng, k=int(k))
                else:
                    rows = db.query_radius(table, lat, lng, radius_km=radius_km)
            self._send_json(200, rows)
            return

        self._send_json(404, {"error": "not found"})

    def do_POST(self):
        if not self._check_auth():
            self._send_json(401, {"error": "unauthorized"})
            return

        match = CAMERA_REPORT_RE.match(self.path)
        if match:
            camera_id = int(match.group(1))
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length) if length else b"{}"
            try:
                note = json.loads(body).get("note")
            except json.JSONDecodeError:
                note = None
            with SpatialDB(DB_PATH) as db:
                db._conn.execute(
                    "INSERT INTO camera_reports (camera_id, note) VALUES (?, ?)",
                    (camera_id, note),
                )
                db._conn.commit()
            self._send_json(201, {"status": "reported", "camera_id": camera_id})
            return

        self._send_json(404, {"error": "not found"})

    def log_message(self, fmt, *args):
        print(f"[hdp-geo-api] {self.address_string()} - {fmt % args}")


def main():
    raise SystemExit(
        "This spatial API entrypoint is retired. Run the canonical FastAPI app instead."
    )


app.include_router(copilot_router, prefix="/api/v1/copilot", tags=["Copilot"])

app.include_router(orchestrator_router, prefix="/api/v1/orchestrator", tags=["Orchestrator"])

try:
    app.include_router(chat_router, prefix="/api/v1", tags=["Chat"])
except Exception:
    pass

try:
    app.include_router(ws_router, prefix="/api/v1", tags=["WebSocket"])
except Exception:
    pass
