---
name: captions-subtitles
description: Phụ đề và text-on-screen chuẩn kênh lớn — kiểu chữ karaoke/word-by-word, vùng an toàn 9:16/16:9, font tiếng Việt, xuất SRT/ASS, Remotion captions. Dùng khi tạo phụ đề, chọn font, đặt vị trí chữ.
---

# Captions & Subtitles

## Trạng thái
- version: 1.0 · last_updated: 2026-11-27 · confidence: trung bình

## Nguyên tắc
- Phần lớn người xem video ngắn bắt đầu với âm thanh tắt → phụ đề gần như bắt buộc cho Shorts/Reels/TikTok.
- **Phong cách Shorts phổ biến:** 1–4 từ mỗi lần, highlight từ đang nói (màu nhấn vàng/xanh lá), chữ đậm, viền/đổ bóng, nảy nhẹ (scale 100→110→100% trong 4–6 frame).
- **Video dài:** phụ đề 1–2 dòng, ≤ 42 ký tự/dòng, kiểu chuẩn; text nhấn mạnh (keyword pop-up) chỉ ở ý quan trọng.
- **Tiếng Việt:** dùng font hỗ trợ đầy đủ dấu: Montserrat, Be Vietnam Pro, Inter, Roboto, Lexend; kiểm tra dấu chồng (ặ, ổ, ữ) không bị cắt viền.

## Thông số
| | 9:16 (1080×1920) | 16:9 (1920×1080) |
|---|---|---|
| Cỡ chữ | 64–90 px | 42–56 px |
| Vị trí | khoảng 60–70% chiều cao, tránh 250px dưới cùng & 200px trên cùng | ~10% từ đáy |
| Vùng an toàn bên | ≥ 120px mỗi bên phải tránh cột nút like/share bên phải | ≥ 96px |
| Viền | 6–10px đen hoặc đổ bóng 0 4 12 rgba(0,0,0,.6) | 3–5px |

## Quy trình
1. Transcribe bằng faster-whisper large-v3 (`word_timestamps=True`, `language="vi"`).
2. Sửa chính tả tên riêng/thuật ngữ bằng từ điển dự án (`skills_lab/glossary.md` nếu có).
3. Gom từ thành cụm theo ngắt nghỉ tự nhiên (dấu câu, khoảng lặng > 0.25s), tối đa 4 từ/cụm cho Shorts.
4. Xuất: `captions.json` cho Remotion (@remotion/captions), `.srt` cho nền tảng, `.ass` nếu burn-in bằng ffmpeg.
5. Kiểm tra: lệch tiếng ≤ 80ms, không đè lên mặt người/chủ thể chính.

## Lệnh tham khảo
```bash
# burn-in ASS (GPU encode NVENC)
ffmpeg -i in.mp4 -vf "ass=captions.ass" -c:v h264_nvenc -preset p5 -cq 20 -c:a copy out.mp4
```

## Áp dụng vào dự án này
- Đã có `projects/2026-11-26_unbox-nuoc-hoa/scripts/make_captions.py`, `auto_edit/remotion/src/videos/unbox-nuoc-hoa/Captions.tsx`, `projects/2026-11-26_unbox-nuoc-hoa/data/captions.json` → chuẩn hoá theo thông số trên; font đặt trong `auto_edit/remotion/public/fonts`.

## Câu hỏi mở
- Xu hướng kiểu caption 2026 của các kênh Việt lớn; ảnh hưởng của caption tự động của nền tảng.
