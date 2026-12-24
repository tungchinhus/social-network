# 📚 SKILL INDEX — Bộ kỹ năng làm & dựng video

Kỹ năng nằm ở `skills/<tên>/SKILL.md` (muốn Claude Code tự nhận: tạo junction `.claude\skills` → `skills`, xem CLAUDE.md).
Phiên nghiên cứu sâu sáng thứ 7 hằng tuần cập nhật bảng này (giao thức: `skills/video-skill-learning/SKILL.md` 2.0).

| Kỹ năng | Phạm vi | Version | Cập nhật | Tin cậy |
|---|---|---|---|---|
| video-skill-learning | Giao thức nghiên cứu sâu hằng tuần (T7, toàn bộ kỹ năng) | 2.0 | 2026-12-12 | — |
| hook-engineering | 3–30s đầu, text hook, Stayed to watch (tên cũ Viewed vs Swiped away), Get feedback, Video A/B sắp có, re-hook | 1.2 | 2026-12-12 | trung bình |
| retention-editing | Nhịp cắt, nhịp thông tin, re-hook thống nhất, đọc retention (key moments, Stayed to watch, Skip rate), nhịp cắt đo ở kênh lớn + lệnh `scdet` | 1.2 | 2026-12-12 | trung bình |
| captions-subtitles | Phụ đề, vùng an toàn theo nền tảng (Meta Ads Guide, overlay YouTube đo px), hộp chung x 120–888 / y 288–1248, nhãn AI đè lên video, tốc độ đọc karaoke, chuẩn phụ đề Việt (Netflix), Remotion captions | 1.3 | 2026-12-19 | trung bình |
| sound-design-music | Loudness (-14 LUFS, chưa nền tảng nào công bố), mix, SFX, room tone, voice AI (3 quy tắc sắt), âm thanh AI (âm gốc model = nháp, Seed Audio 1.5, ElevenLabs v4, ACE Music) | 1.4 | 2026-12-19 | trung bình |
| color-grading-look | Chỉnh màu, khớp màu clip AI, khối style màu trong prompt, giao hàng Rec.709 (gamma xem theo phòng, bản web 2.2), Premiere Color Mode | 1.3 | 2026-12-12 | trung bình |
| shortform-vertical | TikTok/Shorts/Reels 9:16, luật Shorts/Reels/TikTok, reup & inauthentic, YPP 2027, Shorts series, nhãn AI 3 nền tảng (Instagram 02/12), FYF eligibility, tín hiệu Reels (Mosseri, sends per reach), đo lường | 1.4 | 2026-12-12 | trung bình |
| ai-video-generation | Seedance 2.5/2.6, Kling 4.0/4.5, Veo, Wan/HappyWan, LTX, H3, FLUX 3.1 Video, giá cloud, host 24GB (Wan 14B, LTX-2 fp8, H3 FL2VA int8 + offload), laptop 6GB dự phòng, nhãn AI, tin mới tuần | 2.0 | 2026-12-19 | trung bình |
| story-structure-scripting | Quy trình viết (Kurzgesagt, Johnny Harris 2 cột, Zaidan), 3 hồi, sketch hài, series dọc/microdrama, unboxing/review ngắn, shot list/animatic, blueprint | 1.4 | 2026-12-12 | trung bình |
| comedy-writing | Câu chốt, tag/callback (giới hạn 1–2 lần), 3 công cụ Vorhaus, chơi chữ tiếng Việt, nhịp hài, punch-up, trêu bạn bè | 1.1 | 2026-12-12 | trung bình |
| thumbnail-title-packaging | Tiêu đề, thumbnail, thumbnail tuỳ chỉnh Shorts (9:16, crop 4:5), Shorts series art, Test & Compare, dynamic thumbnails | 1.2 | 2026-12-12 | trung bình |
| auto-edit-pipeline | whisper/PhoWhisper/PhoASR/ffmpeg/Remotion, loudnorm 2-pass, thông số xuất YouTube, tin công cụ (Remotion 5 chưa ra, Resolve 21.2.2, Premiere 27.0, FFmpeg 9.1 fruc_vulkan), 2 máy (host 24GB) | 1.6 | 2026-12-19 | trung bình |
| pro-editing-craft | Rule of Six, continuity, J/L, 180°/30°, shutter, speed ramp, nội suy khung local (FILM/RIFE/GIMM, fruc_vulkan) | 1.1 | 2026-12-12 | cao (nghề); nội suy: trung bình |
| ai-footage-realism | Làm clip AI như thật: upscale (SeedVR2 fp16 host / GGUF 6GB; FlashVSR, Topaz)→grade→blur→grain, nội suy (fruc_vulkan), giao hàng 4K (4K gốc cho hero), âm nền, nhãn AI | 1.5 | 2026-12-19 | trung bình |
| visual-style-trends | Look ảnh AI thịnh hành (lo-fi flash, analog, 3/4, cô lập, màu đất), TikTok Next 2027, hiệu ứng dựng (speed ramp, beat sync, glitch, film, VHS, kinetic type), lệnh ffmpeg | 1.1 | 2026-12-12 | trung bình |
| channel-brand-spec | Khóa quy chuẩn kênh (Grill Me 5 câu hỏi), `CHANNEL_SPEC.md`, trích xuất phong cách từ 3 video/6 khung mẫu, nhịp đăng kênh mới | 1.0 | 2026-12-09 | cao |
| youtube-research | Tìm video Outlier (views/subs ≥ 30x), Comment Mining 200 bình luận qua `tools/yt_research.py` | 1.0 | 2026-12-09 | cao |
| hyperframes-motion | HyperFrames (HTML/CSS/GSAP/Three.js → MP4 24fps), đồng bộ `faster-whisper` từng từ, kiến trúc 2 tầng tiết kiệm 90% token | 1.0 | 2026-12-09 | cao |

## Lịch học: 1 phiên nghiên cứu sâu mỗi thứ 7 (từ 2026-12-12)
Mỗi phiên: toàn bộ mục `[ưu tiên]` + 3–4 kỹ năng của vòng tuần đó + **tin mới cả tuần** (luôn cập nhật ai-video-generation và kỹ năng bị ảnh hưởng) + rà soát mâu thuẫn/trùng lặp giữa các kỹ năng. Mỗi kỹ năng được nâng cấp ít nhất 1 lần mỗi ~4 tuần; kỹ năng cũ nhất / tin cậy thấp nhất được đôn lên trước.

| Vòng | Thứ 7 | Kỹ năng chính |
|---|---|---|
| A | 12/12/2026 ✔, 09/01/2027, 06/02/2027 | thumbnail-title-packaging, hook-engineering, shortform-vertical, pro-editing-craft |
| B | 12/12/2026 ✔ (phiên chạy tay, làm sớm), 16/01/2027 | story-structure-scripting, comedy-writing, retention-editing, color-grading-look |
| C | 19/12/2026 ✔, 23/01/2027 | sound-design-music (+ Seed Audio 1.5), captions-subtitles, ai-footage-realism, auto-edit-pipeline (+ Remotion 5, Resolve 21.2) |
| D | 26/12/2026, 02/01/2027 (bù tuần trống, hoặc dồn mục còn dở), 30/01/2027 | visual-style-trends (báo cáo xu hướng 2027), channel-brand-spec, youtube-research, hyperframes-motion |
| Mỗi tuần | — | ai-video-generation (tin mới) + video-skill-learning (giao thức, khi cần) |

Mục `[ưu tiên]` trong `research_queue.md` luôn được làm trước lịch. Phiên bị lỡ (máy mất kết nối) → dồn phần còn dở sang thứ 7 kế tiếp.

## Lưu trữ — lịch cũ (đến 2026-12-11): học hằng ngày, xoay vòng theo thứ
T2 hook + thumbnail · T3 retention + pro-editing · T4 ai-video + ai-footage · T5 sound + captions · T6 shortform · T7 color + story/comedy (+ visual-style mỗi 2 tuần) · CN tổng kết tuần + auto-edit-pipeline. Luôn kèm tin mới model AI / thuật toán nền tảng.
