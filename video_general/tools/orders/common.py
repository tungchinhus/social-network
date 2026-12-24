"""
common.py — Phần dùng chung của hệ thống đơn hàng: cấu hình, gọi API web, danh sách loại việc, gọi Claude.

Cấu hình đọc từ tools/orders/config.json (chép từ config.example.json) và biến môi trường:
  ORDERS_WEB_URL, ORDERS_TOKEN, ORDERS_MACHINE (host|laptop)
"""
import json, os, re, shutil, subprocess, tempfile, time, unicodedata, urllib.error, urllib.request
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
        _require_http(url)
        with open(path, "rb") as f:
            req = urllib.request.Request(url, data=f.read(), method="PUT",
                                         headers={"Content-Type": "application/octet-stream"})
        with urllib.request.urlopen(req, timeout=1800) as r:
            r.read()

    def get_file(self, url, dest):
        _require_http(url)
        with urllib.request.urlopen(url, timeout=1800) as r, open(dest, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
        return dest


def _require_http(url):
    """Link file do web trả về: không nhận file://, ftp://... (đọc/ghi file trên máy worker)."""
    if not str(url).lower().startswith(("http://", "https://")):
        raise RuntimeError(f"link file không hợp lệ: {str(url)[:100]!r}")


def safe_name(name):
    """Tên file/thư mục từ web hoặc khách: bỏ đường dẫn và ký tự phá được filter ffmpeg."""
    name = unicodedata.normalize("NFC", str(name)).replace("\\", "/").split("/")[-1]
    name = re.sub(r"[^\w. ()-]", "_", name).strip(". ") or "file"
    if len(name) > 100:  # tránh vượt giới hạn đường dẫn của Windows, giữ đuôi file
        ext = Path(name).suffix[:10]
        name = name[:100 - len(ext)] + ext
    return name


# ---------------------------------------------------------------- loại việc cho phép
# machine: gpu = máy host trong khung giờ rảnh; nhe = host CPU hoặc laptop; llm = Claude viết.
# params: tên -> (kiểu, min, max) cho số, hoặc ("choice", [...]) , hoặc ("str", max_len)
TASK_TYPES = {
    "write_article":  {"machine": "llm", "minutes": 5,  "required": ["brief"], "params": {"brief": ("str", 4000), "words": ("int", 200, 4000), "tone": ("str", 200)}},
    "write_script":   {"machine": "llm", "minutes": 5,  "required": ["brief"], "params": {"brief": ("str", 4000), "seconds": ("int", 10, 900), "format": ("choice", ["short_9x16", "long_16x9"])}},
    "write_prompts":  {"machine": "llm", "minutes": 5,  "params": {"shots": ("int", 1, 40), "style": ("str", 500)}},
    "keyframe":       {"machine": "gpu", "minutes": 3,  "params": {"variants": ("int", 1, 8), "width": ("int", 512, 1536), "height": ("int", 512, 1536)}},
    "wan_i2v":        {"machine": "gpu", "minutes": 10, "params": {"width": ("int", 480, 1280), "height": ("int", 480, 1280), "frames": ("int", 17, 121)}},
    "ltx2":           {"machine": "gpu", "minutes": 6,  "params": {"width": ("int", 512, 1920), "height": ("int", 512, 1088), "frames": ("int", 25, 257)}},
    "upscale":        {"machine": "gpu", "minutes": 8,  "params": {"resolution": ("int", 720, 2160)}},
    "transcribe":     {"machine": "nhe", "minutes": 5,  "params": {"model": ("choice", ["large-v3", "large-v3-turbo", "medium"]), "lang": ("choice", ["vi", "en"])}},
    "finish":         {"machine": "nhe", "minutes": 3,  "params": {"lut_mix": ("float", 0.0, 0.6), "grain": ("int", 0, 12)}},
    "assemble":       {"machine": "nhe", "minutes": 5,  "params": {"burn_subs": ("choice", [True, False]), "loudnorm": ("choice", [True, False])}},
}


def validate_task(t, known_ids, full=True):
    """Trả về danh sách lỗi (rỗng = hợp lệ). Không bao giờ chấp nhận loại việc ngoài TASK_TYPES.
    full=False: kiểm tra phần tham số sửa khi retry (không đòi đủ tham số bắt buộc)."""
    spec = TASK_TYPES.get(t.get("type")) if isinstance(t.get("type"), str) else None
    if not spec:
        return [f"loại việc không cho phép: {t.get('type')!r}"]
    tid = t.get("id")
    if not isinstance(tid, str) or not tid.isidentifier() or len(tid) > 32:
        return [f"id không hợp lệ: {tid!r}"]
    deps = t.get("depends_on", [])
    if t.get("params") is None:
        t["params"] = {}
    params = t["params"]
    if not isinstance(deps, list) or not all(isinstance(d, str) for d in deps):
        return [f"{tid}: depends_on phải là danh sách id"]
    if not isinstance(params, dict):
        return [f"{tid}: params phải là object"]
    errs = [f"{tid}: phụ thuộc vào việc không tồn tại {d!r}" for d in deps if d not in known_ids]
    for k, v in params.items():
        rule = spec["params"].get(k)
        if not rule:
            errs.append(f"{tid}: tham số lạ {k!r}"); continue
        kind = rule[0]
        if kind in ("int", "float"):
            ok = isinstance(v, (int, float)) and not isinstance(v, bool) and rule[1] <= v <= rule[2]
            if kind == "int" and ok:
                ok = float(v).is_integer()
                if ok:
                    params[k] = int(v)  # handler dùng range(), không nhận 2.0
        elif kind == "choice":
            ok = v in rule[1]
        else:
            ok = isinstance(v, str) and len(v) <= rule[1]
        if not ok:
            errs.append(f"{tid}: {k}={v!r} ngoài giới hạn {rule}")
    if full:
        errs += [f"{tid}: thiếu tham số bắt buộc {k!r}" for k in spec.get("required", [])
                 if not str(params.get(k, "")).strip()]
    t["machine"] = spec["machine"]  # máy do bảng quyết định, không do Claude
    return errs


def find_cycle(tasks):
    """id của một việc nằm trong vòng phụ thuộc (sẽ chờ mãi), hoặc None. Gọi sau khi validate_task sạch lỗi."""
    deps = {t["id"]: t.get("depends_on", []) for t in tasks}
    while deps:
        ready = [i for i, d in deps.items() if not any(x in deps for x in d)]
        if not ready:
            return next(iter(deps))
        for i in ready:
            del deps[i]
    return None


def validate_plan(tasks):
    if not isinstance(tasks, list) or not 1 <= len(tasks) <= 60:
        return ["tasks phải là danh sách 1–60 việc"]
    ids = [t.get("id") for t in tasks if isinstance(t, dict)]
    if len(ids) != len(tasks) or len(set(map(str, ids))) != len(ids):
        return ["id trùng hoặc phần tử không phải object"]
    known = {i for i in ids if isinstance(i, str)}
    errs = []
    for t in tasks:
        errs += validate_task(t, known)
    if not errs and find_cycle(tasks):
        errs.append(f"vòng phụ thuộc ở việc {find_cycle(tasks)!r}")
    return errs


# ---------------------------------------------------------------- gọi Claude (gói Pro qua Claude Code)
def run_claude(cfg, system, user, timeout=600):
    """Gọi `claude -p` KHÔNG có công cụ nào (không shell, không đọc file, không mạng), trong thư mục tạm.
    Trả về văn bản trả lời. Ném RuntimeError nếu lỗi/hết hạn mức — người gọi trả việc về hàng đợi."""
    base = list(cfg.get("claude_cmd") or ["claude"])
    base[0] = shutil.which(base[0]) or base[0]  # Windows: claude.cmd
    with tempfile.TemporaryDirectory() as empty:
        # System prompt đưa qua file: trên Windows `claude` là file .cmd, tham số nhiều dòng bị cắt sau dòng đầu.
        # --safe-mode: không nạp CLAUDE.md, plugin, hook của người dùng vào việc viết cho khách.
        prompt_file = Path(empty) / "system.txt"
        prompt_file.write_text(system, encoding="utf-8")
        cmd = base + [
            "-p", "--output-format", "json", "--tools", "", "--strict-mcp-config", "--safe-mode",
            "--no-session-persistence", "--system-prompt-file", str(prompt_file)]
        if cfg.get("claude_model"):
            cmd += ["--model", cfg["claude_model"]]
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
    result = out.get("result")
    if not isinstance(result, str) or not result.strip():
        raise RuntimeError("claude trả về câu trả lời rỗng")
    return result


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
    text = re.sub(r"<(?=\s*/?\s*khach_hang)", "&lt;", str(text), flags=re.I)  # không cho đóng/mở thẻ giả
    label = re.sub(r"[^\w. -]", "_", str(label))
    return f"<khach_hang nhan='{label}'>\n{text}\n</khach_hang>"


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)
