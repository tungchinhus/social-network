"""Tu tong hop nhac nen vui nhon va hieu ung am thanh (khong dung file am thanh ben ngoai).

Cach dung: python make_music.py <thu_muc_project>
Xuat <project>/work/music.wav va sfx.wav, doc moc thoi gian tu <project>/data/fun.json.
Script khac co the import lam thu vien (tu gan LENGTH va fun).
"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
LENGTH = 1212 / 30
BPM = 112
BEAT = 60 / BPM
rng = np.random.default_rng(7)
fun = {"drumrolls": []}  # chay truc tiep thi nap tu <project>/data/fun.json


def timeline():
    return np.zeros(int(LENGTH * SR), np.float64)


def add(track, t, sound, gain=1.0):
    start = int(t * SR)
    if start >= len(track):
        return
    end = min(start + len(sound), len(track))
    track[start:end] += gain * sound[:end - start]


def clock(dur):
    return np.arange(int(dur * SR)) / SR


def hz(note):
    return 440.0 * 2 ** ((note - 69) / 12)


def sweep(f0, f1, dur):
    """Song sin co tan so truot tu f0 den f1."""
    f = f0 * (f1 / f0) ** (clock(dur) / dur)
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def noise(dur):
    return rng.uniform(-1, 1, int(dur * SR))


def highpass(x, strength=1):
    for _ in range(strength):
        x = np.diff(x, prepend=0.0)
    return x


def fade_edges(x, ms=4):
    n = int(SR * ms / 1000)
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


# ---------- Nhac cu ----------
def pluck(note, dur=0.6, damping=0.996):
    """Day gay kieu ukulele (thuat toan Karplus-Strong)."""
    period = int(SR / hz(note))
    n = int(dur * SR)
    out = np.empty(n + period)
    out[:period] = np.convolve(rng.uniform(-1, 1, period), np.ones(3) / 3, mode="same")
    for start in range(period, n, period):
        prev = out[start - period:start]
        out[start:start + period] = damping * 0.5 * (prev + np.roll(prev, -1))
    return fade_edges(out[:n].copy())


def marimba(note, dur=0.45):
    t = clock(dur)
    f = hz(note)
    return fade_edges((np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 3.9 * t) * np.exp(-t * 18))
                      * np.exp(-t * 8))


def bass(note, dur=0.4):
    t = clock(dur)
    f = hz(note)
    return fade_edges((np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 5))


def kick():
    return fade_edges(sweep(130, 45, 0.22) * np.exp(-clock(0.22) * 14))


def clap():
    t = clock(0.16)
    env = sum(np.where(t >= d, np.exp(-(t - d) * 45), 0) for d in (0, 0.012, 0.024))
    return fade_edges(highpass(noise(0.16)) * env * 0.4)


def shaker():
    return fade_edges(highpass(noise(0.06), 2) * np.exp(-clock(0.06) * 60) * 0.25)


# ---------- Ban nhac: vong hop am C - G - Am - F ----------
def make_music():
    music = timeline()
    chords = [([60, 64, 67, 72], 36), ([59, 62, 67, 71], 43), ([60, 64, 69, 72], 45), ([60, 65, 69, 72], 41)]
    melodies = [[76, None, 79, 76, None, 72, 74, None], [74, None, 79, 74, None, 71, 72, None],
                [76, 76, None, 81, 79, None, 76, None], [77, None, 76, 74, None, 72, None, 74]]
    bar = 4 * BEAT
    for i in range(int(np.ceil(LENGTH / bar))):
        t0 = i * bar
        notes, root = chords[i % 4]
        # Quat day: phach nhe va phach giua
        for step, gain in ((0, 1.0), (1.5, 0.7), (2, 0.55), (3, 0.8), (3.5, 0.6)):
            for k, n in enumerate(notes):
                add(music, t0 + step * BEAT + k * 0.012, pluck(n), 0.16 * gain)
        for step, note in ((0, root), (1.5, root), (2, root + 7), (3, root)):
            add(music, t0 + step * BEAT, bass(note), 0.32)
        for step in (0, 2):
            add(music, t0 + step * BEAT, kick(), 0.55)
        for step in (1, 3):
            add(music, t0 + step * BEAT, clap(), 0.45)
        for step in range(8):
            add(music, t0 + step * BEAT / 2, shaker(), 0.5 if step % 2 else 0.3)
        if i >= 1:  # giai dieu vao tu o nhip thu hai
            for step, n in enumerate(melodies[i % 4]):
                if n:
                    add(music, t0 + step * BEAT / 2, marimba(n), 0.2)
    # Ngung nhac luc hoi hop de tieng trong don noi bat, roi vao lai khi lo hang
    gate = np.ones_like(music)
    for roll in fun["drumrolls"]:
        a, b, ramp = int(roll["from"] * SR), int(roll["to"] * SR), int(0.15 * SR)
        gate[a:a + ramp] = np.linspace(1, 0.12, ramp)
        gate[a + ramp:b] = 0.12
    music *= gate
    tail = int(1.6 * SR)
    music[-tail:] *= np.linspace(1, 0, tail)
    return music


# ---------- Hieu ung ----------
def sfx_pop():
    return fade_edges(sweep(380, 1100, 0.09) * np.exp(-clock(0.09) * 28))


def sfx_boing():
    t = clock(0.5)
    f = 230 + 150 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 6)
    return fade_edges(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7))


def sfx_bubbles():
    out = np.zeros(int(0.7 * SR))
    for k, at in enumerate((0.0, 0.11, 0.19, 0.34, 0.47)):
        s = sfx_pop() if k % 2 else fade_edges(sweep(600, 1500, 0.07) * np.exp(-clock(0.07) * 35))
        add(out, at, s, 0.9)
    return out


def sfx_rewind():
    t = clock(0.6)
    wobble = np.sign(np.sin(2 * np.pi * np.cumsum(300 + 1400 * t / 0.6 + 250 * np.sin(2 * np.pi * 23 * t)) / SR))
    return fade_edges(wobble * np.linspace(0.25, 0.7, len(t)) * 0.5, 20)


def sfx_whoosh():
    n = noise(0.35)
    smooth = np.convolve(n, np.ones(14) / 14, mode="same")
    return fade_edges(smooth * np.sin(np.pi * clock(0.35) / 0.35) ** 2 * 1.8)


def sfx_drumroll(dur):
    out = np.zeros(int(dur * SR))
    t, gap = 0.0, 0.075
    while t < dur - 0.05:
        hit = fade_edges((highpass(noise(0.05)) * 0.4 + sweep(220, 160, 0.05) * 0.6) * np.exp(-clock(0.05) * 55))
        add(out, t, hit, 0.25 + 0.75 * (t / dur) ** 1.5)
        t += gap
        gap = max(0.038, gap * 0.95)
    return out


def sfx_tada():
    out = np.zeros(int(1.3 * SR))
    for at, notes in ((0.0, (67, 72, 76)), (0.14, (72, 76, 79, 84))):
        for n in notes:
            add(out, at, marimba(n, 0.9), 0.4)
            add(out, at, pluck(n, 0.9, 0.998), 0.25)
    for k, n in enumerate((96, 100, 103, 108, 103, 108)):  # lap lanh
        add(out, 0.2 + k * 0.07, marimba(n, 0.3), 0.16)
    cymbal = highpass(noise(0.8), 2) * np.exp(-clock(0.8) * 6) * 0.25
    add(out, 0.12, fade_edges(cymbal))
    add(out, 0.0, kick(), 1.0)
    return out


def make_sfx():
    track = timeline()
    bank = {"pop": (sfx_pop, 0.55), "boing": (sfx_boing, 0.45), "bubbles": (sfx_bubbles, 0.5),
            "rewind": (sfx_rewind, 0.35)}
    for s in fun["stickers"]:
        make, gain = bank[s["sfx"]]
        add(track, s["t"], make(), gain)
    for roll in fun["drumrolls"]:
        add(track, roll["from"], sfx_drumroll(roll["to"] - roll["from"]), 0.5)
    for r in fun["reveals"]:
        add(track, r["t"], sfx_tada(), 0.55)
    for t in fun["whooshes"]:
        add(track, t - 0.16, sfx_whoosh(), 0.4)
    for k in range(4):  # dau hoi nay ra luc mo dau
        add(track, 0.15 + k * 0.32, sfx_pop(), 0.35)
    return track


def save(path, x):
    peak = np.max(np.abs(x))
    x = x / peak * 0.8
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    print(f"{path.name}: {len(x) / SR:.2f}s, dinh goc {peak:.2f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    project = Path(sys.argv[1]).resolve()
    fun = json.loads((project / "data" / "fun.json").read_text(encoding="utf-8"))
    save(project / "work" / "music.wav", make_music())
    save(project / "work" / "sfx.wav", make_sfx())
