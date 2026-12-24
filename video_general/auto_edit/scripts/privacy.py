"""Do va lam mo chu viet tay / dau muc tren thung carton."""
import cv2
import numpy as np


def _kernel(size):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (size, size))


def box_region(frame):
    """Vung thung carton va bang keo vang, da lap cac lo (chu viet) ben trong."""
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    warm = ((h >= 11) & (h <= 32) & (s >= 60) & (v >= 80)).astype(np.uint8) * 255
    warm = cv2.morphologyEx(warm, cv2.MORPH_OPEN, _kernel(7))
    n, labels, stats, _ = cv2.connectedComponentsWithStats(warm)
    if n < 2:
        return np.zeros_like(warm)
    areas = stats[1:, cv2.CC_STAT_AREA]
    keep = np.flatnonzero(areas >= max(3000, 0.12 * areas.max())) + 1
    warm = np.isin(labels, keep).astype(np.uint8) * 255
    return cv2.morphologyEx(cv2.copyMakeBorder(warm, 40, 40, 40, 40, cv2.BORDER_CONSTANT),
                            cv2.MORPH_CLOSE, _kernel(55))[40:-40, 40:-40]


def ink_mask(frame):
    """Net muc: xanh hon va toi hon nen carton/bang keo xung quanh."""
    region = box_region(frame)
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
    light, _, blue_yellow = cv2.split(lab)
    k = _kernel(21)
    dip_color = cv2.morphologyEx(blue_yellow, cv2.MORPH_BLACKHAT, k)
    dip_light = cv2.morphologyEx(light, cv2.MORPH_BLACKHAT, k)
    ink = ((dip_color >= 14) & (dip_light >= 14)) | ((blue_yellow <= 130) & (light <= 150))
    ink = (ink & (cv2.erode(region, _kernel(9)) > 0)).astype(np.uint8) * 255
    ink = cv2.morphologyEx(ink, cv2.MORPH_OPEN, _kernel(3))
    # Chi giu cum net du lon (chu), bo diem nhieu le
    grouped = cv2.dilate(ink, _kernel(25))
    n, labels = cv2.connectedComponents(grouped)
    out = np.zeros_like(ink)
    for i in range(1, n):
        if np.count_nonzero(ink[labels == i]) >= 120:
            out[labels == i] = 255
    return out


def skin_mask(frame):
    """Mang da tay lon (hong hon carton). Dung de khong lam mo ban tay che tren chu."""
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    skin = (((h <= 8) | (h >= 170)) & (s >= 45) & (s <= 190) & (v >= 90)).astype(np.uint8) * 255
    return cv2.morphologyEx(skin, cv2.MORPH_OPEN, _kernel(21))


def apply_blur(frame, mask):
    """Che vung mask bang khoi lon + lam mem, vien chuyen tiep nhe."""
    if not mask.any():
        return frame
    h, w = frame.shape[:2]
    coarse = cv2.resize(frame, (w // 28, h // 28), interpolation=cv2.INTER_AREA)
    coarse = cv2.resize(coarse, (w, h), interpolation=cv2.INTER_LINEAR)
    coarse = cv2.GaussianBlur(coarse, (0, 0), 7)
    # Mo rong truoc khi lam mem de ben trong mask luon duoc che 100%
    soft = cv2.GaussianBlur(cv2.dilate(mask, _kernel(15)), (0, 0), 4).astype(np.float32) / 255
    soft = np.maximum(soft, (mask > 0).astype(np.float32))[..., None]
    return (frame * (1 - soft) + coarse * soft).astype(np.uint8)
