"""
worker.py — Nhận việc từ web và làm. Bạn tự bật trên mỗi máy:
  Host, trong khung giờ GPU rảnh:   python tools/orders/worker.py --mode gpu nhe
  Host, ngoài khung giờ (chỉ CPU):  python tools/orders/worker.py --mode nhe
  Laptop:                           python tools/orders/worker.py --mode nhe llm --machine laptop
  Viết bài/kịch bản (Claude Pro):   thêm "llm" vào --mode trên máy có đăng nhập Claude Code
Chế độ gpu chỉ nhận việc khi đang trong gpu_window và còn đủ thời gian trước khi hết khung (dừng trước N phút).
"""
import argparse, datetime as dt, shutil, threading, time, traceback
from pathlib import Path
from common import TASK_TYPES, Api, load_config, log, safe_name, validate_task
from handlers import HANDLERS, NonRetryable


def window_minutes_left(window, now=None):
    """'23:00-03:00' → số phút còn lại trong khung (0 nếu đang ngoài khung). Hỗ trợ khung qua nửa đêm."""
    if not window:
        return 10**6
    now = now or dt.datetime.now()
    s, e = [dt.datetime.combine(now.date(), dt.time.fromisoformat(x.strip())) for x in window.split("-")]
    if e <= s:  # qua nửa đêm
        if now >= s:
            e += dt.timedelta(days=1)
        elif now < e:
            s -= dt.timedelta(days=1)
        else:
            e += dt.timedelta(days=1)
    return max(0, int((e - now).total_seconds() // 60)) if s <= now < e else 0


class Heartbeat(threading.Thread):
    def __init__(self, api, task_id, every):
        super().__init__(daemon=True); self.api, self.tid, self.every = api, task_id, every
        self.stop = threading.Event()

    def run(self):
        while not self.stop.wait(self.every):
            try:
                self.api.call("POST", f"/api/tasks/{self.tid}/heartbeat", {})
            except Exception as e:
                log("heartbeat lỗi:", e)


def run_task(api, cfg, job):
    task = job["task"]
    work = Path(cfg.get("work_dir") or (Path.home() / "orders_work")) / safe_name(task["order_id"]) / safe_name(task["id"])
    inp, out = work / "in", work / "out"
    inp.mkdir(parents=True, exist_ok=True); out.mkdir(parents=True, exist_ok=True)
    hb = Heartbeat(api, task["id"], max(10, job.get("lease_seconds", 300) // 3)); hb.start()
    t0 = time.time()
    try:
        errs = validate_task({"id": "t", "type": task["type"], "params": task.get("params")}, set(), full=False)
        if errs:  # tham số đi thẳng vào filter ffmpeg/workflow → không tin web
            raise NonRetryable("; ".join(errs))
        files = []
        for f in task.get("inputs", []):
            name = safe_name(f["name"])
            d = inp / "attach" if f.get("source") == "attachment" else inp  # file khách gửi để riêng
            d.mkdir(exist_ok=True)
            files.append(api.get_file(f["url"], d / name))
        log(f"→ {task['type']} {task['order_id']}/{task['id']} ({len(files)} file vào)")
        results = HANDLERS[task["type"]](cfg, task, files, out)
        if not results:  # vd. ComfyUI chạy lỗi nên không có file ra
            raise RuntimeError("việc chạy xong nhưng không tạo ra file nào")
        names = []
        for r in results:
            up = api.call("POST", f"/api/tasks/{task['id']}/upload-url", {"filename": r.name, "size": r.stat().st_size})
            api.put_file(up["put_url"], r); names.append(r.name)
        api.call("POST", f"/api/tasks/{task['id']}/complete",
                 {"outputs": names, "seconds": round(time.time() - t0), "machine": cfg["machine"]})
        log(f"✓ {task['id']} xong {len(names)} file, {time.time() - t0:.0f}s")
    except NonRetryable as e:
        api.call("POST", f"/api/tasks/{task['id']}/fail", {"error": str(e)[:1000], "retryable": False})
        log(f"✗ {task['id']} (không thử lại): {e}")
    except Exception as e:
        api.call("POST", f"/api/tasks/{task['id']}/fail",
                 {"error": (str(e) + "\n" + traceback.format_exc()[-1500:])[:3000], "retryable": True})
        log(f"✗ {task['id']}: {e}")
    finally:
        hb.stop.set()
        if cfg.get("keep_work_files") is False:
            shutil.rmtree(work, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", nargs="+", choices=["gpu", "nhe", "llm"], required=True)
    ap.add_argument("--machine", choices=["host", "laptop"])
    ap.add_argument("--once", action="store_true")
    a = ap.parse_args()
    cfg = load_config()
    if a.machine:
        cfg["machine"] = a.machine
    api = Api(cfg)
    stop_before = cfg.get("gpu_stop_minutes_before_end", 15)
    log(f"Worker {cfg['machine']} chế độ {a.mode}; khung GPU {cfg.get('gpu_window')}. Ctrl+C để dừng.")
    while True:
        modes, max_min = [m for m in a.mode if m != "gpu"], None
        if "gpu" in a.mode:
            left = window_minutes_left(cfg.get("gpu_window")) - stop_before
            if left > 0:
                modes.append("gpu"); max_min = left
        job = None
        if modes:
            try:
                job = api.call("POST", "/api/tasks/claim", {"machine": cfg["machine"], "modes": modes,
                                                            "max_minutes": max_min,
                                                            "types": [k for k, v in TASK_TYPES.items() if v["machine"] in modes]})
            except Exception as e:
                log("không lấy được việc:", e)
        if job and job.get("task"):
            t = job["task"]
            # chốt an toàn phía máy: việc gpu phải kịp xong trong khung
            if TASK_TYPES[t["type"]]["machine"] == "gpu" and max_min is not None and TASK_TYPES[t["type"]]["minutes"] > max_min:
                api.call("POST", f"/api/tasks/{t['id']}/release", {"reason": "không đủ thời gian trong khung GPU"})
            else:
                try:
                    run_task(api, cfg, job)
                except Exception as e:  # web mất kết nối lúc báo lỗi: hết lease web sẽ giao lại, worker không được chết
                    log("lỗi khi báo kết quả:", e)
            if a.once:
                break
            continue
        if a.once:
            log("không có việc"); break
        time.sleep(cfg.get("poll_seconds", 30))


if __name__ == "__main__":
    main()
