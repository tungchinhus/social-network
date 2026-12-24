---
name: hyperframes-motion
description: Dựng video explainer / motion graphics / UI demo bằng HyperFrames (HTML, CSS, GSAP, Three.js 3D -> MP4 24fps), đồng bộ từng mili-giây theo word timestamps của faster-whisper, và kiến trúc 2 tầng tiết kiệm 90% token. Dùng khi làm video công nghệ, tài chính, faceless, mô phỏng giao diện phần mềm hoặc đồ họa 3D.
---

# HyperFrames Motion, Three.js 3D & Kiến Trúc Tiết Kiệm 90% Token

## Trạng thái
- version: 1.0 · last_updated: 2026-12-09 · confidence: cao (HyperFrames `heygen-com/hyperframes`, Node v24 đã có sẵn trên máy, `faster-whisper-large-v3` đã có sẵn)

## Khi nào dùng HyperFrames vs Remotion vs ComfyUI/Seedance?
| Loại video | Engine khuyên dùng | Lý do |
|---|---|---|
| **Explainer / Tech / Finance / UI Demo / Faceless** | **HyperFrames** (HTML/CSS/GSAP/Three.js) | Mỗi frame là 1 trang web sống 24fps: cuộn UI thật, con trỏ chuột, biểu đồ, 3D WebGL, sắc nét từng chữ nhỏ trên TV 45" |
| **Dựng từ footage quay sẵn + caption karaoke** | **Remotion** (`auto_edit/remotion/`) | Tối ưu cho cắt ghép clip thật, phụ đề TikTok/Shorts, overlay nhanh |
| **Phim điện ảnh AI / nhân vật nhất quán** | **ComfyUI / Seedance 2.5** | Sinh cảnh quay AI từ Reference Sheet |

---

## Phần 1: HyperFrames + Three.js 3D (HTML → MP4)

### Yêu cầu môi trường (đã kiểm trên máy)
- Node.js `v22+` (máy hiện có `v24.2.0`), FFmpeg trong `PATH`.
- Khởi tạo project HyperFrames mới trong thư mục video (`projects/<video>/work/hf_project/`):
  ```powershell
  npx hyperframes init
  # Render ra MP4 1080p 24fps (deterministic qua headless Chrome + FFmpeg):
  npx hyperframes render
  ```
- **Font tiếng Việt:** Nạp `BeVietnamPro` từ `auto_edit/remotion/public/fonts/` qua `@font-face` và tuân thủ `CHANNEL_SPEC.md` (xem `skills/channel-brand-spec/SKILL.md`).

### Kết hợp Three.js cho cảnh 3D
- Với các cảnh cần chiều sâu 3D (mô hình sản phẩm, mạng lưới node, không gian dữ liệu, camera bay 3D):
  - Nhúng Three.js (`<canvas>`) vào scene HTML của HyperFrames với ánh sáng PBR, tone mapping, và timeline GSAP điều khiển `camera.position` / `mesh.rotation` theo hàm `seek(timeSeconds)` để đảm bảo **deterministic frame-by-frame** (không dùng `requestAnimationFrame` tự do khi render!).

---

## Phần 2: Đồng bộ từng từ với `faster-whisper`

Để hiệu ứng UI (ví dụ: thanh cảnh báo đỏ rung lên đúng tích tắc miệng đọc tới chữ *"giới hạn tuần"*) khớp chuẩn từng phần nghìn giây:
1. Tạo file audio giọng đọc thô (`voice.wav`).
2. Chạy script xuất word-level timestamps:
   ```powershell
   python auto_edit/scripts/export_word_timestamps.py projects/<video>/05_audio_and_voice/voice.wav --out projects/<video>/data/word_timestamps.json
   ```
3. Đọc `word_timestamps.json` (`[{ "word": "...", "start": 12.340, "end": 12.680 }]`) để gắn mốc kích hoạt GSAP / CSS class / Three.js keyframe đúng vào `start` (sai số ≤ 80ms).

---

## Phần 3: Kiến trúc 2 tầng — Tiết kiệm 90% Token

> **Sai lầm phổ biến:** Bắt AI vừa nghĩ kịch bản, vừa đọc đi đọc lại file render 2.000 dòng, vừa in hàng nghìn dòng log FFmpeg vào cửa sổ chat → bốc hơi sạch hạn mức token trong 15 phút.

**Quy tắc tách 2 tầng bắt buộc:**
1. **Tầng 1 — Bộ máy Render & Mix (Dựng ĐÚNG 1 LẦN đầu tiên):**
   - Khung HTML/CSS/GSAP/Three.js template, script chạy `faster-whisper`, và lệnh `ffmpeg` trộn nhạc nền/loudnorm được viết cố định 1 lần.
   - Khi chạy lệnh render/ffmpeg trong terminal, luôn dùng `-loglevel error` hoặc ghi log ra file (`> render.log 2>&1`) — **tuyệt đối không** in hàng nghìn dòng log vào ngữ cảnh chat của AI.
2. **Tầng 2 — Từ tập số 2 trở đi (AI chỉ viết dữ liệu nhẹ):**
   - AI **chỉ** viết file kịch bản + manifest cảnh nhỏ gọn (`episode_manifest.json` hoặc `scenes.json`, vài chục đến vài trăm dòng) bám theo `CHANNEL_SPEC.md` và `word_timestamps.json`.
   - Bộ máy Tầng 1 tự nạp `episode_manifest.json` và xuất MP4 local 0 đồng.

---

## Áp dụng vào dự án này
- Script xuất word timestamps: `auto_edit/scripts/export_word_timestamps.py`.
- Luôn chạy bước **Grill Me** (`skills/channel-brand-spec/SKILL.md`) trước khi dựng Tầng 1 cho kênh mới.
