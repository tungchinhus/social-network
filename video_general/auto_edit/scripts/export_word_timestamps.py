"""
export_word_timestamps.py — Xuất mốc thời gian từng từ (word-level timestamps) bằng faster-whisper local.

Dùng để đồng bộ hiệu ứng UI/GSAP/Three.js (HyperFrames) hoặc caption (Remotion) khớp từng mili-giây với giọng đọc.

Cách dùng:
  python auto_edit/scripts/export_word_timestamps.py voice.wav --out word_timestamps.json
  python auto_edit/scripts/export_word_timestamps.py voice.wav --language vi --device cuda --out data/word_timestamps.json
"""
import argparse
import json
import sys
from pathlib import Path

import torch  # nạp trước để ctranslate2 tìm thấy DLL CUDA đi kèm PyTorch
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MODEL = ROOT / "models" / "faster-whisper-large-v3"


def export_timestamps(audio_path, out_path, model_path, language="vi", device="cuda", compute_type="int8_float16"):
    model = WhisperModel(str(model_path), device=device, compute_type=compute_type)
    segments, info = model.transcribe(
        str(audio_path),
        language=language,
        beam_size=5,
        word_timestamps=True,
        vad_filter=True,
    )

    words = []
    segs_out = []
    for seg in segments:
        seg_words = []
        for w in seg.words or []:
            item = {
                "word": w.word.strip(),
                "start": round(w.start, 3),
                "end": round(w.end, 3),
                "prob": round(w.probability, 3),
            }
            words.append(item)
            seg_words.append(item)
        segs_out.append({
            "start": round(seg.start, 3),
            "end": round(seg.end, 3),
            "text": seg.text.strip(),
            "words": seg_words,
        })

    payload = {
        "source": str(audio_path),
        "language": info.language,
        "duration": round(info.duration, 3),
        "word_count": len(words),
        "words": words,
        "segments": segs_out,
    }

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Đã xuất {len(words)} từ ({payload['duration']}s) -> {out}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Export word-level timestamps JSON using faster-whisper")
    parser.add_argument("audio", help="Đường dẫn file audio/video (.wav, .mp3, .mp4)")
    parser.add_argument("--out", default="word_timestamps.json", help="File JSON đầu ra")
    parser.add_argument("--model", default=str(DEFAULT_MODEL), help="Đường dẫn model hoặc tên model (vd: turbo)")
    parser.add_argument("--language", default="vi", help="Ngôn ngữ (mặc định: vi)")
    parser.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu", help="cuda hoặc cpu")
    parser.add_argument("--compute-type", default="int8_float16" if torch.cuda.is_available() else "int8", help="int8_float16 / int8")
    args = parser.parse_args()

    export_timestamps(
        audio_path=args.audio,
        out_path=args.out,
        model_path=args.model,
        language=args.language,
        device=args.device,
        compute_type=args.compute_type,
    )


if __name__ == "__main__":
    main()
