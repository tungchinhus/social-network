---
name: auto-edit-pipeline
description: Pipeline dựng tự động của dự án trên máy local có GPU — faster-whisper, ffmpeg NVENC, Remotion, phân tích cảnh, cắt khoảng lặng, làm mờ riêng tư, render. Dùng khi chạy/sửa script trong auto_edit/, tự động hoá dựng, tối ưu render GPU.
---

# Auto-Edit Pipeline (local GPU)

## Trạng thái
- version: 1.5 · last_updated: 2026-12-06 · confidence: trung bình (thông số YouTube, loudnorm 2-pass, phiên bản công cụ: cao; chọn model ASR tiếng Việt: thấp–trung bình, chưa đo trên audio dự án)

## Phần cứng mục tiêu
- Laptop (dựng, Whisper, ffmpeg, Remotion): NVIDIA RTX 4050 Laptop 6GB VRAM, 32GB RAM, Windows; Python 3.10; Node cho Remotion 4.x.
- Máy host GPU 24GB (từ 2026-12-06): ComfyUI sinh ảnh/video/upscale, **người dùng tự bật khi GPU rảnh** (`tools/start_host_comfyui.ps1`); script gửi job từ laptop qua `tools/comfy_client.py` (`--host` > `COMFY_HOST` > `tools/comfy_host.txt`). Không chạy Whisper trên host cùng lúc với ComfyUI.

## Luồng chuẩn
```
input/*.mp4
 → analyze.py        (scene/keyframe, độ mờ, năng lượng âm thanh → work/analysis/)
 → transcribe        (faster-whisper large-v3, word timestamps)
 → cut.py            (bỏ khoảng lặng/lỗi, chọn đoạn hook → timeline_proposal.json)
 → privacy.py        (làm mờ mặt/biển số/thông tin nhạy cảm nếu cần)
 → make_captions.py  (captions.json / .srt / .ass)
 → make_music.py     (nhạc + SFX + ducking + loudnorm)
 → remotion render   (Captions, Footage, EndCards…)
 → output/
```

## Thực hành tốt
- **Idempotent & cache:** mỗi bước ghi output vào `work/` kèm hash nguồn (`source.sha256`); bỏ qua nếu đã có.
- **Phiên bản (kiểm 06/12/2026):** faster-whisper mới nhất vẫn **1.2.1** (31/10/2025) — chưa có bản 2026; cần cuBLAS CUDA 12 + cuDNN 9 (ctranslate2 mới chỉ hỗ trợ CUDA 12/cuDNN 9; máy còn cuDNN 8 thì ghim `ctranslate2==4.4.0`). Giải mã audio bằng PyAV, không cần ffmpeg cho bước này. (nguồn: pypi.org/project/faster-whisper, 12/2026 — tin cậy: cao)
- **Whisper trên 6GB:** `compute_type="int8_float16"`, `beam_size=5`, `vad_filter=True`; gặp OOM → `int8` hoặc model `medium`. Chi tiết chọn model/VRAM: mục "Nhận dạng giọng nói" bên dưới.
- **Encode GPU:** `h264_nvenc`/`hevc_nvenc` `-preset p5 -cq 19–21`; giải mã `-hwaccel cuda`. Chỉ dùng preset `p1–p7` + `-tune hq` và `-rc vbr`/`constqp`: FFmpeg 9.0 (08/2026) đã **xoá các tuỳ chọn NVENC cũ** (kiểu `-preset slow/hq`, `-rc vbr_hq`) và bỏ hỗ trợ SDK < 11.1 → script cũ dùng tên cũ sẽ lỗi khi nâng ffmpeg. Các lệnh trong bộ kỹ năng đã đúng cú pháp mới. (nguồn: phoronix.com 08/2026 — tin cậy: trung bình–cao)
- **Remotion:** render `--concurrency` 2–4 trên laptop; giữ media trong `public/media`, tránh đường dẫn tuyệt đối Windows.
- **Không render lại toàn bộ** khi chỉ sửa caption: tách lớp caption overlay nếu cần.
- Proxy 540p để thử nhanh; render cuối mới full res.

## Thông số xuất bản YouTube (theo trang hỗ trợ chính thức của YouTube)
- Container MP4, H.264 High Profile, quét liên tục (progressive), 2 B-frame liên tiếp, closed GOP dài bằng nửa frame rate, CABAC, chroma 4:2:0, VBR. (nguồn: support.google.com/youtube/answer/1722171 — tin cậy: cao)
- **Giữ frame rate gốc lúc quay/sinh**, không resample. Các mức phổ biến: 24/25/30/48/50/60.
- Bitrate SDR khuyến nghị (fps chuẩn / fps cao): 1080p 8 / 12 Mbps; 1440p 16 / 24; 4K 35–45 / 53–68 Mbps. Âm thanh stereo 384 kbps AAC-LC, 48kHz. Đây là mức tối thiểu tham khảo; upload cao hơn sẽ giảm artifact khi YouTube nén lại. (Trang hỗ trợ có nhiều phiên bản số liệu khác nhau — kiểm lại định kỳ.)
```bash
# 1080p24 cho YouTube: GOP = 12 (nửa fps), 2 B-frame, closed GOP
ffmpeg -i master.mov -c:v h264_nvenc -profile:v high -preset p6 -rc vbr -cq 18 -b:v 16M -maxrate 24M \
  -g 12 -bf 2 -flags +cgop -pix_fmt yuv420p -c:a aac -b:a 384k -ar 48000 -movflags +faststart yt_1080p24.mp4
```

## Nhận dạng giọng nói (ASR) — cập nhật 11/2026
- **VRAM tham chiếu** (bảng benchmark faster-whisper, large-v2, RTX 3070 Ti, audio 13 phút, beam 5): fp16 ≈ 4.5GB / 63s; **int8 ≈ 2.9GB / 59s** (gần như không chậm hơn); chế độ batched `batch_size=8` nhanh ~3.7× nhưng tốn thêm ~1.5GB (int8 batched ≈ 4.5GB). → Trên 6GB: int8/int8_float16 + `BatchedInferencePipeline(batch_size=4–8)` cho file dài; ngoài VRAM của ComfyUI (đừng chạy song song). (nguồn: github.com/SYSTRAN/faster-whisper README, đọc 11/2026 — tin cậy: cao)
- **large-v3-turbo:** large-v3 cắt decoder 32 → 4 lớp (809M so với 1.55B tham số), nhanh hơn nhiều, OpenAI ghi nhận chất lượng giảm nhẹ; độ chính xác không đều giữa các ngôn ngữ. Dùng cho **bản nháp/xem trước**; bản caption cuối tiếng Việt vẫn chạy large-v3 cho đến khi A/B trên audio dự án. faster-whisper nạp trực tiếp: `WhisperModel("turbo", ...)`. (nguồn: huggingface.co/openai/whisper-large-v3-turbo — tin cậy: cao về kiến trúc, thấp về mức suy giảm với tiếng Việt)
- **Tiếng Việt chuyên biệt — PhoWhisper (VinAI):** fine-tune từ Whisper large-v2 trên ~844 giờ tiếng Việt (có trộn nhiễu); WER công bố: VIVOS 4.67, CommonVoice-vi 8.14, VLSP2020 T1 13.75 (large). Bài báo **không so trực tiếp với Whisper gốc** → phải tự A/B. Có bản CTranslate2 cộng đồng (`kiendt/PhoWhisper-large-ct2`) chạy được bằng faster-whisper; kiểm lại license gốc BSD-3 và độ chính xác sau convert. Bản turbo fine-tune đa ngữ (EraX-WoW-Turbo, MIT) chưa có WER tiếng Việt công bố — tin cậy thấp. (nguồn: arxiv.org/abs/2406.02555 03/2024, huggingface.co — tin cậy: trung bình)
- **Word timestamps:** `transcribe(..., word_timestamps=True)` → `segment.words[i].start/end/word`; cần căn chữ chính xác hơn cho karaoke thì dùng WhisperX (forced alignment). Giữ ngưỡng lệch caption ≤ 80ms ở bước QC.
- **FFmpeg 8.x có filter `whisper`** (dùng whisper.cpp, cần build `--enable-whisper`; bản Windows BtbN `win64-gpl` có sẵn). Tuỳ chọn chính: `model` (file ggml), `language`, `queue` (mặc định 3s; 10–30s chính xác hơn), `use_gpu`, `vad_model` (Silero), `format=srt|json|text`, `destination`. **Chỉ ra mốc theo câu (segment), không có mốc từng từ** → hợp làm SRT nháp/QC nhanh, không thay faster-whisper cho caption từng chữ. Model `.en` chèn thẻ kiểu [MUSIC]; large-v3 đa ngữ thì không. (nguồn: rendi.dev 11/2025, tài liệu filter FFmpeg 8.1 — tin cậy: cao)
```bash
# kiểm tra build có filter whisper không (PowerShell: ffmpeg -filters | findstr whisper)
ffmpeg -hide_banner -filters | grep whisper
# SRT nháp từ ffmpeg (model ggml của whisper.cpp)
ffmpeg -i in.mp4 -vn -af "whisper=model=ggml-large-v3-turbo.bin:language=vi:queue=20:format=srt:destination=draft.srt" -f null -
```

## Loudness 2-pass (chuẩn hoá cuối, tuyến tính)
- 1 lượt `loudnorm` là chế độ động (nén theo thời gian) → dễ làm "bơm" âm lượng. Đúng cách: **lượt 1 đo** (`print_format=json`), **lượt 2 áp** các giá trị đo `measured_I/TP/LRA/thresh` + `offset` với `linear=true` (1 mức gain cố định). Mục tiêu theo `sound-design-music`: -14 LUFS, TP ≤ -1 dBTP. (nguồn: dev.to 2026, tài liệu FFmpeg — tin cậy: cao)
- `loudnorm` nội bộ upsample lên 192kHz → **luôn thêm `-ar 48000`** ở lượt 2. Nếu LRA nguồn lớn hơn LRA mục tiêu, ffmpeg có thể quay về chế độ động — xem `normalization_type` trong JSON đầu ra lượt 2; đặt LRA rộng (ví dụ 11–20) cho phim/kể chuyện.
```bash
ffmpeg -hide_banner -i mix.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null - 2> pass1.log
# lấy input_i, input_tp, input_lra, input_thresh, target_offset từ khối JSON cuối pass1.log
ffmpeg -i mix.wav -af "loudnorm=I=-14:TP=-1:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true:print_format=summary" -ar 48000 mix_norm.wav
```

## Tin công cụ (cập nhật 12/2026)
- **Remotion 4.0.4xx:** v4.0.464 (06/2026) thêm `@remotion/effects` với 50+ hiệu ứng pixel (blur, glow, chromatic aberration, halftone…) keyframe được trong Studio — có thể làm grain/halation/glow ngay trong Remotion thay vì thêm 1 lượt ffmpeg. 11/2026: Studio tương tác đầy đủ (chọn, kéo, trim, crop) và Agent Skills (Claude Code dùng được) là cách làm video mặc định. Media Parser ngừng từ 02/2026 → chuyển sang Mediabunny. License: miễn phí cho cá nhân/công ty ≤ 3 người (dự án này thuộc diện này); tin "Remotion 5.0 bắt buộc telemetry" chưa xác minh. (nguồn: remotion.dev/blog 11/2026, remotion.dev/pricing, alphasignal.ai 06/2026 — tin cậy: cao/ trung bình)
- **CapCut World London (26/11/2026):** CapCut công bố >85 công cụ AI; EditPilot (sửa bằng câu lệnh), plugin ChatGPT, thử nghiệm "agentic editing"; thử nghiệm công cụ kiểm tra nội dung có tạo bằng AI của CapCut/Dreamina/Pippit/Hypic không, bên cạnh nhãn AI, C2PA và watermark ẩn → clip AI dựng/sinh trong CapCut nên coi như sẽ bị nhận diện, cứ khai báo AI khi đăng. (nguồn: capcut.com/newsroom 11/2026 — tin cậy: cao). Tin "CapCut dùng Seedance 2.5 làm model video mặc định" chỉ từ blog bên thứ 3 — tin cậy thấp.
- **CapCut plugin ChatGPT/Codex chạy thật từ 30/11/2026 (chỉ Mỹ):** dựng nháp + caption nhiều ngôn ngữ qua chat, kết nối bằng MCP, nút mở project trong CapCut để sửa tay. Ở VN chưa dùng được; pipeline Remotion của dự án vẫn là đường chính. (nguồn: shiftdelete.net 12/2026 — tin cậy: trung bình)
- **Premiere 27.0 (10/11/2026, Adobe MAX):** AI Assistant panel (beta), Generate Music / Sound Effects / Soundscape, Separate Crosstalk (tách người nói chồng tiếng ra stem riêng), Color Mode hết beta + HSL Masking, Generative Extend cho transition; Generative Remove vẫn beta. Không có tính năng caption mới (caption một từ đã có từ 26.3). (nguồn: typoanim.com 11/2026 — tin cậy: trung bình, chưa đọc release note Adobe)
- **Remotion captions:** dự án đang ở 4.0.547 → dùng được `breakOnSilenceAfterMilliseconds` (4.0.514) và `pageBreakAfter` (4.0.517) của `createTikTokStyleCaptions`; chi tiết ở captions-subtitles 1.1. (nguồn: remotion.dev/docs — tin cậy: cao)

- **FFmpeg (12/2026):** bản ổn định mới nhất **9.1 "Gauss" (20/11/2026)**; nhánh 8.0/8.1/9.0 vẫn được vá (8.0.4, 8.1.4, 9.0.3 cuối 11/2026). 9.0: `transpose_cuda`, backend DNN ONNX Runtime có GPU, `v360_vulkan`. 9.1: filter **`fruc_vulkan`** — nội suy khung (frame rate up-conversion) tăng tốc bằng NVIDIA Optical Flow — ứng viên thay RIFE cho clip AI 16→24/30 fps ngay trong ffmpeg, **chưa thử**: cần build có Vulkan, GPU hỗ trợ Optical Flow (RTX 20 trở lên — tin cậy thấp, chưa có tài liệu); so với RIFE trên 1 clip 5s trước khi dùng. 9.1 còn cải thiện mạnh encoder AAC gốc (chưa có số đo). Không thấy thay đổi filter `whisper`/`loudnorm` trong tin phát hành. (nguồn: ffmpeg.org/download, phoronix.com 11/2026 — tin cậy: cao về phiên bản, trung bình về tính năng)
- **Remotion:** không có bài blog mới sau 11/11/2026; dự án giữ 4.0.547.

## Kiểm tra chất lượng tự động
- Loudness (`ebur128`) đạt mục tiêu; không clip.
- Không đoạn đen/đứng hình > 1s (`blackdetect`, `freezedetect`).
- Caption lệch ≤ 80ms; không tràn vùng an toàn.

```bash
ffmpeg -i out.mp4 -vf "blackdetect=d=0.5,freezedetect=n=0.003:d=1" -af ebur128 -f null - 2>&1 | tail -40
```

## Áp dụng vào dự án này
- Thư mục: `auto_edit/scripts/`, `auto_edit/remotion/src/`, model tại `auto_edit/models/faster-whisper-large-v3`.
- Mỗi video một thư mục `projects/<ngày>_<tên>/` (input, data, scripts, work, output). Video mới: `python tools/new_project.py "Tên"`; code Remotion riêng đặt ở `auto_edit/remotion/src/videos/<tên>/`, media ở `public/media/<tên>/`, rồi khai báo composition trong `Root.tsx`.
- Khi học được kỹ thuật dựng mới ở kỹ năng khác → ghi "đề xuất triển khai" vào `skills_lab/research_queue.md` mục "Ý tưởng cho auto_edit"; không tự sửa code trong phiên học.
- Đề xuất triển khai (11/2026, chưa sửa code): thêm `--asr-model {large-v3,turbo,phowhisper}` vào bước transcribe để A/B; loudnorm 2-pass ở cuối make_music.py (đã có trong research_queue).

## CHANGELOG
- 1.5 (2026-12-06): tổng kết tuần CN — faster-whisper 1.2.1 vẫn mới nhất + yêu cầu CUDA/cuDNN; FFmpeg 9.0/9.1 (xoá tuỳ chọn NVENC cũ, `fruc_vulkan` nội suy khung bằng NVIDIA Optical Flow, AAC mới). Rà mâu thuẫn: không thấy lệch số LUFS/ASR giữa các kỹ năng; AAC 384k (bản YouTube) vs 320k (shortform-vertical) không mâu thuẫn thực chất. Lý do: lịch CN + research_queue.
- 1.4 (2026-12-06): phần cứng 2 máy — laptop 6GB dựng/ASR, host 24GB cho ComfyUI (người dùng tự chạy); thêm comfy_client. Lý do: yêu cầu người dùng.
- 1.3 (2026-12-02): tin công cụ 12/2026 (CapCut plugin ChatGPT live, Premiere 27.0, API captions Remotion). Lý do: mục tin mới của phiên học.
- 1.2 (2026-11-29): thêm mục ASR (VRAM int8/batched, large-v3-turbo, PhoWhisper, word timestamps, filter whisper của FFmpeg 8), loudnorm 2-pass có lệnh mẫu, tin công cụ Remotion/CapCut 11/2026. Lý do: phiên tổng kết CN.
- 1.1 (2026-11-27): thông số xuất YouTube chính thức, lệnh QC.
