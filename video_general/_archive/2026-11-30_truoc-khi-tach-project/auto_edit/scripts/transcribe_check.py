"""Nhan dien lai loi thoai theo tung doan ngan, so sanh am thanh goc va am thanh da loc.

Cach dung: python transcribe_check.py <video> <thu_muc_ket_qua>
"""
import json
import subprocess
import sys
from pathlib import Path

import torch  # nap truoc de ctranslate2 tim thay DLL CUDA di kem PyTorch
import numpy as np
from faster_whisper import WhisperModel
from faster_whisper.vad import VadOptions, get_speech_timestamps

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
video, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
SR = 16000


def load(filters):
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(video), "-vn"]
    if filters:
        cmd += ["-af", filters]
    cmd += ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


audios = {
    "goc": load(None),
    "loc": load("highpass=f=90,lowpass=f=7500,afftdn=nf=-25,dynaudnorm=f=250:g=15"),
}

print("== VAD (doan may phat hien co giong nguoi)")
vad = {}
for name, a in audios.items():
    ts = get_speech_timestamps(a, VadOptions(threshold=0.35, min_silence_duration_ms=400, speech_pad_ms=150))
    vad[name] = [[round(t["start"] / SR, 2), round(t["end"] / SR, 2)] for t in ts]
    print(name, len(ts), "doan:", vad[name])

model = WhisperModel(str(ROOT / "models" / "faster-whisper-large-v3"), device="cuda", compute_type="int8_float16")
result = {"vad": vad}
for name, a in audios.items():
    rows = []
    for start in range(0, int(len(a) / SR) + 1, 15):
        chunk = a[start * SR:(start + 15) * SR]
        if len(chunk) < SR:
            continue
        segs, _ = model.transcribe(
            chunk, language="vi", word_timestamps=True, beam_size=5, condition_on_previous_text=False,
            vad_filter=False, hallucination_silence_threshold=1.5,
        )
        for s in segs:
            words = [{"w": w.word.strip(), "s": round(start + w.start, 2), "e": round(start + w.end, 2),
                      "p": round(w.probability, 2)} for w in s.words]
            mean_p = sum(w["p"] for w in words) / max(len(words), 1)
            rows.append({"start": round(start + s.start, 2), "end": round(start + s.end, 2), "text": s.text.strip(),
                         "mean_p": round(mean_p, 2), "no_speech": round(s.no_speech_prob, 2),
                         "compression": round(s.compression_ratio, 2), "words": words})
    result[name] = rows
    print("== LOI THOAI -", name)
    for r in rows:
        print(f"[{r['start']:7.2f}-{r['end']:7.2f}] p={r['mean_p']:.2f} im={r['no_speech']:.2f} | {r['text']}")

(out / "transcript_check.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
