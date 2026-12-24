"""Nhan dien tung cua so co giong noi voi 3 cach xu ly am thanh de doi chieu.

Cach dung: python transcribe_windows.py <video> <bat_dau-ket_thuc> [...]
"""
import subprocess
import sys
from pathlib import Path

import torch  # nap truoc de ctranslate2 tim thay DLL CUDA di kem PyTorch
import numpy as np
from faster_whisper import WhisperModel

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
video = sys.argv[1]
VARIANTS = {
    "goc  ": "anull",
    "loc  ": "highpass=f=120,lowpass=f=6000,afftdn=nf=-25,speechnorm=e=6:r=0.0005:l=1",
    "giong": "highpass=f=200,lowpass=f=3800,loudnorm=I=-16",
}

model = WhisperModel(str(ROOT / "models" / "faster-whisper-large-v3"), device="cuda", compute_type="int8_float16")
for window in sys.argv[2:]:
    a, b = map(float, window.split("-"))
    print(f"== {a}-{b}")
    for name, filters in VARIANTS.items():
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", str(a), "-t", str(b - a), "-i", video,
               "-vn", "-af", filters, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]
        audio = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()
        segs, _ = model.transcribe(audio, language="vi", beam_size=8, word_timestamps=True,
                                   condition_on_previous_text=False, vad_filter=False)
        parts = []
        for s in segs:
            mean_p = sum(w.probability for w in s.words) / max(len(s.words), 1)
            parts.append(f"[{a + s.start:.1f}-{a + s.end:.1f} p={mean_p:.2f} im={s.no_speech_prob:.2f}] {s.text.strip()}")
        print(" ", name, " ".join(parts) or "(trong)")
