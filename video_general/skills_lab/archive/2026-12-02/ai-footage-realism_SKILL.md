---
name: ai-footage-realism
description: Hậu kỳ để clip AI (Seedance, Kling, Veo, Wan, LTX) trông như quay thật — loại bỏ vẻ "nhựa"/quá sắc, thứ tự upscale → chỉnh màu → blur → grain, motion blur, nội suy khung, âm thanh nền, chọn đoạn dùng được. Dùng khi hoàn thiện bất kỳ clip AI nào trước khi dựng hoặc xuất.
---

# AI Footage Realism — Làm clip AI "như thật"

## Trạng thái
- version: 1.2 · last_updated: 2026-11-29 · confidence: trung bình (nguồn chính là invideo — nhà cung cấp công cụ; nguyên lý khớp với kiến thức quay phim cơ bản, cần đối chiếu thêm)

## Vì sao clip AI trông giả
- Clip AI thô thường **quá sắc, quá bão hoà, quá sạch** ở da và chuyển động. (nguồn: invideo.io 07/2026)
- Ống kính và phim thật luôn có độ mềm quang học, nhiễu/grain và đáp ứng màu riêng. Clip AI thiếu cả ba thứ đó, nên hậu kỳ phải bù lại. (nguồn: invideo.io)
- Ngoài ra: chuyển động "trôi", không có motion blur, ánh sáng quá hoàn hảo, âm thanh trống.

## Bước 0 — Chọn lọc trước khi xử lý
- Coi mỗi clip AI như footage thô, không phải shot hoàn chỉnh. Một production được ghi nhận chỉ dùng trung bình khoảng 5s trên mỗi clip 15s, và chỉ khoảng 25% số clip sinh ra lọt vào bản dựng. (nguồn: invideo.io — tin cậy: trung bình)
- Cắt bỏ 0.5–1s đầu/cuối mỗi clip (thường chứa morph/khởi động). Bỏ mọi khung có tay/mặt biến dạng.

## Bước 1–4 — Thứ tự xử lý (đúng thứ tự mới hiệu quả)
1. **Upscale trước**, trên clip thô chưa chỉnh màu (Topaz, hoặc local: Real-ESRGAN / SeedVR / upscaler trong ComfyUI). Chỉnh màu trước rồi upscale sẽ làm upscaler hiểu sai màu và giữ lại độ sắc giả. Khử nhiễu ở mức nhẹ, tắt mọi preset làm mịn da (đó chính là thứ làm mặt AI giống sáp). (nguồn: invideo.io)
2. **Cân màu về trung tính** (correction), rồi **grade** về bảng màu tham chiếu live-action. Giảm bão hoà nhẹ, kéo tông da ra khỏi bảng màu mặc định của AI. (xem `color-grading-look`)
3. **Blur thật nhẹ** để bỏ cạnh "kỹ thuật số" trên da và đường nét. Nếu nhìn full-size thấy mềm là đã quá tay. Thêm motion blur cho shot có chuyển động sắc gắt không tự nhiên. (nguồn: invideo.io)
4. **Grain sau cùng, phủ lên lớp blur.** Grain tạo cảm giác chi tiết. Blur sau grain sẽ làm nhoè grain và lại trông như nhựa. (nguồn: invideo.io)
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

## Phòng từ khâu prompt (để ít phải sửa hơn)
- Thêm vào prompt: handheld camera, ánh sáng tự nhiên một nguồn, motion blur, shallow depth of field, thấy lỗ chân lông/râu, lens grain, chút sương mù. (nguồn: invideo.io)
- Tránh các từ "8k, ultra sharp, hyper detailed, perfect skin" — chúng đẩy model về vẻ nhựa.

## Lệnh ffmpeg tham khảo (local, NVENC)
```bash
# grade (LUT sáng tạo trộn 40%, giảm bão hoà nhẹ) → blur rất nhẹ → grain — đúng thứ tự Bước 2→3→4
ffmpeg -i upscaled.mp4 -filter_complex "[0:v]split[a][b];[b]lut3d=look.cube[l];[a][l]blend=all_mode=normal:all_opacity=0.4,eq=saturation=0.92,gblur=sigma=0.6,noise=alls=7:allf=t" \
  -c:v h264_nvenc -preset p5 -cq 18 -c:a copy real.mp4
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
- RTX 4050 6GB: upscale theo từng clip ngắn, ở 720p→1080p; 4K chỉ khi thật cần.

## Câu hỏi mở
- Đối chiếu quy trình này với nguồn độc lập (colorist/VFX artist, không phải nhà bán công cụ).
- Upscaler local tốt nhất chạy được trên 6GB VRAM cuối 2026.

## CHANGELOG
- 1.2 (2026-11-29): sửa lệnh ffmpeg mẫu — trước đây blur chạy trước LUT (ngược thứ tự Bước 2→3) và LUT để 100%, mâu thuẫn với `color-grading-look` (LUT sáng tạo 30–60%). Nay: LUT trộn 40% → eq → blur → grain. Phát hiện trong phiên rà soát tuần.
