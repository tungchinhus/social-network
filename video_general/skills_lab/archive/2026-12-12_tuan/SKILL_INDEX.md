# 📚 SKILL INDEX — Bộ kỹ năng làm & dựng video

Kỹ năng nằm ở `skills/<tên>/SKILL.md` (muốn Claude Code tự nhận: tạo junction `.claude\skills` → `skills`, xem CLAUDE.md).
Phiên học hằng ngày cập nhật bảng này.

| Kỹ năng | Phạm vi | Version | Cập nhật | Tin cậy |
|---|---|---|---|---|
| video-skill-learning | Giao thức tự học hằng ngày | 1.1 | 2026-12-06 | — |
| hook-engineering | 3–30s đầu, text hook, Viewed vs Swiped away, re-hook | 1.1 | 2026-11-30 | trung bình |
| retention-editing | Nhịp cắt, nhịp thông tin, re-hook thống nhất, đọc retention (key moments) | 1.1 | 2026-12-01 | trung bình |
| captions-subtitles | Phụ đề, vùng an toàn theo nền tảng, chuẩn phụ đề Việt (Netflix), Remotion captions | 1.1 | 2026-12-02 | trung bình |
| sound-design-music | Loudness (-14 LUFS, TikTok/Meta không có mục tiêu chính thức), mix, SFX, room tone, voice AI (3 quy tắc sắt) | 1.3 | 2026-12-09 | trung bình |
| color-grading-look | Chỉnh màu, khớp màu clip AI, giao hàng Rec.709, gamma xem theo phòng, histogram match | 1.2 | 2026-12-05 | trung bình |
| shortform-vertical | TikTok/Shorts/Reels 9:16, luật Shorts/Reels/TikTok, reup & inauthentic, YPP 2027, tín hiệu xếp hạng, đo lường | 1.2 | 2026-12-04 | trung bình |
| ai-video-generation | Seedance/Kling/Veo/Wan/LTX/H3, giá cloud, host 24GB (Wan 14B, LTX-2 fp8, LTX-2.3/2.5 file ComfyUI), laptop 6GB dự phòng, nhãn AI, tin mới | 1.7 | 2026-12-06 | trung bình |
| story-structure-scripting | Quy trình viết, 3 hồi, sketch hài, shot list/animatic, blueprint | 1.3 | 2026-11-30 | trung bình |
| comedy-writing | Câu chốt, tag/callback, chơi chữ tiếng Việt, nhịp hài, punch-up, trêu bạn bè | 1.0 | 2026-11-30 | trung bình |
| thumbnail-title-packaging | Tiêu đề, thumbnail, cover, Test & Compare (A/B) | 1.1 | 2026-11-30 | trung bình |
| auto-edit-pipeline | whisper/PhoWhisper/ffmpeg/Remotion, loudnorm 2-pass, thông số xuất YouTube, tin công cụ (FFmpeg 9.1, NVENC), 2 máy (host 24GB) | 1.5 | 2026-12-06 | trung bình |
| pro-editing-craft | Rule of Six, continuity, J/L, 180°/30°, shutter, speed ramp | 1.0 | 2026-11-27 | cao |
| ai-footage-realism | Làm clip AI như thật: upscale (SeedVR2 fp16 host 24GB / GGUF 6GB)→grade→blur→grain, giao hàng 4K, âm nền | 1.4 | 2026-12-06 | trung bình |
| visual-style-trends | Look ảnh AI thịnh hành (lo-fi flash, analog, 3/4, cô lập, màu đất), hiệu ứng dựng (speed ramp, beat sync, glitch, film, VHS, kinetic type), lệnh ffmpeg | 1.0 | 2026-12-06 | trung bình |
| channel-brand-spec | Khóa quy chuẩn kênh (Grill Me 5 câu hỏi), `CHANNEL_SPEC.md`, trích xuất phong cách từ 3 video/6 khung mẫu, nhịp đăng kênh mới | 1.0 | 2026-12-09 | cao |
| youtube-research | Tìm video Outlier (views/subs ≥ 30x), Comment Mining 200 bình luận qua `tools/yt_research.py` | 1.0 | 2026-12-09 | cao |
| hyperframes-motion | HyperFrames (HTML/CSS/GSAP/Three.js → MP4 24fps), đồng bộ `faster-whisper` từng từ, kiến trúc 2 tầng tiết kiệm 90% token | 1.0 | 2026-12-09 | cao |

## Lịch xoay vòng (trọng tâm theo ngày)
| Thứ | Kỹ năng chính | Luôn kèm |
|---|---|---|
| T2 | hook-engineering + thumbnail-title-packaging | Tin mới model AI / thuật toán nền tảng |
| T3 | retention-editing + pro-editing-craft | 〃 |
| T4 | ai-video-generation + ai-footage-realism | 〃 |
| T5 | sound-design-music + captions-subtitles | 〃 |
| T6 | shortform-vertical | 〃 |
| T7 | color-grading-look + story-structure-scripting / comedy-writing (+ visual-style-trends mỗi 2 tuần) | 〃 |
| CN | Tổng kết tuần: rà soát mâu thuẫn, gộp trùng lặp, auto-edit-pipeline, đề xuất kỹ năng mới | — |

Mục `[ưu tiên]` trong `research_queue.md` luôn được làm trước lịch.
