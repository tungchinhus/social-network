"""
make_score_halong.py — Nhạc nền tạm (temp score) 90s cho "Thủy Quái Vịnh Hạ Long",
bám timecode trong 05_audio_and_voice/voiceover_and_sfx_script.md. Tự tổng hợp, không dùng file ngoài.

Cấu trúc:
  00–08  Ambient huyền bí: pad dây Rê thứ (D dorian), đàn tranh ngũ cung, chuông gió nước
  08–22  Đàn tranh + pad; violin dâng ở 14–22
  22–25.5 Căng thẳng: tremolo dây cao, drone trầm, nhạc mỏng dần
  25.5   NGẮT nhạc (câu "cái gì dưới nước vậy?!")
  28     Sub-drop + impact (cột nước nổ)
  32–60  Hybrid trailer 140 BPM: taiko, toms, ostinato dây trầm; brass 45–53; cao trào 53–60
  60–68  Trống biến tấu hỗn loạn
  68–76  Riser căng kéo dài
  76–84  Trống dừng, drone u ám + vang hang đá
  84–90  Nốt piano lạnh + cú hit kết, fade

Chạy:  python tools/make_score_halong.py
Ra:    05_audio_and_voice/music/halong_score_temp.wav  (+ stems: pads, melody, perc, fx)
"""
import wave
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "05_audio_and_voice/music"
SR = 48000
DUR = 90.0
N = int(DUR * SR)
rng = np.random.default_rng(42)


# ---------------- tiện ích ----------------
def t_(d): return np.arange(int(d * SR)) / SR
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)


def env_adsr(n, a, d, s, r):
    a, d, r = int(a * SR), int(d * SR), int(r * SR)
    sus = max(n - a - d - r, 0)
    e = np.concatenate([np.linspace(0, 1, a, endpoint=False), np.linspace(1, s, d, endpoint=False),
                        np.full(sus, s), np.linspace(s, 0, r)])
    return np.pad(e, (0, max(0, n - len(e))))[:n]


class Track:
    def __init__(self): self.l = np.zeros(N); self.r = np.zeros(N)

    def add(self, t, x, g=1.0, pan=0.0):
        s = int(t * SR)
        if s >= N: return
        e = min(N, s + len(x)); x = x[:e - s] * g
        self.l[s:e] += x * np.sqrt((1 - pan) / 2); self.r[s:e] += x * np.sqrt((1 + pan) / 2)

    def mul(self, curve): self.l *= curve; self.r *= curve
    def stereo(self): return np.stack([self.l, self.r])


def curve(points):
    """points: [(time, gain), ...] → đường gain tuyến tính trên toàn bài."""
    ts, gs = zip(*points)
    return np.interp(np.arange(N) / SR, ts, gs)


def reverb(st, seconds=2.8, mix=0.3, predelay=0.02, damp=6000):
    n = int(seconds * SR)
    ir = rng.standard_normal((2, n)) * np.exp(-np.linspace(0, 7, n))
    ir = np.stack([lp(ch, damp) for ch in ir])
    ir = np.pad(ir, ((0, 0), (int(predelay * SR), 0)))
    wet = np.stack([fftconvolve(st[i], ir[i])[:N] for i in range(2)])
    wet *= np.max(np.abs(st)) / (np.max(np.abs(wet)) + 1e-9)
    return st * (1 - mix) + wet * mix


# ---------------- nhạc cụ ----------------
def supersaw(m, dur, voices=7, detune=0.12, cutoff=2200, a=1.2, r=1.5, vib=0.0):
    t = t_(dur); out = np.zeros(len(t))
    for k in range(voices):
        cents = (k - voices // 2) * detune * 100 / (voices // 2 or 1)
        f = hz(m) * 2 ** (cents / 1200) * (1 + vib * 0.004 * np.sin(2 * np.pi * 5.2 * t))
        ph = np.cumsum(f) / SR + rng.random()
        out += 2 * (ph % 1) - 1
    out = lp(out / voices, cutoff, 2)
    return out * env_adsr(len(t), a, 0.3, 0.85, r)


def zither(m, dur=2.2, bend=0.0):
    """Đàn tranh: Karplus-Strong + luyến (bend) đầu nốt."""
    f0 = hz(m); n = int(dur * SR); period = int(SR / f0)
    buf = rng.uniform(-1, 1, period); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % period]
        buf[i % period] = 0.4985 * (buf[i % period] + buf[(i + 1) % period])
    if bend:  # luyến lên từ dưới (nhấn dây)
        idx = np.arange(n) * (1 - bend * np.exp(-np.arange(n) / (0.12 * SR)))
        out = np.interp(idx, np.arange(n), out)
    out = hp(out, 120) * np.exp(-np.arange(n) / (1.1 * SR))
    return out * env_adsr(n, 0.002, 0.05, 1, 0.3)


def violin(m, dur, a=1.5):
    x = supersaw(m, dur, voices=3, detune=0.04, cutoff=3500, a=a, r=1.2, vib=1.0)
    return bp(x, 250, 6000)


def tremolo_strings(m, dur):
    x = supersaw(m, dur, voices=5, detune=0.06, cutoff=5000, a=0.6, r=0.6)
    return x * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 13 * t_(dur))))


def drone(m, dur, cutoff=400):
    t = t_(dur)
    x = sum(np.sin(2 * np.pi * hz(m) * k * t + rng.random()) / k for k in (1, 2, 3))
    x += 0.3 * lp(rng.standard_normal(len(t)), 120)
    return lp(x, cutoff) * env_adsr(len(t), 2.5, 0.5, 1, 2.5)


def taiko(g=1.0):
    t = t_(1.4)
    body = np.sin(2 * np.pi * np.cumsum(45 + 70 * np.exp(-t * 18)) / SR) * np.exp(-t * 4)
    skin = bp(rng.standard_normal(len(t)), 90, 900) * np.exp(-t * 30) * 0.5
    return (body + skin) * g


def tom(pitch=110):
    t = t_(0.6)
    return (np.sin(2 * np.pi * np.cumsum(pitch + 60 * np.exp(-t * 25)) / SR) * np.exp(-t * 9)
            + bp(rng.standard_normal(len(t)), 200, 2500) * np.exp(-t * 40) * 0.3)


def snare_hit():
    t = t_(0.35)
    return bp(rng.standard_normal(len(t)), 900, 7000) * np.exp(-t * 18) * 0.6 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.3


def brass(notes, dur):
    t = t_(dur); out = 0
    bright = np.minimum(1, t / 0.25) * np.exp(-t * 0.6)  # "filter mở" mô phỏng bằng crossfade 2 dải
    for m in notes:
        ph = np.cumsum(np.full(len(t), hz(m))) / SR
        raw = sum(2 * ((ph * (1 + d) + rng.random()) % 1) - 1 for d in (-0.003, 0, 0.003)) / 3
        x = lp(raw, 500) * (1 - bright) + lp(raw, 3200) * bright
        out = out + x * env_adsr(len(t), 0.06, 0.2, 0.8, 0.4)
    return out


def sub_drop(dur=2.5):
    t = t_(dur)
    return np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t * 1.3) + 25) / SR) * np.exp(-t * 1.4)


def impact():
    t = t_(3.0)
    boom = sub_drop(3.0) * 1.2
    crack = hp(rng.standard_normal(len(t)), 1500) * np.exp(-t * 12) * 0.5
    body = lp(rng.standard_normal(len(t)), 300) * np.exp(-t * 3) * 1.5
    return boom + crack + body


def riser(dur):
    t = t_(dur); prog = t / dur
    noise = rng.standard_normal(len(t))
    lo, mid, hi = bp(noise, 300, 900), bp(noise, 900, 3000), bp(noise, 3000, 12000)
    w1 = np.clip(1 - prog * 2, 0, 1); w3 = np.clip(prog * 2 - 1, 0, 1); w2 = 1 - w1 - w3
    tone = np.sin(2 * np.pi * np.cumsum(110 * 2 ** (prog * 3)) / SR) * 0.25
    return (lo * w1 + mid * w2 + hi * w3 + tone) * prog ** 2


def piano(m, dur=5.0):
    t = t_(dur); f = hz(m); x = 0
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + 0.0004 * k * k)
        x = x + np.sin(2 * np.pi * fk * t) * np.exp(-t * (0.6 + 0.5 * k)) / k
    return x * env_adsr(len(t), 0.003, 0.1, 1, 0.5)


def water_chime():
    t = t_(1.8)
    return sum(np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 3) for m in rng.choice([86, 89, 91, 93, 96], 2)) * 0.5


# ---------------- soạn nhạc ----------------
def compose():
    pads, mel, perc, fx = Track(), Track(), Track(), Track()

    # 1) Pad dây D dorian: Dm – C – Bb – C (mỗi hợp âm 5.5s), 0 → 25.5
    prog = [[50, 57, 62, 65], [48, 55, 60, 64], [46, 53, 58, 62], [48, 55, 60, 67]]
    t = 0.0; i = 0
    while t < 25.5:
        for m in prog[i % 4]:
            pads.add(t, supersaw(m, 6.5, cutoff=2600 if t < 8 else 3400, a=2.0, r=2.0), 0.085, pan=rng.uniform(-0.5, 0.5))
        t += 5.5; i += 1
    pads.add(0, drone(38, 26.0, 260), 0.11)

    # 2) Đàn tranh ngũ cung (D F G A C) — câu nhạc thoáng, có luyến
    phrase = [(2.0, 74, .3), (2.8, 77, 0), (3.6, 79, .2), (5.2, 81, 0), (6.4, 79, 0), (7.0, 77, .25),
              (9.6, 74, 0), (10.2, 72, 0), (10.8, 74, .3), (12.4, 77, 0),
              (15.2, 79, .2), (16.0, 81, 0), (16.8, 84, .25), (18.6, 81, 0), (19.4, 79, 0), (20.6, 77, .3)]
    for at, m, b in phrase:
        mel.add(at, zither(m, 2.4, b), 0.5, pan=0.25)
        mel.add(at + 0.18, zither(m - 12, 1.6), 0.08, pan=-0.3)  # tiếng vọng quãng tám
    for at in (0.5, 4.5, 8.3, 13.1, 18.2):
        fx.add(at, water_chime(), 0.12, pan=rng.uniform(-0.7, 0.7))

    # 3) Violin dâng 14 → 22
    for at, m, d in ((14.0, 69, 4.0), (18.0, 72, 2.5), (20.5, 74, 2.2)):
        mel.add(at, violin(m, d + 1.0, a=1.6), 0.28, pan=-0.2)

    # 4) Căng thẳng 22 → 25.5: tremolo cụm nốt cao + drone thấp
    for m in (86, 87, 89):
        pads.add(22.0, tremolo_strings(m, 3.6), 0.05, pan=rng.uniform(-0.6, 0.6))
    pads.add(21.5, drone(33, 4.5, 180), 0.25)

    # Ngắt nhạc tại 25.5 (fade 120ms)
    gate = curve([(0, 1), (25.4, 1), (25.52, 0), (90, 0)])
    pads.mul(gate); mel.mul(gate)

    # 5) 25.6 sub whoosh dưới nước, 28.0 impact cột nước
    fx.add(25.6, lp(rng.standard_normal(int(2.4 * SR)), 200) * np.linspace(0, 1, int(2.4 * SR)) ** 2, 0.5)
    fx.add(28.0, impact(), 0.9)

    # 6) Hybrid trailer 140 BPM: 32 → 60
    beat = 60 / 140; bar = 4 * beat
    t = 32.0; b = 0
    while t < 60.0:
        intensity = 0.6 + 0.4 * min(1, (t - 32) / 21)
        for k, g in ((0, 1.0), (1.5, 0.7), (2, 0.9), (3, 0.6), (3.5, 0.8)):
            perc.add(t + k * beat, taiko(), 0.55 * g * intensity, pan=rng.uniform(-0.2, 0.2))
        for k in range(8):
            perc.add(t + k * beat / 2, tom(140 + 20 * (k % 3)), 0.12 * intensity, pan=(-0.5 if k % 2 else 0.5))
        perc.add(t + 1 * beat, snare_hit(), 0.25 * intensity)
        perc.add(t + 3 * beat, snare_hit(), 0.3 * intensity)
        # ostinato dây trầm móc 16 nốt trên D
        for k in range(16):
            m = [38, 38, 50, 38, 41, 38, 50, 43][k % 8]
            pads.add(t + k * beat / 4, supersaw(m, beat / 4 * 0.9, voices=3, cutoff=900, a=0.005, r=0.05), 0.11)
        t += bar; b += 1
    # brass cảnh báo 45 → 53 và cao trào 53 → 60
    for at, ch in ((45.0, [50, 57, 62]), (47.6, [48, 55, 60]), (50.0, [46, 53, 58]), (52.3, [45, 52, 57]),
                   (53.5, [50, 57, 62, 65]), (55.2, [53, 60, 65]), (56.9, [55, 62, 67]), (58.6, [57, 64, 69])):
        mel.add(at, brass(ch, 1.6), 0.2)
    pads.add(53.0, drone(26, 7.5, 250), 0.35)

    # 7) 60 → 68 trống biến tấu hỗn loạn (lệch phách, fill dồn)
    t = 60.0
    while t < 68.0:
        for k in (0, 2, 2.5):
            perc.add(t + k * beat, taiko(), 0.6)
        perc.add(t + 3 * beat, snare_hit(), 0.35)
        for k in rng.choice(np.arange(1, 16), 6, replace=False):
            perc.add(t + k * beat / 4, tom(rng.integers(90, 200)), 0.3, pan=rng.uniform(-0.8, 0.8))
        t += bar
    fx.add(61.0, impact(), 0.6)  # xúc tu đập vỡ vách đá

    # 8) 68 → 76 riser
    r8 = riser(8.0); r8[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))
    fx.add(68.0, r8, 0.9)
    for k in range(16):
        perc.add(68.0 + k * 0.5, tom(110), 0.1 + 0.35 * k / 16)

    # 9) 76 → 84 drone u ám + vang hang
    pads.add(75.5, drone(31, 10.0, 220), 0.3)
    pads.add(77.0, tremolo_strings(74, 7.0), 0.025, pan=-0.4)
    pads.add(78.0, tremolo_strings(75, 6.0), 0.025, pan=0.4)

    # 10) 84 → 90 piano lạnh + hit kết
    mel.add(84.5, piano(86, 5.5), 0.35, pan=0.1)
    mel.add(86.0, piano(85, 4.0), 0.18, pan=-0.1)  # quãng 2 thứ gây gai người
    fx.add(88.4, impact(), 0.85)

    tail = curve([(0, 1), (88.8, 1), (90, 0.0)])
    stems = {}
    for name, tr, rv in (("pads", pads, (3.2, 0.35)), ("melody", mel, (2.6, 0.32)),
                         ("perc", perc, (1.6, 0.18)), ("fx", fx, (2.2, 0.2))):
        st = reverb(tr.stereo(), seconds=rv[0], mix=rv[1])
        # vang hang đá thêm cho đoạn 76–90
        cave = reverb(st, seconds=4.5, mix=0.5, predelay=0.06, damp=3500)
        w = curve([(0, 0), (75.5, 0), (77, 1), (90, 1)])
        st = st * (1 - w) + cave * w
        stems[name] = st * tail
    return stems


def write_wav(path, st, peak=0.89):
    st = st / (np.max(np.abs(st)) + 1e-9) * peak
    pcm = (np.clip(st.T, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    stems = compose()
    mix = stems["pads"] * 1.0 + stems["melody"] * 1.0 + stems["perc"] * 1.1 + stems["fx"] * 0.9
    write_wav(OUT / "halong_score_temp.wav", mix)
    norm = np.max(np.abs(mix)) + 1e-9
    for k, v in stems.items():
        write_wav(OUT / f"halong_stem_{k}.wav", v, peak=0.89 * np.max(np.abs(v)) / norm)
    print("Xong:", OUT)


if __name__ == "__main__":
    main()
