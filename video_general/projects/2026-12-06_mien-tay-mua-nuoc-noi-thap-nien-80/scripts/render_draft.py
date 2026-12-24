"""
render_draft.py — Bản dựng thử minh họa (vẽ bằng code) cho "Miền Tây mùa nước nổi thập niên 80".
Dùng để thử nhịp, chữ, look phim analog và âm thanh trước khi có clip AI thật.

Chạy từ thư mục video:
  python scripts/render_draft.py --still 1 3.0        # xuất 1 khung PNG để xem (cảnh 1, giây 3)
  python scripts/render_draft.py --scenes 1 2 3       # render từng cảnh -> work/draft/sXX.mp4
  python scripts/render_draft.py --audio              # âm nền -> 05_audio_and_voice/ambience_draft.wav
  python scripts/render_draft.py --final              # ghép -> 06_final_cut/ban_dung_thu_minh_hoa.mp4
Cần: Python 3 + numpy + Pillow, ffmpeg trong PATH.
"""
import argparse, json, math, os, random, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
HZ = 1010                       # đường chân trời
XF = 0.6                        # crossfade đầu mỗi cảnh (giây)
PAD = 240                       # nền rộng hơn khung để trượt parallax
FONT_CANDIDATES = ["DejaVuSerif.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
                   "C:/Windows/Fonts/times.ttf", "C:/Windows/Fonts/georgia.ttf"]
FONT_SANS = ["DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/arial.ttf"]

FILM_VF = ("crop=iw-24:ih-24:12+3*sin(t*7):12+3*sin(t*5.3),scale=1080:1920,"
           "curves=all='0/0.05 1/0.95',colorbalance=rs=0.04:gs=0.01:bs=-0.05,eq=saturation=0.85,"
           "noise=alls=9:allf=t,vignette=PI/5,format=yuv420p")


def font(size, sans=False):
    for f in (FONT_SANS if sans else FONT_CANDIDATES):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    raise SystemExit("Không tìm thấy font có dấu tiếng Việt (DejaVu / Times).")


def lerp(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(len(a)))


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


# ----------------------------------------------------------------- vẽ vật thể
def gradient(w, h, top, bottom):
    k = np.linspace(0, 1, h)[:, None]
    arr = (np.array(top)[None, None, :] * (1 - k[..., None]) + np.array(bottom)[None, None, :] * k[..., None])
    return Image.fromarray(np.repeat(arr, w, axis=1).astype(np.uint8), "RGB")


def glow(img, cx, cy, r, color, strength=0.6):
    yy, xx = np.ogrid[:img.height, :img.width]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    a = np.clip(1 - d, 0, 1) ** 2 * strength
    base = np.asarray(img, dtype=np.float32)
    out = base * (1 - a[..., None]) + np.array(color, np.float32) * a[..., None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGB")


def palm(d, x, yb, h, col, lean=0.0):
    top = (x + lean * h, yb - h)
    pts_l, pts_r = [], []
    for i in range(11):
        s = i / 10
        cx = x + lean * h * s ** 1.6
        cy = yb - h * s
        wdt = h * 0.035 * (1 - 0.5 * s) + 2
        pts_l.append((cx - wdt, cy)); pts_r.append((cx + wdt, cy))
    d.polygon(pts_l + pts_r[::-1], fill=col)
    L = h * 0.42
    for a in (-170, -140, -110, -70, -40, -10, 200, 160, 20):
        ang = math.radians(a)
        up, lo = [], []
        for i in range(9):
            s = i / 8
            px = top[0] + math.cos(ang) * L * s
            py = top[1] + math.sin(ang) * L * s * 0.5 + L * 0.55 * s * s
            wdt = L * 0.07 * math.sin(math.pi * min(1, s * 1.1)) + 1
            up.append((px, py - wdt)); lo.append((px, py + wdt))
        d.polygon(up + lo[::-1], fill=col)


def treeline(d, y, x0, x1, col, seed, hmin=30, hmax=80, palms=True):
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        w = rnd.randint(40, 110); h = rnd.randint(hmin // 2, hmax // 2)
        d.ellipse([x, y - h, x + w, y + h // 3], fill=col)
        x += rnd.randint(25, 70)
    if palms:
        x = x0
        while x < x1:
            palm(d, x, y, rnd.randint(hmin, hmax) * 1.4, col, rnd.uniform(-0.15, 0.15))
            x += rnd.randint(60, 180)


def house(d, x, yb, s, col, roof, wall):
    for px in (x - 90 * s, x - 30 * s, x + 30 * s, x + 90 * s):
        d.line([(px, yb - 60 * s), (px, yb + 25 * s)], fill=col, width=max(2, int(6 * s)))
    d.rectangle([x - 110 * s, yb - 70 * s, x + 110 * s, yb - 55 * s], fill=col)
    d.rectangle([x - 95 * s, yb - 150 * s, x + 95 * s, yb - 70 * s], fill=wall)
    d.rectangle([x - 25 * s, yb - 130 * s, x + 15 * s, yb - 70 * s], fill=col)
    d.polygon([(x - 135 * s, yb - 140 * s), (x, yb - 235 * s), (x + 135 * s, yb - 140 * s)], fill=roof)
    for i in range(8):
        k = i / 7
        d.line([(x - 135 * s + 270 * s * k, yb - 140 * s), (x, yb - 232 * s)], fill=lerp(roof, col, 0.35), width=1)


def sampan(d, x, y, s, col, rower=True, oar_phase=0.0, hat=None):
    L = 170 * s
    hull = [(x - L, y - 14 * s)]
    for i in range(1, 12):
        k = i / 12
        hull.append((x - L + 2 * L * k, y + 16 * s * math.sin(math.pi * k)))
    hull += [(x + L, y - 14 * s), (x + L * 0.8, y - 2 * s), (x - L * 0.8, y - 2 * s)]
    d.polygon(hull, fill=col)
    if rower:
        bx = x + 40 * s
        d.polygon([(bx - 14 * s, y - 2 * s), (bx + 14 * s, y - 2 * s), (bx + 9 * s, y - 70 * s), (bx - 9 * s, y - 70 * s)], fill=col)
        d.ellipse([bx - 9 * s, y - 90 * s, bx + 9 * s, y - 72 * s], fill=col)
        d.polygon([(bx - 30 * s, y - 80 * s), (bx, y - 104 * s), (bx + 30 * s, y - 80 * s)], fill=hat or col)
        sw = math.sin(oar_phase) * 18 * s
        d.line([(bx + 4 * s, y - 55 * s), (bx + 70 * s + sw, y + 30 * s)], fill=col, width=max(2, int(4 * s)))


def text_block(img, lines, y, sizes, color=(250, 240, 220), alpha=1.0, cx=510, maxw=820, sans=False, panel=True):
    if alpha <= 0:
        return img
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rows_all, yy, widest = [], y, 0
    for text, size in zip(lines, sizes):
        f = font(size, sans)
        words, rows, cur = text.split(), [], ""
        for w_ in words:
            t = (cur + " " + w_).strip()
            if d.textlength(t, font=f) <= maxw:
                cur = t
            else:
                rows.append(cur); cur = w_
        rows.append(cur)
        for r in rows:
            tw = d.textlength(r, font=f); widest = max(widest, tw)
            rows_all.append((r, f, tw, yy, size)); yy += int(size * 1.3)
        yy += int(size * 0.25)
    if panel:
        pl = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(pl).rounded_rectangle([cx - widest / 2 - 40, y - 26, cx + widest / 2 + 40, yy + 4], 28,
                                             fill=(10, 8, 6, int(105 * alpha)))
        pl = pl.filter(ImageFilter.GaussianBlur(18))
    for r, f, tw, ry, size in rows_all:
        for ox, oy in ((3, 3), (2, 2)):
            d.text((cx - tw / 2 + ox, ry + oy), r, font=f, fill=(0, 0, 0, int(150 * alpha)))
        d.text((cx - tw / 2, ry), r, font=f, fill=color + (int(255 * alpha),))
    out = img.convert("RGBA")
    if panel:
        out.alpha_composite(pl)
    out.alpha_composite(layer.filter(ImageFilter.GaussianBlur(0.6)))
    return out.convert("RGB")


# ----------------------------------------------------------------- mặt nước
def water(frame, t, top_col, bot_col, mix=0.55, amp0=2.0):
    arr = np.asarray(frame).copy()
    n = H - HZ
    r = np.arange(n)
    src = np.clip(HZ - 1 - (r * 0.85).astype(int), 0, HZ - 1)
    amp = amp0 + r * 0.012
    shift = (amp * np.sin(r * 0.09 - t * 2.2) + 0.5 * amp * np.sin(r * 0.031 + t * 1.3)).astype(int)
    cols = (np.arange(W)[None, :] + shift[:, None]) % W
    refl = arr[src[:, None], cols].astype(np.float32)
    k = np.linspace(0, 1, n)[:, None, None]
    wcol = np.array(top_col, np.float32) * (1 - k) + np.array(bot_col, np.float32) * k
    m = mix * (1 - 0.5 * k)
    arr[HZ:] = (refl * m + wcol * (1 - m)).clip(0, 255).astype(np.uint8)
    img = Image.fromarray(arr, "RGB").convert("RGBA")
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    rnd = random.Random(7)
    for i in range(90):
        base = rnd.uniform(0, 1)
        yk = (base + t * 0.015) % 1.0
        yy = HZ + 4 + (n - 8) * yk ** 1.8
        xx = (rnd.uniform(0, W) + t * rnd.uniform(-8, 8)) % W
        ln = 10 + 120 * yk ** 1.5
        a = int(40 + 50 * (0.5 + 0.5 * math.sin(t * 2 + i)))
        d.line([(xx, yy), (xx + ln, yy)], fill=(255, 240, 210, a), width=1 + int(2 * yk))
    img.alpha_composite(ov)
    return img.convert("RGB")


# ----------------------------------------------------------------- các cảnh
class Scene:
    dur = 7.0
    lines, sizes, ty = [], [], 1080
    zoom = (1.0, 1.0)

    def text_alpha(self, t):
        return ease((t - 0.9) / 0.7) * (1 - ease((t - (self.dur - 0.9)) / 0.6))

    def finish(self, img, t):
        z = self.zoom[0] + (self.zoom[1] - self.zoom[0]) * (t / self.dur)
        if abs(z - 1) > 1e-3:
            cw, ch = W / z, H / z
            img = img.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H + ch) / 2))).resize((W, H), Image.BICUBIC)
        if self.lines:
            img = text_block(img, self.lines, self.ty, self.sizes, alpha=self.text_alpha(t))
        return img


class S1(Scene):            # bình minh, đồng nước, xuồng trôi ngang
    lines, sizes, ty = ["Miền Tây, mùa nước nổi", "những năm 80"], [64, 46], 330

    def __init__(self):
        bg = gradient(W + PAD, HZ, (62, 84, 128), (243, 182, 128))
        bg = glow(bg, 760, 905, 420, (255, 214, 160), 0.7)
        d = ImageDraw.Draw(bg)
        d.ellipse([705, 850, 815, 960], fill=(255, 226, 180))
        treeline(d, HZ, 0, W + PAD, (120, 104, 112), 11, 18, 40)
        self.bg = bg

    def frame(self, t):
        img = self.bg.crop((int(PAD * t / self.dur * 0.5), 0, int(PAD * t / self.dur * 0.5) + W, HZ))
        full = Image.new("RGB", (W, H)); full.paste(img, (0, 0))
        full = water(full, t, (214, 160, 118), (92, 70, 58))
        d = ImageDraw.Draw(full)
        x = -150 + (W + 300) * (t / 9.0)
        sampan(d, x, 1260, 1.0, (40, 30, 30), oar_phase=t * 2.2, hat=(70, 58, 50))
        return self.finish(full, t)


class S2(Scene):            # nhà gác tre giữa nước, dừa, khói bếp
    lines, sizes, ty = ["Nước lên, nhà kê gác tre.", "Đi đâu cũng bằng xuồng."], [58, 58], 1110
    zoom = (1.0, 1.06)

    def __init__(self):
        bg = gradient(W, HZ, (118, 156, 186), (226, 214, 188))
        d = ImageDraw.Draw(bg)
        treeline(d, HZ, -50, W + 50, (128, 140, 128), 22, 20, 46)
        palm(d, 170, HZ + 10, 430, (52, 66, 52), 0.12)
        palm(d, 900, HZ + 10, 520, (46, 60, 48), -0.1)
        palm(d, 980, HZ + 10, 360, (58, 72, 56), 0.08)
        house(d, 560, HZ + 20, 1.5, (60, 48, 40), (150, 122, 84), (176, 150, 112))
        self.bg = bg
        self.puffs = [(random.Random(i).uniform(0, 1), random.Random(i + 99).uniform(-1, 1)) for i in range(14)]

    def frame(self, t):
        full = Image.new("RGB", (W, H)); full.paste(self.bg, (0, 0))
        full = water(full, t, (190, 184, 160), (88, 80, 64))
        img = full.convert("RGBA")
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for ph, dr in self.puffs:
            k = (ph + t / 5.0) % 1.0
            x = 640 + dr * 20 + k * 120 + math.sin(t + ph * 6) * 10
            y = HZ - 300 - k * 420
            r = 18 + k * 70
            d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 235, 230, int(70 * (1 - k))))
        img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(6)))
        d = ImageDraw.Draw(img)
        sampan(d, 330, HZ + 120 + math.sin(t * 1.5) * 4, 0.8, (48, 38, 32), rower=False)
        return self.finish(img.convert("RGB"), t)


class S3(Scene):            # bông điên điển, bông súng
    lines, sizes, ty = ["Bông điên điển vàng bờ kênh,", "bông súng tím mặt ruộng."], [50, 50], 1110

    def __init__(self):
        bg = gradient(W, HZ, (150, 166, 172), (216, 210, 194))
        d = ImageDraw.Draw(bg)
        treeline(d, HZ, -50, W + 50, (150, 156, 146), 33, 16, 34)
        self.bg = bg
        rnd = random.Random(5)
        self.lilies = [(rnd.uniform(60, W - 60), rnd.uniform(0, 1), rnd.uniform(0, 6.28)) for _ in range(16)]
        self.bush = [(rnd.uniform(-40, 380), rnd.uniform(1180, 1900), rnd.uniform(0, 6.28)) for _ in range(70)]

    def frame(self, t):
        full = Image.new("RGB", (W, H)); full.paste(self.bg, (0, 0))
        full = water(full, t, (196, 192, 176), (82, 84, 70), 0.5)
        d = ImageDraw.Draw(full)
        for x, k, ph in sorted(self.lilies, key=lambda a: a[1]):
            y = HZ + 30 + (H - HZ - 80) * k ** 1.4
            s = 0.4 + 1.6 * k
            y += math.sin(t * 1.4 + ph) * 3 * s
            d.ellipse([x - 46 * s, y - 12 * s, x + 46 * s, y + 12 * s], fill=(66, 98, 60))
            d.pieslice([x - 46 * s, y - 12 * s, x + 46 * s, y + 12 * s], 300, 330, fill=(90, 110, 80))
            for a in range(-60, 61, 30):
                ang = math.radians(a - 90)
                d.polygon([(x, y - 4 * s), (x + math.cos(ang - 0.25) * 14 * s, y - 4 * s + math.sin(ang - 0.25) * 30 * s),
                           (x + math.cos(ang) * 22 * s, y - 4 * s + math.sin(ang) * 42 * s),
                           (x + math.cos(ang + 0.25) * 14 * s, y - 4 * s + math.sin(ang + 0.25) * 30 * s)],
                          fill=(150, 92, 168) if a % 60 else (176, 120, 190))
        for x, y, ph in self.bush:
            sway = math.sin(t * 1.2 + ph) * 6
            d.line([(x, H + 20), (x + sway, y)], fill=(62, 84, 46), width=3)
            for j in range(5):
                fx = x + sway + math.cos(ph + j * 1.3) * 16
                fy = y + math.sin(ph + j * 1.3) * 10 + j * 6
                d.ellipse([fx - 9, fy - 6, fx + 9, fy + 6], fill=(236, 186, 40) if j % 2 else (246, 206, 70))
        return self.finish(full, t)


class S4(Scene):            # hàng cọc lưới, cá quẫy, người kéo lưới
    lines, sizes, ty = ["Cá theo con nước về,", "đong bằng giạ."], [58, 58], 1110

    def __init__(self):
        bg = gradient(W, HZ, (108, 138, 170), (238, 198, 148))
        bg = glow(bg, 200, 760, 380, (255, 210, 150), 0.45)
        d = ImageDraw.Draw(bg)
        treeline(d, HZ, -50, W + 50, (110, 100, 96), 44, 16, 36)
        self.bg = bg

    def frame(self, t):
        full = Image.new("RGB", (W, H)); full.paste(self.bg, (0, 0))
        full = water(full, t, (214, 176, 130), (86, 70, 56))
        d = ImageDraw.Draw(full)
        prev = None
        for i in range(14):
            k = (i / 13) ** 1.7
            x = 980 - 820 * (1 - k) * 0.9 - 40
            y = HZ + 6 + (H - HZ - 200) * k
            ph = 20 + 260 * k
            d.line([(x, y - ph), (x, y + 10 * (1 + k))], fill=(52, 40, 32), width=max(2, int(2 + 6 * k)))
            if prev:
                d.line([prev, (x, y - ph * 0.55)], fill=(70, 60, 50), width=1)
                d.line([(prev[0], prev[1] + 18), (x, y - ph * 0.55 + 18 * (1 + k))], fill=(70, 60, 50), width=1)
            prev = (x, y - ph * 0.55)
        lift = ease((t - 2.0) / 2.5)
        sampan(d, 760, 1420, 1.3, (44, 34, 28), oar_phase=0, hat=(84, 70, 58))
        nx, ny = 560, 1420 - 140 * lift
        d.arc([nx - 120, ny - 60, nx + 120, ny + 80], 0, 180, fill=(80, 70, 60), width=3)
        d.line([(nx - 120, ny + 10), (nx + 120, ny + 10)], fill=(80, 70, 60), width=2)
        d.line([(nx + 120, ny + 10), (812, 1350)], fill=(44, 34, 28), width=5)
        rnd = random.Random(int(t * 6))
        if lift > 0.3:
            for _ in range(10):
                fx, fy = nx + rnd.uniform(-90, 90), ny + rnd.uniform(20, 70)
                d.ellipse([fx - 10, fy - 3, fx + 10, fy + 3], fill=(230, 232, 236))
        for j in range(3):
            tt = (t * 0.7 + j * 0.37) % 1.0
            jx, jy = 220 + j * 200, 1250 + j * 120
            hh = math.sin(math.pi * tt) * 70
            if tt < 0.6:
                d.ellipse([jx + tt * 80 - 12, jy - hh - 4, jx + tt * 80 + 12, jy - hh + 4], fill=(225, 228, 230))
        return self.finish(full, t)


class S5(Scene):            # chiều mưa
    lines, sizes, ty = ["Chiều mưa giăng trắng cánh đồng."], [58], 1130

    def __init__(self):
        bg = gradient(W, HZ, (92, 102, 112), (162, 166, 166))
        d = ImageDraw.Draw(bg)
        treeline(d, HZ, -50, W + 50, (128, 132, 132), 55, 16, 36)
        palm(d, 120, HZ + 5, 300, (90, 96, 96), 0.1)
        self.bg = bg.filter(ImageFilter.GaussianBlur(2))

    def frame(self, t):
        full = Image.new("RGB", (W, H)); full.paste(self.bg, (0, 0))
        full = water(full, t, (150, 154, 152), (70, 74, 74), 0.45, 3.0)
        img = full.convert("RGBA")
        d = ImageDraw.Draw(img)
        sampan(d, 700 + t * 12, HZ + 70, 0.45, (60, 62, 62), oar_phase=t * 2)
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
        rnd = random.Random(int(t * FPS))
        for _ in range(420):
            x, y = rnd.uniform(-200, W), rnd.uniform(0, H)
            ln = rnd.uniform(30, 80)
            o.line([(x, y), (x + ln * 0.25, y + ln)], fill=(225, 230, 235, rnd.randint(50, 110)), width=1)
        for _ in range(40):
            k = rnd.uniform(0, 1); y = HZ + 10 + (H - HZ) * k ** 1.5; x = rnd.uniform(0, W); r = 4 + 30 * k
            o.ellipse([x - r, y - r * 0.25, x + r, y + r * 0.25], outline=(220, 225, 228, 90), width=1)
        img.alpha_composite(ov)
        img.alpha_composite(Image.new("RGBA", img.size, (200, 205, 210, 40)))
        return self.finish(img.convert("RGB"), t)


class S6(Scene):            # đêm trăng, đèn dầu, đom đóm, cần câu
    dur = 8.0
    lines, sizes, ty = ["Đêm thắp đèn dầu", "đi thăm câu."], [58, 58], 1110

    def __init__(self):
        bg = gradient(W, HZ, (8, 14, 34), (36, 52, 86))
        bg = glow(bg, 820, 600, 260, (190, 200, 220), 0.35)
        d = ImageDraw.Draw(bg)
        rnd = random.Random(3)
        for _ in range(160):
            x, y = rnd.uniform(0, W), rnd.uniform(0, HZ - 150)
            s = rnd.choice((1, 1, 1, 2))
            d.ellipse([x, y, x + s, y + s], fill=(220, 225, 240))
        d.ellipse([780, 560, 860, 640], fill=(236, 234, 220))
        treeline(d, HZ, -50, W + 50, (16, 22, 34), 66, 20, 46)
        self.bg = bg
        self.flies = [(rnd.uniform(0, W), rnd.uniform(HZ - 300, HZ + 300), rnd.uniform(0, 6.28)) for _ in range(28)]

    def frame(self, t):
        full = Image.new("RGB", (W, H)); full.paste(self.bg, (0, 0))
        full = water(full, t, (34, 46, 72), (8, 12, 22), 0.6)
        d = ImageDraw.Draw(full)
        for i in range(9):
            k = i / 8
            x = 120 + i * 110
            y = 1180 + 60 * math.sin(i)
            d.line([(x, y + 20), (x + 40, y - 120 - 20 * k)], fill=(14, 16, 22), width=3)
            d.line([(x + 40, y - 120 - 20 * k), (x + 46, y + 10)], fill=(60, 64, 76), width=1)
        bx = 150 + t * 70
        lx, ly = bx + 120, 1300
        full = glow(full, lx, ly, 260 + 10 * math.sin(t * 13), (255, 180, 90), 0.55)
        d = ImageDraw.Draw(full)
        sampan(d, bx, 1360, 1.0, (12, 12, 16), oar_phase=t * 1.5)
        d.line([(bx + 60, 1300), (lx, ly - 10)], fill=(12, 12, 16), width=3)
        d.ellipse([lx - 8, ly - 12, lx + 8, ly + 8], fill=(255, 220, 150))
        img = full.convert("RGBA")
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
        for x, y, ph in self.flies:
            a = max(0.0, math.sin(t * 2.3 + ph))
            fx, fy = x + math.sin(t * 0.7 + ph) * 30, y + math.cos(t * 0.5 + ph) * 20
            o.ellipse([fx - 7, fy - 7, fx + 7, fy + 7], fill=(210, 255, 140, int(70 * a)))
            o.ellipse([fx - 2, fy - 2, fx + 2, fy + 2], fill=(240, 255, 200, int(255 * a)))
        img.alpha_composite(ov)
        return self.finish(img.convert("RGB"), t)


class S7(Scene):            # hoàng hôn, tựa phim
    dur = 5.0
    lines, sizes, ty = ["Mùa nước nổi", "ký ức sông nước"], [84, 54], 330
    zoom = (1.05, 1.0)

    def text_alpha(self, t):
        return ease((t - 0.7) / 0.8) * (1 - ease((t - 4.4) / 0.6))

    def __init__(self):
        bg = gradient(W, HZ, (58, 40, 90), (250, 138, 78))
        bg = glow(bg, 540, 960, 520, (255, 170, 90), 0.7)
        d = ImageDraw.Draw(bg)
        d.ellipse([460, 900, 620, 1060], fill=(255, 196, 120))
        treeline(d, HZ, -50, W + 50, (40, 24, 36), 77, 20, 50)
        palm(d, 140, HZ + 10, 560, (30, 18, 28), 0.14)
        palm(d, 960, HZ + 10, 460, (30, 18, 28), -0.12)
        house(d, 800, HZ + 15, 0.9, (30, 18, 28), (30, 18, 28), (30, 18, 28))
        self.bg = bg

    def frame(self, t):
        full = Image.new("RGB", (W, H)); full.paste(self.bg, (0, 0))
        full = water(full, t, (226, 128, 80), (40, 24, 34), 0.65)
        d = ImageDraw.Draw(full)
        for i in range(5):
            x = -100 + (t * 90 + i * 70) % (W + 200)
            y = 620 + i * 25 + math.sin(t * 3 + i) * 6
            wv = 10 * math.sin(t * 8 + i)
            d.line([(x - 18, y - wv), (x, y), (x + 18, y - wv)], fill=(30, 18, 28), width=3)
        img = self.finish(full, t)
        a = ease((t - 1.2) / 0.8) * (1 - ease((t - 4.4) / 0.6))
        return text_block(img, ["Bản dựng thử · hình minh họa vẽ bằng code"], 1210, [30], color=(240, 228, 210), alpha=a * 0.9, sans=True, panel=False)


SCENES = [S1, S2, S3, S4, S5, S6, S7]


def build(i):
    return SCENES[i - 1]()


# ----------------------------------------------------------------- render
def render_scene(i, out_dir):
    cur = build(i)
    prev = build(i - 1) if i > 1 else None
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp, final = out_dir / f"s{i:02d}.tmp.mp4", out_dir / f"s{i:02d}.mp4"
    n = int(round(cur.dur * FPS))
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", FILM_VF, "-c:v", "libx264", "-preset", "veryfast",
           "-crf", "18", "-maxrate", "20M", "-bufsize", "40M", "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        img = cur.frame(t)
        if i == 1 and t < XF:
            img = Image.blend(Image.new("RGB", (W, H)), img, ease(t / XF))
        elif prev is not None and t < XF:
            img = Image.blend(prev.frame(prev.dur + t), img, ease(t / XF))
        if i == len(SCENES) and t > cur.dur - 0.8:
            img = Image.blend(img, Image.new("RGB", (W, H)), ease((t - (cur.dur - 0.8)) / 0.8))
        p.stdin.write(img.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit(f"ffmpeg lỗi ở cảnh {i}")
    os.replace(tmp, final)
    print("xong", final)


# ----------------------------------------------------------------- âm thanh
SR = 48000


def onepole(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    y = np.empty_like(x); acc = 0.0
    b = 1 - a
    # lọc theo khối để nhanh: dùng lfilter thủ công bằng cumsum xấp xỉ không đủ chính xác -> vòng lặp numpy theo khối
    for s in range(0, len(x), 4096):
        seg = x[s:s + 4096]
        out = np.empty_like(seg)
        for j, v in enumerate(seg):
            acc = a * acc + b * v
            out[j] = acc
        y[s:s + 4096] = out
    return y


def lowpass(x, fc):
    """Lọc thông thấp bằng FFT (đủ cho âm nền)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (f / fc) ** 4)
    return np.fft.irfft(X, len(x))


def env(tt, a, b, fade=1.0):
    return np.clip((tt - a) / fade, 0, 1) * np.clip((b - tt) / fade, 0, 1)


def ks_pluck(freq, dur, rnd):
    n = int(dur * SR); p = int(SR / freq)
    buf = rnd.uniform(-1, 1, p)
    out = np.empty(n)
    for i in range(n):
        v = buf[i % p]
        out[i] = v
        buf[i % p] = 0.996 * 0.5 * (v + buf[(i + 1) % p])
    return out


def make_audio(path, durs=None):
    """durs: thời lượng từng cảnh (mặc định theo bản dựng thử); sự kiện âm thanh bám theo mốc cảnh."""
    durs = list(durs or [S.dur for S in SCENES])
    st = [sum(durs[:i]) for i in range(len(durs) + 1)]
    total = st[-1]
    n = int(total * SR)
    tt = np.arange(n) / SR
    rnd = np.random.default_rng(1)
    # nước vỗ
    brown = np.cumsum(rnd.normal(0, 1, n)); brown -= lowpass(brown, 2)
    brown = lowpass(brown, 700); brown /= np.abs(brown).max() + 1e-9
    lap = 0.55 + 0.45 * np.sin(2 * np.pi * 0.31 * tt) * np.sin(2 * np.pi * 0.11 * tt + 1)
    mix = 0.30 * brown * lap
    # chim sáng 0.5–14s
    birds = np.zeros(n)
    for c in np.arange(1.0, max(2.0, st[2] - 0.5), 1.3) + rnd.uniform(-0.3, 0.3, len(np.arange(1.0, max(2.0, st[2] - 0.5), 1.3))):
        for k in range(2):
            s0 = int((c + k * 0.12) * SR); L = int(0.08 * SR)
            if s0 + L < n:
                ph = np.cumsum(np.linspace(4200, 3000, L)) / SR
                birds[s0:s0 + L] += np.sin(2 * np.pi * ph) * np.hanning(L)
    mix += 0.05 * birds * env(tt, 0, st[2] + 0.5, 1.5)
    # mưa 28–35s
    hiss = lowpass(rnd.normal(0, 1, n), 5000) - lowpass(rnd.normal(0, 1, n), 400)
    hiss /= np.abs(hiss).max()
    mix += 0.30 * hiss * env(tt, st[4] - 0.4, st[5] + 0.6, 1.2)
    # dế + ếch 35–43s
    cr = np.sin(2 * np.pi * 4600 * tt) * (np.sin(2 * np.pi * 32 * tt) > 0.2) * ((tt * 1.3) % 1 < 0.35)
    frog = np.sin(2 * np.pi * 260 * tt) * (np.sin(2 * np.pi * 9 * tt) > 0) * ((tt * 0.6 + 0.3) % 1 < 0.18)
    mix += (0.035 * cr + 0.07 * frog) * env(tt, st[5], st[6] + 0.5, 1.0)
    # nhạc pluck ngũ cung (Rê Fa Sol La Đô)
    notes = [293.66, 349.23, 392.0, 440.0, 523.25, 587.33]
    prng = np.random.RandomState(4)
    music = np.zeros((n, 2))
    t0 = 1.5
    while t0 < total - 3.0:
        f = notes[prng.randint(len(notes))]
        tone = ks_pluck(f, 2.4, prng) * 0.5
        s0 = int(t0 * SR); e0 = min(n, s0 + len(tone))
        pan = prng.uniform(0.35, 0.65)
        music[s0:e0, 0] += tone[:e0 - s0] * (1 - pan); music[s0:e0, 1] += tone[:e0 - s0] * pan
        t0 += prng.choice([0.9, 1.2, 1.2, 1.8, 2.4])
    stereo = np.stack([mix, mix], 1) * np.array([1.0, 0.92]) + 0.5 * music
    fade = np.clip(tt / 1.0, 0, 1) * np.clip((total - tt) / 2.0, 0, 1)
    stereo *= fade[:, None]
    stereo /= np.abs(stereo).max() + 1e-9
    data = (stereo * 0.8 * 32767).astype(np.int16)
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())
    print("xong", path)


def loudnorm(src, dst, I=-14.0):
    """Đo loudness (lượt 1) rồi cộng gain cố định + limiter ở 192 kHz (xấp xỉ true peak) -> ~-14 LUFS, <= -1.5 dBTP.
    Không dùng loudnorm lượt 2: với âm nền LRA lớn nó tự chuyển chế độ động; alimiter phải tắt `level` (mặc định bật
    sẽ tự đẩy đỉnh lên 0 dBFS trên ffmpeg 4.4)."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(src), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = json.loads(re.findall(r"\{[^{}]+\}", r.stderr)[-1])
    gain = I - float(m["input_i"]) + 0.2
    af = f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.8:attack=2:release=60:level=disabled,aresample=48000"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(src), "-af", af, str(dst)], check=True)


def final():
    d = ROOT / "work" / "draft"
    files = [d / f"s{i:02d}.mp4" for i in range(1, len(SCENES) + 1)]
    miss = [f.name for f in files if not f.exists()]
    if miss:
        raise SystemExit("Thiếu cảnh: " + ", ".join(miss))
    lst = d / "list.txt"
    lst.write_text("".join(f"file '{f.as_posix()}'\n" for f in files), encoding="utf-8")
    video = d / "video_only.mp4"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(video)], check=True)
    # grain làm bitrate rất cao: nếu cảnh render bản cũ (không giới hạn), nén lại 1 lần ở 20 Mbps
    small = d / "video_20M.mp4"
    if small.exists() and small.stat().st_mtime > video.stat().st_mtime - 5 and video.stat().st_size > 20e6 / 8 * 50 * 1.3:
        video = small
    elif video.stat().st_size > 20e6 / 8 * 50 * 1.3:
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(video), "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", "20", "-maxrate", "20M", "-bufsize", "40M", "-pix_fmt", "yuv420p", str(small)], check=True)
        video = small
    raw = ROOT / "05_audio_and_voice" / "ambience_draft.wav"
    if not raw.exists():
        make_audio(raw)
    norm = d / "ambience_norm.wav"
    loudnorm(raw, norm)
    out = ROOT / "06_final_cut" / "ban_dung_thu_minh_hoa.mp4"
    tmp = out.with_name("ban_dung_thu_minh_hoa.tmp.mp4")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(video), "-i", str(norm), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "384k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(tmp)], check=True)
    os.replace(tmp, out)
    print("xong", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--still", nargs=2, metavar=("CANH", "GIAY"))
    ap.add_argument("--scenes", nargs="*", type=int)
    ap.add_argument("--audio", action="store_true")
    ap.add_argument("--final", action="store_true")
    a = ap.parse_args()
    if a.still:
        i, t = int(a.still[0]), float(a.still[1])
        out = ROOT / "work" / "draft" / f"still_s{i}_{t:.1f}.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        build(i).frame(t).save(out); print("xong", out)
    if a.scenes:
        for i in a.scenes:
            render_scene(i, ROOT / "work" / "draft")
    if a.audio:
        make_audio(ROOT / "05_audio_and_voice" / "ambience_draft.wav")
    if a.final:
        final()
