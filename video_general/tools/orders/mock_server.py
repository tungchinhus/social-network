"""
mock_server.py — Máy chủ giả lập API đơn hàng để chạy thử orchestrator/worker không cần web thật,
đồng thời là bản tham chiếu cho người làm web (xem ORDER_SYSTEM.md).
  python tools/orders/mock_server.py --port 8787 --token test
  # tạo đơn thử:
  curl -X POST localhost:8787/api/orders -H "Authorization: Bearer test" -d '{"kind":"article","brief":"..."}'
"""
import argparse, base64, hashlib, hmac, json, secrets, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlsplit
import sys
sys.path.insert(0, str(Path(__file__).parent))
from common import TASK_TYPES, safe_name

LOCK = threading.Lock()
S = {"orders": {}, "events": [], "tasks": {}, "files": {}, "workers": {}}
LEASE = 300
TOKEN = "test"
BASE = ""


def now():
    return time.time()


def add_event(order_id, etype, **extra):
    S["events"].append({"id": uuid.uuid4().hex[:10], "type": etype, "order_id": order_id, "created": now(),
                        "locked_until": 0, "done": False, **extra})


def order_tasks(oid):
    return [t for t in S["tasks"].values() if t["order_id"] == oid]


def public_task(t):
    return {"id": t["local_id"], "type": t["type"], "status": t["status"], "params": t["params"],
            "depends_on": t["depends_on"], "error": t.get("error")}


SECRET = secrets.token_bytes(32)


def sign(method, key):
    return hmac.new(SECRET, f"{method} {key}".encode(), hashlib.sha256).hexdigest()


def file_url(key, method="GET"):
    """Link có chữ ký, chỉ đúng cho một file và một thao tác (web thật: presigned URL của S3/R2)."""
    return f"{BASE}/files/{quote(key)}?sig={sign(method, key)}"


def expire_leases():
    for t in S["tasks"].values():
        if t["status"] == "running" and t["lease_until"] < now():
            t["status"] = "ready"
    for e in S["events"]:
        if not e["done"] and e["locked_until"] and e["locked_until"] < now():
            e["locked_until"] = 0


def deps_done(t):
    for d in t["depends_on"]:
        dep = S["tasks"].get(f"{t['order_id']}__{d}")
        if not dep or dep["status"] != "done":
            return False
    return True


def check_order_done(oid):
    ts = order_tasks(oid)
    if ts and all(t["status"] in ("done", "cancelled") for t in ts):
        add_event(oid, "all_tasks_done")


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, obj=None, raw=None):
        body = raw if raw is not None else (json.dumps(obj, ensure_ascii=False).encode() if obj is not None else b"")
        self.send_response(code); self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(n) if n else b""

    def file_key(self, method):
        """Tên file trong link nếu chữ ký đúng; sai → trả 403."""
        u = urlsplit(self.path)
        key = unquote(u.path[7:])
        if not hmac.compare_digest(parse_qs(u.query).get("sig", [""])[0].encode(), sign(method, key).encode()):
            self.send(403, {"error": "chữ ký"}); return None
        return key

    def do_GET(self):
        if self.path.startswith("/files/"):
            key = self.file_key("GET")
            if key is None:
                return
            return self.send(200, raw=S["files"][key]) if key in S["files"] else self.send(404, {})
        if self.path.startswith("/api/state"):
            if not self.authed():
                return
            return self.send(200, {"orders": S["orders"], "tasks": [public_task(t) | {"order": t["order_id"], "outputs": t["outputs"]}
                                                                     for t in S["tasks"].values()],
                                   "events": S["events"]})
        self.send(404, {})

    def do_PUT(self):
        if self.path.startswith("/files/"):
            data = self.body()
            key = self.file_key("PUT")
            if key is not None:
                S["files"][key] = data; self.send(200, {})
            return
        self.send(404, {})

    def authed(self):
        if not hmac.compare_digest((self.headers.get("Authorization") or "").encode(), f"Bearer {TOKEN}".encode()):
            self.send(401, {"error": "token"}); return False
        return True

    def do_POST(self):
        if not self.authed():
            return
        data = json.loads(self.body() or b"{}")
        machine = self.headers.get("X-Machine", "?")
        parts = self.path.strip("/").split("/")
        with LOCK:
            expire_leases()
            S["workers"][machine] = {"last_seen": time.strftime("%H:%M:%S")}
            # ---- tạo đơn (phía web/khách)
            if parts == ["api", "orders"]:
                oid = "O" + uuid.uuid4().hex[:6]
                atts = []
                for a in data.get("attachments", []):
                    name = safe_name(a["name"]); key = f"{oid}/attach/{name}"
                    S["files"][key] = base64.b64decode(a["content_b64"]) if "content_b64" in a else a.get("content", "").encode()
                    atts.append({"name": name, "key": key})
                S["orders"][oid] = {"id": oid, "kind": data.get("kind"), "brief": data.get("brief", ""),
                                    "status": "pending_approval", "attachments": atts, "notes": [],
                                    "contact": data.get("contact")}  # liên hệ KHÔNG gửi cho Claude/worker
                if data.get("auto_approve"):  # chỉ dùng khi thử
                    S["orders"][oid]["status"] = "new"; add_event(oid, "new_order")
                return self.send(200, {"id": oid})
            # ---- chủ xưởng duyệt đơn (web không thu tiền → không duyệt thì không tốn GPU/lượt Claude)
            if len(parts) == 4 and parts[:2] == ["api", "orders"] and parts[3] in ("approve", "decline"):
                o = S["orders"].get(parts[2])
                if not o or o["status"] != "pending_approval":
                    return self.send(409, {"error": "đơn không ở trạng thái chờ duyệt"})
                if parts[3] == "approve":
                    o["status"] = "new"; add_event(o["id"], "new_order")
                else:
                    o["status"] = "declined"; o["notes"].append(data.get("reason", ""))
                return self.send(200, {})
            # ---- điều phối
            if parts == ["api", "orchestrator", "claim"]:
                min_age = data.get("min_age_minutes", 0) * 60
                locked_orders = {e["order_id"] for e in S["events"] if not e["done"] and e["locked_until"] > now()}
                for e in S["events"]:
                    if e["done"] or e["locked_until"] > now() or now() - e["created"] < min_age or e["order_id"] in locked_orders:
                        continue
                    e["locked_until"] = now() + LEASE; e["machine"] = machine
                    o = S["orders"][e["order_id"]]
                    return self.send(200, {"event": {k: e[k] for k in ("id", "type", "order_id") } | {k: v for k, v in e.items() if k in ("task_id", "error")},
                                           "lease_seconds": LEASE,
                                           "order": {"id": o["id"], "kind": o["kind"], "brief": o["brief"],
                                                     "attachments": [{"name": a["name"], "size": len(S["files"][a["key"]])} for a in o["attachments"]]},
                                           "tasks": [public_task(t) for t in order_tasks(o["id"])],
                                           "workers": S["workers"]})
                return self.send(204)
            if len(parts) == 4 and parts[:2] == ["api", "orchestrator"]:
                ev = next((e for e in S["events"] if e["id"] == parts[2]), None)
                if not ev:
                    return self.send(404, {})
                if parts[3] == "release":
                    ev["locked_until"] = 0; return self.send(200, {})
                oid = ev["order_id"]; o = S["orders"][oid]
                for a in data.get("actions", []):
                    k = a["action"]
                    if k == "plan":
                        for t in a["tasks"]:
                            spec = TASK_TYPES[t["type"]]  # web cũng phải kiểm tra lại
                            S["tasks"][f"{oid}__{t['id']}"] = {"local_id": t["id"], "order_id": oid, "type": t["type"],
                                "params": t.get("params", {}), "depends_on": t.get("depends_on", []), "machine": spec["machine"],
                                "minutes": spec["minutes"], "status": "ready", "attempts": 0, "lease_until": 0, "outputs": []}
                        o["status"] = "in_progress"
                    elif k == "retry":
                        t = S["tasks"][f"{oid}__{a['task_id']}"]; t["status"] = "ready"; t["attempts"] = 0
                        t["params"].update(a.get("params") or {})
                    elif k == "cancel_task":
                        S["tasks"][f"{oid}__{a['task_id']}"]["status"] = "cancelled"; check_order_done(oid)
                    elif k == "ready_for_review":
                        o["status"] = "review"; o["notes"].append(a["summary"])
                    elif k == "ask_owner":
                        o["status"] = "need_owner"; o["notes"].append(a["question"])
                    elif k == "reject_order":
                        o["status"] = "reject_pending_owner"; o["notes"].append(a["reason"])
                if data.get("note"):
                    o["notes"].append(data["note"])
                ev["done"] = True
                return self.send(200, {})
            # ---- worker
            if parts == ["api", "tasks", "claim"]:
                modes, maxm, types = set(data.get("modes", [])), data.get("max_minutes"), set(data.get("types", []))
                for tid, t in S["tasks"].items():
                    if t["status"] != "ready" or t["machine"] not in modes or t["type"] not in types or not deps_done(t):
                        continue
                    if t["machine"] == "gpu" and maxm is not None and t["minutes"] > maxm:
                        continue
                    t["status"] = "running"; t["lease_until"] = now() + LEASE; t["attempts"] += 1; t["machine_used"] = machine
                    inputs = []
                    for d in t["depends_on"]:
                        dep = S["tasks"][f"{t['order_id']}__{d}"]
                        inputs += [{"name": n, "url": file_url(f"{t['order_id']}/{d}/{n}"), "source": "task"} for n in dep["outputs"]]
                    for a in S["orders"][t["order_id"]]["attachments"]:
                        inputs.append({"name": a["name"], "url": file_url(a["key"]), "source": "attachment"})
                    return self.send(200, {"task": {"id": tid, "order_id": t["order_id"], "type": t["type"],
                                                    "params": t["params"], "inputs": inputs}, "lease_seconds": LEASE})
                return self.send(204)
            if len(parts) == 4 and parts[:2] == ["api", "tasks"]:
                t = S["tasks"].get(parts[2])
                if not t:
                    return self.send(404, {})
                act = parts[3]
                if act == "heartbeat":
                    t["lease_until"] = now() + LEASE
                elif act == "upload-url":
                    name = safe_name(data["filename"])
                    return self.send(200, {"put_url": file_url(f"{t['order_id']}/{t['local_id']}/{name}", "PUT")})
                elif act == "complete":
                    outputs = [safe_name(n) for n in data.get("outputs", [])]
                    if t["status"] != "running" or not outputs or any(
                            f"{t['order_id']}/{t['local_id']}/{n}" not in S["files"] for n in outputs):
                        return self.send(409, {"error": "việc không đang chạy hoặc thiếu file kết quả"})
                    t["status"] = "done"; t["outputs"] = outputs
                    t["seconds"] = data.get("seconds"); check_order_done(t["order_id"])
                elif act == "release":
                    t["status"] = "ready"; t["attempts"] -= 1
                elif act == "fail":
                    t["error"] = data.get("error", "")[:3000]
                    if data.get("retryable") and t["attempts"] < 3:
                        t["status"] = "ready"
                    else:
                        t["status"] = "failed"; add_event(t["order_id"], "task_failed", task_id=t["local_id"], error=t["error"][:500])
                return self.send(200, {})
        self.send(404, {})


def main():
    global TOKEN, BASE
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8787)
    ap.add_argument("--token", default="test")
    a = ap.parse_args()
    TOKEN, BASE = a.token, f"http://127.0.0.1:{a.port}"
    print(f"Mock API tại {BASE} (token={TOKEN})")
    ThreadingHTTPServer(("127.0.0.1", a.port), H).serve_forever()


if __name__ == "__main__":
    main()
