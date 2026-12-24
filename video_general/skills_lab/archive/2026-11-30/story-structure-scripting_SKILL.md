---
name: story-structure-scripting
description: Viết kịch bản và cấu trúc câu chuyện cho video (phim ngắn AI, YouTube giải thích, Shorts kể chuyện) — 3 hồi, but/therefore, stakes, nhịp tiết lộ thông tin. Dùng khi lên ý tưởng, viết blueprint, viết thoại/voice-over.
---

# Story Structure & Scripting

## Trạng thái
- version: 1.1 · last_updated: 2026-11-28 · confidence: trung bình

## Nguyên tắc
- **"Nhưng / Vì vậy" thay cho "Và rồi":** mỗi nhịp truyện nối bằng xung đột hoặc hệ quả, không liệt kê sự kiện.
- **Stakes rõ ràng sớm:** người xem phải biết nhân vật muốn gì và mất gì nếu thất bại.
- **Tiết lộ thông tin theo bậc thang:** mỗi phần trả lời 1 câu hỏi và mở 1 câu hỏi mới (open loop).
- **Show, don't tell:** với video AI, hình ảnh kể chuyện; thoại ít, ngắn.
- **Viết cho tai:** câu ngắn, động từ mạnh, đọc to thử trước khi chốt.

## Khung theo định dạng
**Phim ngắn AI 60–120s (3 hồi):**
- Hồi 1 (20–25%): thế giới bình thường → biến cố.
- Hồi 2 (50%): leo thang, 2–3 lần thử thất bại, điểm giữa đảo chiều.
- Hồi 3 (25–30%): cao trào → kết (twist hoặc mở cho tập sau).

**YouTube giải thích 8–15 phút:**
- Hook + lời hứa → bối cảnh tối thiểu → 3–5 phần, mỗi phần kết bằng câu hỏi dẫn phần sau → payoff lớn nhất gần cuối → kết ngắn.

**Shorts kể chuyện 30–60s:** bắt đầu từ giữa hành động, 1 twist, kết loop.

## Bài học từ phim ngắn AI đoạt giải 2026
Mẫu quan sát: *A Face Only A Mother Could Love* (Best Short AIMA London + Grand Prix Runway AIFF, 7'50"), *The Last Span* (Best Story Astana, ~17'), *The Well* (Gold Runway, 5'29"), *The First Honest Day* (Grand Prix Astana), *Plastic Erosion* (giải nhất AI for Good). (nguồn: designhero.tv 11/2026, screenweaver.ai 11/2026, ecns.cn 10/2026, aiforgood.itu.int 07/2026 — tin cậy: trung bình; phần lớn là nhận định của người viết, không phải lời ban giám khảo)
- **Ý tưởng nói được trong 1 câu**, phim là câu chuyện chứ không phải demo công nghệ. Tiêu chí Best Story ở Astana: kể chuyện, cấu trúc, tác động cảm xúc.
- **Một nhân vật, một vết thương/mục tiêu rõ, cái kết trả lời đúng vết thương đó.**
- **Chọn điểm cảm xúc cuối trước,** rồi mới mở rộng thế giới; khi rút gọn ý tưởng dài thành phim ngắn, viết lại cái kết theo cung cảm xúc.
- **Tiền đề là một câu hỏi/mâu thuẫn** (lời giải thích ai cũng tin bị lật lại) → tự tạo open loop.
- **Chủ đề trừu tượng → 1 luật hình ảnh cụ thể** (vd. làm điều xấu thì gương mặt xấu đi). Luật hình ảnh hợp với AI vì dễ viết thành prompt lặp lại.
- **Không thoại thì mục tiêu phải nhìn thấy được** trên hình; đầu tư âm thanh/nhạc thật.
- **Thời gian dồn vào kịch bản + phong cách hình,** không phải khâu sinh: đội *The Last Span* làm ~6 tuần, sinh video chỉ hơn 1 tuần.
- Giọng AI tạm thời chỉ để nháp; đoạn cảm xúc quan trọng nên thay bằng giọng người thật.
- Thời lượng phim đoạt giải phổ biến 5–8 phút; muốn dự liên hoan → kiểm luật "công chiếu lần đầu" trước khi đăng công khai.
- Lỗi phá truyện nhanh nhất là **mặt nhân vật trôi giữa các shot** → xem ai-video-generation (nhất quán nhân vật).

## Template blueprint (dùng cho `01_scripts_and_blueprints/`)
```
Logline (1 câu):
Vết thương/mục tiêu nhân vật → cái kết trả lời nó thế nào:
Luật hình ảnh (1 câu, dùng lặp lại trong prompt):
Điểm cảm xúc cuối (viết trước):
Thời lượng / Aspect:
Khán giả & nền tảng:
Stakes:
Tone & look:
Hồi 1 / Hồi 2 / Hồi 3: (mỗi hồi: shot list + thoại + SFX chính)
Hook 3s:
Câu kết / loop:
```

## Checklist kịch bản
- [ ] Logline 1 câu có nhân vật + mục tiêu + chướng ngại.
- [ ] Mỗi cảnh có xung đột hoặc thông tin mới.
- [ ] Không có câu thoại giải thích điều hình đã thể hiện.
- [ ] Đọc to thời lượng khớp mục tiêu (±10%).

## Áp dụng vào dự án này
- `tools/film_generator.py` sinh blueprint → bổ sung trường "Stakes", "Hook 3s", "Loop", "Luật hình ảnh", "Điểm cảm xúc cuối" theo template trên (chỉ đề xuất, phiên học không sửa code).

## CHANGELOG
- 1.1 (2026-11-28): thêm bài học từ phim ngắn AI đoạt giải 2026; template thêm vết thương→kết, luật hình ảnh, điểm cảm xúc cuối.
