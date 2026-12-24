"""Chay thu faster-whisper large-v3 tren GPU voi mot file am thanh.

Cach dung: python test_whisper.py <file_am_thanh>
"""
import sys
import time
from pathlib import Path

import torch  # nap truoc de ctranslate2 tim thay DLL CUDA di kem PyTorch
from faster_whisper import WhisperModel

sys.stdout.reconfigure(encoding="utf-8")
MODEL_DIR = Path(__file__).resolve().parent.parent / "models" / "faster-whisper-large-v3"

t = time.time()
model = WhisperModel(str(MODEL_DIR), device="cuda", compute_type="int8_float16")
segments, info = model.transcribe(sys.argv[1], language="vi", word_timestamps=True)
for s in segments:
    print("[%.2f-%.2f] %s" % (s.start, s.end, s.text.strip()))
    print("   do tin cay tung tu:", " ".join("%s(%.2f)" % (w.word.strip(), w.probability) for w in s.words))
print("Tong thoi gian: %.1fs" % (time.time() - t))
