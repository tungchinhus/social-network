---
name: sound-design-music
description: Âm thanh cho video — loudness theo nền tảng, mix thoại/nhạc/SFX, ducking, SFX nhấn cắt, chọn nhạc theo cảm xúc, lồng tiếng AI tiếng Việt. Dùng khi mix audio, chọn nhạc, thêm SFX, chuẩn hoá âm lượng.
---

# Sound Design & Music

## Trạng thái
- version: 1.3 · last_updated: 2026-12-09 · confidence: trung bình

## Nguyên tắc
- Âm thanh tệ làm người xem rời đi nhanh hơn hình tệ. Âm lượng chênh lệch giữa clip khiến người xem chỉnh volume rồi lướt đi → **chuẩn hoá loudness**. (nguồn: opus.pro 06/2026)
- **Thoại là vua:** nhạc nền thấp hơn thoại ~15–20 dB khi có lời; tự động ducking.
- **SFX nhấn mọi cú cắt quan trọng:** whoosh khi chuyển, pop khi text xuất hiện, impact/bass hit ở hook và cao trào, riser trước reveal.
- **Khoảng lặng có chủ đích** (cắt nhạc 0.5–1s ngay trước cú twist) là pattern interrupt mạnh.

## Thông số loudness (tham khảo, kiểm chứng định kỳ)
| Nền tảng | Integrated | True peak |
|---|---|---|
| YouTube (cả Shorts) | ≈ -14 LUFS (quan sát, YouTube không công bố; chỉ **giảm** file to, không tăng file nhỏ) | ≤ -1 dBTP |
| TikTok / Reels / Facebook | không có mục tiêu chính thức; ước tính ~-14 LUFS; Meta dùng xHE-AAC với loudness thích ứng theo bối cảnh phát | ≤ -1 dBTP |
| Phim/cinematic master | -16 đến -23 LUFS tuỳ nơi phát | ≤ -1/-2 dBTP |

(nguồn: forasoft.com, 06/2026, kiểm lại phần mạng xã hội 05/11/2026 — tin cậy: trung bình; không nền tảng nào công bố số đo cho TikTok/Reels)
- **Quy tắc dự án:** master mọi bản 9:16 và 16:9 ở **-14 LUFS / -1 dBTP**, LRA ≤ 11. Không đẩy lên -12 hay to hơn: YouTube sẽ hạ xuống và chỉ còn lại méo do limiter; trên TikTok/Reels chưa có bằng chứng to hơn = tốt hơn. Giữ thoại rõ quan trọng hơn mức tuyệt đối.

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

## Lồng tiếng AI tiếng Việt (3 quy tắc sắt)
1. **Khóa cứng 1 mã giọng (Voice ID) duy nhất cho cả kênh:** ghi vào `CHANNEL_SPEC.md` và giữ xuyên suốt mọi chương/tập. Tuyệt đối không để đoạn đầu một giọng, đoạn sau nhảy sang giọng khác.
2. **Chèn thẻ lấy hơi & ngắt nghỉ tự nhiên ở đầu câu chuyện:** viết kịch bản thoại theo nhịp nói thật, câu ngắn; đánh dấu cảm xúc từng câu, sinh nhiều take và chọn take tự nhiên nhất.
3. **Cấm dùng bộ lọc ép tốc độ (`atempo=1.1` / `1.15`):** kéo tăng tốc bằng FFmpeg làm bẹp âm sắc tự nhiên, nghe đều đều như tổng đài tự động. Muốn đọc nhanh hơn thì chỉnh nhịp từ bước viết câu ngắn hoặc thông số tốc độ gốc của voice model trước khi xuất file thô.
- Bản quyền: chỉ dùng nhạc/SFX có giấy phép (thư viện CapCut, YouTube Audio Library, nhạc tự sinh có quyền thương mại).

## Áp dụng vào dự án này
- `auto_edit/scripts/make_music.py`, `05_audio_and_voice/` → thêm bước loudnorm 2-pass ở cuối; xuất stem riêng (voice/sfx/music) trong `work/` của video.

## Câu hỏi mở
- Mức loudness thực tế các kênh Shorts lớn đang xuất (đo thử bằng mẫu công khai). (12/2026: chưa có số đo công khai; đã chốt -14 LUFS theo hành vi chuẩn hoá của YouTube)

## CHANGELOG
- 1.3 (2026-12-09): bổ sung 3 quy tắc sắt cho giọng kể AI (khóa cứng 1 Voice ID toàn kênh, thẻ lấy hơi đầu câu, cấm bộ lọc ép tốc độ làm bẹp âm sắc).
- 1.2 (2026-12-04): sửa bảng loudness — bỏ dải "-14 đến -12 LUFS cho TikTok/Reels/Shorts" (không có nguồn), thay bằng: YouTube/Shorts ≈ -14 quan sát được, TikTok/Meta không có mục tiêu chính thức; thêm quy tắc master -14/-1. Lý do: phiên T6, câu hỏi mở về loudness Shorts.
- 1.1 (2026-11-27): thêm dialogue editing chuẩn hậu kỳ.
