"""
comfy_client.py — Kết nối tới ComfyUI trên máy host GPU 24GB (hoặc máy này).

Thứ tự lấy địa chỉ ComfyUI:
  1. tham số --host của script gọi
  2. biến môi trường COMFY_HOST           (vd. setx COMFY_HOST 192.168.1.50:8188)
  3. dòng đầu (không bắt đầu bằng #) của tools/comfy_host.txt
  4. 127.0.0.1:8188                       (khi chạy ngay trên máy host)

Không tự khởi động gì trên host: người dùng tự bật ComfyUI bằng tools/start_host_comfyui.ps1 khi GPU rảnh.
"""
import json, os, urllib.parse, urllib.request
from pathlib import Path

HOST_FILE = Path(__file__).resolve().parent / "comfy_host.txt"
MIN_VRAM_GB = 20  # card 24GB báo ~23.6GB


def get_host(cli_value=None):
    if cli_value:
        return cli_value
    if os.environ.get("COMFY_HOST"):
        return os.environ["COMFY_HOST"].strip()
    if HOST_FILE.exists():
        for line in HOST_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                return line
    return "127.0.0.1:8188"


def api(host, path, data=None, timeout=60):
    req = urllib.request.Request(f"http://{host}{path}",
                                 data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def check_ready(host, need_vram_gb=MIN_VRAM_GB):
    """In tên GPU, VRAM, số job đang chờ. Dừng nếu không kết nối được."""
    try:
        stats = json.loads(api(host, "/system_stats", timeout=10))
        queue = json.loads(api(host, "/queue", timeout=10))
    except Exception as e:
        raise SystemExit(
            f"Không kết nối được ComfyUI tại {host}.\n"
            f"  - Trên máy host: chạy tools\\start_host_comfyui.ps1 (khi GPU rảnh).\n"
            f"  - Trên máy này: đặt COMFY_HOST=<IP host>:8188 hoặc ghi vào tools/comfy_host.txt.\n  ({e})")
    dev = stats["devices"][0]
    total = dev.get("vram_total", 0) / 2**30
    free = dev.get("vram_free", 0) / 2**30
    busy = len(queue.get("queue_running", [])) + len(queue.get("queue_pending", []))
    print(f"ComfyUI OK — {dev['name']} · VRAM {free:.1f}/{total:.1f} GB trống · {busy} job đang chạy/chờ")
    if total and total < need_vram_gb:
        print(f"⚠️  GPU này chỉ có {total:.0f}GB — cấu hình mặc định viết cho card 24GB; giảm độ phân giải/độ dài nếu OOM.")
    if busy:
        print("⚠️  ComfyUI đang có job khác — job mới sẽ xếp hàng sau.")
    return stats


def wait_outputs(host, pid, poll=1.5, timeout=None):
    """Đợi job xong, trả về list (filename, subfolder, type) của ảnh/video đầu ra."""
    import time
    t0 = time.time()
    while True:
        hist = json.loads(api(host, f"/history/{pid}"))
        if pid in hist:
            files = []
            for node in hist[pid].get("outputs", {}).values():
                for key in ("images", "gifs", "videos"):
                    for f in node.get(key, []):
                        files.append((f["filename"], f.get("subfolder", ""), f.get("type", "output")))
            return files
        if timeout and time.time() - t0 > timeout:
            raise TimeoutError(pid)
        time.sleep(poll)


def download(host, filename, subfolder, ftype, dest):
    q = urllib.parse.urlencode({"filename": filename, "subfolder": subfolder, "type": ftype})
    Path(dest).write_bytes(api(host, f"/view?{q}", timeout=600))
    return dest
