"""
realism_test.py — Thử quy trình làm clip AI trông như quay thật (skills/ai-footage-realism).

Thứ tự xử lý: (upscale) -> correction/grade -> blur rất nhẹ -> grain  [+ nội suy fps nếu < 24]
Xuất ra:  <tên>_real.mp4      bản đã xử lý
          <tên>_compare.mp4   trái = gốc, phải = đã xử lý (để so sánh)
          <tên>_compare.png   ảnh so sánh 1 khung giữa clip

Cách dùng (PowerShell, tại thư mục dự án):
  python tools/realism_test.py "projects/<tên>/input/clip.mp4"
  python tools/realism_test.py "projects/<tên>/04_raw_generations/shot1.mp4" --preset ugc
  python tools/realism_test.py clip.mp4 --lut "projects/<tên>/02_characters_and_assets/luts/look.cube" --upscale 1080
Tuỳ chọn:
  --preset cinematic|ugc   (mặc định cinematic)
  --strength 0.5..2.0      nhân cường độ blur/grain (mặc định 1.0)
  --upscale 1080           phóng chiều cao lên 1080 bằng lanczos (thay tạm cho Topaz/Real-ESRGAN)
  --lut path.cube          áp LUT màu (tuỳ chọn)
  --cpu                    ép dùng libx264 thay vì NVENC
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

PRESETS = {
    # sat: độ bão hoà, contrast, blur sigma, grain cường độ, vignette
    "cinematic": dict(sat=0.90, contrast=1.04, gamma=0.98, blur=0.55, grain=6, vignette=True),
    "ugc":       dict(sat=0.95, contrast=1.00, gamma=1.00, blur=0.75, grain=12, vignette=False),
}


def run(cmd):
    print(">", " ".join(str(c) for c in cmd))
    r = subprocess.run(cmd)
    if r.returncode != 0:
        sys.exit(f"Lỗi khi chạy ffmpeg (mã {r.returncode}).")


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height,r_frame_rate:format=duration",
         "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    s = d["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(num) / float(den), float(d["format"].get("duration", 0))


def has_audio(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                          "stream=index", "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout
    return bool(out.strip())


def nvenc_ok():
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "lavfi", "-i", "color=c=black:s=256x256:d=0.1",
                        "-c:v", "h264_nvenc", "-f", "null", "-"], capture_output=True)
    return r.returncode == 0


def default_outdir(src):
    """Clip nằm trong projects/<tên>/ thì xuất vào work/ của project đó."""
    repo = Path(__file__).resolve().parent.parent
    projects = repo / "projects"
    full = src.resolve()
    if projects in full.parents:
        return projects / full.relative_to(projects).parts[0] / "work" / "realism_test"
    return repo / "auto_edit" / "work" / "realism_test"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--preset", default="cinematic", choices=PRESETS)
    ap.add_argument("--strength", type=float, default=1.0)
    ap.add_argument("--upscale", type=int, default=0)
    ap.add_argument("--lut", default="")
    ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--outdir", default="", help="mặc định: <project>/work/realism_test của clip")
    a = ap.parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"Không tìm thấy {tool} trong PATH.")

    src = Path(a.input)
    if not src.exists():
        sys.exit(f"Không thấy file: {src}")
    outdir = Path(a.outdir) if a.outdir else default_outdir(src)
    outdir.mkdir(parents=True, exist_ok=True)
    w, h, fps, dur = probe(src)
    p = PRESETS[a.preset]
    print(f"Nguồn: {w}x{h} @ {fps:.2f}fps, {dur:.1f}s — preset {a.preset}, strength {a.strength}")

    # ---- chuỗi filter theo đúng thứ tự của kỹ năng ----
    vf = []
    if fps < 23.5:  # clip AI 16fps -> nội suy lên 24
        vf.append("minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1")
    if a.upscale and a.upscale > h:
        vf.append(f"scale=-2:{a.upscale}:flags=lanczos")
    vf.append(f"eq=saturation={p['sat']}:contrast={p['contrast']}:gamma={p['gamma']}")
    if a.lut:
        lut = Path(a.lut).as_posix().replace(":", "\\:")
        vf.append(f"lut3d='{lut}'")
    vf.append(f"gblur=sigma={p['blur'] * a.strength:.2f}")
    if p["vignette"]:
        vf.append("vignette=angle=PI/6")
    vf.append(f"noise=c0s={int(p['grain'] * a.strength)}:c0f=t+u")
    vf.append("format=yuv420p")
    vf = ",".join(vf)

    use_gpu = (not a.cpu) and nvenc_ok()
    venc = (["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "18", "-b:v", "0"] if use_gpu
            else ["-c:v", "libx264", "-preset", "medium", "-crf", "18"])
    print("Encoder:", "NVENC (GPU)" if use_gpu else "libx264 (CPU)")
    aenc = ["-c:a", "aac", "-b:a", "320k"] if has_audio(src) else ["-an"]

    real = outdir / f"{src.stem}_real.mp4"
    run(["ffmpeg", "-y", "-hide_banner", "-i", str(src), "-vf", vf, *venc, *aenc,
         "-movflags", "+faststart", str(real)])

    # ---- video so sánh trái/phải (cùng chiều cao, có nhãn) ----
    H = min(1080, max(h, a.upscale or 0))
    label = "drawtext=text='{t}':x=20:y=20:fontsize=36:fontcolor=white:box=1:boxcolor=black@0.5"
    fc = (f"[0:v]scale=-2:{H},fps=24,format=yuv420p,{label.format(t='GOC')}[l];"
          f"[1:v]scale=-2:{H},fps=24,format=yuv420p,{label.format(t='NHU THAT')}[r];"
          f"[l][r]hstack=inputs=2[v]")
    cmp_mp4 = outdir / f"{src.stem}_compare.mp4"
    run(["ffmpeg", "-y", "-hide_banner", "-i", str(src), "-i", str(real), "-filter_complex", fc,
         "-map", "[v]", *venc, "-an", str(cmp_mp4)])

    cmp_png = outdir / f"{src.stem}_compare.png"
    run(["ffmpeg", "-y", "-hide_banner", "-ss", f"{dur * 0.37:.2f}", "-i", str(cmp_mp4),
         "-frames:v", "1", str(cmp_png)])

    print("\nXong. Mở để so sánh:")
    for f in (cmp_png, cmp_mp4, real):
        print("  ", f.resolve())
    print("Mẹo: xem trên điện thoại; nếu thấy mềm quá -> --strength 0.7, còn 'nhựa' -> --strength 1.4")


if __name__ == "__main__":
    main()
