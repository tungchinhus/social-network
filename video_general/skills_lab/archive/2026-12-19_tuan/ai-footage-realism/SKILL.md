---
name: ai-footage-realism
description: Hậu kỳ để clip AI (Seedance, Kling, Veo, Wan, LTX) trông như quay thật — loại bỏ vẻ "nhựa"/quá sắc, thứ tự upscale → chỉnh màu → blur → grain, motion blur, nội suy khung, âm thanh nền, chọn đoạn dùng được. Dùng khi hoàn thiện bất kỳ clip AI nào trước khi dựng hoặc xuất.
---

# AI Footage Realism — Làm clip AI "như thật"

## Trạng thái
- version: 1.4 · last_updated: 2026-12-06 · confidence: trung bình (khung quy trình từ invideo; thứ tự blur → grain và cách chỉnh grain nay đã có xác nhận độc lập từ colorist (Frame.io); upscaler local lấy từ README chính thức; phần giao hàng YouTube dựa trên 1 bài test cũ — cần tự thử)

## Vì sao clip AI trông giả
- Clip AI thô thường **quá sắc, quá bão hoà, quá sạch** ở da và chuyển động. (nguồn: invideo.io 07/2026)
- Ống kính và phim thật luôn có độ mềm quang học, nhiễu/grain và đáp ứng màu riêng. Clip AI thiếu cả ba thứ đó, nên hậu kỳ phải bù lại. (nguồn: invideo.io)
- Ngoài ra: chuyển động "trôi", không có motion blur, ánh sáng quá hoàn hảo, âm thanh trống.

## Bước 0 — Chọn lọc trước khi xử lý
- Coi mỗi clip AI như footage thô, không phải shot hoàn chỉnh. Một production được ghi nhận chỉ dùng trung bình khoảng 5s trên mỗi clip 15s, và chỉ khoảng 25% số clip sinh ra lọt vào bản dựng. (nguồn: invideo.io — tin cậy: trung bình)
- Cắt bỏ 0.5–1s đầu/cuối mỗi clip (thường chứa morph/khởi động). Bỏ mọi khung có tay/mặt biến dạng.

## Bước 1–4 — Thứ tự xử lý (đúng thứ tự mới hiệu quả)
1. **Upscale trước**, trên clip thô chưa chỉnh màu (Topaz, hoặc local: Real-ESRGAN / SeedVR / upscaler trong ComfyUI). Chỉnh màu trước rồi upscale sẽ làm upscaler hiểu sai màu và giữ lại độ sắc giả. Khử nhiễu ở mức nhẹ, tắt mọi preset làm mịn da (đó chính là thứ làm mặt AI giống sáp). (nguồn: invideo.io)
   - **SeedVR2 trên máy host 24GB (chính, từ 2026-12-06):** README khuyên 24GB+ dùng model **fp16** không cần tối ưu bộ nhớ: `offload_device=none`, `blocks_to_swap=0`, tắt tiling (chỉ bật `encode_tiled`/`decode_tiled` khi OOM, tile 1024/overlap 128), `batch_size` 21 (ví dụ 24GB của README), `resolution` 1080. Bắt đầu với `seedvr2_ema_3b_fp16`; thử `seedvr2_ema_7b_sharp_fp16` (README không xác nhận 7B vừa 24GB — bật tile nếu OOM). Model tự tải về `models/SEEDVR2` khi dùng lần đầu. (nguồn: github.com/numz/ComfyUI-SeedVR2_VideoUpscaler, đọc 12/2026 — tin cậy: trung bình)
   - **SeedVR2 local trên RTX 4050 6GB** (laptop dự phòng) (node ComfyUI-SeedVR2_VideoUpscaler, bản 2.5.24 ngày 24/12/2025): dùng model **3B GGUF** (Q4_K_M nếu thiếu VRAM, Q8_0 đẹp hơn), `offload_device=cpu`, `blocks_to_swap` 32 + `swap_io_components`, bật `encode_tiled`/`decode_tiled` (tile 768 hoặc 512), xuất 720p→1080p. README chỉ ghi cấu hình cho ≤8GB, chưa có số cho 6GB → coi là điểm xuất phát, đo VRAM/thời gian rồi ghi lại. (nguồn: github.com/numz/ComfyUI-SeedVR2_VideoUpscaler, đọc 12/2026 — tin cậy: trung bình)
   - `batch_size` phải dạng 4n+1 (5, 9, 13, 21…), **≥5 để giữ ổn định theo thời gian** (1 chỉ dùng cho ảnh); tốt nhất bằng số khung của shot. Giảm batch/độ phân giải là bước cuối cùng vì ảnh hưởng thẳng tới chất lượng. Dùng `temporal_overlap` 2–4 khung và `uniform_batch_size` để batch cuối không lệch; `prepend_frames` giảm lỗi ở đầu clip. (nguồn: như trên)
2. **Cân màu về trung tính** (correction), rồi **grade** về bảng màu tham chiếu live-action. Giảm bão hoà nhẹ, kéo tông da ra khỏi bảng màu mặc định của AI. (xem `color-grading-look`)
3. **Blur thật nhẹ** để bỏ cạnh "kỹ thuật số" trên da và đường nét. Nếu nhìn full-size thấy mềm là đã quá tay. Thêm motion blur cho shot có chuyển động sắc gắt không tự nhiên. (nguồn: invideo.io)
4. **Grain sau cùng, phủ lên lớp blur.** Grain tạo cảm giác chi tiết. Blur sau grain sẽ làm nhoè grain và lại trông như nhựa. (nguồn: invideo.io)
   - **Xác nhận độc lập:** một colorist chuyên nghiệp cũng đặt một node blur nhẹ (gamma Linear, tăng blur vài nấc) ngay trước node grain, để grain là thứ sắc nét nhất trong khung — đúng lý do của Bước 3→4. (nguồn: blog.frame.io 08/2023 — tin cậy: trung bình)
   - **Cách chỉnh:** đặt opacity grain 100% để nhìn rõ → chỉnh Size trước, Strength sau → hạ opacity về khoảng **30%**, tới khi "cảm thấy chứ không nhìn thấy". Áp grain **một lần cho cả timeline**, không chỉnh riêng từng shot (grain lệch giữa các shot phá vỡ look chung). Grain không cứu được ảnh tương phản thấp, "số" — phải có contrast/look đi kèm. (nguồn: blog.frame.io 08/2023 — tin cậy: trung bình)
   - Ghi chú khác biệt: trong Resolve, colorist trên đặt grain ở mức timeline *trước* các node look; quy trình ffmpeg của dự án đặt grain cuối. Cả hai cùng thống nhất blur trước grain — giữ grain cuối cho đơn giản.
   - Grain **đơn sắc (monochrome)** và **chỉ ở vùng trung tính** (để vùng tối và vùng sáng sạch) bị nén ít vỡ hơn grain phủ đều. (nguồn: garretharkawik.com, không rõ năm — tin cậy: thấp)
   - Phim kể chuyện/điện ảnh: grain mảnh, cường độ thấp (khoảng 2–3% ở chế độ Overlay), thêm halation nhẹ ở vùng sáng.
   - Kiểu quay điện thoại/UGC: grain nặng hơn, thêm chút motion blur, có thể thêm chromatic aberration nhẹ. (nguồn: invideo.io)

## Bước 5 — Chuyển động
- Thêm motion blur hậu kỳ theo quy tắc shutter 180° (xem `pro-editing-craft`).
- Clip sinh ở fps thấp (16fps với một số model local) → nội suy lên 24fps bằng RIFE/FILM, rồi kiểm tra artifact ở vùng che khuất.
- Ổn định (stabilize) những clip rung giật không chủ đích; ngược lại, thêm rung tay máy nhẹ cho cảnh cần cảm giác handheld.
- Deflicker cho clip nhấp nháy độ sáng.

## Bước 6 — Âm thanh "neo" hình vào thực tế
- Mọi shot đều cần một lớp room tone/ambience (gió, xe cộ xa, tiếng máy lạnh, tiếng người xa) cùng tiếng động diegetic (bước chân, vải sột soạt). (nguồn: invideo.io)
- Hình AI kèm âm thanh thật, chi tiết sẽ khiến não người xem "tin" hình hơn nhiều.

## Giao hàng: để grain sống sót qua lượt nén của nền tảng
- YouTube/Vimeo nén lại mọi file tải lên (kể cả ProRes) → grain dễ biến thành khối vỡ. Tải lên bản master bitrate cao (ProRes 10-bit hoặc H.264/H.265 bitrate cao, xem `auto-edit-pipeline`). (nguồn: filmconvert.com 05/2018, garretharkawik.com — tin cậy: trung bình)
- **Video dài có grain → cân nhắc xuất 4K.** Một bài test cho thấy cùng clip, bản tải lên 4K được YouTube cấp VP9 ~8 Mbps so với ~1 Mbps cho bản 1080p, và chất lượng VP9 tốt hơn rõ (H.264 gần như không khác). Bài test từ 07/2021, chưa nói riêng về grain → tự thử bằng 1 clip 10s trước khi áp cho cả kênh. (nguồn: provideocoalition.com 07/2021 — tin cậy: thấp–trung bình)
- Nếu xuất 4K: upscale lên 4K **trước** (đúng Bước 1), rồi mới grade → blur → grain ở 4K. Không phủ grain ở 1080p rồi mới phóng lên — grain sẽ to và nhoè.
- Upscale kém (quá sắc, viền giả) có thể xoá hết lợi ích của bản 4K → kiểm full-size trước khi xuất.

## Phòng từ khâu prompt (để ít phải sửa hơn)
- Thêm vào prompt: handheld camera, ánh sáng tự nhiên một nguồn, motion blur, shallow depth of field, thấy lỗ chân lông/râu, lens grain, chút sương mù. (nguồn: invideo.io)
- Tránh các từ "8k, ultra sharp, hyper detailed, perfect skin" — chúng đẩy model về vẻ nhựa.

## Lệnh ffmpeg tham khảo (local, NVENC)
```bash
# grade (LUT sáng tạo trộn 40%, giảm bão hoà nhẹ) → blur rất nhẹ → grain — đúng thứ tự Bước 2→3→4
ffmpeg -i upscaled.mp4 -filter_complex "[0:v]split[a][b];[b]lut3d=look.cube[l];[a][l]blend=all_mode=normal:all_opacity=0.4,eq=saturation=0.92,gblur=sigma=0.6,noise=alls=7:allf=t" \
  -c:v h264_nvenc -preset p5 -cq 18 -c:a copy real.mp4
# bản 4K để tải lên YouTube: phóng lên TRƯỚC rồi mới grade/blur/grain (lanczos khi không có SeedVR2)
ffmpeg -i clip1080.mp4 -vf "scale=3840:2160:flags=lanczos" -c:v h264_nvenc -preset p5 -cq 16 -c:a copy up4k.mp4
# nội suy 16→24fps (nhanh; chất lượng cao hơn thì dùng RIFE)
ffmpeg -i clip16.mp4 -vf "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1" out24.mp4
# deflicker
ffmpeg -i in.mp4 -vf "deflicker=mode=pm:size=5" out.mp4
```

## Checklist "không ai nhận ra là AI"
- [ ] Đã bỏ khung morph đầu/cuối và mọi tay/mặt biến dạng.
- [ ] Thứ tự đúng: upscale → correction → grade → blur → grain.
- [ ] Da có texture, không bóng sáp; không có viền sắc quanh tóc/vật thể.
- [ ] Chuyển động có motion blur; không flicker.
- [ ] Màu khớp giữa các shot (kể cả shot từ model khác nhau).
- [ ] Mọi shot có ambience + tiếng động diegetic.
- [ ] Xem trên điện thoại ở độ sáng thật.
- [ ] Gắn nhãn nội dung AI khi nền tảng yêu cầu.

## Bài học từ thử nghiệm 2026-11-27 (quan trọng)
- **Hậu kỳ không cứu được nguồn "hoạt hình".** Demo dựng từ 1 ảnh tĩnh + zoom/pan vẫn trông như hoạt hình dù đã blur/grain/grade. Hậu kỳ chỉ làm "thật hơn" một clip vốn đã gần thật.
- Hai nguyên nhân gốc:
  1. **Không có chuyển động sống:** ảnh tĩnh thì không chớp mắt, không thở, tóc và nước không chuyển động, không có thị sai. Phải dùng image-to-video (Seedance/Kling/Veo; local: Wan i2v, LTX-Video).
  2. **Ảnh gốc mang "AI look":** da mịn như sáp, ánh sáng HDR quá đẹp, mặt đối xứng hoàn hảo, nền phát sáng. Phải sửa ngay từ khâu tạo ảnh: prompt kiểu nhiếp ảnh thật, CFG thấp, checkpoint photoreal, bỏ "8k/masterpiece".
- Thứ tự ưu tiên khi muốn "như thật": **ảnh gốc thật → chuyển động thật (i2v) → âm thanh thật → cuối cùng mới tới hậu kỳ.**

## Áp dụng vào dự án này
- Thêm script `auto_edit/scripts/realism_pass.py` (đề xuất — đã ghi vào research_queue) chạy chuỗi ffmpeg trên mọi clip trong `04_raw_generations/`.
- Upscale chạy trên máy host 24GB khi GPU rảnh (người dùng tự bật ComfyUI): 720p→1080p mặc định, 4K cho video dài có grain. Laptop RTX 4050 6GB (dự phòng): upscale theo từng clip ngắn, 720p→1080p.

## Câu hỏi mở
- ~~Đối chiếu với nguồn độc lập~~ (12/2026: colorist Frame.io xác nhận blur → grain và cách chỉnh grain; còn thiếu nguồn VFX về lens distortion/halation cho clip AI).
- Đo SeedVR2 3B/7B fp16 trên host 24GB (VRAM đỉnh, giây/khung, batch 21 có vừa không) và so với Real-ESRGAN.
- Thử A/B grain 1080p vs 4K sau khi YouTube nén (clip 10s).

## CHANGELOG
- 1.4 (2026-12-06): thêm cấu hình SeedVR2 fp16 cho máy host 24GB (chính); cấu hình 6GB thành dự phòng. Lý do: yêu cầu người dùng chuyển sang card 24GB.
- 1.3 (2026-12-02): thêm cấu hình SeedVR2 local cho 6GB; xác nhận độc lập thứ tự blur → grain và cách chỉnh grain (opacity ~30%, một lần cho cả timeline); thêm mục giao hàng (grain sống sót qua nén, cân nhắc xuất 4K, upscale trước khi grain); lệnh ffmpeg upscale 4K. Lý do: research_queue "đối chiếu nguồn độc lập" + "upscaler 6GB", phiên T4.
- 1.2 (2026-11-29): sửa lệnh ffmpeg mẫu — trước đây blur chạy trước LUT (ngược thứ tự Bước 2→3) và LUT để 100%, mâu thuẫn với `color-grading-look` (LUT sáng tạo 30–60%). Nay: LUT trộn 40% → eq → blur → grain. Phát hiện trong phiên rà soát tuần.
