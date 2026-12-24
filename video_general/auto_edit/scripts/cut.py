"""Cat ghep theo timeline da duyet va lam mo chu tren thung. Video goc chi duoc doc.

Cach dung: python cut.py <project>/work/<timeline.json> <phien_ban: A|B> <video_ra> [--debug]
Truong "source" trong timeline tinh tu thu muc project; blur_refs.json nam canh timeline.
--debug: to mau vung lam mo (de kiem tra) thay vi lam mo.
"""
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

from privacy import apply_blur, ink_mask, skin_mask

sys.stdout.reconfigure(encoding="utf-8")
FPS, W, H = 30, 720, 1280
debug = "--debug" in sys.argv
timeline_path, version, out_path = sys.argv[1], sys.argv[2], Path(sys.argv[3]).resolve()

timeline_path = Path(timeline_path).resolve()
PROJECT = timeline_path.parent.parent
timeline = json.loads(timeline_path.read_text(encoding="utf-8"))
source = PROJECT / timeline["source"]
if out_path == source.resolve() or (PROJECT / "input") in out_path.parents:
    raise SystemExit("Khong duoc ghi vao thu muc input.")
refs_cfg = json.loads((timeline_path.parent / "blur_refs.json").read_text(encoding="utf-8"))

segments = [dict(s) for s in timeline["version_A"]]
if version == "B":
    cfg = timeline["version_B"]
    segments = [s for s in segments if s["id"] not in cfg["remove_ids"]]
    for change in cfg["override"]:
        next(s for s in segments if s["id"] == change["id"]).update(change)
for s in segments:
    s["f0"], s["f1"] = round(s["start"] * FPS), round(s["end"] * FPS)


def read_frames(f0, f1):
    """Doc cac khung [f0, f1) theo so thu tu khung hinh."""
    seek = max(f0 / FPS - 0.5 / FPS, 0)
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{seek:.5f}", "-i", str(source),
           "-frames:v", str(f1 - f0), "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=bgr24",
           "-f", "rawvideo", "-"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    count = 0
    while len(buf := proc.stdout.read(W * H * 3)) == W * H * 3:
        count += 1
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    if proc.wait() != 0 or count != f1 - f0:
        raise RuntimeError(f"Doc khung loi: can {f1 - f0}, nhan {count}")


# --- Bam theo mat thung bang diem dac trung ---
sift = cv2.SIFT_create(nfeatures=4000, contrastThreshold=0.02)
matcher = cv2.BFMatcher()


def poly_mask(polys):
    mask = np.zeros((H, W), np.uint8)
    for p in polys:
        cv2.fillPoly(mask, [np.array(p, np.int32)], 255)
    return mask


references = []
for ref in refs_cfg["references"]:
    frame = next(read_frames(round(ref["t"] * FPS), round(ref["t"] * FPS) + 1))
    kp, des = sift.detectAndCompute(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), poly_mask([ref["face"]]))
    references.append((ref, kp, des))


def manual(t):
    """Vung khoanh tay noi suy theo thoi gian; None neu ngoai khoang khoanh tay."""
    keys = refs_cfg["manual_keyframes"]
    if not keys[0]["t"] <= t <= keys[-1]["t"]:
        return None
    for a, b in zip(keys, keys[1:]):
        if a["t"] <= t <= b["t"]:
            r = (t - a["t"]) / (b["t"] - a["t"])
            return poly_mask([(1 - r) * np.array(p) + r * np.array(q) for p, q in zip(a["polys"], b["polys"])])


def track(frame, t):
    """Tra ve (so diem khop, mat na vung can che) tu khung tham chieu khop tot nhat."""
    hand_drawn = manual(t)
    if hand_drawn is not None:
        return (1, hand_drawn)
    kp, des = sift.detectAndCompute(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), None)
    best = (0, None)
    for ref, rkp, rdes in references:
        if not any(a <= t < b for a, b in ref["ranges"]):
            continue
        good = [m for m, n in matcher.knnMatch(rdes, des, k=2) if m.distance < 0.75 * n.distance]
        if len(good) < 10:
            continue
        src = np.float32([rkp[m.queryIdx].pt for m in good])
        dst = np.float32([kp[m.trainIdx].pt for m in good])
        matrix, inliers = cv2.findHomography(src, dst, cv2.RANSAC, 4.0)
        if matrix is None or int(inliers.sum()) < 12 or int(inliers.sum()) <= best[0]:
            continue
        face = cv2.perspectiveTransform(np.float32([ref["face"]]), matrix)[0]
        ratio = cv2.contourArea(face) / cv2.contourArea(np.float32(ref["face"]))
        if not 0.35 < ratio < 2.8:  # bo phep bien doi bi meo
            continue
        polys = [cv2.perspectiveTransform(np.float32([p]), matrix)[0] for p in ref["hide"]]
        best = (int(inliers.sum()), poly_mask(polys))
    return best


def segment_masks(frames, f0):
    """Mat na lam mo cho tung khung cua mot doan; None neu doan khong can che."""
    times = [(f0 + i) / FPS for i in range(len(frames))]
    needs = [any(a <= t < b for a, b in refs_cfg["tracked_ranges"]) and t <= refs_cfg["writing_visible_until"]
             for t in times]
    masks = [np.zeros((H, W), np.uint8) for _ in frames]
    if any(needs):
        tracked = [track(f, t) if n else (0, None) for f, t, n in zip(frames, times, needs)]
        good = [i for i, (_, m) in enumerate(tracked) if m is not None]
        weak = [round(times[i], 2) for i, n in enumerate(needs) if n and tracked[i][1] is None]
        print(f"  bam duoc {len(good)}/{sum(needs)} khung; khung khong bam duoc: {weak}")
        if not good:
            raise RuntimeError("Khong bam duoc mat thung trong doan nay")
        for i, n in enumerate(needs):
            if not n:
                continue
            # Gop cac khung lan can de bu sai so; khung mat dau thi muon khung bam duoc gan nhat
            near = [j for j in good if abs(j - i) <= 2]
            if tracked[i][1] is None:
                near += [max([j for j in good if j < i], default=good[0]),
                         min([j for j in good if j > i], default=good[-1])]
            for j in near:
                masks[i] |= tracked[j][1]
            # Bo sung net muc sat vung da bam, roi chua lai ban tay
            masks[i] |= ink_mask(frames[i]) & cv2.dilate(masks[i], np.ones((41, 41), np.uint8))
            masks[i] &= ~skin_mask(frames[i])
    for region in refs_cfg["static_regions"]:
        a, b = region["range"]
        for i, t in enumerate(times):
            if a <= t < b:
                masks[i] |= poly_mask([region["poly"]])
    return masks


# --- Am thanh: cat dung cac moc khung hinh, noi voi fade 30 ms de khong bi lup bup ---
parts, labels = [], []
for k, s in enumerate(segments):
    a, b = s["f0"] / FPS, s["f1"] / FPS
    parts.append(f"[1:a]atrim={a:.5f}:{b:.5f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,"
                 f"afade=t=out:st={b - a - 0.03:.5f}:d=0.03[a{k}]")
    labels.append(f"[a{k}]")
graph = ";".join(parts) + ";" + "".join(labels) + f"concat=n={len(segments)}:v=0:a=1[aout]"

out_path.parent.mkdir(parents=True, exist_ok=True)
encoder = subprocess.Popen(
    ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
     "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
     "-i", str(source), "-filter_complex", graph, "-map", "0:v", "-map", "[aout]",
     "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
     "-c:v", "libx264", "-preset", "slow", "-crf", "15",
     "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out_path)],
    stdin=subprocess.PIPE)

position, layout = 0, []
for s in segments:
    print(f"Doan {s['id']:2d}: {s['start']:.2f}-{s['end']:.2f}  {s['label']}")
    frames = list(read_frames(s["f0"], s["f1"]))
    for frame, mask in zip(frames, segment_masks(frames, s["f0"])):
        if debug and mask.any():
            frame = frame.copy()
            frame[mask > 0] = (0.4 * frame[mask > 0] + 0.6 * np.array([255, 0, 255])).astype(np.uint8)
        else:
            frame = apply_blur(frame, mask)
        encoder.stdin.write(frame.tobytes())
    layout.append({"id": s["id"], "label": s["label"], "source_start": s["start"], "source_end": s["end"],
                   "out_start": round(position / FPS, 3), "out_end": round((position + len(frames)) / FPS, 3)})
    position += len(frames)
encoder.stdin.close()
if encoder.wait() != 0:
    raise SystemExit("FFmpeg ma hoa that bai")
out_path.with_suffix(".layout.json").write_text(json.dumps(layout, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Xong: {out_path} ({position / FPS:.2f}s)")
