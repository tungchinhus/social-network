"""
setup_models.py — Tải các model cần cho pipeline "photoreal + Wan 2.2" vào D:\\ComfyUI\\models.
Trước khi tải, script in ra tên file, nguồn, dung lượng và hỏi xác nhận.

Cách dùng (PowerShell):
  python tools/setup_models.py                 # liệt kê + hỏi tải từng nhóm
  python tools/setup_models.py --comfy D:\\ComfyUI --yes keyframe   # tải nhóm keyframe không hỏi

Nhóm:
  keyframe : RealVisXL V5.0 (SDXL photoreal) ~6.5GB          -> models/checkpoints
  upscale  : RealESRGAN x4plus ~64MB                          -> models/upscale_models
  wan5b    : Wan 2.2 TI2V-5B GGUF (Q8/Q6) + UMT5 fp8 + VAE   -> models/unet, text_encoders, vae
             (cần custom node ComfyUI-GGUF: cài qua ComfyUI-Manager)
"""
import argparse, fnmatch, json, sys, urllib.request
from pathlib import Path

GROUPS = {
    "keyframe": [("SG161222/RealVisXL_V5.0", "RealVisXL_V5.0_fp16.safetensors", "checkpoints")],
    "upscale": [("url:https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth",
                 "RealESRGAN_x4plus.pth", "upscale_models")],
    "wan5b": [
        ("QuantStack/Wan2.2-TI2V-5B-GGUF", "*Q8_0.gguf", "unet"),
        ("Comfy-Org/Wan_2.2_ComfyUI_Repackaged", "*umt5_xxl_fp8_e4m3fn_scaled.safetensors", "text_encoders"),
        ("Comfy-Org/Wan_2.2_ComfyUI_Repackaged", "*wan2.2_vae.safetensors", "vae"),
    ],
}


def hf_files(repo):
    with urllib.request.urlopen(f"https://huggingface.co/api/models/{repo}/tree/main?recursive=1", timeout=60) as r:
        return [(f["path"], f.get("size", 0)) for f in json.load(r) if f.get("type") == "file"]


def resolve(entry):
    src, pattern, sub = entry
    if src.startswith("url:"):
        return src[4:], pattern, sub, 0
    for path, size in hf_files(src):
        if fnmatch.fnmatch(path, pattern) or fnmatch.fnmatch(Path(path).name, pattern):
            return f"https://huggingface.co/{src}/resolve/main/{path}", Path(path).name, sub, size
    raise SystemExit(f"Không tìm thấy {pattern} trong {src}")


def download(url, dest):
    tmp = dest.with_suffix(dest.suffix + ".part")
    have = tmp.stat().st_size if tmp.exists() else 0
    req = urllib.request.Request(url, headers={"Range": f"bytes={have}-"} if have else {})
    with urllib.request.urlopen(req, timeout=60) as r, open(tmp, "ab" if have else "wb") as f:
        total = have + int(r.headers.get("Content-Length", 0))
        done = have
        while chunk := r.read(1 << 22):
            f.write(chunk); done += len(chunk)
            print(f"\r    {done/1e9:.2f}/{total/1e9:.2f} GB", end="", flush=True)
    tmp.rename(dest); print()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("groups", nargs="*", default=list(GROUPS))
    ap.add_argument("--comfy", default=r"D:\ComfyUI")
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    models = Path(a.comfy) / "models"
    if not models.exists():
        sys.exit(f"Không thấy {models}")
    for g in a.groups:
        items = [resolve(e) for e in GROUPS[g]]
        print(f"\n[{g}]")
        for url, name, sub, size in items:
            print(f"  {name}  ({size/1e9:.2f} GB nếu biết)  <- {url}  -> models/{sub}")
        if not a.yes and input("  Tải nhóm này? [y/N] ").strip().lower() != "y":
            continue
        for url, name, sub, size in items:
            dest = models / sub / name
            if dest.exists():
                print(f"  Đã có {name}, bỏ qua"); continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            print(f"  Tải {name}"); download(url, dest)
    print("\nXong. Khởi động lại ComfyUI để nhận model mới.")


if __name__ == "__main__":
    main()
