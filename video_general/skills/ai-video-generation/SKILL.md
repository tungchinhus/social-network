---
name: ai-video-generation
description: Tạo video bằng model AI (Seedance, Kling, Veo, Runway, Wan, LTX) — chọn model theo shot, giữ nhất quán nhân vật, cấu trúc prompt điện ảnh, chạy local qua ComfyUI trên máy host GPU 24GB (dự phòng laptop 6GB). Dùng khi viết prompt video AI, chọn model, xử lý lỗi nhất quán/flicker.
---

# AI Video Generation

## Trạng thái
- version: 2.0 · last_updated: 2026-12-19 · confidence: trung bình (lĩnh vực thay đổi hằng tuần — ưu tiên cập nhật; giá phần lớn từ nhà bán lại/bảng giá niêm yết, kiểm lại trước khi mua gói)

## Bức tranh model (cuối 2026 — kiểm chứng lại mỗi tuần)
- **Không có model thắng mọi shot — chọn model theo từng shot.** Seedance mạnh về nhân vật nhất quán qua reference-to-video, Veo mạnh về thoại photoreal có âm thanh đồng bộ, Kling mạnh về chuyển động và multi-shot trong một lần sinh. (nguồn: invideo.io 07/2026)
- Kling 4.0 ra mắt 15/10/2026: tối đa 30s một lần sinh (3.0 là 15s), tối đa 10 keyframe, Omni Reference tới 15 ảnh/video/nhân vật, 720p/1080p lúc ra mắt (10-bit HDR, nối dài 2 phút: "sắp có"). Wikipedia (đọc 12/2026) ghi bản đầy đủ phát hành toàn cầu 10/2026 với 4K gốc 10-bit HDR và **âm thanh stereo 2 kênh gốc**; chưa thấy nguồn chính thức về API/giá 4K. (nguồn: kie.ai 10/2026, tech-insider.org, en.wikipedia.org/wiki/Kling_AI 12/2026 — tin cậy: trung bình)
- Seedance 2.5 (công bố ~07/2026): 4–30s/lượt, 480p/720p/1080p (không 4K), 24fps, nhiều tỉ lệ khung kể cả 9:16 và 21:9; reference tới 30 ảnh + 10 video + 10 audio (video ref 2–30s, tổng ≤30s); **âm thanh gốc bật mặc định** (thoại + nhạc + SFX, mono). Có trên Runway, Higgsfield, LTX Studio, Akool, Dreamina/CapCut. (nguồn: seedance25api.com 09/2026, mitte.ai 10/2026 — tin cậy: trung bình)
  - Cập nhật: changelog Magic Hour ghi thêm **4K cho text-to-video Seedance 2.5 từ 19/11/2026** trên nền tảng của họ — mâu thuẫn "không 4K" ở trên; chưa thấy trang ByteDance xác nhận, có thể là bước upscale của nền tảng. (nguồn: magichour.ai 11/2026 — tin cậy: thấp)
- Seedance 2.5 Flash (12/11/2026): rẻ/nhanh hơn, chỉ 480p/720p, ref tới 10 ảnh + 5 video + 5 audio — hợp để thử take nháp. (nguồn: kie.ai 11/2026 — tin cậy: thấp)
- Veo 3.1: tối đa 8s/lượt, audio gốc; có 3 bậc Standard / Fast / Lite (Lite từ 31/03/2026: 4/6/8s, 720p/1080p, 16:9 và 9:16, giá < 50% Fast). Akool báo endpoint *Preview* Veo 3.1 trên Gemini API đã tắt 22/10/2026 → dùng bản GA. (nguồn: blog.google 03/2026, invideo.io 08/2026, akool.com 10/2026 — tin cậy: trung bình)
  - **Google Flow ngừng Veo 3.1 Fast, Veo 3.1 Quality và Omni Flash 1.1 ngày 05/12/2026**; Veo Extend đã ngừng 05/11. Trong Flow chỉ còn Veo 3.1 Lite và Omni Flash 1.2 → project Flow cũ đang dùng Fast/Quality phải chuyển model. (nguồn: support.google.com/flow/answer/16526234, đọc 12/2026 — tin cậy: cao)
  - Gemini API: từ 03/12/2026 lệnh gọi `gemini-omni-1.1-flash` tự chuyển sang 1.2. Vertex AI vẫn liệt kê `veo-3.1-generate-001` và `veo-3.1-fast-generate-001`, ngừng "không sớm hơn 04/05/2027" → muốn Veo 3.1 Standard/Fast qua API thì dùng Vertex hoặc nhà cung cấp trung gian. (nguồn: kenerateai.com tổng hợp từ trang Google, 11/2026; magichour.ai — tin cậy: trung bình)
- Sora: OpenAI công bố ngừng 24/03/2026; app đóng 26/04/2026; API dự kiến tắt 24/09/2026 (Wikipedia dẫn trang OpenAI Help Center) → bỏ Sora khỏi pipeline. (nguồn: invideo.io 10/2026, en.wikipedia.org/wiki/Sora 12/2026 — tin cậy: trung bình)
- **Tin mới 11/2026** (nguồn: nocode.mba release tracker, cập nhật 30/11/2026 — tin cậy: thấp–trung bình, chờ trang chính thức):
  - Gemini Omni 1.2 Flash (Google, 05/11): tối đa 15s, chỉ 720p, ~0.07 $/s, sửa bằng hội thoại nhiều lượt — rẻ ngang Veo 3.1 Lite, hợp làm nháp.
  - MAGI-2 (Sand AI, 24/11): tối đa 30s 1080p 25fps có cả hình và tiếng, reference + điều khiển timeline + sửa video. Trọng số bản flagship **vẫn chưa mở** (kiểm 29/11/2026); bản mở duy nhất là **MAGI-2 Preview** (08/2026, 114B MoE / ~6B hoạt động, ~307 GB, Apache 2.0, clip cố định 10s, cần cụm GPU Hopper) → không chạy được trên host 24GB; dùng qua partner node ComfyUI (~0,11 $/s). (nguồn: huggingface.co/sand-ai/MAGI-2-preview, poyo.ai 29/11/2026, creativeainews.com 12/2026 — tin cậy: trung bình–cao)
  - Runway Praxis-1 (11/11, 27B, Apache 2.0) và PAN 2 là *world model* (dự đoán cảnh/hành động), không phải công cụ làm phim — bỏ qua.
- **Tin mới 01–12/12/2026** (đối chiếu docs.comfy.org/changelog + trang nhà phát triển):
  - **FLUX 3.1 Video** (Black Forest Labs, 09–10/12): reference-to-video gộp tới **8 reference** (ảnh, clip, audio) trong 1 lệnh, prompt gán vai cho từng ref (nhân vật, bối cảnh, chuyển động, nhạc); 5–20s, **luôn có audio đồng bộ**; #1 hai bảng reference-to-video của Design Arena (09/12); partner node ComfyUI v0.48.2. Ứng viên cho shot cần giữ nhân vật/sản phẩm — so với Seedance 2.5 khi có giá. Giá niêm yết: fast T2V/I2V 0,10 $/s (HD) · 0,20 (FHD) · 0,26 (QHD) · 0,39 (UHD); quality 0,12–0,41; reference/edit 0,11–0,44; giảm 50% tới 23/12, 25% tới 06/01/2027. (nguồn: bfl.ai/blog/flux-3-1-video, docs.bfl.ai/release-notes 12/2026 — tin cậy: cao)
  - **Seed Audio 1.5** (ByteDance, 30/11): video → âm thanh (thoại, nhạc, ambience, SFX khớp hình), lồng tiếng 30+ ngôn ngữ giữ giọng gốc, **tách track** (giọng/SFX/ambience, theo nhân vật), tối đa 6 phút/lần, tới 6 audio ref; có trên Dreamina và partner node ComfyUI v0.47.0. Hợp để dựng lớp âm thanh cho clip AI câm — vẫn mix/loudnorm theo sound-design-music; ByteDance tự nhận track tách còn rò tiếng. (nguồn: seed.bytedance.com blog 30/11/2026, technode.com 01/12 — tin cậy: cao về tính năng)
  - **pi-H3 1.5** (02/12): adapter chưng cất 2/4 bước cho **MiniMax H3** image-to-video — giữ ảnh gốc suốt clip, bớt nhấp nháy; cần prompt chi tiết theo định dạng H3 (prompt ngắn còn tệ hơn 1.0); chỉ có nhánh FL2VA (chưa có Ref2VA). File ComfyUI: `pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors` (hoặc 4step) trong `models/loras/` + `minimax_h3_fl2va_pruned_int8_convrot.safetensors`; node ComfyUI-piFlow; bản Kijai `Kijai/MiniMax-H3_comfy`. Tác giả đo trên **RTX 3090 24GB** (2 bước DWD, INT8, CUDA 13): 5s 864×480 ≈ 15s, 5s 1344×768 ≈ 35s, 10s 1344×768 ≈ 81s. Dùng Spark-Attn; Sol-Attn INT8 làm giảm chất lượng. → **ứng viên nháp I2V nhanh cho host 24GB** (cùng cỡ VRAM) — chưa đo trên host. (nguồn: comfyui-wiki.com/news 02/12/2026, aiwiki.ai/wiki/pi_h3 — tin cậy: trung bình–cao)
  - **ComfyUI v0.47.0 → v0.48.2** (01–10/12), partner node mới: Seed Audio 1.5 (0.47.0); OmniHuman 2.0 lip-sync 4–300s audio + Viggle Video Remix (0.47.1); LTX Video Compositing (0.47.2); LTX Video Shot Edit — sửa shot từ 1–10 ảnh vẽ, tới 241 khung 1080p (0.47.3); Wan HappyWan ref/I2V/edit/extend + Viggle Remake (0.47.4); MiniMax H3 context windows cho shot dài (0.48.0); FLUX 3.1 Video (0.48.2). Model mở: FastPAN2 (world model), BiRefNet v2 (tách nền). Runway Gen3a bị gỡ. Kling 4.0 4K/HDR và MAGI-2 có partner node từ khoảng v0.46.x–0.47 (changelog chính thức ghi MAGI-2 ở v0.46.4 ngày 28/11; creativeainews xếp vào v0.47). (nguồn: docs.comfy.org/changelog — cao)
  - **Kling 4.0 4K/HDR qua API:** giá nhà bán lại ~0,44–0,55 $/s (4K), ~0,50–0,59 $/s (4K HDR) — gấp 2–4 lần 1080p; chưa có giá chính thức Kuaishou → chỉ render 4K cho take đã duyệt. (nguồn: json2video.com 29/11/2026, unifically.com 12/2026 — tin cậy: thấp–trung bình)
  - **HappyWan** (Alibaba, ra 07–08/12): **45s một lần sinh** (dài nhất hiện nay), tối đa 1080p (không 4K), có audio, tới **70 reference** (50 ảnh, 10 video, 10 audio); fal.ai ~0,10 $/s 720p có tiếng, nháp 480p 0,05 $/s (giảm 50% tới 14/12); có trên Higgsfield, Qianwen ("HappyWan Prime"), partner node ComfyUI v0.47.4; chưa thấy trọng số mở. → ứng viên cho shot dài 1 take/cảnh thoại liền mạch, so với Seedance 2.5 (30s) trước khi dùng. (nguồn: pctechmag.com 12/2026 dẫn trang fal.ai, aliteq.com 11/12, yomimono.id 11/12 — tin cậy: trung bình)
  - ~~Tin đồn Seedance 2.6 (45s, 70 ref) / Kling 4.5~~ → cả hai đã ra (khối 13–19/12 bên dưới); con số 45s/70 ref gán cho Seedance 2.6 **không đúng** theo trang Dreamina (30s, 50 ref). Seedance 3.0: Volcano Engine nhắc "đầu 2027", chưa có ngày.
  - Agnes Video 3.0 Preview tự công bố #1 bảng Artificial Analysis text-to-video (Elo 1.178, 09/12): tới 15s 1080p có tiếng, API 0,08 $/s, bản đầy đủ "sắp có"; trọng số mở không nói — thông cáo trả phí, chỉ theo dõi. (nguồn: PRNewswire qua finance.yahoo.com 11/12 — tin cậy: thấp)
- **Tin mới 13–19/12/2026:**
  - **Kling 4.5 Preview** (Kuaishou, 14/12): **3–45s một lần sinh** (chỉnh từng giây), T2V + I2V (khung đầu/cuối), prompt tới 16.000 token (mô tả cả chuỗi shot), audio stereo có thoại khớp môi + nhạc + SFX, thêm 18 ngôn ngữ (phần chữ không nêu tiếng Việt). **Draft Mode 480p** rẻ → chọn bản nháp rồi render 1080p từ `draft_id` (giữ 14 ngày; nháp và bản cuối tính tiền riêng). Mở cho thuê bao toàn cầu; API chỉ cho doanh nghiệp chọn lọc; chưa có giá chính thức (Creaa: 10 credit/s 480p, 30 credit/s 1080p). Partner node ComfyUI cùng ngày (Text/Image to Video + Draft to Final; template cần ComfyUI 0.48.3/0.49.0); Runway thêm 15/12. (nguồn: kling.ai/blog 14/12/2026, comfyui-wiki.com/news 14/12, technode.com 15/12 — tin cậy: cao)
  - **Seedance 2.6 + 2.6 Flash** (ByteDance/Volcano Engine, công bố 16/12 tại FORCE): mạnh hơn ở sửa video, nối dài, giữ reference, chuyển động ổn định. Trang Dreamina: 4–30s/lần, tới 50 ref (30 ảnh, 10 video, 10 audio), 10-bit, 4K cho tài khoản đủ điều kiện, nháp 480p. Bảng giá BytePlus ModelArk (clip 5s 16:9, không video input): Flagship ~0,24 $/s 720p · ~0,60 1080p · ~0,97 **4K gốc**; Flash ~0,16 720p · ~0,40 1080p (không 480p/4K). Ngày 16–17/12 API **chưa gọi được**; một nguồn nói đã mở trên BytePlus/Dreamina 18/12 với giá khác → kiểm lại trước khi dùng. CapCut báo sẽ có đầu tiên trên CapCut. (nguồn: pandaily.com 16/12, orcarouter.ai 12/2026, yottalabs.ai 16/12, wavespeed.ai 16/12 — tin cậy: cao về công bố, trung bình về thông số/giá)
  - **ComfyUI v0.48.3 → v0.49.0** (tag 14/12, phát hành 15/12): partner node Kling 4.5; model nhạc mở **ACE Music V1 Flash**; node Seamless Tiling; video input cho Qwen 3.x; sparse attention chạy được trên GPU dòng 16/20. Không có model video/upscale/nội suy mở mới. Bản 16/12 chỉ sửa lỗi. (Một nguồn không thấy 0.48.1/0.48.2 — nhưng template Kling 4.5 đòi 0.48.3, nên nhánh 0.48.x có thật.) (nguồn: github.com/comfy-org/ComfyUI releases, comfyui-wiki.com 12/2026 — tin cậy: cao)
  - **HappyWan:** fal gắn tên "Wan 4.0"; giá API Trung Quốc từ 0,3 tệ/s; vẫn không mở trọng số. (nguồn: alizila.com, technode.com 08/12/2026 — cao)
  - Không thấy Veo 4 (tin đồn 11/12 chưa xác nhận), Runway/Luma/Pika/MiniMax model mới; LTX-2.5 vẫn là bản LTX mới nhất. Meta "Muse Video 2" (16/12) chỉ có 1 nguồn — thấp, theo dõi. Không có model video mở mới vừa 24GB trong tuần.
- **Wan3.0** (Alibaba, 07/08/2026): tối đa 30s/clip (Wan2.7 là 15s), nhận đồng thời chữ + ảnh + video + audio, cả PDF/PowerPoint/trang web làm đầu vào; reference cho nhân vật, đạo cụ, giọng, bố cục, phong cách; có giọng nói đa ngôn ngữ. Đang beta trên Alibaba Cloud Model Studio / Qwen Cloud; thông cáo không nói tới trọng số mở → coi là **chỉ cloud**, bản tải về mới nhất cho local vẫn Wan 2.2. (nguồn: alibabacloud.com 08/2026 — tin cậy: cao cho thông số, trung bình cho "không mở trọng số")
- **MiniMax H3** (31/07/2026): bản host 15s, 2K, audio stereo gốc; trọng số bản base mở 03/08, còn các tầng Context-IR và Regenerate-2K thì không. Chưa thấy số VRAM. (nguồn: magichour.ai 11/2026 — tin cậy: thấp–trung bình)
- Local/open: Wan (Alibaba), LTX-Video/LTX-2.x (Lightricks) — chạy được trên GPU tầm trung với bản lượng tử hoá. LTX-2.5 (11/08/2026) có bản Fast và Pro tới 4K, trọng số nằm trong repo LTX-2 chính thức. (nguồn: magichour.ai 11/2026 — tin cậy: thấp–trung bình)
- **Workflow > model:** generate → so sánh → tái sử dụng → lặp. (nguồn: dev.to 2026)

## Bảng giá & giới hạn cloud (11/2026 — USD/giây đầu ra, giá niêm yết API, chưa gồm thuế)
| Model | Dài tối đa/lượt | 720p | 1080p | Audio gốc | Reference |
|---|---|---|---|---|---|
| Seedance 2.5 (API) | 30s | ~0.27 | ~0.46 | có, kèm giá | 30 ảnh/10 video/10 audio |
| Seedance 2.5 (gói tháng, Higgsfield/OpenArt…) | 30s | ~0.24–0.49 hiệu dụng | — | có | như trên |
| Kling 4.0 (API) | 30s | ~0.16 | ~0.24 | có (stereo, theo Wikipedia) | 15 (Omni), 10 keyframe |
| Kling 4.0 (app) | 30s | 10 credit/s | 15 credit/s | — | — |
| Veo 3.1 Standard (Vertex; Flow ngừng 05/12) | 8s | 0.40 | 0.40 | có | ảnh khung đầu/cuối |
| Veo 3.1 Fast (Vertex; Flow ngừng 05/12) | 8s | 0.10 | 0.12 | có | 〃 |
| Veo 3.1 Lite | 8s | 0.05 | 0.08 | có | 〃 |
| Seedance 2.6 (BytePlus, niêm yết 16/12; xác nhận API đã mở chưa) | 30s (Dreamina) | ~0.24 | ~0.60 (4K ~0.97) | có | 30 ảnh/10 video/10 audio (Dreamina) |
| Seedance 2.6 Flash | 30s | ~0.16 | ~0.40 | ? | ? |
| Kling 4.5 Preview (thuê bao; API doanh nghiệp) | 45s | nháp 480p | chưa có giá chính thức | có (stereo) | khung đầu/cuối |
| FLUX 3.1 Video fast (bfl.ai) | 20s | 0.10 (HD) | 0.20 | có | 8 ref |
(nguồn: seedance25api.com 09/2026, mitte.ai 10/2026, glbgpt.com 11/2026, kie.ai 10/2026, invideo.io 08/2026 — tin cậy: trung bình; fal tính Veo 3.1 riêng: 0.20/s không audio, 0.40/s có audio)
- **Mẹo tiết kiệm Seedance:** ảnh và audio reference miễn phí; video reference bị tính tiền theo độ dài (tối thiểu ~5/3 thời lượng đầu ra) → khoá nhân vật bằng **ảnh**, chỉ dùng video ref khi cần chép chuyển động.
- **Akool tính bằng credit riêng**, không quy đổi trực tiếp từ giá API → trước khi render loạt, sinh 1 clip 5s 720p rồi ghi số credit bị trừ vào `skills_lab/model_matrix.md`.
- **Chiến lược render theo chi phí:** nháp chuyển động bằng Veo 3.1 Lite / Seedance Flash / Wan local (≤0.08 $/s) → chỉ take đã duyệt mới chạy Seedance 2.5 1080p hoặc Kling 4.0 1080p. Một phim 60s hero 1080p bằng Seedance ≈ 28 $ nếu không phải sinh lại; dự trù ×3 cho số take hỏng.
- Shot dài một hơi (>8s, thoại liền, camera chạy) → Seedance 2.5 hoặc Kling 4.0 (30s). Shot ngắn có thoại photoreal ≤8s → Veo 3.1.

## Pipeline chuẩn (6 giai đoạn của dự án + bổ sung)
1. Ý tưởng → 2. Blueprint (logline, thời lượng, aspect, tone, 3 hồi) → 3. Storyboard keyframe → 4. Master reference sheet → 5. Turnaround nhân vật/đạo cụ → 6. Prompt điện ảnh & render → 7. Hậu kỳ.
- **Sinh ảnh khung trước (image-first):** khoá nhân vật/bối cảnh bằng ảnh tĩnh rồi mới image-to-video → nhất quán hơn text-to-video thuần.
- **Thử ở 720p trước,** chỉ render độ phân giải cao cho take đã duyệt. (nguồn: higgsfield.ai)

## Công thức prompt shot (5 thành tố)
```
[Shot & chuyển động máy] + [Chủ thể @tag + hành động] + [Bối cảnh & ánh sáng] + [Động lực/vật lý] + [Continuity & look]
```
Ví dụ: `Low-angle tracking shot, @man_char grips the wheel as the boat banks hard left, limestone karsts in rolling fog, overcast teal light, spray and white foam trailing, maintain identical outfit and boat design, cinematic 35mm, subtle film grain`
- Một shot = một hành động chính. Nhiều hành động → tách shot.
- Ghi rõ ống kính/khẩu độ (24mm wide, 85mm close-up, shallow depth of field) để model hiểu bố cục.
- Negative/tránh: chữ trong hình, tay biến dạng, đổi trang phục.

## Nhất quán nhân vật
- Reference sheet đa góc (chính diện, 45°, nghiêng, toàn thân) nền trơn.
- Dùng cùng tag & mô tả nguyên văn cho mỗi nhân vật trong mọi prompt (copy từ `02_characters_and_assets/reference_sheet.md`).
- Local: IPAdapter / PuLID / LoRA nhân vật trong ComfyUI.
- Nối shot: dùng khung cuối của shot trước làm khung đầu shot sau (first/last frame).

## Chạy trên máy host GPU 24GB (chính, từ 2026-12-06)
- **Phần cứng host:** RTX PRO 4000 Blackwell (24GB GDDR7 ECC, 672 GB/s, 145W, Tensor Core thế hệ 5 có FP4) + 96GB RAM. Cần driver R570+ và PyTorch cu128+. Đủ RAM cho LTX-2 fp8, không cần page file. Băng thông và công suất thấp hơn RTX 3090 → coi các số đo trên 3090 bên dưới là cận dưới; ước tính chậm hơn 1,5–2 lần (suy luận, chưa đo). (nguồn: nvidia.com 12/2026 — tin cậy: cao cho thông số card)
- Cài: `tools/setup_host_24gb.ps1` (ComfyUI portable + Manager, GGUF, KJNodes, VideoHelperSuite, LTXVideo, SeedVR2; model qua `setup_models.py --profile host24`). Bật khi GPU rảnh: `tools/start_host_comfyui.ps1` (kiểm tra nvidia-smi, `--listen` cho LAN). Laptop gửi job qua `tools/comfy_client.py`. Hướng dẫn: `HOST_24GB_SETUP.md`.
- **Wan 2.2 14B (T2V/I2V A14B):** dùng bản `*_14B_fp8_scaled` (~14.3GB mỗi file high/low-noise, nạp lần lượt), text encoder `umt5_xxl_fp8_e4m3fn_scaled`, **VAE `wan_2.1_vae`** (VAE 2.2 chỉ cho 5B), LoRA `wan2.2_*_lightx2v_4steps_*` high/low (Comfy-Org repack). Docs ComfyUI gợi ý ~720p khi đủ VRAM; điểm xuất phát 1280×720, 81 khung. (nguồn: docs.comfy.org, huggingface.co Comfy-Org 12/2026 — tin cậy: cao cho tên file, thấp cho thông số — cần đo)
- **LTX-2 19B distilled fp8** (27.1GB) + Gemma 3 12B fp8 (13.2GB) + spatial upscaler x2: một người dùng đo trên RTX 3090 24GB — 720p 121 khung ~96s, 1080p (1920×1088, 2 pass: nửa độ phân giải 8 bước → upscale → 3 bước) ~198s khi đã nạp; VRAM đỉnh 23.3GB, RAM ~45GB (RAM < 64GB → page file ≥32GB). Distilled cần CFG 1.0 + euler_ancestral (CFG 4 làm méo màu); audio sinh ra kém → làm tiếng riêng. NVIDIA khuyên chạy thử 1280×720, bản cuối 1920×1088, ≤121 khung để bám khung cuối. (nguồn: codeshrew.github.io 02/2026 — tin cậy: trung bình, 1 người đo; nvidia.com 03/2026 — cao)
- Model 33B: **Pika H3 Flex** / bộ H3 đầy đủ vẫn quá lớn (bộ base ~210GB, thử trên H100 80GB) → dùng API. **Ngoại lệ: MiniMax H3 FL2VA pruned int8 / ConvRot** (file 19,5–21,9 GiB theo tài liệu tích hợp của MiniMax 11/2026) — vừa 24GB chỉ khi **offload text encoder (NVFP4) sang RAM** và RAM ≥ 64GB (host 96GB đạt); một bài đo không offload thấy đỉnh ~31,7GB VRAM → luôn bật offload. Đây là đường chạy pi-H3 1.5 ở trên. (nguồn: github.com/MiniMax-AI/awesome-minimax-h3-integration 11/2026, openclawdc.com 12/2026, medium.com 08/2026 — tin cậy: trung bình, chưa đo trên host)

## Chạy local trên RTX 4050 6GB + 32GB RAM (laptop — dự phòng khi host bận)
- Ưu tiên bản GGUF/FP8, độ phân giải 480–720p, 2–5s mỗi lượt, rồi upscale + nội suy khung (RIFE/FILM).
- Bật `--lowvram` / offload CPU; đóng ứng dụng khác dùng GPU.
- Ghi seed + workflow JSON cho mỗi take đạt để tái tạo.

## Lỗi thường gặp → cách xử lý
| Lỗi | Xử lý |
|---|---|
| Mặt đổi giữa các cảnh | image-first + reference cố định, giảm độ dài shot |
| Flicker/morph | shot ngắn hơn, chuyển động máy đơn giản, grain + deflicker hậu kỳ |
| Chuyển động "trôi" | chỉ định rõ động từ vật lý và hướng máy |
| Lệch màu giữa model | khớp màu (color-grading-look) |

## Kiến trúc khuyến nghị: hybrid cloud + GPU local (cập nhật 2026-11-27)
Mục tiêu là hình sống động và thật nhất với RTX 4050 6GB + 32GB RAM.
| Khâu | Chạy ở đâu | Công cụ |
|---|---|---|
| Kịch bản, shot list, prompt | Claude | skills story/hook/pro-editing |
| Ảnh khung (keyframe) photoreal, nhân vật | **Host 24GB** | RealVisXL/SDXL (1344×768, batch 4) hoặc Flux, IPAdapter/PuLID giữ mặt |
| Shot chính có người (hero) | **Cloud** | Seedance 2.5 (gần footage thật nhất, nhất quán reference), Veo 3.1 (photoreal + âm thanh), Kling 4.0 (chuyển động, ổn định); cảnh liền 30–45s: thử Kling 4.5 Preview (nháp 480p rẻ) / HappyWan / Seedance 2.6 (12/2026) |
| B-roll, cảnh nền, shot phụ có chuyển động | **Host 24GB** | Wan 2.2 I2V-A14B fp8 + LoRA lightx2v 4 bước, 1280×720, 81 khung; LTX-2 19B distilled fp8 khi cần âm nền |
| Upscale, nội suy fps, realism pass | **Host 24GB** (laptop: realism pass ffmpeg) | SeedVR2 7B/3B fp16, RIFE, tools/realism_test.py |
| Thoại, phụ đề, nhạc/SFX, dựng, render | **Local** | TTS, faster-whisper, ffmpeg NVENC, Remotion |
- Lý do: host 24GB chạy được Wan 14B 720p và LTX-2 fp8 nhưng chi tiết người vẫn kém model cloud hàng đầu → trả tiền cloud cho shot hero có người; mọi thứ khác chạy trên host khi GPU rảnh (người dùng tự bật — không tự lên lịch). Laptop 6GB chỉ dùng khi host bận.
- (2026-12-06) Đã có máy host 24GB — cấu hình ở mục "Chạy trên máy host GPU 24GB"; nâng tiếp: GPU 32GB+ hoặc thuê GPU theo giờ cho model 33B (MiniMax H3, Pika H3 Flex).
- LTX-2.x: bản đầy đủ cần VRAM lớn (khoảng 16–32GB trở lên). **Ngoại lệ (11/2026):** bản LTX-2 *distilled* GGUF Q4 + text encoder Gemma 3 12B GGUF (Q2–Q4) + ComfyUI-GGUF + KJNodes có người dùng chạy được trên RTX 3050 6GB (RAM 44GB) ở 1280×736, clip 10s, dưới ~15 phút; tác giả workflow khuyên 832×480 hoặc 960×544 cho card 6–8GB, RAM ≥32GB và page file lớn. LTX-2 có **audio đồng bộ gốc** — lựa chọn local duy nhất có tiếng. Bản mới nhất đã biết: **LTX-2.5 (08/2026)** — sinh 10s trong <7s (trên phần cứng của hãng), multishot gốc, có checkpoint để fine-tune, hướng world model; nguồn gọi là open weights nhưng chưa có số VRAM/bản GGUF. LTX-2.3 (03/2026) kèm LTX Desktop chạy local. (nguồn: huggingface.co Kijai/LTXV2_comfy thảo luận 02/2026, wikipedia LTX-2 — tin cậy: thấp, báo cáo cộng đồng)
- Wan 2.2: TI2V-5B là bản duy nhất ComfyUI chính thức nói vừa ~8GB nhờ offload → trên 6GB dùng GGUF (QuantStack/bullerwins, nạp bằng city96/ComfyUI-GGUF) + LoRA lightx2v 4-step; 14B (T2V/I2V A14B, 2 file high/low-noise) chỉ thử khi chấp nhận offload rất chậm. (nguồn: docs.comfy.org, dev.to 11/2026 — tin cậy: trung bình)
- **Model open 33B mới (11/2026) — không hợp 6GB:** MiniMax H3 base (trọng số 08/2026) chỉ ra **768p** (tối đa 1792×768); 2K là module H3-Regenerate-2K trong API — hết mâu thuẫn 768p vs 2K. Giấy phép loại trừ Mỹ/Anh/EU/Hàn (phải xin phép), cấm distill, dùng thương mại phải ghi tên model; Việt Nam không nằm trong danh sách loại trừ. (nguồn: deeplearning.ai The Batch 08/2026 — tin cậy: cao). **Pika H3 Flex** (05/11/2026) là adapter mở trên nền H3: 33B, 5–15s, 24fps, 480p/768p (1080p–4K chỉ qua API Pika), audio stereo 32kHz, 6 bước lấy mẫu, có workflow ComfyUI + LoRA BF16; chỉ thử trên H100 80GB, bộ base ~210GB đĩa. **Pika Enact** (19/11, research preview) cho đạo diễn diễn viên/máy quay theo thời gian thực. (nguồn: huggingface.co Pika-Labs 12/2026, thursdai.news 11/2026 — tin cậy: cao/trung bình) → với RTX 4050 chỉ dùng qua cloud; local vẫn Wan 2.2 / LTX-2.
- **LTX-2.3 / LTX-2.5 cho ComfyUI (kiểm 06/12/2026):**
  - LTX-2.3 (03/2026, 22B): `ltx-2.3-22b-dev-fp8.safetensors` (T2V/I2V/audio→video) và `ltx-2.3-22b-distilled-fp8.safetensors` → `models/checkpoints/` (all-in-one: diffusion + TE + VAE); LoRA distilled 1.1 để chạy ít bước; text encoder `gemma_3_12B_it_fp4_mixed`; upscaler latent `ltx-2.3-spatial-upscaler-x2-1.1`. Template chính thức không ghi VRAM. (nguồn: docs.comfy.org LTX-2.3 — tin cậy: cao)
  - LTX-2.5 (08/2026, 22B, multishot, tới 50 fps, 4K qua upscale x2): repo gated, phải chấp nhận giấy phép trên HF. ComfyUI dùng bản **int8 convrot** (`ltx-2.5-22b-distilled-transformer-comfy-int8-convrot`, TE Gemma 4 12B int8); repo còn có `...distilled-transformer-nvfp4` — **NVFP4 hợp GPU Blackwell của host** (chưa có số đo). VAE video mặc định là diffusion decoder rất tốn VRAM, không offload được → OOM thì đổi sang `ltx-2.5-video-vae-conv-bf16` (nhanh/nhẹ, mặt và chữ mềm hơn). Prompt enhancer tuỳ chọn +~5GB, +1–2 phút. Kích thước chia hết 32, `num_frames % 8 == 1` (ví dụ 1920×1088, 121 khung, 24 fps). (nguồn: docs.comfy.org LTX-2.5, huggingface.co/Lightricks/LTX-2.5 — tin cậy: cao)
  - Giấy phép LTX-2.x Community: miễn phí thương mại khi doanh thu cả đơn vị < 10 triệu USD/năm → dự án này dùng được. (nguồn: HF model card — tin cậy: cao)
  - Trên host: thử LTX-2.5 distilled (int8 hoặc nvfp4) + VAE conv trước, so với LTX-2 19B fp8 hiện tại; giữ LTX-2 nếu 2.5 vượt 24GB khi decode.
- Thứ tự thử trên host 24GB: (1) ảnh khung RealVisXL; (2) Wan 2.2 I2V-A14B fp8 720p 5s cho B-roll từ ảnh khung; (3) LTX-2 fp8 cho cảnh cần âm nền/chuyển động dài; (4) SeedVR2 upscale. Laptop 6GB (dự phòng): Wan 2.2 TI2V-5B GGUF 480p, LTX-2 distilled GGUF 832×480. Ghi thời gian render + VRAM đỉnh vào `skills_lab/model_matrix.md`.

## Gắn nhãn AI khi đăng (11/2026)
- **YouTube:** bắt buộc chọn "Yes" mục AI trong Studio nếu cảnh/người trông như thật mà người xem có thể nhầm; không công khai nhiều lần → có thể bị gỡ hoặc rút khỏi YPP; YouTube nói nhãn không tự làm giảm reach/kiếm tiền. (nguồn: photoroom.com 11/2026 — tin cậy: trung bình)
  - Cập nhật 05/2026: nhãn hiện **đè trên video Shorts** và dưới player video dài; YouTube tự gắn nhãn khi phát hiện AI chân thực mà không khai; nhãn vĩnh viễn nếu làm bằng công cụ AI của YouTube hoặc file có C2PA báo AI tạo. (nguồn: blog.youtube 27/05/2026 — cao)
- **TikTok:** từ 11/2026 siết nhãn cho nội dung AI/chỉnh sửa đáng kể (cảnh sinh mới, đổi mặt, giọng tổng hợp, kịch bản hư cấu); chỉnh màu, khử nhiễu, filter thường không cần. Không tự gắn → TikTok tự gắn nhãn kém đẹp hơn. TikTok đọc C2PA + watermark ẩn, có công cụ kiểm tra AI công khai (kiểm nội dung có được làm/sửa bằng tính năng AI của chính TikTok không), cho người xem hạn chế nội dung AI trong For You, và **bắt đầu tung Likeness Detection toàn cầu 04/12/2026** (opt-in, creator đủ điều kiện tìm và báo clip AI dùng mặt/giọng mình) — newsroom.tiktok.com 04/12/2026, tin cậy cao (thay mốc 23/11 của nguồn thứ cấp). Hai nguồn lệch nhau về phạm vi → cứ phim AI là gắn nhãn. (nguồn: creatornewsdesk.com 11/2026, dataconomy.com 11/2026, photoroom.com 11/2026 — tin cậy: trung bình)
- **Meta (Instagram/Facebook, 02/12/2026):** bài organic có video/audio/**ảnh** AI chân thực phải tự gắn nhãn; thiếu nhãn → không được đề xuất cho người chưa follow, tái phạm → cả hồ sơ; nhãn tự nó không giảm phân phối; quảng cáo vẫn tự gắn "AI info" khi phát hiện. (nguồn: techcrunch.com 02/12/2026 — cao; photoroom.com 11/2026 — trung bình) Kèm theo: Instagram cảnh báo **trước khi đăng** nếu file mang tín hiệu AI (thêm nhãn hoặc xin xem xét lại), và có nhãn **"Captured with a camera"** cho ảnh/video xác minh được là quay bằng máy, chỉnh nhẹ (cắt, độ sáng) vẫn giữ — hiện chỉ áp cho camera trong app Instagram. Thông báo gốc: cập nhật 02/12/2026 trong bài about.fb.com về nhãn AI. (nguồn: about.fb.com, techcrunch.com 02/12/2026 — cao)
- Quy tắc dự án: mọi phim AI kể chuyện → bật nhãn AI trên cả 3 nền tảng; không dùng mặt/giọng người thật khi chưa có đồng ý.

## Áp dụng vào dự án này
- `03_prompts/canvas_prompts_seedance25.json` là nơi lưu prompt chuẩn; mỗi take tốt ghi thêm `model, seed, duration, resolution, notes`.
- Lưu bảng so sánh model theo loại shot tại `skills_lab/model_matrix.md` (tạo khi có dữ liệu thử nghiệm).

## Câu hỏi mở
- Số credit Akool thực tế cho Seedance 2.5 / Veo 3.1 / Kling 4.0 (đo bằng 1 clip 5s 720p).
- Kling 4.0: giá API khi bật audio stereo / 4K (audio gốc đã có theo Wikipedia 12/2026).
- Đo thực tế trên host 24GB (người dùng tự chạy khi GPU rảnh): Wan 2.2 I2V 14B fp8 720p 81 khung, LTX-2 fp8 720p/1080p, SeedVR2 7B — thời gian, VRAM đỉnh, RAM.
- Có model open mới hơn chạy được 6GB không? (12/2026: Wan3.0 chỉ cloud; MiniMax H3 base / Pika H3 Flex 33B quá lớn; LTX-2.5 có trọng số + bản GGUF cộng đồng agosh/LTX-2.5-Comfy-GGUF — chưa có số VRAM.)
- LTX-2.5 nvfp4 vs int8 vs LTX-2 fp8 trên host Blackwell: thời gian, VRAM đỉnh lúc decode.
- ~~Seedance có 4K thật?~~ (19/12/2026: Seedance 2.6 Flagship có 4K gốc trên bảng giá BytePlus ~0,97 $/s; 4K của 2.5 vẫn chỉ thấy ở nền tảng trung gian)
- pi-H3 1.5 trên host 24GB: INT8 ConvRot chạy được không, thời gian 5s 1344×768, so với Wan 2.2 I2V 14B + LoRA 4 bước.
- FLUX 3.1 Video: ~~giá/giây chính thức~~ (19/12: đã có — docs.bfl.ai); còn: có trên Akool/Dreamina chưa, giữ mặt nhân vật qua 8 ref có hơn Seedance 2.5/2.6 không.
- Kling 4.5 Preview: thoại tiếng Việt khớp môi được không; giá API chính thức; 1 cảnh 30–45s nháp 480p so HappyWan.
- Seedance 2.6: API mở ngày nào, giá chính thức, có trên Akool chưa (dự án dùng Akool Canvas/Seedance).

## CHANGELOG
- 2.0 (2026-12-19): tin mới 13–19/12 — Kling 4.5 Preview (45s, Draft 480p), Seedance 2.6/2.6 Flash (4K gốc, bảng giá BytePlus, tin đồn 45s/70 ref bị bác), ComfyUI 0.48.3–0.49.0 (Kling 4.5, ACE Music V1 Flash), giá FLUX 3.1 Video chính thức, HappyWan = "Wan 4.0" trên fal; thêm 4 dòng vào bảng giá; sửa mâu thuẫn "H3 33B quá lớn cho 24GB" với dòng pi-H3 (FL2VA int8 vừa 24GB khi offload TE); nhãn "Captured with a camera" + cảnh báo trước khi đăng của Instagram. Lý do: tin mới cả tuần + rà soát chéo.
- 1.9 (2026-12-12, phiên chạy tay): thêm HappyWan (45s, 70 ref, giá fal.ai), tin đồn Seedance 2.6/3.0, chi tiết Agnes Video 3.0; mốc Likeness Detection TikTok theo newsroom chính thức 04/12. Lý do: tin mới cả tuần.
- 1.8 (2026-12-12): tin mới tuần (FLUX 3.1 Video, Seed Audio 1.5, pi-H3 1.5 — ứng viên host 24GB, ComfyUI 0.47.0–0.48.2, giá Kling 4.0 4K); sửa dòng MAGI-2 (flagship chưa mở, Preview 114B không hợp host); nhãn AI Meta/YouTube theo nguồn chính thức 05 & 12/2026. Lý do: tin mới tuần + mục dồn từ phiên 07/12.
- 1.7 (2026-12-06): tin mới — tên file ComfyUI LTX-2.3 (fp8) và LTX-2.5 (int8 convrot, nvfp4 cho Blackwell, VAE diffusion vs conv), ràng buộc khung/kích thước, giấy phép < 10 triệu USD. Tracker 01–06/12/2026 không có model video mới. Lý do: research_queue mục LTX-2.3/2.5 cho host + tin mới phiên CN.
- 1.6 (2026-12-06): chuyển GPU local chính sang máy host 24GB (người dùng tự chạy khi GPU rảnh); thêm cấu hình Wan 2.2 14B fp8 + LoRA 4 bước + VAE 2.1, LTX-2 19B fp8 (số đo RTX 3090), cập nhật bảng kiến trúc; laptop 6GB thành dự phòng. Lý do: yêu cầu người dùng.
- 1.5 (2026-12-05): MiniMax H3 base chỉ 768p (2K là module API) + điều khoản giấy phép; thêm Pika H3 Flex (33B, open, không hợp 6GB) và Pika Enact. Lý do: mục tin mới phiên T7 + research_queue mâu thuẫn H3 768p/2K.
- 1.4 (2026-12-02): Google Flow ngừng Veo 3.1 Fast/Quality + Omni Flash 1.1 ngày 05/12 (trang trợ giúp Google, tin cậy cao); Vertex vẫn có Veo 3.1 tới ≥05/2027; thêm Wan3.0 (chỉ cloud), MiniMax H3, LTX-2.5 Fast/Pro; ghi chú Seedance 2.5 4K trên Magic Hour. Lý do: mục tin mới phiên T4 + research_queue kiểm chứng Wan 3.0/MiniMax H3.
- 1.3 (2026-12-01): mục tin mới 11/2026 (Gemini Omni 1.2 Flash, MAGI-2, world model không dùng), Kling 4.0 có audio stereo + 4K HDR, lịch ngừng Sora nâng tin cậy, LTX-2.5 là bản mới nhất. Lý do: mục "tin mới" phiên T3.
- 1.2 (2026-11-28): thêm bảng giá/giới hạn cloud 11/2026, chi tiết Seedance 2.5 (+Flash), Kling 4.0, Veo 3.1 3 bậc, Sora API ngừng; sửa nhận định "LTX-2 không hợp 6GB" (bản distilled GGUF chạy được, tin cậy thấp); thêm mục gắn nhãn AI. Lý do: research_queue [ưu tiên].
