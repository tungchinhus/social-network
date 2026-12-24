"""
render_test_image.py — Render 1 ảnh thử nhân vật Dân qua ComfyUI trên máy host GPU 24GB.
Bật ComfyUI trên host trước (tools\\start_host_comfyui.ps1, khi GPU rảnh).
  python scripts/render_test_image.py [--host IP:8188] [--ckpt RealVisXL_V5.0_fp16.safetensors]
Ảnh lưu về: 04_raw_generations/test/
"""
import argparse, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parent.parent / "tools"))
from comfy_client import api, check_ready, download, get_host, wait_outputs  # noqa: E402

POS = ("Cinematic portrait of a 29-year-old handsome Vietnamese athletic man named Dan, short black hair, "
       "wearing dark navy blue technical windbreaker jacket, standing on a high-speed boat in Ha Long Bay, "
       "breathtaking limestone karsts in the background, misty atmosphere, golden hour sun rays, photorealistic 8k, "
       "detailed facial features, highly detailed")
NEG = "ugly, deformed, bad anatomy, bad hands, blurry, low quality, cartoon, 3d render, watermark, text"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host")
    ap.add_argument("--ckpt", default="DreamShaper_8_pruned.safetensors")
    ap.add_argument("--w", type=int, default=768); ap.add_argument("--h", type=int, default=512)
    a = ap.parse_args()
    host = get_host(a.host)
    check_ready(host)
    g = {
        "3": {"class_type": "KSampler", "inputs": {"seed": 123456, "steps": 25, "cfg": 7.5,
              "sampler_name": "euler_ancestral", "scheduler": "karras", "denoise": 1,
              "model": ["4", 0], "positive": ["6", 0], "negative": ["7", 0], "latent_image": ["5", 0]}},
        "4": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": a.ckpt}},
        "5": {"class_type": "EmptyLatentImage", "inputs": {"width": a.w, "height": a.h, "batch_size": 1}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"text": POS, "clip": ["4", 1]}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"text": NEG, "clip": ["4", 1]}},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["3", 0], "vae": ["4", 2]}},
        "9": {"class_type": "SaveImage", "inputs": {"filename_prefix": "Dan_character_sample", "images": ["8", 0]}},
    }
    print("Gửi lệnh render ảnh nhân vật Dân lên ComfyUI host...")
    pid = json.loads(api(host, "/prompt", {"prompt": g}))["prompt_id"]
    print(f"Đã xếp hàng: {pid} — đang đợi GPU...")
    out = ROOT / "04_raw_generations/test"; out.mkdir(parents=True, exist_ok=True)
    for fn, sub, ft in wait_outputs(host, pid, timeout=900):
        print("Ảnh đã lưu:", download(host, fn, sub, ft, out / fn))


if __name__ == "__main__":
    main()
