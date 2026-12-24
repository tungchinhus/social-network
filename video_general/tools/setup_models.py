"""
setup_models.py — Tải model cho ComfyUI. Trước khi tải, in tên file, nguồn, dung lượng và hỏi xác nhận.

Hai cấu hình máy:
  --profile host24  : máy host GPU 24GB (mặc định từ 2026-12-06) — Wan 2.2 14B fp8, LTX-2 19B fp8, SeedVR2 7B fp16
  --profile laptop6 : laptop RTX 4050 6GB (dự phòng) — Wan 2.2 TI2V-5B GGUF

Cách dùng:
  python tools/setup_models.py --profile host24                               # liệt kê + hỏi từng nhóm
  python tools/setup_models.py --comfy D:\\ComfyUI_windows_portable\\ComfyUI wan14b_i2v ltx2
  python tools/setup_models.py --profile laptop6 --comfy D:\\ComfyUI --yes

Nhóm:
  keyframe   : RealVisXL V5.0 (SDXL photoreal) ~6.5GB                         -> checkpoints
  upscale    : RealESRGAN x4plus ~64MB                                         -> upscale_models
  wan5b      : Wan 2.2 TI2V-5B GGUF Q8 + UMT5 fp8 + VAE 2.2 (laptop 6GB)       -> unet, text_encoders, vae
  wan14b_i2v : Wan 2.2 I2V-A14B fp8 high+low noise + LoRA lightx2v 4 bước + UMT5 + VAE 2.1  ~37GB
  wan14b_t2v : Wan 2.2 T2V-A14B fp8 high+low noise + LoRA lightx2v 4 bước + UMT5 + VAE 2.1  ~37GB
  ltx2       : LTX-2 19B distilled fp8 + spatial upscaler x2 + Gemma 3 12B fp8 ~41GB (có audio)
  seedvr2    : SeedVR2 7B sharp fp16 + VAE (node cũng tự tải khi dùng lần đầu) -> SEEDVR2
"""
import argparse, fnmatch, json, shutil, sys, urllib.request
from pathlib import Path

WAN = "Comfy-Org/Wan_2.2_ComfyUI_Repackaged"
WAN_VAE21 = "Comfy-Org/Wan_2.2_ComfyUI_Repackaged|Comfy-Org/Wan_2.1_ComfyUI_repackaged"  # thử lần lượt

GROUPS = {
    "keyframe": [("SG161222/RealVisXL_V5.0", "RealVisXL_V5.0_fp16.safetensors", "checkpoints")],
    "upscale": [("url:https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth",
                 "RealESRGAN_x4plus.pth", "upscale_models")],
    "wan5b": [
        ("QuantStack/Wan2.2-TI2V-5B-GGUF", "*Q8_0.gguf", "unet"),
        (WAN, "*umt5_xxl_fp8_e4m3fn_scaled.safetensors", "text_encoders"),
        (WAN, "*wan2.2_vae.safetensors", "vae"),
    ],
    "wan14b_i2v": [
        (WAN, "*wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors", "diffusion_models"),
        (WAN, "*wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors", "diffusion_models"),
        (WAN, "*wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors", "loras"),
        (WAN, "*wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors", "loras"),
        (WAN, "*umt5_xxl_fp8_e4m3fn_scaled.safetensors", "text_encoders"),
        (WAN_VAE21, "*wan_2.1_vae.safetensors", "vae"),
    ],
    "wan14b_t2v": [
        (WAN, "*wan2.2_t2v_high_noise_14B_fp8_scaled.safetensors", "diffusion_models"),
        (WAN, "*wan2.2_t2v_low_noise_14B_fp8_scaled.safetensors", "diffusion_models"),
        (WAN, "*wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors", "loras"),
        (WAN, "*wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors", "loras"),
        (WAN, "*umt5_xxl_fp8_e4m3fn_scaled.safetensors", "text_encoders"),
        (WAN_VAE21, "*wan_2.1_vae.safetensors", "vae"),
    ],
    "ltx2": [
        ("Lightricks/LTX-2", "ltx-2-19b-distilled-fp8.safetensors", "checkpoints"),
        ("Lightricks/LTX-2", "ltx-2-spatial-upscaler-x2-1.0.safetensors", "latent_upscale_models"),
        ("Comfy-Org/ltx-2", "*gemma_3_12B_it_fp8_scaled.safetensors", "text_encoders"),
    ],
    "seedvr2": [
        ("numz/SeedVR2_comfyUI", "*seedvr2_ema_7b_sharp_fp16.safetensors", "SEEDVR2"),
        ("numz/SeedVR2_comfyUI", "*ema_vae_fp16.safetensors", "SEEDVR2"),
    ],
}
PROFILES = {
    "host24": ["keyframe", "upscale", "wan14b_i2v", "ltx2", "seedvr2", "wan14b_t2v"],
    "laptop6": ["keyframe", "upscale", "wan5b"],
}


def hf_files(repo):
    with urllib.request.urlopen(f"https://huggingface.co/api/models/{repo}/tree/main?recursive=1", timeout=60) as r:
        return [(f["path"], f.get("size", 0)) for f in json.load(r) if f.get("type") == "file"]


def resolve(entry):
    src, pattern, sub = entry
    if src.startswith("url:"):
        return src[4:], pattern, sub, 0
    for repo in src.split("|"):
        try:
            files = hf_files(repo)
        except Exception as e:
            print(f"  (không đọc được {repo}: {e})"); continue
        for path, size in files:
            if fnmatch.fnmatch(path, pattern) or fnmatch.fnmatch(Path(path).name, pattern):
                return f"https://huggingface.co/{repo}/resolve/main/{path}", Path(path).name, sub, size
    raise SystemExit(f"Không tìm thấy {pattern} trong {src} — repo có thể đã đổi tên file; kiểm tra trên huggingface.co")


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


def find_models_dir(comfy):
    for cand in (Path(comfy) / "models", Path(comfy) / "ComfyUI" / "models"):
        if cand.exists():
            return cand
    sys.exit(f"Không thấy thư mục models trong {comfy}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("groups", nargs="*", help="bỏ trống = theo --profile")
    ap.add_argument("--profile", choices=PROFILES, default="host24")
    ap.add_argument("--comfy", default=r"D:\ComfyUI_windows_portable\ComfyUI")
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    models = find_models_dir(a.comfy)
    groups = a.groups or PROFILES[a.profile]
    print(f"Thư mục models: {models} · trống {shutil.disk_usage(models).free/1e9:.0f} GB")
    for g in groups:
        items = [resolve(e) for e in GROUPS[g]]
        need = sum(s for u, n, sub, s in items if not (models / sub / n).exists())
        print(f"\n[{g}]  cần tải ~{need/1e9:.1f} GB")
        for url, name, sub, size in items:
            have = " (đã có)" if (models / sub / name).exists() else ""
            print(f"  {name}  {size/1e9:.2f} GB{have}  <- {url}  -> models/{sub}")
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
