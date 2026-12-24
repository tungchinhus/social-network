# 🎬 Scene 1 — Bộ sản xuất photoreal (hybrid cloud + GPU local)

Dữ liệu từng shot (prompt ảnh khung, prompt chuyển động, âm thanh) nằm trong `scene1_realism_shots.json`.
Quy trình bám theo `skills/ai-video-generation` (mục kiến trúc hybrid) và `skills/ai-footage-realism`.

## 0. Hiện trạng máy (kiểm tra 2026-11-27)
- `D:\ComfyUI` có **DreamShaper 8** (SD1.5, ra ảnh kiểu minh hoạ → đây là lý do ảnh Dân trông như hoạt hình) và **LTX-Video 2B 0.9.1** (thiếu text encoder T5, chưa chạy được).
- Chưa có checkpoint photoreal, Wan, upscaler, IPAdapter, ComfyUI-GGUF.

## 1. Cài model (một lần, ~13GB)
```powershell
cd D:\projects\social_media\video_general\projects\2026-11-21_halong-thuy-quai
python ..\..\tools\setup_models.py            # script in tên file, nguồn, dung lượng rồi hỏi y/N cho từng nhóm
```
| Nhóm | File | Dung lượng | Thư mục |
|---|---|---|---|
| keyframe | RealVisXL_V5.0_fp16.safetensors (SG161222) | 6.94 GB | models/checkpoints |
| upscale | RealESRGAN_x4plus.pth | ~64 MB | models/upscale_models |
| wan5b | Wan2.2-TI2V-5B-Q8_0.gguf (QuantStack) | ~5.4 GB | models/unet |
| wan5b | umt5_xxl_fp8_e4m3fn_scaled.safetensors (Comfy-Org) | ~6.7 GB | models/text_encoders |
| wan5b | wan2.2_vae.safetensors (Comfy-Org) | ~1.4 GB | models/vae |

Sau đó, trong ComfyUI-Manager → Install Custom Nodes: **ComfyUI-GGUF** (city96) và **ComfyUI-VideoHelperSuite**. Khởi động lại ComfyUI.
> Thiếu chỗ ổ đĩa hoặc muốn nhẹ hơn: đổi `*Q8_0.gguf` thành `*Q6_K.gguf` (~3.9GB) trong `tools/setup_models.py`.

## 2. Ảnh khung photoreal (local GPU)
```powershell
D:\ComfyUI\run_comfyui.bat                     # để chạy nền
python scripts\comfy_keyframes.py                # 8 shot × 4 biến thể → 04_raw_generations\scene1\keyframes\
python scripts\comfy_keyframes.py --shots 1.3 1.4 1.6 --n 8   # thêm biến thể cho shot có người
```
Chọn ảnh: da có lỗ chân lông, ánh sáng mềm tự nhiên, tay và mặt không lỗi. **Dân và Linh phải giữ cùng một khuôn mặt giữa các shot.** Chọn 1 ảnh mặt chuẩn cho mỗi người làm reference trên Akool.
Cấu hình mặc định: 1344×768, 30 bước, CFG 4.5, dpmpp_2m_sde karras. Trên card 6GB, mỗi ảnh mất khoảng 1–2 phút.

## 3. Shot chính có người → Seedance 2.5 trên Akool (cloud)
Shot **1.3, 1.4, 1.6, 1.8** (và 1.1/1.7 nếu bản local chưa đạt):
1. Akool Canvas: tải ảnh khung đã chọn + ảnh mặt chuẩn, gán tag `@man_char`, `@woman_char`, `@patrol_boat`, `@halong_env`.
2. Node Video → Seedance 2.5, 1080p, thời lượng theo cột `duration` cộng thêm 1–2s để có đoạn thừa ở đầu và cuối cho việc cắt (handle).
3. Dán `motion_seedance` của shot. Sinh 2 output, giữ bản đẹp hơn → `04_raw_generations\scene1\clips\`.
Nguyên tắc prompt chuyển động: chuyển động nhỏ và có thật (chớp mắt, thở, gió thổi tóc), máy cầm tay rung nhẹ, **không** dùng "8k / cinematic masterpiece".

## 4. B-roll → Wan 2.2 5B (local GPU)
Shot **1.2, 1.5** (thử thêm 1.1, 1.7):
1. ComfyUI → Workflow → Browse Templates → Video → **Wan 2.2 5B Video Generation**.
2. Đổi node load model sang *Unet Loader (GGUF)* → chọn `Wan2.2-TI2V-5B-Q8_0.gguf`.
3. Load Image = ảnh khung của shot; prompt = `motion_wan`.
4. Cấu hình cho 6GB: **832×480, length 49–73 frame (2–3s @24fps)**. Lỗi hết VRAM (OOM) → hạ xuống 640×352 / 33 frame.
5. Lưu vào `04_raw_generations\scene1\clips\`.

## 5. Hậu kỳ (local)
```powershell
python ..\..\tools\realism_test.py "04_raw_generations\scene1\clips\shot_1.2.mp4" --upscale 1080
```
Rồi dựng theo `skills/pro-editing-craft`: cắt khi đang có chuyển động (cut on action), thoại vào trước hình 0.5s (J-cut), luôn có room tone nền.

## 6. Nhạc nền
- **Bản tạm có sẵn:** `05_audio_and_voice\music\halong_score_temp.wav` (90s, bám timecode kịch bản) và 4 stem tách riêng (pads/melody/perc/fx) để chỉnh mix. Bản nghe thử có kèm thoại và ducking: `halong_audio_preview.mp3`.
- Dựng lại hoặc chỉnh nhạc: `python scripts\make_score_halong.py` (cần `pip install numpy scipy`).
- **Bản final chất lượng cao hơn:** dùng model nhạc AI hoặc thư viện nhạc có giấy phép, bám cue sheet sau:

| Đoạn | Thời gian | Prompt gợi ý cho model nhạc AI |
|---|---|---|
| Huyền bí | 0:00–0:25 | mystical Vietnamese ambient, đàn tranh zither pentatonic melody, soft string pad in D dorian, gentle water chimes, 70 bpm, calm, wide reverb |
| Ngắt + nổ | 0:25–0:32 | sudden silence, deep sub drop, huge water explosion impact |
| Rượt đuổi | 0:32–1:00 | epic hybrid trailer, taiko drums, 140 bpm, low string ostinato in D minor, brass warning stabs, building to climax |
| Hỗn loạn | 1:00–1:08 | chaotic broken percussion, rock crash impacts |
| Riser | 1:08–1:16 | long tension riser, accelerating toms |
| Hang đá | 1:16–1:30 | dark drone, cave reverb, sparse cold piano note, final heavy cinematic hit |
Nhạc AI: kiểm tra điều khoản sử dụng thương mại trước khi đăng. Nếu đi thi Akool Film Challenge, đọc thêm thể lệ về nhạc.
