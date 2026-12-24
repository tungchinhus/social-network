"""
build_demo_test.py — Dựng cảnh demo 15s từ tài nguyên AI của dự án để thử kỹ năng dựng:
  - 3 shot (toàn cảnh vịnh -> cận Dân -> góc nhìn chiếc thuyền) dựng từ ảnh nhân vật, chuyển động máy chậm (16fps, mô phỏng clip AI)
  - Thoại từ 05_audio_and_voice/generated_voices
  - 2 bản âm thanh: HARD CUT (thoại bắt đầu đúng lúc đổi hình) và J-CUT (thoại vào trước hình 12 frame)
  - Room tone / ambience nền liên tục, chuẩn hoá -14 LUFS
Sau đó chạy tools/realism_test.py (dùng chung) cho bản J-cut.

Chạy (từ thư mục project):  python scripts/build_demo_test.py
Kết quả: <project>/work/demo_test/
"""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # thư mục project của phim này
REPO = ROOT.parents[1]
IMG = ROOT / "04_raw_generations/Dan_character_sample_00001_.png"
V = ROOT / "05_audio_and_voice/generated_voices"
LINES = [V / "sc1_01_dan_dep_phet.mp3", V / "sc1_02_linh_chua_tung_thay.mp3", V / "sc1_03_linh_cai_gi_vay.mp3"]
OUT = ROOT / "work/demo_test"
FPS = 16  # mô phỏng clip AI fps thấp; realism_test sẽ nội suy lên 24

# shot: (crop x,y,w,h trên ảnh gốc 768x512, giây, kiểu chuyển động)
SHOTS = [
    ((0, 34, 768, 432), 3.5, "push"),    # toàn cảnh vịnh, đẩy máy chậm
    ((315, 70, 320, 180), 4.0, "push"),  # cận mặt Dân
    ((0, 310, 256, 144), 7.5, "pan"),    # chiếc thuyền / mặt nước (góc nhìn của Linh)
]
CUT1, CUT2 = 3.5, 7.5
J = 12 / 24  # J-cut: thoại vào trước hình 12 frame (@24fps) = 0.5s


def run(cmd):
    print(">", " ".join(map(str, cmd))[:300])
    if subprocess.run(cmd).returncode != 0:
        sys.exit("ffmpeg lỗi")


def build_video():
    parts = []
    for i, ((x, y, w, h), sec, move) in enumerate(SHOTS):
        d = int(sec * FPS)
        if move == "push":
            zp = f"zoompan=z='1+0.0018*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={d}:s=1280x720:fps={FPS}"
        else:
            zp = f"zoompan=z=1.12:x='(iw-iw/zoom)*on/{d}':y='ih/2-(ih/zoom/2)':d={d}:s=1280x720:fps={FPS}"
        p = OUT / f"_shot{i}.mp4"
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(IMG), "-vf",
             f"crop={w}:{h}:{x}:{y},scale=2560:1440:flags=lanczos,{zp},format=yuv420p",
             "-frames:v", str(d), "-c:v", "libx264", "-crf", "16", str(p)])
        parts.append(p)
    lst = OUT / "_list.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
    vid = OUT / "_video16.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid)])
    return vid


def build(vid, starts, name):
    total = sum(s[1] for s in SHOTS)
    ins, fc, mix = [], [], []
    for i, (f, t) in enumerate(zip(LINES, starts)):
        ins += ["-i", str(f)]
        ms = int(t * 1000)
        fc.append(f"[{i+1}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,adelay={ms}|{ms}[l{i}]")
        mix.append(f"[l{i}]")
    # room tone: tiếng nước/gió nền rất nhỏ, liên tục suốt cảnh
    fc.append(f"anoisesrc=color=brown:amplitude=0.5:d={total}:r=48000,lowpass=f=900,highpass=f=60,volume=0.06,aformat=sample_fmts=fltp:channel_layouts=stereo[amb]")
    fc.append(f"{''.join(mix)}[amb]amix=inputs={len(LINES)+1}:normalize=0,loudnorm=I=-14:TP=-1:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a]")
    out = OUT / f"demo_{name}.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(vid), *ins, "-filter_complex", ";".join(fc),
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-t", str(total), str(out)])
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    vid = build_video()
    hard = build(vid, [CUT1 + 0.15, CUT2 + 0.15, CUT2 + 3.6], "hardcut")
    jcut = build(vid, [CUT1 - J, CUT2 - J, CUT2 + 3.1], "jcut")
    run([sys.executable, str(REPO / "tools/realism_test.py"), str(jcut), "--upscale", "1080",
         "--outdir", str(OUT)])
    for p in OUT.glob("_*"):
        try: p.unlink()
        except OSError: pass
    print("\nXong:", OUT)


if __name__ == "__main__":
    main()
