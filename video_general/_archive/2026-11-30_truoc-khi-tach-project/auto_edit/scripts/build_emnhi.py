"""Dung video "em Nhi": FFmpeg chinh hinh/tieng, Remotion them bong thoai, FFmpeg ghep lai.

Cach dung:
  python build_emnhi.py preview   -> work/preview_emNhi_v2.mp4 (720x1280, de duyet)
  python build_emnhi.py final     -> output/emNhi_9x16.mp4 (1080x1920); khong ghi de file da co
Moc thoi gian va loi thoai: remotion/src/emnhi.json
Vi tri mui ten: chay track_emnhi.py truoc khi dung (khi doi moc KEYS)
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

import make_music as mm

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "work"
REMOTION = ROOT / "remotion"
SOURCE = Path.home() / "Downloads" / "emNhi" / "123.mp4"  # chi doc, khong sua
BASE = REMOTION / "public" / "media" / "emnhi_base.mp4"
data = json.loads((REMOTION / "src" / "emnhi.json").read_text(encoding="utf-8"))
TOTAL = data["totalSeconds"]

mode = sys.argv[1] if len(sys.argv) > 1 else ""
if mode not in ("preview", "final"):
    raise SystemExit(__doc__)
target = WORK / "preview_emNhi_v2.mp4" if mode == "preview" else ROOT / "output" / "emNhi_9x16.mp4"
if mode == "final" and target.exists():
    raise SystemExit(f"Da co {target}, khong ghi de. Doi ten hoac chuyen file cu truoc.")


def run(cmd, **kw):
    return subprocess.run([str(c) for c in cmd], check=True, **kw)


def ffmpeg(*args):
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args])


def loudnorm(inputs, graph, setting):
    """Chuan hoa do to 2 luot; tra ve chuoi loc cho luot thu hai."""
    log = run(["ffmpeg", "-hide_banner", "-nostats", *inputs, "-filter_complex",
               f"{graph},loudnorm={setting}:print_format=json", "-f", "null", "-"],
              capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    m = json.loads(log[log.rindex("{"):log.rindex("}") + 1])
    return (f"{graph},loudnorm={setting}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
            f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']},"
            "aresample=48000,alimiter=limit=0.84:level=false")


def sfx_siren():
    t = mm.clock(1.3)
    f = 760 + 240 * np.sign(np.sin(2 * np.pi * 3.1 * t))
    return mm.fade_edges(np.sin(2 * np.pi * np.cumsum(f) / mm.SR) * np.linspace(1, 0.4, len(t)), 15)


print("1/4 Chinh hinh nen 1080x1920, lam mo doan quay giay to")
blur = data["blur"]
ffmpeg("-i", SOURCE, "-an", "-vf",
       f"gblur=sigma=14:steps=2:enable='between(t,{blur['from']},{blur['to']})',"
       "hqdn3d=1.5:1.5:4:4,scale=1080:1920:flags=lanczos,eq=brightness=0.02:contrast=1.05:saturation=1.08,"
       "unsharp=5:5:0.45", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-g", "24", "-pix_fmt", "yuv420p",
       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", BASE)

print("2/4 Am thanh: tieng goc ha nho, nhac nen va hieu ung")
original = WORK / "emnhi_audio_goc.wav"
graph = loudnorm(["-i", SOURCE], "[0:a]highpass=f=90,afftdn=nr=8:nf=-40,"
                 "acompressor=threshold=-24dB:ratio=3.5:attack=8:release=250:makeup=2", "I=-16:TP=-1.5:LRA=11")
ffmpeg("-i", SOURCE, "-vn", "-filter_complex", f"{graph},apad,atrim=0:{TOTAL}", "-ar", "48000",
       "-c:a", "pcm_s16le", original)

mm.LENGTH = TOTAL
mm.fun = {"drumrolls": []}
music, effects = WORK / "emnhi_music.wav", WORK / "emnhi_sfx.wav"
mm.save(music, mm.make_music())
bank = {"pop": (mm.sfx_pop, 0.55), "boing": (mm.sfx_boing, 0.45), "bubbles": (mm.sfx_bubbles, 0.5),
        "tada": (mm.sfx_tada, 0.55), "siren": (sfx_siren, 0.28)}
track = mm.timeline()
for item in data["items"]:
    make, gain = bank[item["sfx"]]
    mm.add(track, item["from"], make(), gain)
for t in data["whooshes"]:
    mm.add(track, t - 0.16, mm.sfx_whoosh(), 0.4)
mm.save(effects, track)

mixed = WORK / "emnhi_audio_mix.wav"
inputs = ["-i", original, "-i", music, "-i", effects]
graph = ("[0:a]volume=-9dB,aformat=channel_layouts=stereo[orig];"
         "[1:a]aformat=channel_layouts=stereo,volume=-9dB[music];"
         "[2:a]aformat=channel_layouts=stereo,volume=-5dB,asplit=2[fx][key];"
         "[music][key]sidechaincompress=threshold=0.04:ratio=4:attack=5:release=220[ducked];"
         "[orig][ducked][fx]amix=inputs=3:duration=first:normalize=0")
ffmpeg(*inputs, "-filter_complex", loudnorm(inputs, graph, "I=-14:TP=-1.5:LRA=11"), "-ar", "48000",
       "-c:a", "pcm_s16le", mixed)

print("3/4 Remotion ket xuat hinh")
silent = WORK / f"render_emnhi_{mode}_silent.mp4"
quality = [f"--scale={2 / 3!r}", "--crf=21"] if mode == "preview" else ["--crf=17"]
run(["npx.cmd" if sys.platform == "win32" else "npx", "remotion", "render", "src/index.ts", "EmNhi", silent,
     "--muted", "--concurrency=4", "--color-space=bt709", "--log=warn", *quality], cwd=REMOTION)

print("4/4 Ghep hinh va tieng")
target.parent.mkdir(parents=True, exist_ok=True)
ffmpeg("-i", silent, "-i", mixed, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
       "-shortest", "-movflags", "+faststart", target)
silent.unlink()
print("Xong:", target)
