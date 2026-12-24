"""Thu bo do muc tren thung: to do vung se lam mo len vai khung de kiem tra bang mat.

Cach dung: python blur_probe.py <video> <anh_ra> <giay> [<giay> ...]
"""
import subprocess
import sys

import cv2
import numpy as np

video, out = sys.argv[1], sys.argv[2]
W, H = 720, 1280


def grab(t):
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", str(t), "-i", video, "-frames:v", "1",
           "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.uint8).reshape(H, W, 3)


from privacy import ink_mask  # noqa: E402

tiles = []
for t in sys.argv[3:]:
    frame = grab(float(t))
    mask = ink_mask(frame)
    vis = frame.copy()
    vis[mask > 0] = (0.35 * vis[mask > 0] + 0.65 * np.array([255, 0, 255])).astype(np.uint8)
    cv2.putText(vis, t, (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
    tiles.append(cv2.resize(vis, (360, 640)))
while len(tiles) % 5:
    tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(out, np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]))
