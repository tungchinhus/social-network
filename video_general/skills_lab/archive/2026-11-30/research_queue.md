# 🔎 Research Queue

Thêm câu hỏi bất kỳ lúc nào. Đánh dấu `[ưu tiên]` để phiên học sau làm trước. Gạch `~~…~~` khi xong (ghi ngày).

## Đang chờ
- [ưu tiên] Đo credit Akool thực tế cho 1 clip 5s 720p với Seedance 2.5 / Veo 3.1 / Kling 4.0 (cần người dùng chạy thử, ghi vào model_matrix.md).
- Kling 4.0: có audio gốc không, developer API đã mở chưa.
- Kiểm chứng Sora 2 API ngừng 24/09/2026 bằng trang OpenAI.
- Model open mới hơn Wan 2.2 / LTX-2.3 (Wan 2.5+, HunyuanVideo mới) có chạy được 6GB không.
- Mức loudness thực tế các kênh Shorts lớn đang xuất.
- Kiểu caption và hook đang hiệu quả với khán giả Việt Nam (quan sát kênh VN lớn).
- Retention 3s chính thức / khuyến nghị creative mới nhất của YouTube Shorts, TikTok, Reels.
- Mẫu cắt (cutting patterns) theo niche: phim AI kể chuyện, giáo dục, review.
- Xu hướng thumbnail & look màu của các kênh phim AI nổi bật cuối 2026 (11/2026: chưa có nguồn dữ liệu về look — cần quan sát trực tiếp kênh).
- Xem trực tiếp *The Well* / *A Face Only A Mother Could Love* (Runway gallery) để phân tích nhịp dựng + look màu.
- Kiểm chứng tác động gamma 2.2 vs 2.4 khi xuất cho YouTube trên điện thoại bằng bản thử trong dự án.
- Quy định gắn nhãn AI: đọc trang chính thức TikTok/YouTube/Meta để chốt phạm vi organic (nguồn thứ cấp đang lệch nhau).

- Đối chiếu quy trình ai-footage-realism (nguồn chính là invideo) với nguồn độc lập: colorist/VFX artist, Netflix, Blackmagic.
- Upscaler + nội suy khung local tốt nhất cho 6GB VRAM (Real-ESRGAN, SeedVR, RIFE, FILM).
- A/B ASR tiếng Việt trên audio thoại dự án: large-v3 vs large-v3-turbo vs PhoWhisper-large-ct2 (WER tự chấm trên 2–3 phút, thời gian, VRAM; ghi vào learning_log). (11/2026)
- Phiên bản faster-whisper mới nhất + ngày (GitHub releases bị chặn khi đọc; thử pypi.org).
- Kiểm tra bản ffmpeg trên máy có filter whisper không; nếu không, có nên dùng bản BtbN win64-gpl.
- Remotion @remotion/effects: thử grain/halation trong Remotion so với lượt ffmpeg (chất lượng, thời gian render trên laptop).

## Ý tưởng cho auto_edit (chỉ đề xuất, không tự sửa code)
- realism_pass.py: chuỗi upscale → grade → blur nhẹ → grain cho 04_raw_generations/.
- J/L-cut tự động trong Remotion (audio vào trước video 8–15 frame ở chỗ chuyển cảnh).
- Preset xuất YouTube (GOP nửa fps, 2 B-frame, closed GOP) trong build.py.
- Reframe 16:9 → 9:16 tự động bằng tracking chủ thể.
- Bước QC tự động: blackdetect/freezedetect/ebur128 trước khi xuất.
- Loudnorm 2-pass ở cuối make_music.py (lệnh mẫu đã có trong auto-edit-pipeline 1.2, nhớ `-ar 48000`).
- Tham số `--asr-model` trong bước transcribe để A/B large-v3 / turbo / PhoWhisper.

## Đã xong
- ~~Rà soát mâu thuẫn tuần 1~~ (2026-11-29: sửa lệnh ffmpeg ai-footage-realism; sửa version trong SKILL_INDEX)
- ~~Phân tích cấu trúc phim ngắn AI đạt giải (phần kịch bản)~~ (2026-11-28 — phần nhịp dựng còn mở ở trên)
- ~~Giá, thời lượng, reference Seedance 2.5 vs Kling 4.0 vs Veo~~ (2026-11-28, trừ credit Akool)
- ~~Model video local cho 6GB VRAM: Wan 2.2 5B GGUF, LTX-2 distilled GGUF~~ (2026-11-28, chưa đo thực tế)
- ~~Quy định gắn nhãn AI YouTube/TikTok/Meta (bản tóm tắt)~~ (2026-11-28)
