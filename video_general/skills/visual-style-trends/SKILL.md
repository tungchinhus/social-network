---
name: visual-style-trends
description: Phong cách ảnh AI và hiệu ứng video đang thịnh hành (cuối 2026 → 2027) — look ảnh (lo-fi flash, analog, góc 3/4, bố cục cô lập, màu đất), hiệu ứng dựng (speed ramp, beat sync, glitch mở đầu, retro film, VHS, kinetic type, collage) kèm cụm prompt và lệnh ffmpeg/Remotion. Dùng khi chọn look cho ảnh khung, thumbnail, cover, phim AI hoặc khi thêm hiệu ứng vào bản dựng.
---

# Visual Style Trends — phong cách ảnh & hiệu ứng video theo xu hướng

## Trạng thái
- version: 1.1 · last_updated: 2026-12-12 · confidence: trung bình (xu hướng ảnh có dữ liệu prompt của Envato: trung bình–cao; hiệu ứng video chủ yếu từ nguồn không có số liệu: thấp–trung bình). Xu hướng đổi nhanh → rà lại mỗi 1–2 tháng.

## Bức tranh chung (đọc trước khi chọn look)
- **"Bằng chứng có con người" là xu hướng lớn nhất.** Ảnh quá bóng bẩy giờ bị đọc là AI → các look thắng thế đều cố ý có lỗi: flash trực diện, grain, nghiêng nhẹ, khoảnh khắc không tạo dáng. 76% người được hỏi (creator, nghệ sĩ, brand Anh/Mỹ, n=4.500) cho rằng nội dung do người làm đang thành hàng cao cấp. (nguồn: epidemicsound.com 2026; dreamstime.com 10/2026; midastools.co 06/2026 — tin cậy: trung bình–cao, nhiều nguồn độc lập cùng hướng)
- **"Cinematic" chung chung đang giảm.** Trên dữ liệu Envato, tỉ lệ người tạo ảnh dùng chữ "cinematic" giảm từ 15,7% xuống 9,1%; thay vào đó là chỉ đạo cụ thể bằng thuật ngữ máy ảnh (chữ "photographic" tăng 1,01% → 3,2% số prompt). → Đừng viết "cinematic, epic"; hãy ghi ống kính, độ cao máy, kiểu đèn. (nguồn: elements.envato.com 11/2026 — tin cậy: trung bình–cao, dữ liệu một nền tảng)
- **Hài phi lý / siêu thực** là chủ đề lặp lại ở Adobe ("Surreal Silliness": 68% giới trẻ tìm nội dung hài để thoát thực tại, số VICE) và Dreamstime (tĩnh vật deadpan màu bão hoà). Hợp với sketch hài của dự án. (nguồn: business.adobe.com 12/2025, dreamstime.com 10/2026 — tin cậy: trung bình)
- **Đời thường, người thật, bản địa:** TikTok Next 2026 ("Reali-TEA") và Adobe ("Local Flavors", "Connectioneering") cùng nói khán giả chán ảo tưởng bóng bẩy, chuộng câu chuyện thật, chất địa phương. Với kênh Việt: bối cảnh, đồ vật, ánh sáng Việt cụ thể thắng cảnh "đẹp chung chung". (nguồn: newsroom.tiktok.com 01/2026, business.adobe.com 12/2025 — tin cậy: trung bình)
- **TikTok Next 2027** (ra 10/12/2026, chủ yếu là tài liệu bán quảng cáo): khám phá/tìm kiếm dẫn hướng; **"lore drops"** — câu chuyện nhiều tập, nối tiếp làn sóng microdrama; "fluency" — nói đúng ngôn ngữ, tham chiếu văn hoá của cộng đồng, kèm cảnh báo về "AI slop"; **sống chậm** — nội dung nghỉ ngơi, du lịch, hoài niệm, chống "mệt vì tối ưu". Số liệu duy nhất được nêu: 68% người dùng muốn brand vào trò chuyện trong bình luận. → Hợp với hướng "đời thường, bản địa" ở trên; phim AI nên có chất riêng, tránh look AI đại trà. (nguồn: tubefilter.com 10/12/2026 — tin cậy: trung bình; chưa đọc báo cáo gốc)

## Phong cách ảnh (dùng cho ảnh khung, thumbnail, cover, ảnh bài đăng)
| Look | Nhận diện | Cụm prompt gợi ý (EN) | Dùng khi | Tin cậy |
|---|---|---|---|---|
| Lo-fi flash snapshot | Flash trực diện, hơi cháy sáng, grain, bóng gắt sau lưng, khoảnh khắc chưa tạo dáng | `direct on-camera flash, slightly overexposed, harsh shadow behind subject, visible 35mm film grain, slight motion blur, candid, unposed` | Hài, đời thường, hậu trường, thumbnail "thật" | trung bình–cao (Envato: Flash Portrait ×1,64, Analog Diffraction ×1,82; Dreamstime, midastools) |
| Analog / 90s studio | Grain phim, ám màu ấm, đen nhạt, có thể date stamp | `90s studio portrait, analog film texture, warm color shift, lifted blacks, subtle halation` | Hoài niệm, phim AI kể chuyện thập niên cũ | trung bình (Envato: 90s Studio ×1,78) |
| Máy ảnh "thật" (camera-aware) | Ghi rõ ống kính, độ cao, góc, đèn | `shot on 50mm at eye level, f/2.8, softbox key from camera left, natural skin texture with visible pores` | Mọi ảnh khung photoreal để image-to-video | trung bình–cao |
| Góc 3/4 + đèn studio mạnh | Chủ thể xoay 30–50°, phía xa chìm bóng; B&W hoặc màu đất | `front three-quarter view, subject turned 40 degrees, strong single key light, deep shadow on far side` | Chân dung nhân vật, reference sheet, poster | trung bình (Envato: "front three-quarter" tăng nhanh ×4,74) |
| Cô lập trung tâm + khoảng trống | Một chủ thể ở giữa, nền trống, ánh sáng làm nổi chất liệu | `single subject centered, generous negative space, isolated on plain textured backdrop, grounded with realistic contact shadow` | Thumbnail (chừa chỗ chữ), cover Shorts, sản phẩm | trung bình–cao (Envato: "isolation" ×7,77; "central isolation" +50% prompt) |
| Yên tĩnh, tiết chế | Màu trầm, nhiều khoảng thở, nhịp chậm | `restrained, muted palette, understated, quiet morning light, calm composition` | Phim AI cảm xúc, video du lịch chậm (Hạ Long) | trung bình (Envato: nhóm từ này 1,48% → 2,02%) |
| Chất liệu chạm được | Macro vải lanh, gốm, đá, giấy; B&W thô | `macro texture of linen and glazed ceramic, raking side light, tactile, raw black and white` | Chèn cảnh B-roll, intro, sản phẩm thủ công | thấp–trung bình (không có số) |
| Siêu thực deadpan | Tình huống phi lý dàn dựng nghiêm túc, màu bão hoà | `deadpan staged still life, absurd situation, saturated flat colors, straight-on symmetrical framing` | Sketch hài, hook gây tò mò | trung bình |
- **Sản phẩm "đang dùng"** thay vì studio vô trùng: đặt sản phẩm trong bếp, bồn rửa, túi xách — hợp video khui kiện/review. (Envato 11/2026 — tin cậy: trung bình)
- **Look đang bão hoà / tránh làm mặc định:** teal-orange + lens flare anamorphic + 2.39:1 cho mọi thứ (vẫn được dùng nhưng không còn nổi bật); ảnh da mịn nhựa; "epic cinematic" không chỉ đạo cụ thể. (Envato "Cinematic Horizon" chỉ còn 0,27 lần tỉ lệ cũ)

## Màu & bố cục
- **Bảng "Earthen Glow" (Envato theo WGSN):** đất nung, xanh xô thơm (sage), hồng cổ, xanh xám bụi, ô liu đậm. Mã màu gần đúng do dự án tự chọn để làm LUT/thiết kế (không phải số của nguồn): `#C2673F` đất nung · `#9CAF88` sage · `#C8908C` hồng cổ · `#6E7F99` xanh bụi · `#55593A` ô liu. Ghép với chất liệu vải lanh/canvas và glow nhẹ. (tin cậy: trung bình về hướng màu, thấp về mã)
- **Tỉ lệ "tạp chí":** người tạo ảnh trên Envato chọn 3:4 nhiều hơn (13,3% → 15,8%), 9:16 giảm (29,4% → 27,0%) trong 06–08/2026. → Ảnh bài đăng feed/Facebook: thử 3:4 hoặc 4:5; video vẫn giữ 9:16 cho Shorts/Reels/TikTok và 16:9 cho YouTube. (tin cậy: trung bình — dữ liệu ảnh, không phải video)
- Thiết kế đồ hoạ 2027 (Envato): nét vẽ tay/giấy xé ("visible fracture" — tìm kiếm asset vẽ tay +25%, texture giấy +16%), neo-brutalism (font condensed/tall +28%, typewriter/monospace +22%), kính mờ nhiều lớp ("soft interfaces"), vật thể trung tâm 3D ("hero object"). Dùng cho chữ trên thumbnail, title card, lower third. (nguồn: elements.envato.com 11/2026 — tin cậy: trung bình, không công bố cỡ mẫu)

## Hiệu ứng video đang dùng nhiều
| Hiệu ứng | Ở đâu trong video | Cách làm trong dự án | Tin cậy |
|---|---|---|---|
| Speed ramp (nhanh ↔ chậm theo nhịp) | Điểm nhấn hành động, chuyển cảnh theo beat | Remotion/CapCut; ffmpeg: tách đoạn + `setpts` (lệnh dưới). Clip AI 24fps làm chậm phải nội suy (RIFE / `minterpolate` / `fruc_vulkan` của FFmpeg 9.1) | trung bình (CapCut 03/2026) |
| Beat sync | Montage, du lịch, intro | Lấy mốc beat (ví dụ librosa `beat_track` → beats.json) rồi đặt cắt/hiện chữ đúng beat trong Remotion | trung bình |
| Glitch / RGB split / chớp | **Chỉ 0–1s đầu** hoặc chuyển đoạn năng lượng cao | `rgbashift` + `noise` có `enable` theo thời gian; chớp trắng bằng `xfade=fadewhite` 0,1–0,2s | trung bình (CapCut nói dùng để giữ người xem giây đầu) |
| Retro film | Phim AI kể chuyện, hoài niệm | grain + gate weave (rung khung nhẹ) + vignette + LUT film; chuyển cảnh film burn/light leak | trung bình |
| VHS / camcorder | Sketch hài, "found footage", flashback | hạ phân giải rồi phóng lại, `chromashift`, giảm bão hoà, nhiễu, scanline (`drawgrid`); date stamp làm ở Remotion | trung bình |
| Kinetic typography | Hook chữ, câu chốt, trích dẫn | Chữ co giãn/xoay/tách rồi ráp lại, chạm đúng beat; Remotion `spring()` + `interpolate()` | trung bình |
| Cutout / collage giấy | Giải thích, intro, chuyển đoạn | Ảnh cắt nền + texture giấy scan, trượt/xoay/nảy, bóng phẳng | thấp–trung bình |
| Vòng lặp ngắn (loop) | Cover, nền chữ, end card | Vật thể lơ lửng/nhấp nháy 2–4s lặp liền | thấp |
| Kính mờ / blur nhiều lớp | Lower third, khung thông tin | Remotion: lớp `backdrop-filter: blur()` hoặc `@remotion/effects` blur | thấp–trung bình |
(nguồn bảng: capcut.com/help 03/2026; graphicdesignjunction.com 01/2026 — không có số liệu; elements.envato.com 11/2026 cho kính mờ/chuyển cảnh 3D)

## Ngân sách hiệu ứng (quy tắc dự án)
- Hiệu ứng mạnh (glitch, chớp, zoom giật) chỉ ở **hook 0–1s** và **tối đa 1 lần mỗi 15–20s** ở điểm chuyển đoạn; mọi thứ khác phục vụ câu chuyện (xem retention-editing, pro-editing-craft). Đây là quy tắc tự đặt để tránh lạm dụng — chưa có số đo, cần A/B.
- Phim AI kể chuyện: ưu tiên retro film/grain nhẹ và chuyển cảnh mềm; **không glitch** (dễ lộ cảm giác clip AI rẻ tiền và lẫn với lỗi flicker).
- Một video = một "ngôn ngữ hình" (1 look ảnh + 1–2 kiểu hiệu ứng). Trộn VHS + glitch + collage + film trong cùng 60s sẽ rối.
- Áp look ở ảnh khung (image-first) trước khi image-to-video → clip ra đã đúng look, hậu kỳ chỉ tinh chỉnh (xem ai-video-generation, ai-footage-realism, color-grading-look).

## Lệnh tham khảo (đã chạy thử trên ffmpeg 6.1, 2026-12-06)
```bash
# Glitch RGB + nhiễu chỉ trong 0.4s đầu
ffmpeg -i in.mp4 -vf "rgbashift=rh=-8:bh=8:enable='lt(t,0.4)',noise=alls=20:allf=t:enable='lt(t,0.4)'" -c:v h264_nvenc -preset p5 -cq 19 -c:a copy hook_glitch.mp4
# Retro film: gate weave nhẹ + grain + vignette (1280x720; đổi số theo kích thước)
ffmpeg -i in.mp4 -vf "crop=iw-16:ih-16:8+3*sin(t*7):8+3*sin(t*5.3),scale=1280:720,noise=alls=8:allf=t,vignette=PI/5" -c:v h264_nvenc -preset p5 -cq 19 -c:a copy film.mp4
# VHS: hạ phân giải, lệch màu, giảm bão hoà, nhiễu, scanline
ffmpeg -i in.mp4 -vf "scale=640:360,scale=1280:720:flags=neighbor,chromashift=cbh=4:crh=-4,eq=saturation=0.8:contrast=1.05,noise=alls=12:allf=t,drawgrid=h=4:w=iw:t=1:c=black@0.25" -c:v h264_nvenc -preset p5 -cq 19 -c:a copy vhs.mp4
# Chớp trắng 0.15s giữa 2 clip (offset = độ dài clip A - 0.15)
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v][1:v]xfade=transition=fadewhite:duration=0.15:offset=3.85[v];[0:a][1:a]acrossfade=d=0.15[a]" -map "[v]" -map "[a]" flash.mp4
# Speed ramp: 0-2s thường, 2-3s chậm 0.5x (nội suy blend), 3-4s thường (chỉ hình)
ffmpeg -i in.mp4 -filter_complex "[0:v]split=3[s1][s2][s3];[s1]trim=0:2,setpts=PTS-STARTPTS[v1];[s2]trim=2:3,setpts=2*(PTS-STARTPTS),minterpolate=fps=24:mi_mode=blend[v2];[s3]trim=3:4,setpts=PTS-STARTPTS[v3];[v1][v2][v3]concat=n=3:v=1:a=0[v]" -map "[v]" -an ramp.mp4
```
- `minterpolate` chạy CPU, chậm; bản cuối nên nội suy bằng RIFE trên host. Dùng `mi_mode=mci` cho chuyển động mượt hơn nhưng dễ méo với clip AI.

## Lỗi thường gặp → cách xử lý
| Lỗi | Xử lý |
|---|---|
| Lo-fi trông "bẩn" chứ không "thật" | Giữ 1–2 lỗi có chủ đích (flash + grain), mặt vẫn rõ nét; đừng chồng blur + nhiễu + nghiêng cùng lúc |
| Grain/VHS bị nén mất trên nền tảng | Áp grain sau upscale, xuất bitrate cao (xem ai-footage-realism mục giao hàng) |
| Glitch đè lên chữ hook khó đọc | Đặt chữ sau khi glitch xong (≥0,4s) hoặc để chữ ở lớp Remotion không bị hiệu ứng |
| Nhiều look trong một video | Chốt 1 look ảnh + 1–2 hiệu ứng trong blueprint trước khi sinh ảnh |
| Slow-mo clip AI giật | Sinh clip ở fps cao hơn nếu model cho phép, hoặc nội suy RIFE trước khi làm chậm |

## Bản quyền & đạo đức
- Không ghi tên studio, đạo diễn, hoạ sĩ còn bản quyền hay nhân vật có bản quyền trong prompt; mô tả **thuộc tính** (đối xứng, pastel, máy đặt chính diện) thay vì "theo phong cách X". Envato ghi nhận prompt kiểu tên đạo diễn/hãng phim vẫn phổ biến, nhưng dự án không dùng.
- Trend "chân dung thập niên/kỷ yếu" chỉ làm với ảnh của người đã đồng ý; không dùng mặt người thật nổi tiếng.
- Mọi ảnh/clip photoreal sinh bằng AI → bật nhãn AI khi đăng (ai-video-generation).

## Áp dụng vào dự án này
- Blueprint (`01_scripts_and_blueprints/`) thêm 1 dòng `Look:` (tên look ở bảng trên + 1–2 hiệu ứng) và dán cụm prompt tương ứng vào `03_prompts/`.
- Ảnh khung trên host 24GB (RealVisXL/SDXL/Flux): ghép cụm prompt look vào phần "Bối cảnh & ánh sáng" và "Continuity & look" của công thức 5 thành tố.
- Thumbnail: ưu tiên "cô lập trung tâm + khoảng trống" hoặc "lo-fi flash" + chữ font condensed (xem thumbnail-title-packaging).
- Đề xuất cho auto_edit (chưa sửa code): preset hiệu ứng `--look film|vhs|glitch-hook` gọi các lệnh trên; component Remotion `KineticWord` chạy theo beats.json.

## Câu hỏi mở
- Look nào đang hiệu quả với khán giả Việt (cần quan sát 5–10 kênh VN lớn; người dùng gửi danh sách kênh tham khảo).
- A/B trên Shorts của dự án: lo-fi flash vs ảnh bóng bẩy cho thumbnail/cover; glitch hook vs không glitch (theo Viewed vs Swiped away).
- Nguồn có số liệu cho hiệu ứng video (CapCut/TikTok chưa công bố số); ~~TikTok Next 2027~~ (2026-12-12: đã có qua tubefilter, còn đọc báo cáo gốc); Pinterest Predicts / Adobe 2027.
- Cụm prompt cho từng model: Nano Banana / Flux / SDXL phản ứng khác nhau với "direct flash", "film grain" — cần thử trên host.

## CHANGELOG
- 1.1 (2026-12-12): thêm xu hướng TikTok Next 2027 (lore drops, fluency, sống chậm). Lý do: tin mới cả tuần; mục câu hỏi mở.
- 1.0 (2026-12-06): tạo kỹ năng theo yêu cầu người dùng — 8 look ảnh có dữ liệu Envato, màu Earthen Glow, tỉ lệ 3:4, 9 hiệu ứng video, ngân sách hiệu ứng, 5 lệnh ffmpeg đã chạy thử.
