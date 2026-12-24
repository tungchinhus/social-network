---
name: shortform-vertical
description: Sản xuất video dọc 9:16 cho TikTok, YouTube Shorts, Reels — cấu trúc kịch bản, thời lượng, loop, reframe từ 16:9, thông số xuất. Dùng khi làm video ngắn hoặc cắt clip ngắn từ video dài.
---

# Short-form Vertical (TikTok / Shorts / Reels)

## Trạng thái
- version: 1.0 · last_updated: 2026-11-27 · confidence: trung bình

## Cấu trúc kịch bản chuẩn
```
[0–3s]   HOOK — dừng cuộn (xem hook-engineering)
[3–8s]   NGỮ CẢNH — vì sao điều này quan trọng
[8–40s]  GIÁ TRỊ — giao đúng lời hứa, mỗi 2–4s một thông tin/hình mới
[cuối]   PAYOFF + LOOP — câu cuối nối liền câu đầu để xem lại
```
(nguồn: dev.to templates 2026 — tin cậy: trung bình)

## Nguyên tắc
- **Trình bày giá trị trong 3s đầu** (khuyến nghị creative của TikTok for Business). (nguồn: teleprompter.com 06/2026)
- **Loop:** khung cuối khớp khung đầu (hình hoặc câu nói) → tăng lượt xem lại.
- **Thời lượng:** viết đủ ý rồi cắt tối đa; nội dung kể chuyện/AI film thường 30–90s; mẹo/fact 15–35s.
- **Text-on-screen + phụ đề** luôn có; giữ trong vùng an toàn (xem captions-subtitles).
- **Một ý một video.** Video ngắn ôm nhiều ý → retention giảm.

## Reframe từ 16:9 sang 9:16
- Theo dõi chủ thể (face/subject tracking) và crop động; với cảnh rộng dùng bố cục "blur nền + khung giữa" hoặc chia đôi trên/dưới.
- Không crop cứng ở giữa nếu chủ thể ra khỏi khung.

## Thông số xuất
- 1080×1920, 30 fps (hoặc 24 cho cinematic, 60 cho game/thể thao), H.264 high, 12–20 Mbps, AAC 320 kbps 48kHz.
```bash
ffmpeg -i in.mp4 -c:v h264_nvenc -preset p5 -rc vbr -cq 19 -b:v 16M -maxrate 20M -pix_fmt yuv420p -c:a aac -b:a 320k -ar 48000 -movflags +faststart out_9x16.mp4
```

## Đo lường
- Theo dõi: tỉ lệ xem qua 3s, % xem hết, lượt xem lại, share/save. Thử 2–3 hook cho cùng nội dung.

## Áp dụng vào dự án này
- `projects/2026-11-27_emnhi/scripts/track_emnhi.py` + `projects/2026-11-26_unbox-nuoc-hoa/work/cut_B.layout.json` đã có hướng tracking → mở rộng thành reframe tự động cho mọi clip 16:9.
- Phim AI: render bản 9:16 riêng từ prompt (khai báo aspect ratio 9:16 ngay khi sinh) thay vì crop.
