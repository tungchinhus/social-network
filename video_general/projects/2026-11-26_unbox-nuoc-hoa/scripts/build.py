"""Dung video: FFmpeg xu ly hinh/tieng, Remotion them hieu ung, FFmpeg ghep lai.

Cach dung (chay tu thu muc project):
  python scripts/build.py preview   -> work/preview_B.mp4 (720x1280, de duyet)
  python scripts/build.py final     -> output/<ten>.mp4 (1080x1920); khong ghi de file da co
  them --vui                -> ban vui nhon co nhac nen va hieu ung am thanh (file rieng)
"""
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent  # thu muc project cua video nay
ENGINE = ROOT.parents[1] / "auto_edit"  # bo may dung dung chung
REMOTION = ENGINE / "remotion"
CUT = ROOT / "work" / "cut_B.mp4"
BASE = REMOTION / "public" / "media" / "unbox-nuoc-hoa" / "cut_base.mp4"
AUDIO = ROOT / "work" / "audio_B.wav"
TOTAL_SECONDS = 1212 / 30  # khop TOTAL_FRAMES trong remotion/src/videos/unbox-nuoc-hoa/plan.ts
LOUDNESS = "I=-16:TP=-1.5:LRA=11"

mode = sys.argv[1] if len(sys.argv) > 1 else ""
if mode not in ("preview", "final"):
    raise SystemExit(__doc__)
fun = "--vui" in sys.argv
suffix = "_vui" if fun else ""
target = (ROOT / "work" / f"preview_B{suffix}.mp4" if mode == "preview"
          else ROOT / "output" / f"unbox_nuoc_hoa{suffix}_9x16.mp4")
if mode == "final" and target.exists():
    raise SystemExit(f"Da co {target}, khong ghi de. Doi ten hoac chuyen file cu truoc.")


def run(cmd, **kw):
    return subprocess.run([str(c) for c in cmd], check=True, **kw)


def ffmpeg(*args):
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args])


print("1/4 Chinh hinh nen 1080x1920")
BASE.parent.mkdir(parents=True, exist_ok=True)
ffmpeg("-i", CUT, "-an", "-vf",
       "hqdn3d=1.5:1.5:4:4,scale=1080:1920:flags=lanczos,eq=brightness=0.015:contrast=1.04:saturation=1.05,"
       "unsharp=5:5:0.45", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-g", "30", "-pix_fmt", "yuv420p",
       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", BASE)

print("2/4 Can bang am thanh (loudnorm 2 luot)")
# Loc u nen, giam on nhe, nen cac dot on lon (xe chay qua) roi chuan hoa do to
clean = ("highpass=f=90,afftdn=nr=8:nf=-40,"
         "acompressor=threshold=-24dB:ratio=3.5:attack=8:release=250:makeup=2")
log = run(["ffmpeg", "-hide_banner", "-nostats", "-i", CUT, "-vn", "-af",
           f"{clean},loudnorm={LOUDNESS}:print_format=json", "-f", "null", "-"],
          capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
m = json.loads(log[log.rindex("{"):log.rindex("}") + 1])
second = (f"loudnorm={LOUDNESS}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}")
ffmpeg("-i", CUT, "-vn", "-af",
       f"{clean},{second},aresample=48000,alimiter=limit=0.84:level=false,"
       f"apad,atrim=0:{TOTAL_SECONDS},afade=t=out:st={TOTAL_SECONDS - 1.2}:d=1.2",
       "-ar", "48000", "-c:a", "pcm_s16le", AUDIO)

if fun:
    print("    Tron nhac nen va hieu ung")
    run([sys.executable, ENGINE / "scripts" / "make_music.py", ROOT])
    mixed = ROOT / "work" / "audio_B_vui.wav"
    # Tieng goc ha xuong lam nen; nhac tu giam khi hieu ung vang len; chuan hoa lai tong the
    graph = ("[0:a]volume=-9dB,aformat=channel_layouts=stereo[orig];"
             "[1:a]aformat=channel_layouts=stereo,volume=-9dB[music];"
             "[2:a]aformat=channel_layouts=stereo,volume=-5dB,asplit=2[fx][key];"
             "[music][key]sidechaincompress=threshold=0.04:ratio=4:attack=5:release=220[ducked];"
             "[orig][ducked][fx]amix=inputs=3:duration=first:normalize=0")
    inputs = ["-i", AUDIO, "-i", ROOT / "work" / "music.wav", "-i", ROOT / "work" / "sfx.wav"]
    target_loud = "I=-14:TP=-1.5:LRA=11"
    log = run(["ffmpeg", "-hide_banner", "-nostats", *inputs, "-filter_complex",
               f"{graph},loudnorm={target_loud}:print_format=json", "-f", "null", "-"],
              capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    m = json.loads(log[log.rindex("{"):log.rindex("}") + 1])
    ffmpeg(*inputs, "-filter_complex",
           f"{graph},loudnorm={target_loud}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
           f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']},"
           "aresample=48000,alimiter=limit=0.84:level=false", "-ar", "48000", "-c:a", "pcm_s16le", mixed)
    AUDIO = mixed

print("3/4 Remotion ket xuat hinh")
silent = ROOT / "work" / f"render_{mode}{suffix}_silent.mp4"
quality = [f"--scale={2 / 3!r}", "--crf=21"] if mode == "preview" else ["--crf=17"]
run(["npx.cmd" if sys.platform == "win32" else "npx", "remotion", "render", "src/index.ts",
     "Vui" if fun else "Main", silent,
     "--muted", "--concurrency=4", "--color-space=bt709", "--log=warn", *quality], cwd=REMOTION)

print("4/4 Ghep hinh va tieng")
target.parent.mkdir(parents=True, exist_ok=True)
ffmpeg("-i", silent, "-i", AUDIO, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
       "-shortest", "-movflags", "+faststart", target)
silent.unlink()
print("Xong:", target)
