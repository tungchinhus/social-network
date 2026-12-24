"""
common.py — Phần dùng chung của hệ thống đơn hàng: cấu hình, gọi API web, danh sách loại việc, gọi Claude.

Cấu hình đọc từ tools/orders/config.json (chép từ config.example.json) và biến môi trường:
  ORDERS_WEB_URL, ORDERS_TOKEN, ORDERS_MACHINE (host|laptop)
"""
import json, os, shutil, subprocess, tempfile, time, urllib.error, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent


def load_config():
    cfg = {}
    files = [HERE / "config.example.json", Path(os.environ["ORDERS_CONFIG"]) if os.environ.get("ORDERS_CONFIG") else HERE / "config.json"]
    for p in files:
        if p.exists():
            cfg.update(json.loads(p.read_text(encoding="utf-8")))
    for key, env in (("web_url", "ORDERS_WEB_URL"), ("token", "ORDERS_TOKEN"), ("machine", "ORDERS_MACHINE")):
        if os.environ.get(env):
            cfg[key] = os.environ[env]
    if not cfg.get("web_url") or not cfg.get("token"):
        raise SystemExit("Thiếu web_url/token: chép tools/orders/config.example.json thành config.json và điền.")
    return cfg


# ---------------------------------------------------------------- API web
class Api:
    def __init__(self, cfg):
        self.base = cfg["web_url"].rstrip("/")
        self.token = cfg["token"]
        self.machine = cfg.get("machine", "host")

    def call(self, method, path, data=None, timeout=60):
        body = json.dumps(data).encode() if data is not None else None
        req = urllib.request.Request(self.base + path, data=body, method=method, headers={
            "Authorization": f"Bearer {self.token}", "Content-Type": "application/json",
            "X-Machine": self.machine})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read()
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as e:
            if e.code == 204:
                return None
            raise RuntimeError(f"{method} {path} → HTTP {e.code}: {e.read()[:300]!r}")

    def put_file(self, url, path):
        with open(path, "rb") as f:
            req = urllib.request.Request(url, data=f.read(), method="PUT",
                                         headers={"Content-Type": "application/octet-stream"})
        with urllib.request.urlopen(req, timeout=1800) as r:
            r.read()

    def get_file(self, url, dest):
        with urllib.request.urlopen(url, timeout=1800) as r, open(dest, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
        return dest


# ---------------------------------------------------------------- loại việc cho phép
# machine: gpu = máy host trong khung giờ rảnh; nhe = host CPU hoặc laptop; llm = Claude viết.
# params: tên -> (kiểu, min, max) cho số, hoặc ("choice", [...]) , hoặc ("str", max_len)
TASK_TYPES = {
    "write_article":  {"machine": "llm", "minutes": 5,  "params": {"brief": ("str", 4000), "words": ("int", 200, 4000), "tone": ("str", 200)}},
    "write_script":   {"machine": "llm", "minutes": 5,  "params": {"brief": ("str", 4000), "seconds": ("int", 10, 900), "format": ("choice", ["short_9x16", "long_16x9"])}},
    "write_prompts":  {"machine": "llm", "minutes": 5,  "params": {"shots": ("int", 1, 40), "style": ("str", 500)}},
    "keyframe":       {"machine": "gpu", "minutes": 3,  "params": {"variants": ("int", 1, 8), "width": ("int", 512, 1536), "height": ("int", 512, 1536)}},
    "wan_i2v":        {"machine": "gpu", "minutes": 10, "params": {"width": ("int", 480, 1280), "height": ("int", 480, 1280), "frames": ("int", 17, 121)}},
    "ltx2":           {"machine": "gpu", "minutes": 6,  "params": {"width": ("int", 512, 1920), "height": ("int", 512, 1088), "frames": ("int", 25, 257)}},
    "upscale":        {"machine": "gpu", "minutes": 8,  "params": {"resolution": ("int", 720, 2160)}},
    "transcribe":     {"machine": "nhe", "minutes": 5,  "params": {"model": ("choice", ["large-v3", "large-v3-turbo", "medium"]), "lang": ("choice", ["vi", "en"])}},
    "finish":         {"machine": "nhe", "minutes": 3,  "params": {"lut_mix": ("float", 0.0, 0.6), "grain": ("int", 0, 12)}},
    "assemble":       {"machine": "nhe", "minutes": 5,  "params": {"burn_subs": ("choice", [True, False]), "loudnorm": ("choice", [True, False])}},
}


def validate_task(t, known_ids):
    """Trả về danh sách lỗi (rỗng = hợp lệ). Không bao giờ chấp nhận loại việc ngoài TASK_TYPES."""
    errs = []
    spec = TASK_TYPES.get(t.get("type"))
    if not spec:
        return [f"loại việc không cho phép: {t.get('type')!r}"]
    if not isinstance(t.get("id"), str) or not t["id"].isidentifier() or len(t["id"]) > 32:
        errs.append(f"id không hợp lệ: {t.get('id')!r}")
    for dep in t.get("depends_on", []):
        if dep not in known_ids:
            errs.append(f"{t.get('id')}: phụ thuộc vào việc không tồn tại {dep!r}")
    for k, v in (t.get("params") or {}).items():
        rule = spec["params"].get(k)
        if not rule:
            errs.append(f"{t['id']}: tham số lạ {k!r}"); continue
        kind = rule[0]
        if kind in ("int", "float"):
            ok = isinstance(v, (int, float)) and not isinstance(v, bool) and rule[1] <= v <= rule[2]
            if kind == "int" and ok:
                ok = float(v).is_integer()
        elif kind == "choice":
            ok = v in rule[1]
        else:
            ok = isinstance(v, str) and len(v) <= rule[1]
        if not ok:
            errs.append(f"{t['id']}: {k}={v!r} ngoài giới hạn {rule}")
    t["machine"] = spec["machine"]  # máy do bảng quyết định, không do Claude
    return errs


def validate_plan(tasks):
    if not isinstance(tasks, list) or not 1 <= len(tasks) <= 60:
        return ["tasks phải là danh sách 1–60 việc"]
    ids = [t.get("id") for t in tasks if isinstance(t, dict)]
    if len(ids) != len(set(ids)) or len(ids) != len(tasks):
        return ["id trùng hoặc phần tử không phải object"]
    errs = []
    for t in tasks:
        errs += validate_task(t, set(ids))
    return errs


# ---------------------------------------------------------------- gọi Claude (gói Pro qua Claude Code)
def run_claude(cfg, system, user, timeout=600):
    """Gọi `claude -p` KHÔNG có công cụ nào (không shell, không đọc file, không mạng), trong thư mục trống.
    Trả về văn bản trả lời. Ném RuntimeError nếu lỗi/hết hạn mức — người gọi trả việc về hàng đợi."""
    base = list(cfg.get("claude_cmd") or ["claude"])
    base[0] = shutil.which(base[0]) or base[0]  # Windows: claude.cmd
    cmd = base + [
        "-p", "--output-format", "json", "--tools", "", "--strict-mcp-config",
        "--no-session-persistence", "--system-prompt", system]
    if cfg.get("claude_model"):
        cmd += ["--model", cfg["claude_model"]]
    with tempfile.TemporaryDirectory() as empty:
        p = subprocess.run(cmd, input=user, capture_output=True, text=True, encoding="utf-8",
                           cwd=empty, timeout=timeout)
    if p.returncode != 0:
        raise RuntimeError(f"claude lỗi ({p.returncode}): {(p.stderr or p.stdout)[:500]}")
    try:
        out = json.loads(p.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude trả về không phải JSON: {p.stdout[:300]}")
    if out.get("is_error"):
        raise RuntimeError(f"claude báo lỗi: {str(out.get('result'))[:300]}")
    return out.get("result", "")


# ---------------------------------------------------------------- việc viết: Gemini (tuỳ chọn) rồi tới Claude
def run_writer(cfg, system, user, task_type, json_mode=False):
    """Việc viết (write_article/write_script/write_prompts). Nếu task_type nằm trong cfg["gemini_tasks"] → gọi Gemini
    (tools/gemini_client.py) để tiết kiệm hạn mức Claude; Gemini lỗi/hết hạn mức → quay về Claude khi
    gemini_fallback_claude=true. Mặc định gemini_tasks rỗng = chỉ dùng Claude như cũ.
    Lưu ý: gói Gemini MIỄN PHÍ có thể dùng nội dung gửi lên để cải thiện sản phẩm của Google → chỉ bật cho đơn
    không chứa dữ liệu cá nhân, hoặc dùng khoá gói trả phí."""
    if task_type in (cfg.get("gemini_tasks") or []):
        try:
            import sys as _sys
            _sys.path.insert(0, str(PROJECT / "tools"))
            from gemini_client import generate
            text = generate(user, system=system, json_mode=json_mode)
            log(f"{task_type}: viết bằng Gemini")
            return text
        except Exception as e:  # thiếu khoá, hết hạn mức, mạng lỗi...
            if not cfg.get("gemini_fallback_claude", True):
                raise RuntimeError(f"Gemini lỗi: {e}")
            log(f"{task_type}: Gemini lỗi ({str(e)[:200]}) → dùng Claude")
    return run_claude(cfg, system, user)


def extract_json(text):
    """Lấy object JSON đầu tiên trong câu trả lời (Claude có thể bọc trong ```json)."""
    s = text.find("{"); e = text.rfind("}")
    if s < 0 or e < s:
        raise ValueError("không thấy JSON trong câu trả lời")
    return json.loads(text[s:e + 1])


def untrusted(label, text):
    """Bọc nội dung khách gửi để Claude coi là dữ liệu, không phải lệnh."""
    text = str(text).replace("</khach_hang>", "")
    return f"<khach_hang nhan='{label}'>\n{text}\n</khach_hang>"


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)
