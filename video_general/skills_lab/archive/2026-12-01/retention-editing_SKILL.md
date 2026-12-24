---
name: retention-editing
description: Dựng video theo hướng giữ chân người xem (retention editing) — nhịp cắt, pattern interrupt, B-roll, zoom, open loop, cấu trúc phần giữa và kết. Dùng khi lên timeline, cắt thô, rà soát nhịp, đọc biểu đồ retention.
---

# Retention Editing

## Trạng thái
- version: 1.0 · last_updated: 2026-11-27 · confidence: trung bình

## Nguyên tắc cốt lõi
- **Mỗi khoảnh khắc phải trả lời 1 câu hỏi:** đoạn này giữ người xem hay cho họ lý do rời đi? Clean edit vẫn có thể mất người xem. (nguồn: air.io 10/2026)
- **Cắt nhanh không phải là mục tiêu.** Cắt bỏ thời gian không giúp người xem hiểu, cảm hoặc mong đợi. (nguồn: dreamina.capcut.com 09/2026)
- **Dựng quá tay cũng giết retention** — người xem mệt trước khi hết chủ đề. Năng lượng phải lên xuống có chủ đích. (nguồn: air.io)
- **Nhịp "beat":** với video dài, đặt một điểm kích thích (thông tin mới, hình mới, câu hỏi, SFX, đổi cảnh) khoảng mỗi 20–30s; video ngắn: thay đổi thị giác mỗi 1–3s. (nguồn: toptal.com)
- **Mục tiêu retention tham khảo:** đa số kênh nên nhắm 40–50% trung bình; top creator giữ 75–85% ở 30s đầu. (nguồn: descript.com; coconote tóm tắt — tin cậy thấp cho con số top)

## Bộ kỹ thuật
1. **Jump cut / cắt khoảng lặng:** bỏ hơi thở, "ờ", lặp ý. Giữ 2–4 frame đệm để không bị giật tiếng.
2. **Punch-in zoom 110–120%** trên talking head để tạo đổi khung mà không cần cảnh mới.
3. **B-roll minh hoạ đúng câu nói** (nói gì thấy nấy), mỗi B-roll 1–3s.
4. **Pattern interrupt:** đổi góc máy, đổi màu nền, chèn meme/graphic, SFX, tạm dừng nhạc đột ngột.
5. **Open loop:** "lát nữa tôi sẽ chỉ…" rồi trả lời muộn hơn; chapter title tạo tò mò.
6. **J-cut / L-cut:** âm thanh cảnh sau vào trước hình (J) → chuyển cảnh mượt, kéo người xem sang cảnh mới.
7. **Re-hook giữa video:** tại các điểm rơi thường gặp (≈30%, ≈60% thời lượng) đặt lời hứa mới.
8. **Kết không rò rỉ:** không nói "video đến đây là hết"; chuyển thẳng sang end screen/video gợi ý trước khi nội dung kết thúc hẳn.

## Đọc biểu đồ retention (YouTube Studio)
- Rơi dốc 0–30s → lỗi hook/khớp tiêu đề.
- Rơi bậc thang tại 1 điểm → xem đoạn đó: intro thừa, quảng cáo, đoạn chậm.
- Gờ tăng (spike) → người xem tua lại: đoạn hay, làm nhiều hơn kiểu đó; hoặc khó hiểu, cần làm rõ.
- Đường dốc đều → nhịp chung chậm; tăng mật độ beat.

## Checklist rà soát timeline
- [ ] Không có đoạn nào > 5s không đổi hình/âm (Shorts) hoặc > 30s không có beat (video dài).
- [ ] Mỗi phần có mục đích: hiểu / cảm / mong đợi.
- [ ] Loudness đồng đều giữa các clip (xem kỹ năng sound-design).
- [ ] Có ít nhất 1 open loop được trả lời ở nửa sau.
- [ ] Kết thúc dứt khoát, có CTA ngắn hoặc chuyển end screen.

## Áp dụng vào dự án này
- `auto_edit/scripts/cut.py` + faster-whisper: tự động cắt khoảng lặng > 0.35s, giữ đệm 80ms.
- `analyze.py`: xuất danh sách đoạn "đứng hình" (không đổi cảnh > N giây) để gợi ý chèn B-roll/zoom.
- Remotion: dùng `@remotion/transitions` cho punch-in/whip, tránh lạm dụng transition hoa mỹ.

## Câu hỏi mở
- Mẫu cắt (cutting patterns) cụ thể theo niche: giáo dục, review, phim AI kể chuyện.
