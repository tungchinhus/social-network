---
name: captions-subtitles
description: Phụ đề và text-on-screen chuẩn kênh lớn — kiểu chữ karaoke/word-by-word, vùng an toàn 9:16/16:9, font tiếng Việt, xuất SRT/ASS, Remotion captions. Dùng khi tạo phụ đề, chọn font, đặt vị trí chữ.
---

# Captions & Subtitles

## Trạng thái
- version: 1.3 · last_updated: 2026-12-19 · confidence: trung bình (vùng an toàn Meta đã đọc trực tiếp Ads Guide; YouTube là số đo overlay của bên thứ ba; tốc độ đọc karaoke chưa có chuẩn; kiểu caption VN chưa có dữ liệu)

## Nguyên tắc
- Phần lớn người xem video ngắn bắt đầu với âm thanh tắt → phụ đề gần như bắt buộc cho Shorts/Reels/TikTok.
- **Phong cách Shorts phổ biến:** 1–4 từ mỗi lần, highlight từ đang nói (màu nhấn vàng/xanh lá), chữ đậm, viền/đổ bóng, nảy nhẹ (scale 100→110→100% trong 4–6 frame).
- **Tốc độ đọc caption karaoke (1–4 từ):** không nền tảng nào công bố chuẩn và chưa thấy nghiên cứu riêng cho kiểu này. Nghiên cứu eye-tracking phụ đề (thử 12/20/28 ký tự/giây) cho thấy hiểu bài giảm khi tốc độ tăng; người khiếm thính thích dòng 6–12 từ hơn từng từ một vì phải chia mắt giữa chữ và hình. → Quy tắc dự án (tin cậy thấp): caption karaoke chỉ cho lời thoại nhanh/giải trí; câu chứa số liệu, tên riêng, ý chính → hiện cả cụm 6–10 từ đủ lâu (≤ ~15 ký tự/giây). (nguồn: Applied Psycholinguistics 12/2021 Liao/Kruger + bản lặp lại Szarkowska 2024; par.nsf.gov 2021 — tin cậy: trung bình cho nghiên cứu, thấp khi áp sang short-form)
- **Video dài:** phụ đề tối đa 2 dòng, ≤ 42 ký tự/dòng, ưu tiên 1 dòng; tốc độ đọc ≤ 17 ký tự/giây (nội dung trẻ em ≤ 13); mỗi phụ đề hiện 0,83s–7s. Text nhấn mạnh (keyword pop-up) chỉ ở ý quan trọng. (nguồn: Netflix Vietnamese Timed Text Style Guide 12/2025 + General Requirements 10/2022 — tin cậy: cao)
- **Tiếng Việt:** dùng font hỗ trợ đầy đủ dấu: Montserrat, Be Vietnam Pro, Inter, Roboto, Lexend; kiểm tra dấu chồng (ặ, ổ, ữ) không bị cắt viền.

## Thông số
| | 9:16 (1080×1920) | 16:9 (1920×1080) |
|---|---|---|
| Cỡ chữ | 64–90 px | 42–56 px |
| Vị trí | tâm cụm chữ ở ~y 1000–1150 (52–60% chiều cao); mép dưới chữ không thấp hơn y ≈ 1250 | ~10% từ đáy, căn giữa |
| Vùng an toàn trên/dưới | trên ≥ 270px, dưới ≥ 670px (xem bảng nền tảng) | dùng overlay chính thức của Google |
| Vùng an toàn bên | trái ≥ 120px, **phải ≥ 180px** (cột nút like/share) | ≥ 96px |
| Viền | 6–10px đen hoặc đổ bóng 0 4 12 rgba(0,0,0,.6) | 3–5px |

### Vùng an toàn theo nền tảng (quy ra 1080×1920)
| Nền tảng | Trên | Dưới | Trái/phải | Nguồn |
|---|---|---|---|---|
| TikTok (template In-Feed chính thức) | 240px | 660px; caption 4 dòng + anchor: ~1014px | 120px; cột nút phải rộng 180px | manypixels.co đo từ template TikTok, 11/2026 — trung bình |
| Instagram/Facebook Reels (Stories: dưới 20%) | 14% ≈ 270px | Reels 35% ≈ 670px (Stories 20% ≈ 385px) | 6% ≈ 65px | facebook.com/business/ads-guide (Instagram Reels, đọc trực tiếp 12/2026) — cao cho quảng cáo; Meta không công bố số riêng cho bài organic |
| YouTube Shorts | 288px (15%) | 672px (35%) | trái 48px; phải 192px | đo từ overlay chính thức của Google (services.google.com universalsafezones-youtube.pdf) bởi adkit.so, 10/2026 — trung bình (Google không ghi số) |

- **Hộp an toàn chung cho cả 3 nền tảng (khuyến nghị dự án, từ 19/12/2026):** x 120–888, y 288–1248 — lấy cạnh chặt nhất của 3 nền tảng (trái TikTok 120, phải YouTube 192, trên YouTube 288, dưới YouTube 672). Chữ quan trọng (caption, text hook) nằm trong hộp này. Số liệu là của quảng cáo/overlay; bài đăng thường cũng có caption + nút tương tự nên dùng chung (suy luận, tin cậy trung bình).
- Video sẽ chạy quảng cáo / Spark Ads với caption dài → hạ mép dưới chữ lên y ≈ 900.
- **Nhãn AI đè lên video:** YouTube Shorts hiện nhãn nội dung AI dạng overlay ở **góc dưới trái** của video (từ 05/2026); Instagram/Facebook hiện nhãn AI trên chính media (12/2026). Phim AI luôn bật nhãn → không đặt chữ quan trọng ở góc dưới trái; hộp an toàn chung (mép dưới y 1250) vẫn dùng được, kiểm lại bằng ảnh chụp màn hình sau khi đăng. (nguồn: 9to5google.com 27/05/2026, blog.youtube; techcrunch.com 02/12/2026 — tin cậy: trung bình–cao; vị trí px chưa đo)

### Chuẩn phụ đề tiếng Việt (rút từ Netflix, dùng cho video dài & phụ đề SRT)
- Ngắt 2 dòng theo hình kim tự tháp (dòng dưới dài hơn); không để 1–2 từ lẻ ở dòng trên.
- Ngắt sau dấu câu, trước liên từ/giới từ; không tách: danh từ–tính từ, họ–tên, chủ ngữ–động từ, động từ–phủ định/trợ động từ.
- Dấu ba chấm dùng một ký tự `…`; không thêm `…` khi câu chỉ kéo sang phụ đề kế tiếp.
- Hai người nói trong một phụ đề: mỗi người một dòng, mở đầu bằng `- `.
- Số: viết chữ từ một đến mười, số từ 11 trở lên; thập phân dùng dấu phẩy (2,5), hàng nghìn dùng dấu chấm (1.000). Caption Shorts kiểu karaoke có thể dùng chữ số cho gọn (quy ước dự án).
- Nghiêng: giọng thuyết minh/ngoài khung hình, độc thoại nội tâm, tên phim/sách; không dùng nghiêng để nhấn mạnh.
- Giữ đủ dấu trong tên riêng.

## Quy trình
1. Transcribe bằng faster-whisper large-v3 (`word_timestamps=True`, `language="vi"`).
2. Sửa chính tả tên riêng/thuật ngữ bằng từ điển dự án (`skills_lab/glossary.md` nếu có).
3. Gom từ thành cụm theo ngắt nghỉ tự nhiên (dấu câu, khoảng lặng > 0.25s), tối đa 4 từ/cụm cho Shorts.
   - Remotion (dự án đang dùng @remotion/captions 4.0.547): `createTikTokStyleCaptions({captions, combineTokensWithinMilliseconds: 800–1200, breakOnSilenceAfterMilliseconds: 250})` → `pages` (mỗi page có `tokens` để highlight từng từ). `breakOnSilenceAfterMilliseconds` (từ 4.0.514) chính là luật khoảng lặng 0.25s; đặt `pageBreakAfter: true` ở token cuối vế dẫn để ép ngắt ngay trước câu chốt (từ 4.0.517). Mỗi `text` phải có dấu cách đứng đầu và khung chữ đặt `white-space: pre`, nếu không các từ dính thành một trang. (nguồn: remotion.dev/docs/captions, đọc 12/2026 — tin cậy: cao)
   - Video dài/SRT: gom theo ≤ 42 ký tự/dòng và ≤ 17 ký tự/giây; cụm nào vượt tốc độ đọc thì tách hoặc rút gọn chữ.
4. Xuất: `captions.json` cho Remotion (@remotion/captions), `.srt` cho nền tảng, `.ass` nếu burn-in bằng ffmpeg.
5. Kiểm tra: lệch tiếng ≤ 80ms, không đè lên mặt người/chủ thể chính, không ra ngoài hộp an toàn chung (x 120–888, y 288–1248); xem thử với overlay TikTok/Shorts/Reels.

## Lệnh tham khảo
```bash
# burn-in ASS (GPU encode NVENC)
ffmpeg -i in.mp4 -vf "ass=captions.ass" -c:v h264_nvenc -preset p5 -cq 20 -c:a copy out.mp4
```

## Công cụ có sẵn caption tự động (tin 2026)
- Premiere 26.3 (06/2026) có caption một từ (one-word captions); Premiere 27.0 (10/11/2026) không thêm gì mới về caption, chủ yếu AI Assistant (beta), Generate Music/SFX/Soundscape, Color Mode, Separate Crosstalk. (nguồn: typoanim.com 11/2026 — tin cậy: trung bình)
- CapCut plugin trong ChatGPT/Codex chạy từ 30/11/2026, chỉ ở Mỹ: dựng nháp bằng chat, tạo caption nhiều ngôn ngữ, rồi mở project trong CapCut để sửa. Dự án ở VN chưa dùng được. (nguồn: shiftdelete.net 12/2026 — tin cậy: trung bình)
- Caption tự sinh của công cụ vẫn phải soát chính tả tiếng Việt + tên riêng như bước 2.
- Remotion 4.0.548 (30/11/2026): chỉ thêm tài liệu caption + codemod `insertBasicCaptions()`; Remotion 5 (chưa phát hành) không đổi API `@remotion/captions` theo hướng dẫn migration → `createTikTokStyleCaptions` ở bước 3 giữ nguyên. (nguồn: github.com/remotion-dev/remotion/releases, remotion.dev/docs/5-0-migration 12/2026 — tin cậy: trung bình–cao)
- ASR có dấu câu cho bước 1–2: PhoASR (Qualcomm AI Research, 2026) ra luôn dấu câu, viết hoa, mốc thời gian → ứng viên giảm việc sửa tay; chưa A/B (xem `auto-edit-pipeline`).

## Áp dụng vào dự án này
- Đã có `projects/2026-11-26_unbox-nuoc-hoa/scripts/make_captions.py`, `auto_edit/remotion/src/videos/unbox-nuoc-hoa/Captions.tsx`, `projects/2026-11-26_unbox-nuoc-hoa/data/captions.json` → chuẩn hoá theo thông số trên; font đặt trong `auto_edit/remotion/public/fonts`.

## Câu hỏi mở
- Xu hướng kiểu caption 2026 của các kênh Việt lớn; ảnh hưởng của caption tự động của nền tảng.
- ~~Meta Ads Guide + overlay YouTube~~ (19/12/2026: đã chốt trong bảng). Còn mở: chụp màn hình 1 bài đăng thật trên mỗi nền tảng để kiểm vùng organic + vị trí nhãn AI.
- Tốc độ đọc tối đa cho caption kiểu karaoke 1–4 từ: (19/12/2026: không có chuẩn chính thức; đã ghi quy tắc tạm ≤ ~15 ký tự/giây ở mục Nguyên tắc) — còn mở: tự A/B caption karaoke vs cụm 6–10 từ trên 1 Short giáo dục.

## Lưu trữ (nội dung cũ đã thay thế)
- (1.2) Hộp an toàn chung "x 120–900, y 270–1250" và hàng Meta "gộp Reels + Stories 20–35%" theo billo.app → thay bằng số đọc trực tiếp Meta Ads Guide + số đo overlay YouTube (19/12/2026).
- (1.0) Vị trí 9:16: "khoảng 60–70% chiều cao, tránh 250px dưới cùng & 200px trên cùng" → thay vì 70% (y 1344) rơi vào vùng caption/nút TikTok (dưới 660px) và Reels (35%).
- (1.0) Vùng an toàn bên 9:16: "≥ 120px mỗi bên" → bên phải tăng lên 180px theo template TikTok.
- (1.0) Video dài: "phụ đề 1–2 dòng, ≤ 42 ký tự/dòng, kiểu chuẩn" → bổ sung tốc độ đọc và thời lượng theo Netflix.

## CHANGELOG
- 1.3 (2026-12-19): vùng an toàn Meta đọc trực tiếp Ads Guide (Reels 14/35/6%, Stories dưới 20%); YouTube Shorts có số px đo từ overlay Google (trên 288, dưới 672, phải 192); hộp an toàn chung đổi thành x 120–888, y 288–1248; quy tắc tạm tốc độ đọc caption karaoke; tin Remotion 4.0.548/5.0 cho captions, PhoASR. Lý do: vòng C + 2 câu hỏi mở trong research_queue.
- 1.2 (2026-12-12): thêm vùng nhãn AI đè lên video (YouTube Shorts góc dưới trái, Instagram trên media). Lý do: rà soát chéo sau cập nhật nhãn AI ở shortform-vertical 1.3.
- 1.1 (2026-12-02): vùng an toàn có nguồn theo TikTok/Meta/YouTube + hộp an toàn chung; chuẩn phụ đề tiếng Việt (Netflix: 42 ký tự, 17 cps, 0,83–7s, ngắt dòng, số, nghiêng); API createTikTokStyleCaptions (breakOnSilence, pageBreakAfter); tin công cụ Premiere 27.0 / CapCut plugin. Lý do: kỹ năng chưa cập nhật từ 27/11, vị trí 60–70% mâu thuẫn vùng an toàn.
- 1.0 (2026-11-27): bản đầu.
