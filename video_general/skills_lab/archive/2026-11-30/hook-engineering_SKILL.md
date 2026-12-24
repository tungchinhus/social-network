---
name: hook-engineering
description: Thiết kế 1–30 giây đầu video (hook) cho Shorts/TikTok/Reels và YouTube dài để giữ người xem. Dùng khi viết kịch bản mở đầu, dựng intro, chọn khung hình đầu, viết text-on-screen mở màn.
---

# Hook Engineering

## Trạng thái
- version: 1.0 · last_updated: 2026-11-27 · confidence: trung bình

## Nguyên tắc cốt lõi
- **Quyết định xảy ra trong ~1.5–3 giây đầu** với video ngắn: người xem đánh giá rất nhanh có nên ở lại hay vuốt đi. (nguồn: capcut.com, opus.pro, 06/2026, tin cậy: trung bình)
- **Không chào hỏi, không logo, không "hey guys".** Vào thẳng khoảnh khắc hấp dẫn nhất hoặc vấn đề/kết quả. (nguồn: prapermedia.com 02/2026, jellymarketing.ca 06/2026)
- **Xếp chồng 3 lớp cùng lúc:** hình ảnh gây dừng cuộn + 1 dòng text-on-screen hứa hẹn + 1 câu nói mở "khoảng trống tò mò" hoặc gọi tên nỗi đau. (nguồn: vidico.com, 10/2026)
- **Text khung đầu quan trọng** vì nhiều người lướt khi tắt tiếng. Hook phải hiểu được khi không có âm thanh.
- **Thiết lập "stakes"** sớm (kiểu MrBeast): người xem biết ngay điều gì đang bị đặt cược / phần thưởng cuối cùng là gì. (nguồn: descript.com)
- Hook hay mà nội dung không giao đúng lời hứa → tụt mạnh ngay sau hook. Hook phải trung thực với nội dung.

## 6 kiểu hook (chọn ≥1 trước giây thứ 3)
| Kiểu | Công thức | Ví dụ (phim AI) |
|---|---|---|
| Kết quả trước | Cho thấy cảnh cao trào/kết quả, rồi tua về | Xúc tu thủy quái quật vỡ ca nô → "30 giây trước…" |
| Khoảng trống tò mò | Đặt câu hỏi mà chỉ xem tiếp mới biết | "Có thứ gì đó dưới vịnh Hạ Long…" |
| Phá vỡ khuôn mẫu | Hình/âm bất ngờ, chuyển động mạnh khung 1 | Mặt nước lặng → bùng nổ |
| Tuyên bố táo bạo | Một khẳng định gây tranh luận nhẹ | "Phim này làm 100% trên laptop 6GB VRAM" |
| Nỗi đau | Gọi tên vấn đề của người xem | "Nhân vật AI của bạn đổi mặt mỗi cảnh?" |
| Bằng chứng xã hội / số liệu | Con số cụ thể | "Tôi phân tích 50 phim AI top đầu…" |

## Checklist hook (chấm trước khi xuất)
- [ ] Khung hình 0 có chuyển động hoặc chủ thể rõ, không màn đen/fade-in.
- [ ] Text-on-screen ≤ 7 từ, nằm trong vùng an toàn, đọc được trong 1 giây.
- [ ] Câu nói đầu ≤ 2 giây, không lời dẫn thừa.
- [ ] Người xem biết "video này về cái gì / được gì" trước giây 3.
- [ ] Có âm thanh nhấn (whoosh/impact/bass hit) ở khung đầu hoặc cú cắt đầu tiên.
- [ ] Xem thử khi tắt tiếng vẫn hiểu.
- [ ] Làm 2–3 biến thể hook cho cùng nội dung để thử A/B (phương pháp 3-3-3).

## Video dài (YouTube 8–20 phút)
- 30 giây đầu: hook (0–5s) → xác nhận lời hứa/tiêu đề (5–15s) → lý do phải xem đến cuối (open loop) (15–30s).
- Tránh intro dạo đầu > 10s; logo/kênh để sau phần giá trị đầu tiên.

## Áp dụng vào dự án này
- Với phim AI 90s (Thủy Quái Vịnh Hạ Long): dựng cảnh xúc tu trồi lên làm cold open 2–3s rồi mới vào Scene 1.
- Trong Remotion: tạo composition `HookCard` (text lớn + impact SFX) tái sử dụng; trong `auto_edit/scripts/cut.py` ưu tiên đoạn có năng lượng âm thanh cao nhất làm 3s đầu.

## Câu hỏi mở / cần nghiên cứu
- Số liệu retention 3s chính thức theo từng nền tảng năm 2026.
- Hook hiệu quả riêng cho khán giả Việt Nam.
