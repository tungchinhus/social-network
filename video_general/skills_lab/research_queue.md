# 🔎 Research Queue

Thêm câu hỏi bất kỳ lúc nào. Đánh dấu `[ưu tiên]` để phiên học sau làm trước. Gạch `~~…~~` khi xong (ghi ngày).

## Đang chờ
- [ưu tiên] Đo credit Akool thực tế cho 1 clip 5s 720p với Seedance 2.5 / Veo 3.1 / Kling 4.0 (cần người dùng chạy thử, ghi vào model_matrix.md).
- ~~Kling 4.0: có audio gốc không~~ (2026-12-01: có, stereo — Wikipedia). Còn mở: developer API / giá khi bật audio, 4K.
- Kiểm chứng Sora 2 API ngừng 24/09/2026 bằng trang OpenAI. (12/2026: Wikipedia dẫn OpenAI Help Center — gần xong; còn đọc trực tiếp help.openai.com)
- Model open mới hơn Wan 2.2 / LTX-2.3 (Wan 2.5+, HunyuanVideo mới) có chạy được 6GB không. (2026-12-02: Wan3.0 chỉ cloud; MiniMax H3 base + LTX-2.5 có trọng số — còn thiếu bản GGUF/số VRAM)
- Mức loudness thực tế các kênh Shorts lớn đang xuất. (2026-12-04: không có số đo công khai; YouTube ≈ -14 quan sát, TikTok/Meta không công bố → đã chốt -14/-1 trong sound-design-music 1.2. Còn mở: tự đo 5–10 Shorts lớn bằng ebur128 nếu người dùng cung cấp file)
- Kiểu caption và hook đang hiệu quả với khán giả Việt Nam (quan sát kênh VN lớn). (2026-12-02: vẫn chưa có nguồn dữ liệu; đã chốt chuẩn phụ đề Việt theo Netflix + vùng an toàn)
- Retention 3s chính thức / khuyến nghị creative mới nhất của YouTube Shorts, TikTok, Reels. (11/2026: đã có TikTok 3s/6s + YouTube Viewed vs Swiped away + luật nội dung gốc Instagram; còn thiếu số retention Reels và ngưỡng số)
- Tin mới cần kiểm chứng bằng trang chính thức (11/2026, nguồn thứ cấp): Gemini Omni 1.2 Flash (Google, 05/11/2026, 3–15s, audio gốc, ~0.07 $/s 720p); Kling 4.0 có audio stereo gốc + 4K/HDR qua API (19/11); MiniMax H3 bản 768p mở trọng số; LTX-2.5 mở trọng số; Wan 3.0 chỉ cloud (bản tải được mới nhất vẫn Wan 2.2). → cập nhật ai-video-generation phiên T4. (2026-12-01: đã ghi Gemini Omni 1.2 Flash, Kling 4.0 audio/4K, LTX-2.5 vào ai-video-generation 1.3; còn mở: MiniMax H3 768p, Wan 3.0, trang chính thức của Google) (2026-12-02: Wan3.0 xác nhận bằng alibabacloud.com — chỉ cloud; MiniMax H3 ghi theo magichour; Google Flow ngừng Veo 3.1 Fast/Quality 05/12 xác nhận bằng support.google.com. Còn mở: trang chính thức Gemini Omni 1.2 Flash, mâu thuẫn MiniMax H3 768p vs 2K)
- MiniMax H3 768p / LTX-2.5 open weights: có bản GGUF/quant chạy được RTX 4050 6GB không. (2026-12-05: H3 base 768p, 2K là module API — đã rõ; H3/Pika H3 Flex 33B quá lớn cho 6GB; còn mở: LTX-2.5 GGUF)
- Đọc nguồn gốc phân tích "35 tỷ view Shorts" (Nate Black) về độ dài 13s/60s. (2026-12-04: chưa tìm thấy; tạm dùng khảo sát Adobe 507 creator — số tự khai)
- Ghi kết quả Test & Compare của từng video dài vào learning_log (cần người dùng đăng video).
- Mẫu cắt (cutting patterns) theo niche: phim AI kể chuyện, giáo dục, review. (2026-12-12: số đo kênh lớn chung cho short-form — 167 video, shot median 2.3s, ~25 cut/phút — đã vào retention-editing 1.2; còn mở: tách CSV theo niche, chưa có dữ liệu phim AI)
- Xu hướng thumbnail & look màu của các kênh phim AI nổi bật cuối 2026 (11/2026: chưa có nguồn dữ liệu về look — cần quan sát trực tiếp kênh).
- Xem trực tiếp *The Well* / *A Face Only A Mother Could Love* (Runway gallery) để phân tích nhịp dựng + look màu.
- Kiểm chứng tác động gamma 2.2 vs 2.4 khi xuất cho YouTube trên điện thoại bằng bản thử trong dự án. (2026-12-05: phần lý thuyết xong — gamma xem chọn theo phòng, ghi trong color-grading-look 1.2; còn mở: A/B thực tế 20s trên điện thoại sau nén, cần người dùng xem)
- Quy định gắn nhãn AI: đọc trang chính thức TikTok/YouTube/Meta để chốt phạm vi organic (nguồn thứ cấp đang lệch nhau). (2026-12-12: blog.youtube 27/05/2026, newsroom.tiktok.com 10/07/2026, Instagram 02/12/2026 qua TechCrunch → shortform-vertical 1.3. Còn mở: đọc bài gốc Instagram/about.fb.com)

- ~~Đối chiếu quy trình ai-footage-realism với nguồn độc lập~~ (2026-12-02: colorist Frame.io xác nhận blur → grain). Còn mở: nguồn VFX về lens distortion/halation cho clip AI.
- Upscaler + nội suy khung local tốt nhất cho 6GB VRAM (Real-ESRGAN, SeedVR, RIFE, FILM). (2026-12-02: đã ghi cấu hình SeedVR2 3B GGUF + BlockSwap; cần người dùng đo thực tế; RIFE/FILM chưa nghiên cứu) (2026-12-12: RIFE/FILM/GIMM/fruc_vulkan → pro-editing-craft 1.1 mục 4b; còn đo thực tế)
- A/B ASR tiếng Việt trên audio thoại dự án: large-v3 vs large-v3-turbo vs PhoWhisper-large-ct2 (WER tự chấm trên 2–3 phút, thời gian, VRAM; ghi vào learning_log). (11/2026)
- ~~Phiên bản faster-whisper mới nhất + ngày~~ (2026-12-06: 1.2.1, 31/10/2025 — pypi.org; ghi trong auto-edit-pipeline 1.5)
- Kiểm tra bản ffmpeg trên máy có filter whisper không; nếu không, có nên dùng bản BtbN win64-gpl.
- Remotion @remotion/effects: thử grain/halation trong Remotion so với lượt ffmpeg (chất lượng, thời gian render trên laptop).

- ~~Hợp nhất mốc re-hook đang lệch nhau~~ (2026-12-01: thống nhất ở retention-editing 1.1 mục 7)
- ~~MAGI-2 (Sand AI, 24/11/2026): theo dõi ngày phát hành trọng số + bản quant có chạy 6GB không.~~ (2026-12-12: flagship chưa mở; Preview 114B ~307 GB không hợp máy dự án → chỉ dùng partner node)
- A/B grain sau khi YouTube nén: cùng clip 10s xuất 1080p vs 4K (upscale trước grain) → so trên điện thoại. (12/2026)
- Seedance 2.5 có 4K gốc (trang ByteDance) hay chỉ upscale của nền tảng (Magic Hour ghi 4K từ 19/11/2026)? (2026-12-19: Seedance 2.6 Flagship có 4K gốc trên bảng giá BytePlus; 2.5 vẫn chưa rõ)
- Xuất Shorts có grain: Shorts có được cấp VP9/AV1 bitrate cao khi tải lên 4K dọc không?
- Benchmark % xem trung bình theo độ dài có công bố mẫu/phương pháp (vidIQ, Lenos không công bố dữ liệu). (2026-12-12: có quso.ai 508K Shorts — median ~45% — và socialinsider 9,8M Reels — skip rate 60–65% — nhưng đều bên bán công cụ, không chia theo độ dài → retention-editing 1.2. Còn mở: số theo độ dài)
- DaVinci Resolve 21.1/21.2 AI assistant làm được gì cho dựng (đọc release note chính thức Blackmagic). (2026-12-19: AI Assistant + MCP chỉ Studio, AI nâng cao cần 16GB VRAM — nguồn thứ cấp; còn đọc trang Blackmagic)
- ~~Cấu trúc kịch bản unboxing / review sản phẩm dạng ngắn~~ (2026-12-12: khung 6 nhịp + chuỗi 3 video → story-structure-scripting 1.4; tin cậy thấp–trung bình, cần kiểm bằng video khui nước hoa)
- Quy trình viết của Veritasium / Johnny Harris từ nguồn phỏng vấn gốc (11/2026: mới thấy tóm tắt podcast). (2026-12-12: Johnny Harris xong qua transcript podcast → story-structure-scripting 1.4; thêm quy tắc Zaidan MIT OCW. Còn mở: Veritasium)
- ~~Đọc trang chính thức YouTube về cách đếm view Shorts~~ (2026-12-12: support.google.com/youtube/answer/12220281 — view tính khi bắt đầu phát; metric "Stayed to watch")
- Luật nội dung gốc / không gốc của TikTok và YouTube Shorts (đã có Instagram). (2026-12-04: đã có YouTube Shorts reup 10/2026 + inauthentic 07/2026; còn TikTok — đọc trang Community Guidelines "Integrity and Authenticity" + For You eligibility) (2026-12-12: CG Integrity & Authenticity — nội dung không gốc không vào FYF, lý do hiện trong analytics → shortform-vertical 1.3. Còn mở: Creator Academy mục "ineligible for FYF")
- ~~Đọc trực tiếp Meta Ads Guide + overlay YouTube~~ (2026-12-19: Meta 14/35/6% — đọc trực tiếp; YouTube trên 288/dưới 672/phải 192px — số đo overlay của adkit.so → captions-subtitles 1.3)
- Tốc độ đọc phù hợp cho caption kiểu karaoke 1–4 từ trên Shorts (Netflix 17 ký tự/giây chỉ áp cho phụ đề 1–2 dòng). (12/2026) (2026-12-19: không có chuẩn chính thức; quy tắc tạm ≤ ~15 ký tự/giây + cụm 6–10 từ cho ý chính → captions-subtitles 1.3; còn A/B thực tế)
- Đọc release note chính thức Adobe cho Premiere 27.0 (helpx.adobe.com quá dài, chưa tới phần release). (12/2026) (2026-12-19: đã đọc phần tính năng; còn bảng VRAM tối thiểu của 27.0)

- Nguồn thực hành tiếng Việt về miếng hài, tung hứng (nhóm hài, kênh hài lớn). (11/2026: phỏng vấn tìm được chỉ nói chung; advertisingvietnam.com về Saigon Tếu trả 403)
- A/B nhịp ngắt trước câu chốt trên video của dự án (hai nghiên cứu cho kết quả khác hướng; cần đọc toàn văn).
- Đọc trang gốc về tag/callback (backstage.com trả 403) và nghiên cứu trêu đùa 2025 (springer yêu cầu đăng nhập). (2026-12-12: tag/callback xong qua thescriptlab + Greg Dean → comedy-writing 1.1; còn mở: nghiên cứu trêu đùa 2025)

## Ý tưởng cho auto_edit (chỉ đề xuất, không tự sửa code)
- realism_pass.py: chuỗi upscale → grade → blur nhẹ → grain cho 04_raw_generations/.
- J/L-cut tự động trong Remotion (audio vào trước video 8–15 frame ở chỗ chuyển cảnh).
- Preset xuất YouTube (GOP nửa fps, 2 B-frame, closed GOP) trong build.py.
- Reframe 16:9 → 9:16 tự động bằng tracking chủ thể.
- Bước QC tự động: blackdetect/freezedetect/ebur128 trước khi xuất.
- Captions.tsx: chuyển sang `createTikTokStyleCaptions` với `breakOnSilenceAfterMilliseconds: 250`, cờ `pageBreakAfter` trước câu chốt, và kiểm hộp an toàn x 120–900 / y 270–1250 (captions-subtitles 1.1). (2026-12-19: hộp an toàn đổi thành x 120–888 / y 288–1248 — captions-subtitles 1.3)
- Loudnorm 2-pass ở cuối make_music.py (lệnh mẫu đã có trong auto-edit-pipeline 1.2, nhớ `-ar 48000`).
- Tham số `--asr-model` trong bước transcribe để A/B large-v3 / turbo / PhoWhisper.

## Đã xong
- ~~Rà soát mâu thuẫn tuần 1~~ (2026-11-29: sửa lệnh ffmpeg ai-footage-realism; sửa version trong SKILL_INDEX)
- ~~Phân tích cấu trúc phim ngắn AI đạt giải (phần kịch bản)~~ (2026-11-28 — phần nhịp dựng còn mở ở trên)
- ~~Giá, thời lượng, reference Seedance 2.5 vs Kling 4.0 vs Veo~~ (2026-11-28, trừ credit Akool)
- ~~Model video local cho 6GB VRAM: Wan 2.2 5B GGUF, LTX-2 distilled GGUF~~ (2026-11-28, chưa đo thực tế)
- ~~Quy định gắn nhãn AI YouTube/TikTok/Meta (bản tóm tắt)~~ (2026-11-28)

## Thêm 2026-12-04
- Đọc trực tiếp thread YouTube Help Community "Prioritizing original content on Shorts" và trang spam policy (định nghĩa scraped content) để xác nhận chi tiết luật reup.
- Ngày ra mắt Shorts series (mùa/tập) và trợ lý dựng AI Gemini Omni trong YouTube Create — có ở Việt Nam chưa. (2026-12-12: Shorts series đã phát hành — trang 16590581. Còn mở: trợ lý dựng AI trong YouTube Create, có ở VN chưa)
- Thanh trượt nội dung AI của TikTok (Manage topics): đã ra chính thức chưa, ảnh hưởng reach phim AI ra sao. (2026-12-12: newsroom 10/07/2026 vẫn "đang thử")
- ~~Xác nhận 3 tín hiệu Reels của Mosseri bằng bài gốc~~ (2026-12-12: socialmediatoday 01/2025 trích nguyên lời Mosseri + cập nhật 11/2026 → shortform-vertical 1.4)
- Kiểm tra các tuyên bố "thuật toán TikTok 2026" (retention kép, search theo lời nói, âm thanh gốc) bằng nguồn TikTok chính thức.

## Thêm 2026-12-05
- ~~Đọc trực tiếp bài Cullen Kelly "Grading for Mixed Delivery"~~ (2026-12-12: bài nói về gamma bản giao web 2.2, không mâu thuẫn gamma xem theo phòng → color-grading-look 1.3)
- Thử khớp màu histogram (skimage match_histograms trên 1 khung → áp cả clip) với 2 clip AI cùng cảnh; so với Resolve Shot Match. (chỉ đề xuất cho auto_edit)
- Pika H3 Flex: có bản quant/GGUF nào chạy được ≤8GB VRAM không; giá API 4K của Pika.
- Look màu thịnh hành ở kênh phim AI cuối 2026 vẫn chưa có nguồn — cần quan sát trực tiếp (người dùng gửi 3–5 kênh tham khảo).

## Thêm 2026-12-06 — máy host GPU 24GB (người dùng tự chạy khi GPU rảnh)
- [ưu tiên] Sau khi chạy tools/setup_host_24gb.ps1: ghi dung lượng ổ + phiên bản PyTorch/CUDA vào skills_lab/model_matrix.md. (2026-12-06: đã biết GPU RTX PRO 4000 Blackwell 24GB, 96GB RAM)
- Thử LTX-2 dev fp4 + Gemma fp4_mixed trên Blackwell (FP4 phần cứng) so với distilled fp8: tốc độ, chất lượng, VRAM.
- Đo trên host: Wan 2.2 I2V-A14B fp8 + LoRA 4 bước 1280×720 81 khung (thời gian, VRAM đỉnh); LTX-2 19B fp8 720p/1080p; SeedVR2 3B vs 7B fp16 batch 21; SDXL 1344×768 batch 4.
- Có cần `--highvram`/`--reserve-vram` cho ComfyUI trên host khi chạy Wan 2 model high/low liên tiếp không.
- Bản LTX-2.3 / LTX-2.5 fp8 cho ComfyUI (tên file, VRAM) — thay LTX-2 khi có số đo 24GB. (2026-12-06: đã có tên file — LTX-2.3 fp8, LTX-2.5 int8 convrot/nvfp4 — trong ai-video-generation 1.7; còn mở: số VRAM đo trên host)

## Thêm 2026-12-06 (CN)
- Thử `fruc_vulkan` (FFmpeg 9.1, NVIDIA Optical Flow) nội suy clip AI 16→24 fps trên laptop RTX 4050, so với RIFE: artifact quanh tay/mặt, thời gian. Cần build ffmpeg 9.1 có Vulkan; xác nhận GPU yêu cầu từ tài liệu filter chính thức. (2026-12-12: yêu cầu GPU đã rõ — Ampere+, VK_NV_optical_flow, không chạy trong WSL; còn thử thực tế)
- Kiểm tra script trong auto_edit/ và tools/ có dùng tuỳ chọn NVENC cũ (`-preset slow/hq/ll`, `-rc vbr_hq/cbr_hq`) không trước khi nâng lên FFmpeg 9.x (chỉ đề xuất — người dùng sửa).
- ~~YouTube: thumbnail Shorts cho mọi creator + Shorts series → xác nhận bằng trang trợ giúp~~ (2026-12-12: trang 72431 + 16590581 → thumbnail-title-packaging 1.2, shortform-vertical 1.3)
- Encoder AAC gốc mới của FFmpeg 9.1: có đủ tốt để bỏ `libfdk_aac` không (cần nguồn đo / nghe thử). (2026-12-19: vẫn chưa có số đo công khai)

## Thêm 2026-12-06 — visual-style-trends
- Quan sát 5–10 kênh VN lớn (phim AI, hài, du lịch): look ảnh + hiệu ứng nào đang dùng (cần người dùng gửi danh sách kênh).
- A/B cover/thumbnail Shorts: lo-fi flash vs bóng bẩy; glitch hook vs không glitch (đo Viewed vs Swiped away).
- Thử cụm prompt "direct flash / film grain / three-quarter" trên RealVisXL, Flux (host) và Nano Banana: model nào giữ look tốt nhất.
- TikTok Next 2027 / Pinterest Predicts 2027 / Adobe Creative Trends 2027 khi phát hành (thường 12–01).
- Ý tưởng auto_edit (chỉ đề xuất): preset `--look film|vhs|glitch-hook`; Remotion `KineticWord` theo beats.json (librosa beat_track).

## Thêm 2026-12-12 (phiên tuần, vòng A)
- [ưu tiên] Khi YouTube mở **Video A/B** (≤ 3 bản dựng) hoặc dynamic thumbnails cho kênh: thử ngay với 1 Short (3 hook khác nhau, thân giữ nguyên), ghi kết quả vào learning_log. (cần người dùng)
- Xuất baseline 90 ngày "Stayed to watch" của kênh từ Studio để đặt mốc riêng (cần người dùng).
- Thử pi-H3 1.5 (INT8 ConvRot, 2 bước DWD) trên host 24GB: VRAM, thời gian 5s 1344×768; so Wan 2.2 I2V 14B + LoRA 4 bước (người dùng tự chạy khi GPU rảnh).
- So nội suy RIFE vs FILM vs GIMM-VFI vs `fruc_vulkan` trên 1 clip Wan 16fps (laptop/host).
- Seed Audio 1.5: thử video→audio cho 1 clip AI câm; đo loudness, nghe rò tiếng khi tách track → cập nhật sound-design-music (vòng C, 26/12). (2026-12-19: tính năng/tiếng Việt/API/giá bán lại → sound-design-music 1.4; còn thử thực tế — cần người dùng)
- FLUX 3.1 Video: giá chính thức/giây; có trên Akool/Dreamina chưa. Kling 4.0 4K: giá chính thức Kuaishou. (2026-12-19: giá FLUX đã có — docs.bfl.ai → ai-video-generation 2.0; còn Akool/Dreamina + giá Kling chính thức)
- Thumbnail tuỳ chỉnh Shorts: so view Shorts có/không thumbnail riêng trong 4 tuần.
- ~~Vòng C cho auto-edit-pipeline: Remotion 5, Resolve 21.2.x + MCP, Premiere 27.0 VRAM~~ (2026-12-19: Remotion 5 chưa ra — danh sách breaking + 6 package bị bỏ; Resolve 21.2.2, AI Assistant MCP chỉ Studio + 16GB VRAM → không dùng trên laptop; Premiere 27.0 cần Win 11 24H2, số VRAM tối thiểu 27.0 chưa đọc được → auto-edit-pipeline 1.6)
- CLAUDE.md vẫn ghi "Phiên học tự động hằng ngày" — phiên học không sửa CLAUDE.md; nhờ người dùng đổi thành "hằng tuần (thứ 7)".
- ~~Vòng B (19/12)~~ → đã làm sớm ở phiên chạy tay 12/12 (xem learning_log). Còn mang theo: nguồn thực hành hài Việt, Veritasium, look màu kênh phim AI, A/B gamma.

## Thêm 2026-12-12 (phiên chạy tay, vòng B)
- Tự đo nhịp cắt 3–5 video đã đăng của dự án bằng `scdet=threshold=8` (lệnh trong retention-editing 1.2), so với bảng kênh lớn; ghi cut/phút + cut đầu vào learning_log.
- Tách CSV của nghiên cứu 167 video (github.com/shortformkit) theo niche: giáo dục vs giải trí có nhịp khác nhau không.
- HappyWan (45s, 70 ref, ~0,10 $/s 720p trên fal.ai): thử 1 cảnh thoại 30–45s một take, so Seedance 2.5 (giữ mặt, khớp môi tiếng Việt, giá). Kiểm có trên Akool không.
- ~~Theo dõi Seedance 2.6 / Kling 4.5~~ (2026-12-19: Kling 4.5 Preview 14/12, Seedance 2.6 công bố 16/12 → ai-video-generation 2.0). Còn: Seedance 3.0 (đầu 2027).
- Thử khối style màu cố định (hex + tỉ lệ sáng) trên 4–6 khung của video phim AI kế tiếp: có giảm việc khớp màu sau sinh không.
- Thử 1 Shorts series 3–5 tập theo khung microdrama (story-structure-scripting 1.4): retention tập 1 → tập 2, tỉ lệ bấm Watch series.
- Đọc báo cáo gốc TikTok Next 2027 (newsroom.tiktok.com / tiktok.com/business) thay vì tubefilter.
- Nguồn thực hành hài Việt: tìm phỏng vấn/clip hậu trường của nhóm hài lớn (blog marketing tiếng Việt không đủ).

## Thêm 2026-12-19 (phiên tuần, vòng C)
- [ưu tiên] Khi Seedance 2.6 có trên Akool/BytePlus: đo credit/giá 1 clip 5s 720p, so Seedance 2.5 cùng prompt (giữ mặt, chuyển động) — cần người dùng chạy; ghi vào model_matrix.md.
- Kling 4.5 Preview: 1 cảnh thoại tiếng Việt 30–45s ở Draft 480p — khẩu hình, giọng, có giữ nhân vật không; so HappyWan (cần người dùng).
- MiniMax H3 FL2VA pruned int8 + offload text encoder trên host 24GB/96GB RAM: VRAM đỉnh, thời gian 5s 1344×768 (kèm pi-H3 1.5) — người dùng tự chạy khi GPU rảnh.
- FlashVSR (Full/Tiny) vs SeedVR2 3B fp16 trên host; cập nhật node SeedVR2 trước khi đo (lỗi VRAM với PyTorch 2.9+).
- A/B ASR: thêm PhoASR-whisper-small (có dấu câu) vào bộ large-v3 / turbo / PhoWhisper; kiểm có bản CTranslate2 không; đọc bảng WER trong arxiv 2603.14779.
- ACE Music V1 Flash (ComfyUI 0.49): giấy phép thương mại + chất lượng nhạc nền 30–60s so thư viện có sẵn.
- Ý tưởng auto_edit (chỉ đề xuất): trước khi nâng Remotion 5, rà package bị bỏ (light-leaks, starburst, whisper-web, media-parser, webcodecs, enable-scss), `getVideoMetadata()`, `loadFont()` không khai weights.
- Chụp màn hình 1 bài đăng thật/nền tảng để kiểm hộp an toàn chung mới + vị trí nhãn AI (cần người dùng).
- Instagram "Captured with a camera": khi mở cho app camera khác — có ích cho video quay thật của dự án (unbox) không.
- Veo 4 (tin đồn 11/12) và Meta Muse Video 2 (1 nguồn, 16/12): chờ trang chính thức.
- CLAUDE.md vẫn ghi "Phiên học tự động hằng ngày" — phiên học không sửa CLAUDE.md; nhờ người dùng đổi thành "hằng tuần (thứ 7)".
