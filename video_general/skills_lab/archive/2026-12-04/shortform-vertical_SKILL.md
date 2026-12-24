---
name: shortform-vertical
description: Sản xuất video dọc 9:16 cho TikTok, YouTube Shorts, Reels — cấu trúc kịch bản, thời lượng, loop, luật nền tảng (Shorts 3 phút, nhạc, nội dung gốc), đo lường, reframe từ 16:9, thông số xuất. Dùng khi làm video ngắn, đăng video ngắn hoặc cắt clip ngắn từ video dài.
---

# Short-form Vertical (TikTok / Shorts / Reels)

## Trạng thái
- version: 1.1 · last_updated: 2026-11-30 · confidence: trung bình

## Cấu trúc kịch bản chuẩn
```
[0–3s]   HOOK — dừng cuộn (xem hook-engineering)
[3–8s]   NGỮ CẢNH — tình huống/vấn đề, vì sao đáng quan tâm
[8–40s]  GIÁ TRỊ — giao đúng lời hứa, mỗi 2–4s một thông tin/hình mới
         CAO TRÀO — khoảnh khắc đáng nhớ nhất, đặt gần cuối
[cuối]   PAYOFF + LOOP / CTA — câu cuối nối liền câu đầu, hoặc 1 hành động rõ (lưu, bình luận, theo dõi)
```
(nguồn: dev.to templates 2026; amis.misa.vn 11/2026 — mẫu Việt Nam 5 phần: hook, bối cảnh/vấn đề, nội dung chính, cao trào, CTA — tin cậy: trung bình; hai bên đều là blog công cụ)

Tiểu phẩm hài: dùng beat sheet sketch trong story-structure-scripting.

## Nguyên tắc
- **Trình bày giá trị trong 3s đầu** (khuyến nghị creative của TikTok for Business). (nguồn: teleprompter.com 06/2026)
- **Loop:** khung cuối khớp khung đầu (hình hoặc câu nói) → tăng lượt xem lại.
- **Thời lượng:** viết đủ ý rồi cắt tối đa; nội dung kể chuyện/AI film thường 30–90s; mẹo/fact 15–35s.
- **Text-on-screen + phụ đề** luôn có; giữ trong vùng an toàn (xem captions-subtitles).
- **Một ý một video,** nói đúng 1 thông điệp. Video ngắn ôm nhiều ý → retention giảm.

## Luật nền tảng cần biết trước khi viết
**YouTube Shorts** (nguồn: support.google.com/youtube/answer/15424877, đọc 11/2026 — tin cậy: cao)
- Video vuông hoặc dọc ≤ 3 phút, tải lên từ 15/10/2024 → tính là Shorts. Muốn không thành Shorts → dùng khung ngang (vd. 16:9).
- Shorts **> 1 phút** dính bất kỳ claim bản quyền đang hiệu lực → bị chặn toàn cầu, không đề xuất, không kiếm tiền (claim gỡ hoặc khiếu nại được; kênh không bị phạt).
- Trong Short 3 phút, đa số bài nhạc dùng được tối đa 90s, một số chỉ 60s hoặc 30s; nhạc royalty-free từ Audio Library không bị Content ID claim.
- → Mặc định giữ ≤ 60s; làm dài hơn thì chỉ dùng nhạc tự làm hoặc Audio Library.

**Instagram** (nguồn: creators.instagram.com, 30/04/2026 — tin cậy: cao)
- Tài khoản đăng chủ yếu nội dung không gốc (reels, ảnh, carousel) không được đưa vào đề xuất; người đã follow vẫn thấy.
- Gốc = tự làm hoàn toàn, hoặc chỉnh nội dung người khác có giá trị thật (thông tin, bối cảnh, góc nhìn mới, vd. chữ trên hình thêm ngữ cảnh). **Chỉ thêm viền, watermark, phụ đề hoặc ghi nguồn thì không tính.**
- Phục hồi khi phần đáng kể bài đăng trong 30 ngày gần nhất là gốc (không công bố ngưỡng). Vẫn phải tự xin phép chủ nội dung.
- Muốn thử ý mới: dùng **trial Reels**. (nguồn: socialmediatoday.com, 24/09/2026, dẫn Adam Mosseri — tin cậy: trung bình)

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
- YouTube Studio → Analytics → Content → chip Shorts: xem **"How many chose to view"** (% chọn xem so với vuốt qua). So video **cùng định dạng**, học cả video tốt lẫn kém, không lấy video viral làm chuẩn. (nguồn: support.google.com/youtube/answer/12942217 — tin cậy: cao)
- Từ 31/03/2025, "views" của Shorts đếm mỗi lần phát/phát lại, không cần thời lượng tối thiểu; chỉ số cũ là **"engaged views"** (Advanced mode, dùng xét kiếm tiền) → đánh giá video bằng engaged views. (nguồn: support.google.com thread 333869549, mới đọc qua tóm tắt tìm kiếm — tin cậy: trung bình)

## Áp dụng vào dự án này
- `projects/2026-11-27_emnhi/scripts/track_emnhi.py` + `projects/2026-11-26_unbox-nuoc-hoa/work/cut_B.layout.json` đã có hướng tracking → mở rộng thành reframe tự động cho mọi clip 16:9.
- Hai video đang chờ duyệt (33s và 40s) đều dưới 60s.
- Trước khi đăng video dựng từ clip có sẵn: xác nhận ai quay, có quyền đăng và người trong hình đồng ý; bong thoại thêm ngữ cảnh có thể tính là chỉnh sửa đáng kể trên Instagram, phụ đề đơn thuần thì không.
- Phim AI: render bản 9:16 riêng từ prompt (khai báo aspect ratio 9:16 ngay khi sinh) thay vì crop.

## CHANGELOG
- 1.1 (2026-11-30): thêm luật Shorts 3 phút + nhạc/claim, luật nội dung gốc Instagram, trial Reels, chỉ số đo Shorts chính thức, phần cao trào + CTA trong cấu trúc. Lý do: phiên học theo yêu cầu người dùng.
- 1.0 (2026-11-27): bản đầu.
