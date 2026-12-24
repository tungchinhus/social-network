"""
gen_real.py — Bản "người thật" cho video Miền Tây mùa nước nổi thập niên 80.
Ảnh khung photoreal (RealVisXL) → clip Wan 2.2 I2V 14B (máy host 24GB) → hậu kỳ như phim → chữ + âm thanh.

ComfyUI chạy trên MÁY HOST: bạn tự bật tools\\start_host_comfyui.ps1 khi GPU rảnh. Địa chỉ: --host > COMFY_HOST >
tools/comfy_host.txt. Model cần có (tools/setup_models.py --profile host24): keyframe + wan14b_i2v.

Chạy tại thư mục video (PowerShell):
  python scripts/gen_real.py keyframes                 # 4 ảnh/shot -> 04_raw_generations/keyframes/
  python scripts/gen_real.py sheet                     # tờ chọn ảnh -> 04_raw_generations/keyframes/_chon_anh.jpg
  python scripts/gen_real.py i2v --pick s01=2 s02=1    # ảnh đã chọn (mặc định số 1) -> clip 5s -> 04_raw_generations/clips/
  python scripts/gen_real.py assemble                  # -> 06_final_cut/mien_tay_nguoi_that.mp4
Thêm --shots s01 s03 để làm riêng vài shot. i2v lỗi tên node → Export (API) mẫu Wan 2.2 I2V trong ComfyUI,
đặt placeholder như tools/orders/workflows/README.md, rồi chạy: i2v --workflow duong_dan.json
"""
import argparse, json, random, subprocess, sys, uuid, urllib.error, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parent.parent / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
PACK = json.loads((ROOT / "03_prompts/real_shots.json").read_text(encoding="utf-8"))
KEYS = ROOT / "04_raw_generations/keyframes"
CLIPS = ROOT / "04_raw_generations/clips"
W, H, FPS = 1080, 1920, 24
WAN = {"high": "wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors", "low": "wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors",
       "lora_high": "wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors",
       "lora_low": "wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors",
       "clip": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "vae": "wan_2.1_vae.safetensors"}


def shots(sel):
    return [s for s in PACK["shots"] if not sel or s["id"] in sel]


def comfy():
    from comfy_client import api, check_ready, download, get_host, wait_outputs
    return api, check_ready, download, get_host, wait_outputs


def submit(api, host, graph):
    try:
        return json.loads(api(host, "/prompt", {"prompt": graph}))["prompt_id"]
    except urllib.error.HTTPError as e:
        raise SystemExit(f"ComfyUI từ chối workflow (HTTP {e.code}):\n{e.read()[:1500].decode('utf-8', 'replace')}\n"
                         "→ Thiếu model/node hoặc tên input khác phiên bản ComfyUI. Xem gợi ý --workflow ở đầu file.")


# ------------------------------------------------------------------ 1. ảnh khung
def kf_graph(d, pos, seed, prefix):
    return {
        "4": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": d["model"]}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"text": pos, "clip": ["4", 1]}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"text": d["negative"], "clip": ["4", 1]}},
        "5": {"class_type": "EmptyLatentImage", "inputs": {"width": d["width"], "height": d["height"], "batch_size": 1}},
        "3": {"class_type": "KSampler", "inputs": {"seed": seed, "steps": d["steps"], "cfg": d["cfg"], "sampler_name": d["sampler"],
              "scheduler": d["scheduler"], "denoise": 1.0, "model": ["4", 0], "positive": ["6", 0], "negative": ["7", 0], "latent_image": ["5", 0]}},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["3", 0], "vae": ["4", 2]}},
        "9": {"class_type": "SaveImage", "inputs": {"images": ["8", 0], "filename_prefix": prefix}},
    }


def keyframes(a):
    api, check_ready, download, get_host, wait_outputs = comfy()
    host = get_host(a.host); check_ready(host)
    d = PACK["keyframe_defaults"]; KEYS.mkdir(parents=True, exist_ok=True)
    for s in shots(a.shots):
        pos = s["keyframe"].format(**PACK["characters"]) + ", " + d["positive_suffix"]
        have = len(list(KEYS.glob(f"{s['id']}_v*.png")))
        for k in range(have + 1, have + 1 + (a.n or d["variants_per_shot"])):
            seed = random.randint(1, 2**31 - 1)
            print(f"  {s['id']} v{k} seed {seed} ...", end=" ", flush=True)
            files = wait_outputs(host, submit(api, host, kf_graph(d, pos, seed, f"miental/{s['id']}")))
            if files:
                png = KEYS / f"{s['id']}_v{k}.png"
                download(host, *files[0], png)
                png.with_suffix(".txt").write_text(f"{pos}\n\nNEG: {d['negative']}\nseed={seed}", encoding="utf-8")
            print("xong" if files else "lỗi")
    sheet(a)


def sheet(a):
    from render_draft import font
    rows = []
    for s in shots(a.shots):
        ims = sorted(KEYS.glob(f"{s['id']}_v*.png"), key=lambda p: int(p.stem.split("_v")[1]))
        if ims:
            rows.append((s["id"], ims))
    if not rows:
        raise SystemExit("Chưa có ảnh khung — chạy: python scripts/gen_real.py keyframes")
    tw, th, cols = 270, 472, max(len(r[1]) for r in rows)
    out = Image.new("RGB", (90 + cols * (tw + 8), len(rows) * (th + 8)), (20, 20, 20))
    d = ImageDraw.Draw(out); f = font(30, sans=True)
    for r, (sid, ims) in enumerate(rows):
        y = r * (th + 8); d.text((10, y + th // 2 - 15), sid, font=f, fill="white")
        for c, p in enumerate(ims):
            x = 90 + c * (tw + 8)
            out.paste(Image.open(p).convert("RGB").resize((tw, th)), (x, y))
            d.rectangle([x, y, x + 44, y + 40], fill=(0, 0, 0)); d.text((x + 10, y + 4), str(c + 1), font=f, fill="yellow")
    dest = KEYS / "_chon_anh.jpg"; out.save(dest, quality=88); print("Tờ chọn ảnh:", dest)


# ------------------------------------------------------------------ 2. image-to-video (Wan 2.2 I2V 14B + LoRA 4 bước)
def upload(host, path):
    b = uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{path.name}\"\r\n"
            "Content-Type: image/png\r\n\r\n").encode() + path.read_bytes() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(f"http://{host}/upload/image", data=body, headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read())["name"]


def wan_graph(img, pos, neg, seed, w, prefix):
    m = WAN
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": m["high"], "weight_dtype": "default"}},
        "2": {"class_type": "UNETLoader", "inputs": {"unet_name": m["low"], "weight_dtype": "default"}},
        "3": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": m["lora_high"], "strength_model": 1.0}},
        "4": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["2", 0], "lora_name": m["lora_low"], "strength_model": 1.0}},
        "5": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["3", 0], "shift": w["shift"]}},
        "6": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["4", 0], "shift": w["shift"]}},
        "7": {"class_type": "CLIPLoader", "inputs": {"clip_name": m["clip"], "type": "wan", "device": "default"}},
        "8": {"class_type": "CLIPTextEncode", "inputs": {"text": pos, "clip": ["7", 0]}},
        "9": {"class_type": "CLIPTextEncode", "inputs": {"text": neg, "clip": ["7", 0]}},
        "10": {"class_type": "VAELoader", "inputs": {"vae_name": m["vae"]}},
        "11": {"class_type": "LoadImage", "inputs": {"image": img}},
        "12": {"class_type": "WanImageToVideo", "inputs": {"positive": ["8", 0], "negative": ["9", 0], "vae": ["10", 0],
               "width": w["width"], "height": w["height"], "length": w["length"], "batch_size": 1, "start_image": ["11", 0]}},
        "13": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["5", 0], "add_noise": "enable", "noise_seed": seed, "steps": 4, "cfg": 1.0,
               "sampler_name": "euler", "scheduler": "simple", "positive": ["12", 0], "negative": ["12", 1], "latent_image": ["12", 2],
               "start_at_step": 0, "end_at_step": 2, "return_with_leftover_noise": "enable"}},
        "14": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["6", 0], "add_noise": "disable", "noise_seed": seed, "steps": 4, "cfg": 1.0,
               "sampler_name": "euler", "scheduler": "simple", "positive": ["12", 0], "negative": ["12", 1], "latent_image": ["13", 0],
               "start_at_step": 2, "end_at_step": 10000, "return_with_leftover_noise": "disable"}},
        "15": {"class_type": "VAEDecode", "inputs": {"samples": ["14", 0], "vae": ["10", 0]}},
        "16": {"class_type": "CreateVideo", "inputs": {"images": ["15", 0], "fps": w["fps"]}},
        "17": {"class_type": "SaveVideo", "inputs": {"video": ["16", 0], "filename_prefix": prefix, "format": "mp4", "codec": "h264"}},
    }


def from_workflow(path, values):
    raw = Path(path).read_text(encoding="utf-8")
    for k, v in values.items():
        tag = "{{" + k + "}}"
        raw = raw.replace(f'"{tag}"', json.dumps(v)).replace(tag, json.dumps(str(v))[1:-1])
    return json.loads(raw)


def i2v(a):
    api, check_ready, download, get_host, wait_outputs = comfy()
    host = get_host(a.host); check_ready(host)
    pick = dict(p.split("=") for p in (a.pick or []))
    w = PACK["wan_defaults"]; CLIPS.mkdir(parents=True, exist_ok=True)
    for s in shots(a.shots):
        src = KEYS / f"{s['id']}_v{pick.get(s['id'], '1')}.png"
        if not src.exists():
            print(f"  {s['id']}: thiếu {src.name} — bỏ qua"); continue
        seed = random.randint(1, 2**31 - 1)
        name = upload(host, src)
        if a.workflow:
            g = from_workflow(a.workflow, {"prompt": s["motion"], "negative": w["negative"], "image": name, "seed": seed,
                                           "width": w["width"], "height": w["height"], "frames": w["length"]})
        else:
            g = wan_graph(name, s["motion"], w["negative"], seed, w, f"miental/{s['id']}")
        print(f"  {s['id']} ({src.name}) seed {seed} ... (vài phút)", end=" ", flush=True)
        files = wait_outputs(host, submit(api, host, g), timeout=3600)
        vids = [f for f in files if Path(f[0]).suffix.lower() in (".mp4", ".webm", ".mov", ".mkv")]
        if vids:
            k = len(list(CLIPS.glob(f"{s['id']}_t*.mp4"))) + 1
            dest = CLIPS / f"{s['id']}_t{k}{Path(vids[0][0]).suffix}"
            download(host, *vids[0], dest); (CLIPS / f"{s['id']}_chon.txt").write_text(dest.name, encoding="utf-8")
            print("xong", dest.name)
        else:
            print("không có video đầu ra", files)


# ------------------------------------------------------------------ 3. hậu kỳ + ghép
LOOK = ("gblur=sigma=0.6,curves=all='0/0.04 1/0.96',colorbalance=rs=0.03:bs=-0.04,eq=saturation=0.9,"
        "noise=alls=6:allf=t,vignette=PI/5")


def text_png(s, path):
    from render_draft import font
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    sizes = s.get("text_sizes") or [58] * len(s["text"])
    rows, y, widest = [], s.get("text_y", 1110), 0
    for t, sz in zip(s["text"], sizes):
        f = font(sz); tw = d.textlength(t, font=f); widest = max(widest, tw); rows.append((t, f, tw, y)); y += int(sz * 1.55)
    y0 = s.get("text_y", 1110)
    panel = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(panel).rounded_rectangle([510 - widest / 2 - 40, y0 - 26, 510 + widest / 2 + 40, y + 4], 28, fill=(10, 8, 6, 105))
    img.alpha_composite(panel.filter(ImageFilter.GaussianBlur(18)))
    for t, f, tw, yy in rows:
        d.text((510 - tw / 2 + 3, yy + 3), t, font=f, fill=(0, 0, 0, 150))
        d.text((510 - tw / 2, yy), t, font=f, fill=(250, 240, 220, 255))
    img.save(path)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("ffmpeg lỗi:\n" + r.stderr[-1500:])


def shot_file(s, work, interp):
    """1 shot -> work/real/<id>.mp4 (1080x1920, 24fps, look phim, chữ). Ưu tiên clip; thiếu clip thì dùng ảnh khung (cảnh báo)."""
    out = work / f"{s['id']}.mp4"; tmp = work / f"{s['id']}.tmp.mp4"
    txt = work / f"{s['id']}_text.png"; text_png(s, txt)
    chosen = CLIPS / f"{s['id']}_chon.txt"
    clip = CLIPS / chosen.read_text(encoding="utf-8").strip() if chosen.exists() else None
    mi = "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc" if interp == "mci" else "minterpolate=fps=24:mi_mode=blend"
    if clip and clip.exists():
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(clip)],
                                   capture_output=True, text=True).stdout.strip()) - 0.6
        src = ["-i", str(clip)]
        vf = (f"[0:v]trim=start=0.4:duration={dur:.3f},setpts=PTS-STARTPTS,scale=720:1280:force_original_aspect_ratio=increase,"
              f"crop=720:1280,{mi},scale={W}:{H}:flags=lanczos,{LOOK}[v]")
    else:
        key = KEYS / f"{s['id']}_v1.png"
        if not key.exists():
            raise SystemExit(f"{s['id']}: chưa có clip lẫn ảnh khung")
        print(f"  ! {s['id']}: chưa có clip, tạm dùng ảnh tĩnh (sẽ trông giả hơn)")
        dur = 4.5
        src = ["-framerate", str(FPS), "-loop", "1", "-t", f"{dur}", "-i", str(key)]
        vf = (f"[0:v]scale=1188:2079:force_original_aspect_ratio=increase,crop=1188:2079,"
              f"crop={W}:{H}:(iw-{W})/2:(ih-{H})/2*(1-t/{dur}),{LOOK}[v]")
    fo = dur - 1.0 if not s.get("end_card") else dur - 0.6
    vf += (f";[1:v]format=rgba,fade=t=in:st=0.5:d=0.6:alpha=1,fade=t=out:st={fo:.2f}:d=0.5:alpha=1[t];"
           f"[v][t]overlay=0:0:shortest=1,format=yuv420p[o]")
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *src, "-framerate", str(FPS), "-loop", "1", "-i", str(txt),
         "-filter_complex", vf, "-map", "[o]", "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "18", "-maxrate", "20M", "-bufsize", "40M", "-pix_fmt", "yuv420p", str(tmp)])
    tmp.replace(out)
    return out, dur


def assemble(a):
    import render_draft as rd
    work = ROOT / "work/real"; work.mkdir(parents=True, exist_ok=True)
    parts = [shot_file(s, work, a.interp) for s in PACK["shots"]]
    XF = 0.5
    ins, fc, prev, off = [], [], "0:v", 0.0
    for i, (p, d) in enumerate(parts):
        ins += ["-i", str(p)]
    for i in range(1, len(parts)):
        off += parts[i - 1][1] - XF
        lab = f"x{i}"
        fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[{lab}]")
        prev = lab
    total = sum(d for _, d in parts) - XF * (len(parts) - 1)
    fc.append(f"[{prev}]fade=t=in:st=0:d=0.6,fade=t=out:st={total - 0.8:.3f}:d=0.8[vout]")
    video = work / "video_only.mp4"
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[vout]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-maxrate", "20M", "-bufsize", "40M", "-pix_fmt", "yuv420p", str(video)])
    durs = [d - (XF if i < len(parts) - 1 else 0) for i, (_, d) in enumerate(parts)]
    raw = work / "ambience_real.wav"; rd.make_audio(raw, durs)
    norm = work / "ambience_real_norm.wav"; rd.loudnorm(raw, norm)
    out = ROOT / "06_final_cut/mien_tay_nguoi_that.mp4"; tmp = out.with_name("mien_tay_nguoi_that.tmp.mp4")
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(video), "-i", str(norm), "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "384k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(tmp)])
    tmp.replace(out); print(f"xong {out} ({total:.1f}s)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("buoc", choices=["keyframes", "sheet", "i2v", "assemble"])
    ap.add_argument("--host"); ap.add_argument("--shots", nargs="*"); ap.add_argument("--n", type=int)
    ap.add_argument("--pick", nargs="*", help="vd. s01=2 s04=3 (số trên tờ chọn ảnh)")
    ap.add_argument("--workflow", help="workflow Wan I2V dạng API có placeholder")
    ap.add_argument("--interp", choices=["blend", "mci"], default="blend", help="nội suy 16→24fps: blend nhanh, mci mượt hơn nhưng chậm")
    a = ap.parse_args()
    {"keyframes": keyframes, "sheet": sheet, "i2v": i2v, "assemble": assemble}[a.buoc](a)
