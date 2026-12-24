"""
comfy_keyframes.py — Tạo hàng loạt ảnh khung (keyframe) photoreal cho các shot qua ComfyUI API.

ComfyUI chạy trên MÁY HOST GPU 24GB: bạn tự bật bằng tools\\start_host_comfyui.ps1 khi GPU rảnh.
Địa chỉ host lấy theo --host > COMFY_HOST > tools/comfy_host.txt > 127.0.0.1:8188 (xem tools/comfy_client.py).
Cần checkpoint SDXL photoreal trong models/checkpoints (mặc định RealVisXL_V5.0_fp16.safetensors).

Cách dùng (PowerShell, tại thư mục video):
  python scripts/comfy_keyframes.py                        # tất cả shot, số biến thể theo pack
  python scripts/comfy_keyframes.py --shots 1.3 1.4 --n 6
  python scripts/comfy_keyframes.py --host 192.168.1.50:8188 --w 1344 --h 768
Ảnh lưu vào: 04_raw_generations/scene1/keyframes/shot_<id>_<seed>.png  (kèm .txt chứa prompt + seed)
"""
import argparse, json, random, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parent.parent / "tools"))
from comfy_client import api, check_ready, download, get_host, wait_outputs  # noqa: E402

PACK = ROOT / "03_prompts/scene1_realism_shots.json"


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host")
    ap.add_argument("--ckpt", default="RealVisXL_V5.0_fp16.safetensors")
    ap.add_argument("--shots", nargs="*")
    ap.add_argument("--n", type=int)
    ap.add_argument("--w", type=int); ap.add_argument("--h", type=int)
    a = ap.parse_args()
    host = get_host(a.host)

    pack = json.loads(PACK.read_text(encoding="utf-8"))
    d = pack["keyframe_defaults"]
    chars = pack["characters"]
    out = ROOT / "04_raw_generations/scene1/keyframes"; out.mkdir(parents=True, exist_ok=True)
    check_ready(host)

    for shot in pack["shots"]:
        if a.shots and shot["id"] not in a.shots:
            continue
        pos = shot["keyframe"].format(**chars) + ", " + d["positive_suffix"]
        for _ in range(a.n or d["variants_per_shot"]):
            seed = random.randint(1, 2**31 - 1)
            g = graph(a.ckpt, pos, d["negative"], a.w or d["width"], a.h or d["height"], d["steps"], d["cfg"],
                      d["sampler"], d["scheduler"], seed, f"scene1/shot_{shot['id']}")
            pid = json.loads(api(host, "/prompt", {"prompt": g}))["prompt_id"]
            png = out / f"shot_{shot['id']}_{seed}.png"
            print(f"  shot {shot['id']} seed {seed} ...", end=" ", flush=True)
            files = wait_outputs(host, pid)
            if files:
                download(host, *files[0], png)
            png.with_suffix(".txt").write_text(f"{pos}\n\nNEG: {d['negative']}\nseed={seed} ckpt={a.ckpt}", encoding="utf-8")
            print("xong" if files else "lỗi")
    print("\nẢnh ở:", out)


if __name__ == "__main__":
    main()
