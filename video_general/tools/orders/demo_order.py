"""
demo_order.py — Tạo (và duyệt luôn) một đơn thử trên mock_server, rồi xem trạng thái.
  python tools/orders/demo_order.py article "Viết bài 600 chữ giới thiệu cà phê muối Huế cho fanpage quán"
  python tools/orders/demo_order.py video "Kịch bản video 30s quảng bá quán cà phê" --files clip1.mp4 voice.wav
  python tools/orders/demo_order.py --state          # xem đơn/việc hiện có
"""
import argparse, base64, json, sys, urllib.request
from pathlib import Path


def call(base, token, path, data=None):
    req = urllib.request.Request(base + path, data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    raw = urllib.request.urlopen(req, timeout=30).read()
    return json.loads(raw) if raw else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", nargs="?", choices=["article", "video"])
    ap.add_argument("brief", nargs="?")
    ap.add_argument("--files", nargs="*", default=[])
    ap.add_argument("--no-approve", action="store_true", help="để đơn ở trạng thái chờ duyệt")
    ap.add_argument("--state", action="store_true")
    ap.add_argument("--base", default="http://127.0.0.1:8787")
    ap.add_argument("--token", default="test")
    a = ap.parse_args()
    if a.state:
        st = call(a.base, a.token, "/api/state")
        for o in st["orders"].values():
            print(f"{o['id']}  {o['kind']:7}  {o['status']:20}  {o['brief'][:50]}")
            for n in o.get("notes", []):
                print("      ghi chú:", n[:200])
        for t in st["tasks"]:
            print(f"   {t['order']}/{t['id']:12} {t['type']:14} {t['status']:9} {', '.join(t['outputs'])}")
        return
    if not a.kind or not a.brief:
        sys.exit("cần kind và brief (xem --help)")
    atts = [{"name": Path(f).name, "content_b64": base64.b64encode(Path(f).read_bytes()).decode()} for f in a.files]
    oid = call(a.base, a.token, "/api/orders", {"kind": a.kind, "brief": a.brief, "attachments": atts})["id"]
    if not a.no_approve:
        call(a.base, a.token, f"/api/orders/{oid}/approve", {})
    print(f"Đã tạo đơn {oid} ({'đã duyệt' if not a.no_approve else 'chờ duyệt'}).")


if __name__ == "__main__":
    main()
