"""
comfy_keyframes.py — Tạo hàng loạt ảnh khung (keyframe) photoreal cho các shot qua ComfyUI API.

Chạy từ thư mục project: python scripts/comfy_keyframes.py
Yêu cầu: ComfyUI đang chạy (D:\\ComfyUI\\run_comfyui.bat → http://127.0.0.1:8188)
         và có checkpoint SDXL photoreal trong models/checkpoints (mặc định RealVisXL_V5.0_fp16.safetensors).

Cách dùng (PowerShell, tại thư mục dự án):
  python tools/comfy_keyframes.py                        # tất cả shot, 4 biến thể/shot
  python tools/comfy_keyframes.py --shots 1.3 1.4 --n 6
  python tools/comfy_keyframes.py --ckpt DreamShaper_8_pruned.safetensors --w 912 --h 512   # thử nhanh với model sẵn có (kém thật hơn)
Ảnh lưu vào: 04_raw_generations/scene1/keyframes/shot_<id>_<seed>.png  (kèm .txt chứa prompt + seed)
"""
import argparse, json, random, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "03_prompts/scene1_realism_shots.json"


def api(host, path, data=None):
    req = urllib.request.Request(f"http://{host}{path}",
                                 data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def graph(ckpt, pos, neg, w, h, steps, cfg, sampler, scheduler, seed, prefix):
    return {
        "4": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": ckpt}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"text": pos, "clip": ["4", 1]}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"text": neg, "clip": ["4", 1]}},
        "5": {"class_type": "EmptyLatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "3": {"class_type": "KSampler", "inputs": {
            "seed": seed, "steps": steps, "cfg": cfg, "sampler_name": sampler, "scheduler": scheduler,
            "denoise": 1.0, "model": ["4", 0], "positive": ["6", 0], "negative": ["7", 0], "latent_image": ["5", 0]}},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["3", 0], "vae": ["4", 2]}},
        "9": {"class_type": "SaveImage", "inputs": {"images": ["8", 0], "filename_prefix": prefix}},
    }


def wait_and_fetch(host, pid, out_png):
    while True:
        hist = json.loads(api(host, f"/history/{pid}"))
        if pid in hist:
            for node in hist[pid]["outputs"].values():
                for img in node.get("images", []):
                    q = urllib.parse.urlencode({"filename": img["filename"], "subfolder": img["subfolder"], "type": img["type"]})
                    out_png.write_bytes(api(host, f"/view?{q}"))
                    return True
            return False
        time.sleep(1.5)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1:8188")
    ap.add_argument("--ckpt", default="RealVisXL_V5.0_fp16.safetensors")
    ap.add_argument("--shots", nargs="*")
    ap.add_argument("--n", type=int)
    ap.add_argument("--w", type=int); ap.add_argument("--h", type=int)
    a = ap.parse_args()

    pack = json.loads(PACK.read_text(encoding="utf-8"))
    d = pack["keyframe_defaults"]
    chars = pack["characters"]
    out = ROOT / "04_raw_generations/scene1/keyframes"; out.mkdir(parents=True, exist_ok=True)
    try:
        stats = json.loads(api(a.host, "/system_stats"))
        print("ComfyUI OK —", stats["devices"][0]["name"])
    except Exception as e:
        raise SystemExit(f"Không kết nối được ComfyUI tại {a.host}. Hãy chạy D:\\ComfyUI\\run_comfyui.bat trước. ({e})")

    for shot in pack["shots"]:
        if a.shots and shot["id"] not in a.shots:
            continue
        pos = shot["keyframe"].format(**chars) + ", " + d["positive_suffix"]
        for _ in range(a.n or d["variants_per_shot"]):
            seed = random.randint(1, 2**31 - 1)
            g = graph(a.ckpt, pos, d["negative"], a.w or d["width"], a.h or d["height"], d["steps"], d["cfg"],
                      d["sampler"], d["scheduler"], seed, f"scene1/shot_{shot['id']}")
            pid = json.loads(api(a.host, "/prompt", {"prompt": g}))["prompt_id"]
            png = out / f"shot_{shot['id']}_{seed}.png"
            print(f"  shot {shot['id']} seed {seed} ...", end=" ", flush=True)
            ok = wait_and_fetch(a.host, pid, png)
            png.with_suffix(".txt").write_text(f"{pos}\n\nNEG: {d['negative']}\nseed={seed} ckpt={a.ckpt}", encoding="utf-8")
            print("xong" if ok else "lỗi")
    print("\nẢnh ở:", out)


if __name__ == "__main__":
    main()
