"""Phan tich video goc: loi thoai, khoang lang, chuyen canh, anh khung hinh.

Cach dung: python analyze.py <video> <thu_muc_ket_qua>
Video goc chi duoc doc.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import torch  # nap truoc de ctranslate2 tim thay DLL CUDA di kem PyTorch
from faster_whisper import WhisperModel

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
video = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
(out / "frames").mkdir(parents=True, exist_ok=True)


def ffmpeg_log(*args):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), *args, "-f", "null", "-"]
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stderr


# 1. Khoang lang (hai nguong de phan biet im hang va nen nho)
silences = {}
for db in (-35, -28):
    log = ffmpeg_log("-vn", "-af", f"silencedetect=noise={db}dB:d=0.35")
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    silences[str(db)] = [[round(a, 2), round(b, 2)] for a, b in zip(starts, ends)]

# 2. Chuyen canh
log = ffmpeg_log("-an", "-vf", "select='gt(scene,0.25)',showinfo")
scenes = [round(float(x), 2) for x in re.findall(r"pts_time:([\d.]+)", log)]

# 3. Anh khung hinh moi 1 giay, ghep thanh bang co ghi thoi gian (giay) cua dung khung do
font = ROOT / "remotion" / "public" / "fonts" / "BeVietnamPro-Bold.ttf"
vf = (
    "select='not(mod(n,30))',scale=240:426,"
    "drawtext=fontfile=BeVietnamPro-Bold.ttf:text='%{eif\\:t\\:d}s':x=6:y=6:fontsize=30:"
    "fontcolor=white:box=1:boxcolor=black@0.7,"
    "tile=8x3:padding=4:color=gray"
)
subprocess.run(
    ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(video), "-vf", vf,
     "-fps_mode", "vfr", "-q:v", "4", str(out / "frames" / "sheet_%02d.jpg")],
    cwd=font.parent, check=True,
)

# 4. Loi thoai
model = WhisperModel(str(ROOT / "models" / "faster-whisper-large-v3"), device="cuda", compute_type="int8_float16")
segments, _ = model.transcribe(
    str(video), language="vi", word_timestamps=True, beam_size=5,
    condition_on_previous_text=False, vad_filter=True,
    vad_parameters={"min_silence_duration_ms": 350},
)
transcript = [
    {
        "start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
        "avg_logprob": round(s.avg_logprob, 3), "no_speech_prob": round(s.no_speech_prob, 3),
        "words": [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)}
                  for w in s.words],
    }
    for s in segments
]

(out / "analysis.json").write_text(
    json.dumps({"video": str(video), "silences": silences, "scenes": scenes, "transcript": transcript},
               ensure_ascii=False, indent=1), encoding="utf-8")

print("== LOI THOAI")
for i, s in enumerate(transcript, 1):
    low = [f"{w['w']}({w['p']})" for w in s["words"] if w["p"] < 0.6]
    print(f"{i:02d} [{s['start']:7.2f}-{s['end']:7.2f}] {s['text']}" + (f"   ?? {', '.join(low)}" if low else ""))
print("== KHOANG LANG")
for db, items in silences.items():
    print(db, "dB:", len(items), "doan,", round(sum(b - a for a, b in items), 1), "s:",
          " ".join(f"{a}-{b}" for a, b in items))
print("== CHUYEN CANH", len(scenes), scenes)
