"""
gemini_client.py — Gọi Gemini API (Google AI Studio, gói miễn phí hoặc trả phí) cho các việc viết tốn token:
viết nháp bài/kịch bản, viết prompt hàng loạt, dịch, tóm tắt. Claude giữ vai điều phối và duyệt.

Khoá API: biến môi trường GEMINI_API_KEY (khuyên dùng), hoặc dòng đầu không phải chú thích trong tools/gemini_key.txt.
  Tạo khoá tại aistudio.google.com (Get API key). Không đưa khoá vào git/chia sẻ.
Cấu hình (tuỳ chọn): tools/gemini_config.json — chép từ gemini_config.example.json:
  {"models": ["<model chính>", "<model dự phòng>"], "rpm": 10, "rpd": 0, "temperature": 0.7, "max_output_tokens": 8192}
  rpm = số lần gọi tối đa/phút (đặt thấp hơn hạn mức thật); rpd = trần số lần/ngày tự đặt (0 = không giới hạn).

LƯU Ý DỮ LIỆU: theo trang giá của Google, nội dung gửi qua gói MIỄN PHÍ có thể được dùng để cải thiện sản phẩm của Google.
→ Chỉ gửi nội dung công khai/của chính bạn. Dữ liệu khách hàng, thông tin cá nhân → dùng gói trả phí hoặc Claude.

Chạy:
  python tools/gemini_client.py --list-models                     # model mà khoá của bạn gọi được
  python tools/gemini_client.py --prompt "Viết 5 tiêu đề..." [--system-file s.txt] [--json] [--out kq.md]
  python tools/gemini_client.py --prompt-file brief.md --out draft.md
Trong code:  from gemini_client import generate;  text = generate(user, system=..., json_mode=False)
"""
import argparse, json, os, sys, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = os.environ.get("GEMINI_API_BASE", "https://generativelanguage.googleapis.com/v1beta").rstrip("/")
STATE = HERE / ".gemini_state.json"     # đếm số lần gọi để tự giới hạn tốc độ (không chứa khoá)


class GeminiError(RuntimeError):
    pass


class QuotaExhausted(GeminiError):
    pass


def _key():
    k = os.environ.get("GEMINI_API_KEY", "").strip()
    if not k:
        f = HERE / "gemini_key.txt"
        if f.exists():
            for line in f.read_text(encoding="utf-8").splitlines():
                if line.strip() and not line.lstrip().startswith("#"):
                    k = line.strip(); break
    if not k:
        raise GeminiError("Chưa có khoá: đặt biến môi trường GEMINI_API_KEY (hoặc tạo tools/gemini_key.txt).")
    return k


def load_config():
    cfg = {"models": [], "rpm": 10, "rpd": 0, "temperature": 0.7, "max_output_tokens": 8192, "timeout": 180}
    for name in ("gemini_config.example.json", "gemini_config.json"):
        p = HERE / name
        if p.exists():
            cfg.update(json.loads(p.read_text(encoding="utf-8")))
    if os.environ.get("GEMINI_MODEL"):
        cfg["models"] = [os.environ["GEMINI_MODEL"]] + [m for m in cfg["models"] if m != os.environ["GEMINI_MODEL"]]
    return cfg


def _request(method, path, body=None, timeout=180):
    req = urllib.request.Request(API + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"x-goog-api-key": _key(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        msg = e.read()[:800].decode("utf-8", "replace")
        if e.code == 429:
            daily = "per day" in msg.lower() or "perday" in msg.lower().replace("_", "")
            raise (QuotaExhausted if daily else GeminiError)(f"HTTP 429: {msg}") from None
        raise GeminiError(f"HTTP {e.code}: {msg}") from None
    except urllib.error.URLError as e:
        raise GeminiError(f"Không kết nối được {API}: {e.reason}") from None


# ------------------------------------------------------------ tự giới hạn tốc độ
def _pacific_day():
    return (datetime.now(timezone.utc) - timedelta(hours=8)).strftime("%Y-%m-%d")   # hạn mức ngày reset theo giờ Pacific


def _throttle(cfg):
    st = {}
    if STATE.exists():
        try:
            st = json.loads(STATE.read_text(encoding="utf-8"))
        except ValueError:
            st = {}
    if st.get("day") != _pacific_day():
        st = {"day": _pacific_day(), "count": 0, "last": 0}
    if cfg.get("rpd") and st["count"] >= cfg["rpd"]:
        raise QuotaExhausted(f"Đã chạm trần tự đặt {cfg['rpd']} lần/ngày (gemini_config.json).")
    gap = 60.0 / max(1, cfg.get("rpm", 10))
    wait = st.get("last", 0) + gap - time.time()
    if wait > 0:
        time.sleep(wait)
    st["last"] = time.time(); st["count"] += 1
    STATE.write_text(json.dumps(st), encoding="utf-8")


# ------------------------------------------------------------ API công khai
def list_models():
    out, token = [], ""
    while True:
        r = _request("GET", "/models?pageSize=200" + (f"&pageToken={token}" if token else ""))
        for m in r.get("models", []):
            if "generateContent" in m.get("supportedGenerationMethods", []):
                out.append({"name": m["name"].split("/", 1)[-1], "input": m.get("inputTokenLimit"), "output": m.get("outputTokenLimit")})
        token = r.get("nextPageToken")
        if not token:
            return out


def _extract(resp):
    cands = resp.get("candidates") or []
    if not cands:
        fb = resp.get("promptFeedback", {})
        raise GeminiError(f"Gemini không trả kết quả (bị chặn?): {json.dumps(fb)[:300]}")
    parts = cands[0].get("content", {}).get("parts", [])
    text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
    if not text.strip():
        raise GeminiError(f"Câu trả lời rỗng (finishReason={cands[0].get('finishReason')})")
    return text


def generate(user, system=None, json_mode=False, model=None, temperature=None, max_output_tokens=None, retries=3):
    """Trả về văn bản. Thử lại khi 429/5xx; hết hạn mức ngày của một model → chuyển model kế tiếp trong cấu hình."""
    cfg = load_config()
    models = [model] if model else list(cfg["models"])
    if not models:
        raise GeminiError("Chưa chọn model: điền \"models\" trong tools/gemini_config.json (xem --list-models) hoặc truyền --model.")
    body = {"contents": [{"role": "user", "parts": [{"text": user}]}],
            "generationConfig": {"temperature": cfg["temperature"] if temperature is None else temperature,
                                 "maxOutputTokens": max_output_tokens or cfg["max_output_tokens"]}}
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    if json_mode:
        body["generationConfig"]["responseMimeType"] = "application/json"
    last = None
    for m in models:
        for attempt in range(retries):
            _throttle(cfg)
            try:
                return _extract(_request("POST", f"/models/{m}:generateContent", body, cfg.get("timeout", 180)))
            except QuotaExhausted as e:
                last = e; break                                   # sang model kế tiếp
            except GeminiError as e:
                last = e
                transient = any(c in str(e) for c in ("HTTP 429", "HTTP 500", "HTTP 503", "Không kết nối"))
                if not transient or attempt == retries - 1:
                    break
                time.sleep(5 * 3 ** attempt)                      # 5s, 15s, 45s
    raise GeminiError(f"Gemini thất bại với {models}: {last}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--list-models", action="store_true")
    ap.add_argument("--prompt"); ap.add_argument("--prompt-file"); ap.add_argument("--system-file")
    ap.add_argument("--model"); ap.add_argument("--json", action="store_true"); ap.add_argument("--out")
    ap.add_argument("--temperature", type=float)
    a = ap.parse_args()
    try:
        if a.list_models:
            for m in list_models():
                print(f"{m['name']:45} vào {m['input']}  ra {m['output']}")
            sys.exit(0)
        user = a.prompt or (Path(a.prompt_file).read_text(encoding="utf-8") if a.prompt_file else None)
        if not user:
            ap.error("cần --prompt, --prompt-file hoặc --list-models")
        system = Path(a.system_file).read_text(encoding="utf-8") if a.system_file else None
        text = generate(user, system, a.json, a.model, a.temperature)
        if a.out:
            Path(a.out).write_text(text, encoding="utf-8"); print("đã ghi", a.out)
        else:
            print(text)
    except GeminiError as e:
        sys.exit(f"Lỗi: {e}")
