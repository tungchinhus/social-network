---
name: sound-design-music
description: Âm thanh cho video — loudness theo nền tảng, mix thoại/nhạc/SFX, ducking, SFX nhấn cắt, chọn nhạc theo cảm xúc, lồng tiếng AI tiếng Việt. Dùng khi mix audio, chọn nhạc, thêm SFX, chuẩn hoá âm lượng.
---

# Sound Design & Music

## Trạng thái
- version: 1.1 · last_updated: 2026-11-27 · confidence: trung bình

## Nguyên tắc
- Âm thanh tệ làm người xem rời đi nhanh hơn hình tệ. Âm lượng chênh lệch giữa clip khiến người xem chỉnh volume rồi lướt đi → **chuẩn hoá loudness**. (nguồn: opus.pro 06/2026)
- **Thoại là vua:** nhạc nền thấp hơn thoại ~15–20 dB khi có lời; tự động ducking.
- **SFX nhấn mọi cú cắt quan trọng:** whoosh khi chuyển, pop khi text xuất hiện, impact/bass hit ở hook và cao trào, riser trước reveal.
- **Khoảng lặng có chủ đích** (cắt nhạc 0.5–1s ngay trước cú twist) là pattern interrupt mạnh.

## Thông số loudness (tham khảo, kiểm chứng định kỳ)
| Nền tảng | Integrated | True peak |
|---|---|---|
| YouTube | ≈ -14 LUFS | ≤ -1 dBTP |
| TikTok / Reels / Shorts | -14 đến -12 LUFS (nhiều creator để to hơn) | ≤ -1 dBTP |
| Phim/cinematic master | -16 đến -23 LUFS tuỳ nơi phát | ≤ -1/-2 dBTP |

```bash
# Chuẩn hoá 2 pass bằng loudnorm
ffmpeg -i in.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
ffmpeg -i in.wav -af loudnorm=I=-14:TP=-1:LRA=11:measured_I=...:measured_TP=...:measured_LRA=...:measured_thresh=... out.wav
# Ducking nhạc theo thoại
ffmpeg -i voice.wav -i music.wav -filter_complex "[1][0]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[m];[0][m]amix=inputs=2:weights=1 0.6" mix.wav
```

## Bố cục lớp âm thanh
1. Thoại / voice-over (EQ: high-pass 80Hz, de-ess, compressor nhẹ)
2. SFX (đồng bộ frame với hình)
3. Ambience (gió, sóng, phòng) — làm cảnh AI "thật" hơn
4. Nhạc nền (đổi bài/đổi đoạn theo hồi kịch)

## Dialogue editing chuẩn hậu kỳ (bổ sung 2026-11-27)
- **Room tone giữ bản dựng liền mạch:** mọi không gian đều có "nền âm". Khi cắt thoại tạo ra khoảng trống mà để im lặng tuyệt đối, khán giả nghe thấy ngay cú cắt. Lấp bằng room tone, trải suốt cả video. (nguồn: frame.io workflow guide, vfs.edu, nhtraining.syr.edu — tin cậy: cao)
- Room tone "sạch" là chỉ có tiếng nền, không có tiếng còi xe, sột soạt hay hơi thở. Cần một đoạn đủ dài, vì lặp một mẩu vài frame sẽ nghe ra là lặp. (nguồn: frame.io)
- Thứ tự: chọn take → cắt ở chỗ ngừng nghỉ, crossfade ngắn → lấp room tone → khớp mức bằng clip gain rồi mới tới automation → EQ/de-ess → xuất stem riêng thoại/nhạc/hiệu ứng. (nguồn: pixflow.net — tin cậy: trung bình)
- Phóng to tới mức sample khi cắt để tránh tiếng click/pop. (nguồn: fiveable)
- Mix thoại xong rồi mới thêm nhạc. Nhạc hỗ trợ chứ không tranh với thoại. (nguồn: nhtraining.syr.edu)
- Clip AI và giọng AI thường "khô" → thêm room tone/ambience cùng không gian với hình (xem `ai-footage-realism`).

## Lồng tiếng AI tiếng Việt
- Viết kịch bản thoại theo nhịp nói thật, câu ngắn; đánh dấu cảm xúc từng câu.
- Sinh nhiều take, chọn take tự nhiên nhất; thêm hơi thở/khoảng nghỉ nếu giọng quá liền.
- Bản quyền: chỉ dùng nhạc/SFX có giấy phép (thư viện CapCut, YouTube Audio Library, nhạc tự sinh có quyền thương mại).

## Áp dụng vào dự án này
- `auto_edit/scripts/make_music.py`, `05_audio_and_voice/` → thêm bước loudnorm 2-pass ở cuối; xuất stem riêng (voice/sfx/music) trong `work/` của video.

## Câu hỏi mở
- Mức loudness thực tế các kênh Shorts lớn đang xuất (đo thử bằng mẫu công khai).
