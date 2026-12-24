"""Tao file SRT va ASS (kieu chu noi bat cho video 9:16) tu danh sach chu mo ta.

Cach dung (chay tu thu muc project): python scripts/make_captions.py
Sua noi dung trong CAPTIONS roi chay lai. Moc thoi gian tinh theo ban cat work/cut_B.mp4.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YELLOW, WHITE = r"{\c&H0AD6FF&}", r"{\c&HFFFFFF&}"  # ASS ghi mau theo thu tu BGR

# (bat dau, ket thuc, noi dung, cum tu to vang)
CAPTIONS = [
    (0.00, 1.95, "Trong thùng này\ncó gì?", "có gì?"),
    (2.00, 3.65, "Khui kiện\nnước hoa", "nước hoa"),
    (3.70, 7.65, "Rạch lớp băng keo", "băng keo"),
    (7.70, 12.15, "Mở nắp thùng", "Mở nắp"),
    (12.20, 14.65, "2 gói bọc\nchống sốc kỹ", "chống sốc"),
    (14.70, 17.65, "Mở gói đầu tiên", "đầu tiên"),
    (17.70, 20.65, "Lộ diện\nhộp màu xanh", "màu xanh"),
    (20.70, 24.65, "John Varvatos\nArtisan Blu", "Artisan Blu"),
    (24.70, 27.65, "Tới gói thứ hai", "thứ hai"),
    (27.70, 32.15, "Gỡ lớp xốp\nchống sốc", "chống sốc"),
    (32.20, 35.15, "Club de Nuit\nIntense Man", "Intense Man"),
    (35.20, 36.95, "Logo Armaf\ndưới đáy hộp", "Armaf"),
    (37.00, 38.90, "Bạn chọn\nchai nào?", "chai nào?"),
]


# Cum chu (theo moc bat dau) dat phia tren de khong che ten in tren hop
TOP = {0.00, 20.70, 32.20}


def stamp(t, sep, digits):
    units = round(t * 10 ** digits)
    seconds, fraction = divmod(units, 10 ** digits)
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{fraction:0{digits}d}"


srt = "".join(f"{i}\n{stamp(a, ',', 3)} --> {stamp(b, ',', 3)}\n{text}\n\n"
              for i, (a, b, text, _) in enumerate(CAPTIONS, 1))
(ROOT / "work" / "captions_B.srt").write_text(srt, encoding="utf-8")

header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Be Vietnam Pro Black,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,8,3,2,120,120,440,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
events = []
for a, b, text, key in CAPTIONS:
    if key not in text:
        raise SystemExit(f"Cum to vang '{key}' khong co trong '{text}'")
    styled = text.replace(key, f"{YELLOW}{key}{WHITE}").replace("\n", r"\N")
    margin_v, place = (230, r"{\an8}") if a in TOP else (0, "")
    events.append(f"Dialogue: 0,{stamp(a, '.', 2)[1:]},{stamp(b, '.', 2)[1:]},Main,,0,0,{margin_v},,{place}{styled}")
(ROOT / "work" / "captions_B.ass").write_text(header + "\n".join(events) + "\n", encoding="utf-8-sig")

# Du lieu cho Remotion (cung mot nguon chu voi SRT)
data = [{"start": a, "end": b, "text": text, "key": key, "top": a in TOP} for a, b, text, key in CAPTIONS]
(ROOT / "data" / "captions.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(CAPTIONS), "cum chu -> captions_B.srt, captions_B.ass, data/captions.json")
