"""Vercel serverless function: scans a batch of random Roblox group IDs for ownerless, joinable groups.

GET /api/scan?count=10&min=1000000&max=1150000
Optional: set DISCORD_WEBHOOK_URL env var in Vercel to post hits to Discord.
"""
import json
import os
import random
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

import requests

MAX_COUNT = 25
WEBHOOK = os.environ.get("DISCORD_WEBHOOK_URL")


def check_group(gid):
    try:
        r = requests.get(f"https://groups.roblox.com/v1/groups/{gid}", timeout=8)
        if r.status_code == 429:
            return {"id": gid, "status": "rate_limited"}
        data = r.json()
        if "errors" in data:
            return {"id": gid, "status": "not_found"}
        if data.get("isLocked"):
            return {"id": gid, "status": "locked"}
        if data.get("owner") is not None:
            return {"id": gid, "status": "owned"}
        if not data.get("publicEntryAllowed"):
            return {"id": gid, "status": "no_entry"}
        url = f"https://www.roblox.com/groups/{gid}"
        if WEBHOOK:
            try:
                requests.post(WEBHOOK, json={"content": f"Hit: {url}"}, timeout=5)
            except requests.RequestException:
                pass
        return {"id": gid, "status": "hit", "name": data.get("name"), "url": url}
    except Exception as e:  # noqa: BLE001
        return {"id": gid, "status": "error", "error": str(e)}


def _int(qs, key, default):
    try:
        return int(qs.get(key, [default])[0])
    except (TypeError, ValueError):
        return default


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        qs = parse_qs(urlparse(self.path).query)
        count = max(1, min(_int(qs, "count", 10), MAX_COUNT))
        lo = _int(qs, "min", 1000000)
        hi = _int(qs, "max", 1150000)
        if lo > hi:
            lo, hi = hi, lo
        ids = [random.randint(lo, hi) for _ in range(count)]
        with ThreadPoolExecutor(max_workers=count) as pool:
            results = list(pool.map(check_group, ids))
        body = json.dumps({"results": results, "hits": [r for r in results if r["status"] == "hit"]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)
