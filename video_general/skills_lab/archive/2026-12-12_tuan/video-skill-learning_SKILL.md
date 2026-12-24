---
name: video-skill-learning
description: Quy trình tự học hằng ngày — nghiên cứu cách các kênh lớn (YouTube, TikTok, Reels, Shorts, phim AI) đang làm video hiện nay rồi cập nhật bộ kỹ năng trong skills. Dùng khi chạy phiên học định kỳ hoặc khi được yêu cầu "cập nhật kỹ năng video".
---

# Video Skill Learning — Giao thức học hằng ngày

Mục tiêu: mỗi ngày bộ kỹ năng trong `skills/` chính xác hơn, cụ thể hơn và bám sát thực tế của các kênh lớn — không phình to bằng lý thuyết chung chung.

## Nguyên tắc
1. **Bằng chứng trước, kết luận sau.** Mỗi điều đưa vào kỹ năng phải có nguồn (link + ngày) hoặc là kết quả thử nghiệm thực tế trong dự án này. Ghi mức tin cậy: `cao` (nhiều nguồn độc lập / số liệu nền tảng chính thức), `trung bình` (1–2 nguồn uy tín), `thấp` (quan sát đơn lẻ, cần kiểm chứng).
2. **Cụ thể, đo được, làm được ngay.** "Cắt mỗi 2–4s ở phần mở đầu Shorts" tốt hơn "giữ nhịp nhanh". Ưu tiên thông số: thời lượng, fps, LUFS, cỡ chữ, vùng an toàn, prompt mẫu, lệnh ffmpeg.
3. **Sửa, đừng chỉ thêm.** Nếu thông tin mới mâu thuẫn với nội dung cũ → cập nhật dòng cũ, ghi lý do vào CHANGELOG của kỹ năng. Giữ mỗi SKILL.md dưới ~400 dòng; chi tiết dài chuyển vào `references/` trong thư mục kỹ năng.
4. **Không sao chép nguyên văn.** Tóm tắt bằng lời của mình; trích dẫn < 15 từ nếu thật cần. Không tải video/ảnh có bản quyền về dự án.
5. **Phục vụ pipeline thật của dự án:** Akool Canvas/Seedance, ComfyUI (Wan 2.2 14B, LTX-2, SeedVR2) trên máy host GPU 24GB — người dùng tự chạy khi GPU rảnh, phiên học chỉ đề xuất thông số/lệnh — laptop RTX 4050 6GB dự phòng, faster-whisper, ffmpeg, Remotion, CapCut. Kỹ năng nào cũng có mục "Áp dụng vào dự án này".
6. **Không bịa.** Không tìm được nguồn → ghi vào `skills_lab/research_queue.md` thay vì đoán.

## Quy trình mỗi phiên (~30–45 phút)
1. **Đọc trạng thái:** `skills_lab/SKILL_INDEX.md`, 20 dòng cuối `skills_lab/learning_log.md`, `skills_lab/research_queue.md`.
2. **Chọn trọng tâm hôm nay** (theo thứ tự ưu tiên):
   a. Mục trong research_queue có đánh dấu `[ưu tiên]`.
   b. Kỹ năng có `last_updated` cũ nhất hoặc `confidence` thấp nhất.
   c. Theo lịch xoay vòng trong SKILL_INDEX (mỗi ngày trong tuần một chủ đề) + 1 mục "tin mới" (model AI video mới, thay đổi thuật toán nền tảng, tính năng mới của CapCut/Premiere/Resolve/Remotion).
   Chọn 1 kỹ năng chính + tối đa 1 kỹ năng phụ.
3. **Nghiên cứu:** 6–12 lượt tìm kiếm. Ưu tiên nguồn gốc: blog chính thức YouTube/TikTok/Meta Creators, tài liệu của nhà phát triển model (ByteDance Seed, Kuaishou Kling, Google Veo, Alibaba Wan, Lightricks LTX), phỏng vấn/breakdown của editor các kênh lớn (MrBeast, Ali Abdaal, Johnny Harris, Kurzgesagt, Veritasium, kênh phim AI nổi bật…), báo cáo có dữ liệu (OpusClip, vidIQ, Tubular…). Kênh Việt Nam lớn cũng là nguồn quan sát tốt cho thị trường nội địa.
4. **Chắt lọc:** viết thành quy tắc / checklist / thông số / prompt mẫu / lệnh. Mỗi mục kèm `(nguồn: <domain>, <tháng/năm>, tin cậy: …)`.
5. **Cập nhật file:**
   - Sửa `SKILL.md` của kỹ năng; tăng `version` (x.y → x.y+1), cập nhật `last_updated`, `confidence` trong khối "Trạng thái".
   - Thêm nguồn mới vào `skills_lab/sources.md` (không trùng lặp).
   - Nếu phát hiện chủ đề đáng thành kỹ năng riêng → tạo thư mục mới theo `skills_lab/_template_SKILL.md`, thêm vào SKILL_INDEX.
   - Cập nhật `research_queue.md` (gạch mục đã xong, thêm câu hỏi mới phát sinh).
6. **Ghi nhật ký:** thêm 1 khối vào `skills_lab/learning_log.md`:
   ```
   ## YYYY-MM-DD — <kỹ năng chính>
   - Đã học: 3–5 gạch đầu dòng
   - File đã sửa: ...
   - Câu hỏi mở: ...
   ```
7. **Tự kiểm tra:** frontmatter mỗi SKILL.md vẫn hợp lệ (`name`, `description`), không có link hỏng rõ ràng, không file nào > 400 dòng, không xoá nội dung của người dùng.
8. **Báo cáo ngắn** (3–6 dòng): hôm nay học gì, sửa file nào, 1 điều nên thử trong video tiếp theo.

## An toàn file
- Chỉ ghi trong `skills/`, `skills_lab/`. Không đụng `projects/`, `auto_edit/`, `tools/` (code và dữ liệu sản xuất) trừ khi người dùng yêu cầu.
- Không xoá file; nội dung lỗi thời chuyển xuống mục "Lưu trữ" cuối SKILL.md hoặc `skills_lab/archive/`.
- Nếu ổ D: / thư mục không truy cập được → dừng, báo lỗi, không ghi chỗ khác.
