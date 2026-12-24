---
name: video-skill-learning
description: Quy trình nghiên cứu sâu hằng tuần (1 phiên sáng thứ 7, phạm vi toàn bộ kỹ năng) — nghiên cứu cách các kênh lớn (YouTube, TikTok, Reels, Shorts, phim AI) đang làm video hiện nay rồi cập nhật bộ kỹ năng trong skills. Dùng khi chạy phiên học định kỳ hoặc khi được yêu cầu "cập nhật kỹ năng video".
---

# Video Skill Learning — Giao thức nghiên cứu sâu hằng tuần

## Trạng thái
- version: 2.0 · last_updated: 2026-12-12 · lịch: 1 phiên sâu mỗi thứ 7, phạm vi toàn bộ kỹ năng trong `skills/` (vòng xoay 4 tuần trong `skills_lab/SKILL_INDEX.md`)

Mục tiêu: mỗi tuần bộ kỹ năng trong `skills/` chính xác hơn, cụ thể hơn và bám sát thực tế của các kênh lớn — không phình to bằng lý thuyết chung chung.

## Nguyên tắc
1. **Bằng chứng trước, kết luận sau.** Mỗi điều đưa vào kỹ năng phải có nguồn (link + ngày) hoặc là kết quả thử nghiệm thực tế trong dự án này. Ghi mức tin cậy: `cao` (nhiều nguồn độc lập / số liệu nền tảng chính thức), `trung bình` (1–2 nguồn uy tín), `thấp` (quan sát đơn lẻ, cần kiểm chứng).
2. **Cụ thể, đo được, làm được ngay.** "Cắt mỗi 2–4s ở phần mở đầu Shorts" tốt hơn "giữ nhịp nhanh". Ưu tiên thông số: thời lượng, fps, LUFS, cỡ chữ, vùng an toàn, prompt mẫu, lệnh ffmpeg.
3. **Sửa, đừng chỉ thêm.** Nếu thông tin mới mâu thuẫn với nội dung cũ → cập nhật dòng cũ, ghi lý do vào CHANGELOG của kỹ năng. Giữ mỗi SKILL.md dưới ~400 dòng; chi tiết dài chuyển vào `references/` trong thư mục kỹ năng.
4. **Không sao chép nguyên văn.** Tóm tắt bằng lời của mình; trích dẫn < 15 từ nếu thật cần. Không tải video/ảnh có bản quyền về dự án.
5. **Phục vụ pipeline thật của dự án:** Akool Canvas/Seedance, ComfyUI (Wan 2.2 14B, LTX-2, SeedVR2) trên máy host GPU 24GB — người dùng tự chạy khi GPU rảnh, phiên học chỉ đề xuất thông số/lệnh — laptop RTX 4050 6GB dự phòng, faster-whisper, ffmpeg, Remotion, CapCut. Kỹ năng nào cũng có mục "Áp dụng vào dự án này".
6. **Không bịa.** Không tìm được nguồn → ghi vào `skills_lab/research_queue.md` thay vì đoán.

## Quy trình mỗi phiên (1 phiên sâu sáng thứ 7, ~2–3 giờ)
1. **Đọc trạng thái:** `CLAUDE.md`, `skills_lab/SKILL_INDEX.md` (bảng + vòng xoay 4 tuần), 40 dòng cuối `skills_lab/learning_log.md`, `skills_lab/research_queue.md`. Nhật ký thiếu phiên trước (máy mất kết nối) → dồn phần còn dở vào tuần này.
2. **Chọn trọng tâm tuần** (theo thứ tự):
   a. Toàn bộ mục `[ưu tiên]` trong research_queue (mục cần người dùng chạy thử → ghi "chờ người dùng", không đoán).
   b. 3–4 kỹ năng của vòng tuần này trong SKILL_INDEX; kỹ năng có `last_updated` cũ nhất / `confidence` thấp nhất được đôn lên. Mỗi kỹ năng được nâng cấp ít nhất 1 lần mỗi ~4 tuần.
   c. **Tin mới cả tuần** (luôn làm): model AI video mới, thay đổi thuật toán/chính sách YouTube/TikTok/Instagram, release note CapCut/Premiere/DaVinci/Remotion/ComfyUI/FFmpeg → ghi vào ai-video-generation và kỹ năng bị ảnh hưởng.
   d. **Rà soát chéo:** mâu thuẫn và trùng lặp giữa các kỹ năng (LUFS, vùng an toàn, tên metric nền tảng, tên model/file…); chốt ở một nơi, nơi khác trỏ về.
3. **Nghiên cứu sâu:** ~25–40 lượt WebSearch/WebFetch. Ưu tiên nguồn gốc: blog/trợ giúp chính thức của nền tảng, trang nhà phát triển model (ByteDance Seed, Kuaishou Kling, Google Veo, Alibaba Wan, Lightricks LTX, BFL…), release note/changelog, báo cáo có số liệu (OpusClip, vidIQ, Metricool, Tubular…), breakdown của editor kênh lớn; kênh Việt lớn cho thị trường nội địa. Điều quan trọng đối chiếu ≥ 2 nguồn; đọc nguồn gốc thay vì chỉ đọc tóm tắt thứ cấp. Có thể giao subagent nghiên cứu song song từng chủ đề (brief rõ: câu hỏi, nguồn ưu tiên; trả về = điều mới + nguồn + tháng/năm + mức tin cậy).
4. **Chắt lọc:** quy tắc / checklist / thông số / prompt mẫu / lệnh, mỗi mục kèm `(nguồn: <domain>, <tháng/năm>, tin cậy: …)`. Tóm tắt bằng lời của mình.
5. **Cập nhật file:**
   - Sao lưu trước: copy mọi file sẽ sửa vào `skills_lab/archive/<YYYY-MM-DD>_tuan/`.
   - Sửa bằng script đọc-sửa-ghi (không gõ lại cả file từ kết quả công cụ): sửa dòng lỗi thời (bản cũ còn giá trị → mục "Lưu trữ"), tăng `version`, cập nhật `last_updated`/`confidence`, ghi CHANGELOG có lý do.
   - SKILL.md > ~400 dòng → chuyển chi tiết dài vào `references/` trong thư mục kỹ năng.
   - Cập nhật `SKILL_INDEX.md`, `sources.md` (không trùng), `research_queue.md` (gạch mục xong, thêm câu hỏi mới).
   - Kỹ năng mới chỉ tạo khi thật cần, theo `skills_lab/_template_SKILL.md`, rồi thêm vào SKILL_INDEX và một vòng xoay.
6. **Ghi nhật ký tuần** vào `skills_lab/learning_log.md`:
   ```
   ## YYYY-MM-DD (T7, phiên tuần) — <các kỹ năng chính>
   - Lý do chọn / Đã học (kèm tin cậy) / Tin mới của tuần / Rà soát chéo / Hạn chế
   - File đã sửa (version cũ→mới) + thư mục sao lưu
   - Câu hỏi mở
   ```
7. **Tự kiểm tra:** frontmatter (`name`, `description`) hợp lệ; so số dòng với bản sao lưu (không file nào bị cắt cụt/mất nội dung); không file nào > 400 dòng; không xoá nội dung của người dùng.
8. **Báo cáo** tiếng Việt 5–8 dòng: kỹ năng đã nâng cấp (version cũ→mới), 3 điều mới quan trọng nhất, tin mới đáng chú ý, 1–2 điều nên thử trong video tiếp theo. Phiên chạy tự động → gửi thông báo đẩy kèm tóm tắt.

## An toàn file
- Chỉ ghi trong `skills/`, `skills_lab/`. Không đụng `projects/`, `auto_edit/`, `tools/` (code và dữ liệu sản xuất) trừ khi người dùng yêu cầu.
- Không xoá file; nội dung lỗi thời chuyển xuống mục "Lưu trữ" cuối SKILL.md hoặc `skills_lab/archive/`.
- Nếu ổ D: / thư mục không truy cập được → dừng, báo lỗi, không ghi chỗ khác.

## CHANGELOG
- 2.0 (2026-12-12): đổi từ phiên hằng ngày xoay vòng theo thứ sang 1 phiên nghiên cứu sâu mỗi thứ 7, phạm vi toàn bộ kỹ năng; vòng xoay 4 tuần; 25–40 lượt nghiên cứu, đối chiếu ≥ 2 nguồn, sao lưu `_tuan`, tự kiểm tra số dòng. Lý do: người dùng đổi lịch.
- 1.1 (2026-12-06): nguyên tắc 5 — pipeline có máy host GPU 24GB.
- 1.0 (2026-11-27): bản đầu (phiên hằng ngày).
