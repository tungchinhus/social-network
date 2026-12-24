"""Do lai net muc tren ban da lam mo de tim khung con lo chu, ghep cac khung nghi ngo de xem bang mat.

Cach dung: python check_residual.py <video> <khung_dau> <khung_cuoi> <anh_ra>
"""
import sys

import cv2
import numpy as np

from privacy import ink_mask

video, first, last, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
cap = cv2.VideoCapture(video)
scores = []
for n in range(last):
    ok, frame = cap.read()
    if not ok:
        break
    if n >= first:
        scores.append((int(np.count_nonzero(ink_mask(frame))), n, frame))
# Lay 18 khung diem cao nhat, cach nhau it nhat 4 khung
picked = []
for score, n, frame in sorted(scores, key=lambda x: -x[0]):
    if all(abs(n - m) >= 4 for _, m, _ in picked):
        picked.append((score, n, frame))
    if len(picked) == 18:
        break
tiles = []
for score, n, frame in sorted(picked, key=lambda x: x[1]):
    vis = frame.copy()
    contours, _ = cv2.findContours(ink_mask(frame), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(vis, contours, -1, (255, 0, 255), 2)
    cv2.putText(vis, f"{n / 30:.2f}s {score}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
    tiles.append(cv2.resize(vis, (360, 640)))
while len(tiles) % 6:
    tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(out, np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)]))
print("khung kiem tra:", len(scores), "| diem cao nhat:", max(s for s, _, _ in scores))
