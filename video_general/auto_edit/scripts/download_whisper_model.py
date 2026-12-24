"""Tai mo hinh faster-whisper large-v3 (~3 GB) vao auto_edit/models va nap thu tren GPU.

Chi can chay lai khi thu muc models bi xoa hoac cai tren may khac.
"""
import time
from pathlib import Path

import torch  # nap truoc de ctranslate2 tim thay DLL CUDA di kem PyTorch
from faster_whisper import WhisperModel, download_model

MODEL_DIR = Path(__file__).resolve().parent.parent / "models" / "faster-whisper-large-v3"

download_model("large-v3", output_dir=str(MODEL_DIR))
t = time.time()
WhisperModel(str(MODEL_DIR), device="cuda", compute_type="int8_float16")
print("Nap len GPU OK: %.1fs | CUDA: %s" % (time.time() - t, torch.cuda.is_available()))
