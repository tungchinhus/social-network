"""Bam theo vi tri dau tung nguoi de mui ten chi dung nguoi noi.

Moc KEYS duoc cham tay (toa do goc 720x1280); giua hai moc dung optical flow di xuoi va di nguoc roi tron lai.
Cach dung: python scripts/track_emnhi.py   -> data/emnhi_tracks.json (toa do 1080x1920 theo tung khung hinh)
"""
import json
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "input" / "123.mp4"  # chi doc
SCALE = 1.5

# ten doan: (khung dau, khung cuoi, {khung: (x, y)})
KEYS = {
    "nhi1": (8, 60, {5: (474, 170), 17: (428, 160), 29: (486, 170), 41: (620, 210), 53: (650, 220), 59: (668, 230)}),
    "viet1": (60, 229, {61: (450, 450), 73: (328, 456), 85: (360, 400), 97: (404, 380), 109: (464, 450),
                        121: (604, 390), 133: (612, 370), 145: (560, 140), 157: (594, 580), 169: (412, 510),
                        181: (256, 480), 193: (134, 570), 205: (136, 460), 217: (438, 540), 229: (496, 480)}),
    "viet6": (229, 289, {232: (505, 450), 243: (557, 450), 254: (450, 612), 265: (355, 535), 276: (345, 635),
                        287: (320, 395)}),
    "viet4": (342, 408, {343: (430, 210), 355: (382, 290), 367: (424, 385), 379: (425, 397), 391: (414, 407),
                        405: (414, 402)}),
    "viet5": (588, 626, {589: (455, 100), 596: (392, 190), 603: (335, 195), 610: (342, 250), 617: (372, 272),
                        625: (409, 287)}),
    "viet2": (289, 340, {289: (310, 410), 301: (438, 460), 313: (380, 464), 325: (448, 400), 337: (590, 340),
                         349: (358, 270)}),
    "do1": (342, 408, {349: (598, 180), 361: (626, 160), 373: (654, 240), 385: (650, 240), 397: (658, 280),
                       407: (646, 260)}),
    "nhi2": (420, 469, {421: (248, 230), 433: (376, 210), 445: (424, 300), 457: (320, 350), 463: (80, 230),
                        468: (108, 170)}),
    "nhi3": (588, 634, {592: (680, 130), 596: (665, 140), 608: (580, 110), 620: (615, 100), 632: (655, 100)}),
    "viet3": (626, 673, {620: (370, 280), 632: (424, 310), 644: (372, 310), 656: (304, 310), 668: (170, 240), 680: (218, 180)}),
    "do2": (681, 715, {686: (182, 190), 692: (316, 220), 704: (414, 240), 712: (450, 220)}),
}

cap = cv2.VideoCapture(str(SOURCE))
gray = []
while True:
    ok, frame = cap.read()
    if not ok:
        break
    gray.append(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
LAST = len(gray) - 1


def step(a, b, p):
    """Dich diem p tu khung a sang khung b theo trung vi chuyen dong cua cac diem quanh no."""
    mask = np.zeros_like(gray[a])
    cv2.circle(mask, (int(p[0]), int(p[1])), 55, 255, -1)
    pts = cv2.goodFeaturesToTrack(gray[a], 40, 0.01, 4, mask=mask)
    if pts is None:
        return p
    new, found, _ = cv2.calcOpticalFlowPyrLK(gray[a], gray[b], pts, None, winSize=(31, 31), maxLevel=4)
    move = (new - pts).reshape(-1, 2)[found.ravel() == 1]
    return p + np.median(move, axis=0) if len(move) else p


def walk(start, point, end):
    path = {start: np.array(point, float)}
    d = 1 if end >= start else -1
    for f in range(start, end, d):
        path[f + d] = step(f, f + d, path[f])
    return path


tracks = {}
for name, (first, last, keys) in KEYS.items():
    frames = sorted(keys)
    pos = {}
    for a, b in zip(frames, frames[1:]):
        forward, backward = walk(a, keys[a], b), walk(b, keys[b], a)
        for f in range(a, b + 1):
            w = (f - a) / (b - a)
            pos[f] = (1 - w) * forward[f] + w * backward[f]
    if first < frames[0]:
        pos.update(walk(frames[0], keys[frames[0]], first))
    if last > frames[-1]:
        pos.update(walk(frames[-1], keys[frames[-1]], min(last, LAST)))
    # Lam muot 5 khung de mui ten khong rung
    out = []
    for f in range(first, min(last, LAST) + 1):
        near = [pos[g] for g in range(f - 2, f + 3) if g in pos]
        x, y = np.mean(near, axis=0) * SCALE
        out.append([round(float(x)), round(float(y))])
    tracks[name] = {"first": first, "points": out}
    print(name, len(out), "khung")

(ROOT / "data" / "emnhi_tracks.json").write_text(json.dumps(tracks), encoding="utf-8")
