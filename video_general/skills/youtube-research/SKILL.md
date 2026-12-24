---
name: youtube-research
description: Nghiên cứu chủ đề YouTube bằng phương pháp Outlier (kênh nhỏ có video bùng nổ gấp ≥30x lượt đăng ký) và Comment Mining (mổ xẻ ~200 bình luận tìm "chỗ ngứa" của khán giả). Dùng trước khi viết kịch bản hoặc chọn chủ đề video mới.
---

# YouTube Research & Comment Mining

## Trạng thái
- version: 1.0 · last_updated: 2026-12-09 · confidence: cao (dựa trên quy trình TubeLab / outlier research + `yt-dlp` chạy local 0 đồng)

## Nguyên tắc sống còn: Không nhìn kênh triệu sub
- Kênh triệu người đăng ký có quán tính thương hiệu: họ đăng gì cũng có view.
- Hãy lọc **các kênh mới lập / kênh nhỏ** (vài trăm đến vài nghìn subscriber) nhưng đột nhiên có 1 video vọt lên **15.000 – 20.000+ lượt xem trong vài ngày**.
- **Chỉ số Outlier chuẩn:**
  $$\text{Outlier Ratio} = \frac{\text{Lượt xem video}}{\text{Số người đăng ký kênh}} \ge 30$$
  Khi `views / subs ≥ 30`, chứng tỏ **chủ đề + tiêu đề + thumbnail** đó đang chạm đúng cơn khát thật của thị trường, không phải nhờ danh tiếng kênh.

---

## Quy trình 3 bước thực chiến (0 đồng với `yt-dlp`)

### Bước 1: Quét & kiểm tra Outlier
Dùng `tools/yt_research.py` (gọi `yt-dlp` local, không tốn token AI):
```powershell
# Kiểm tra chỉ số outlier của 1 video
python tools/yt_research.py --url "https://www.youtube.com/watch?v=<ID>"

# Hoặc tìm top video theo từ khóa và tính tỷ lệ views/subs
python tools/yt_research.py --search "từ khóa ngách" --limit 10
```

### Bước 2: Mổ xẻ 200 bình luận tìm "chỗ ngứa" (Comment Mining)
Không sao chép y nguyên video đối thủ. Thay vào đó, hút ~200 bình luận dưới video outlier để xem khán giả đang phàn nàn, thắc mắc hoặc thiếu gì:
```powershell
python tools/yt_research.py --url "https://www.youtube.com/watch?v=<ID>" --comments 200 --out projects/<video>/01_scripts_and_blueprints/research_comments.md
```
Các nhóm "chỗ ngứa" thường gặp:
- Kẹt kỹ thuật / giới hạn công cụ (vd: *cài xong đụng limit, lỗi Windows/Mac, thiếu bước*).
- Người làm video nói lý thuyết quá nhanh, người xem làm theo không kịp.
- Thiếu tài nguyên mẫu / link / câu lệnh copy 1 chạm.

### Bước 3: Chốt góc làm bài (Angle) & Brief cho Gemini
Đưa file `research_comments.md` cho Gemini (`tools/gemini_client.py`) hoặc Claude tóm tắt thành:
1. **3 nỗi đau lớn nhất** trong 200 bình luận.
2. **Hook mở đầu** đánh thẳng vào nỗi đau số 1 (giải quyết tận gốc ngay trong video của mình).
3. **Cấu trúc giải pháp** từng bước kèm tài nguyên đi kèm.

---

## Áp dụng vào dự án này
- Script local: `tools/yt_research.py` (dùng `yt-dlp`, miễn phí 100%, không tốn token).
- Kết hợp với `skills/hook-engineering/SKILL.md` và `skills/thumbnail-title-packaging/SKILL.md` để chốt tiêu đề/thumbnail sau khi có outlier insight.
