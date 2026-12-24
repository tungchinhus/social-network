---
name: retention-editing
description: Dựng video theo hướng giữ chân người xem (retention editing) — nhịp cắt, pattern interrupt, B-roll, zoom, open loop, cấu trúc phần giữa và kết. Dùng khi lên timeline, cắt thô, rà soát nhịp, đọc biểu đồ retention.
---

# Retention Editing

## Trạng thái
- version: 1.2 · last_updated: 2026-12-12 · confidence: trung bình (đọc biểu đồ: cao — trang trợ giúp YouTube/Instagram; nhịp cắt kênh lớn: trung bình — đo 167 video 11/2026; benchmark % xem: thấp–trung bình)

## Nguyên tắc cốt lõi
- **Mỗi khoảnh khắc phải trả lời 1 câu hỏi:** đoạn này giữ người xem hay cho họ lý do rời đi? Clean edit vẫn có thể mất người xem. (nguồn: air.io 10/2026)
- **Cắt nhanh không phải là mục tiêu.** Cắt bỏ thời gian không giúp người xem hiểu, cảm hoặc mong đợi. (nguồn: dreamina.capcut.com 09/2026)
- **Dựng quá tay cũng giết retention** — người xem mệt trước khi hết chủ đề. Năng lượng phải lên xuống có chủ đích. (nguồn: air.io)
- **Nhịp "beat":** với video dài, đặt một điểm kích thích (thông tin mới, hình mới, câu hỏi, SFX, đổi cảnh) khoảng mỗi 20–30s; video ngắn: thay đổi thị giác mỗi 1–3s — khớp số đo kênh lớn (shot median ~2.3s, xem mục "Nhịp cắt đo được"). (nguồn: toptal.com)
- **Nhịp = tốc độ đưa thông tin MỚI, không phải tốc độ cắt.** Không xếp liền nhiều khoảnh khắc "không tiến triển" (đùa, meme, nhắc lại) — tối đa ~1 cái mỗi đoạn. Xen đoạn năng lượng cao với đoạn nói chậm, rõ; đặt nhạc nhỏ dưới đoạn chậm. Tự hỏi: người khác có làm lại được video này mà không cần nghiên cứu không? Nếu có → thiếu nội dung riêng. (nguồn: vidpros.com 02/2026, ý kiến Mario Joos — cựu chiến lược retention của MrBeast — qua bài viết lại, tin cậy: trung bình)
- **Không có con số retention "chuẩn" — so với chính kênh mình.** YouTube Studio so "typical retention" với 10 video gần nhất có độ dài tương tự của kênh; Joos cũng nói mốc "70% thần kỳ" là huyền thoại, chỉ so với video cùng niche. (nguồn: support.google.com đọc 12/2026, tin cậy: cao; vidpros.com 02/2026)
- **Benchmark trên blog chỉ để tham khảo thô** (không công bố dữ liệu, các bảng lệch nhau): % xem trung bình <5 phút ~50–70%, 5–15 phút ~40–55%, 15–30 phút ~30–45%, >30 phút ~25–35%. Một điểm dữ liệu thật: kênh vidIQ (video dài, 16.5M view, 06/2025–06/2026) đạt ~30% xem, AVD ~3:11. (nguồn: vidiq.com 07/2026; lenostube.com 06/2026 — tin cậy: thấp) Bản cũ "40–50% / top 75–85% ở 30s đầu" (descript, coconote) chuyển xuống Lưu trữ.
- **Shorts / Reels — số có công bố cỡ mẫu (đều từ bên bán công cụ, chỉ để định vị thô):** quso.ai (508K Shorts, 1.900+ creator, 12 tháng tới 06/2026): % xem trung bình median ~45%, top 10% ~91%; kênh vidIQ: Shorts ~73,6% (12 tháng tới 06/2026) — chênh nhau lớn → vẫn so với Shorts cùng độ dài của kênh mình. Reels: skip rate (bỏ trong 3s đầu) median 60–65% trên 9,8 triệu Reels của brand 1K–1M follower (H1/2026), giảm dần khi tài khoản lớn hơn. (nguồn: quso.ai 06/2026, vidiq.com 07/2026, socialinsider.io 06/2026 — tin cậy: thấp–trung bình)

## Bộ kỹ thuật
1. **Jump cut / cắt khoảng lặng:** bỏ hơi thở, "ờ", lặp ý. Giữ 2–4 frame đệm để không bị giật tiếng.
2. **Punch-in zoom 110–120%** trên talking head để tạo đổi khung mà không cần cảnh mới.
3. **B-roll minh hoạ đúng câu nói** (nói gì thấy nấy), mỗi B-roll 1–3s.
4. **Pattern interrupt:** đổi góc máy, đổi màu nền, chèn meme/graphic, SFX, tạm dừng nhạc đột ngột.
5. **Open loop:** "lát nữa tôi sẽ chỉ…" rồi trả lời muộn hơn; chapter title tạo tò mò.
6. **J-cut / L-cut:** âm thanh cảnh sau vào trước hình (J) → chuyển cảnh mượt, kéo người xem sang cảnh mới.
7. **Re-hook giữa video — quy tắc thống nhất (2026-12-01, áp dụng cho cả hook-engineering và story-structure-scripting):**
   a. Mặc định video dài: một lời hứa / open loop / pattern interrupt mới mỗi 60–120s, bắt buộc có một cái quanh **2:00–2:30** (gần thời lượng xem TB 2026, metricool 07/2026).
   b. Video ≥ 8 phút: thêm đoạn đặc biệt hấp dẫn ở ~**phút 3** và ~**phút 6** (mẫu MrBeast rò rỉ, tin cậy thấp–trung bình).
   c. Từ video thứ hai trở đi: đọc mục **Dips** trong YouTube Studio của video trước, đặt re-hook ngay trước các điểm rơi thật — số liệu kênh mình thắng mọi mốc chung.
   Mốc cũ "≈30% / ≈60% thời lượng" đã bỏ vì không có nguồn. (tin cậy: thấp–trung bình — tổng hợp, cần kiểm bằng retention kênh mình)
8. **Kết không rò rỉ:** không nói "video đến đây là hết"; chuyển thẳng sang end screen/video gợi ý trước khi nội dung kết thúc hẳn.

## Nhịp cắt đo được ở kênh lớn (short-form, 11/2026)
167 video ngắn mới nhất của 21 creator lớn (giải trí, ẩm thực, thể thao, công nghệ, giáo dục), đo bằng ffmpeg `scdet` ngưỡng 8 + Whisper, dữ liệu CSV mở CC BY 4.0. (nguồn: github.com/shortformkit/short-form-video-hook-study-2026, đo 17/11/2026 — tin cậy: trung bình; mô tả việc kênh lớn làm, **không chứng minh** nhân quả)

| Chỉ số (median) | Reels | TikTok | Shorts |
|---|---|---|---|
| Cut đầu tiên | 2.5s | 2.7s | 2.5s |
| Độ dài shot | 2.2s | 3.1s | 2.3s |
| Cut / phút | 25.5 | 16.9 | 25.4 |
| Có lời trong 2s đầu (video có lời) | 90% | 82% | 81% |
| Có chữ trên khung đầu | 54% | 63% | 58% |

- 53% video cắt lần đầu trong 3s, 14% trong 1s; 13% **không có cut nào** (một take liền vẫn chạy được nếu nội dung tự giữ người xem). ~47% video đăng chéo cả 3 nền tảng.
- Dùng làm khung tham chiếu: Shorts/Reels nói-trước-ống-kính ~2–3s/shot; TikTok chậm hơn ~3s/shot. **Phim AI kể chuyện** không cần 25 cut/phút — giữ 2–6s/shot theo story-structure-scripting, nhưng cut đầu nên tới trong ~2.5s.
- Tự đo video của mình (cùng cách đo, đã chạy thử trên ffmpeg 6.1):
```bash
ffmpeg -i in.mp4 -vf "scdet=threshold=8,metadata=print:key=lavfi.scd.time:file=cuts.txt" -f null -
# cuts.txt: mỗi dòng lavfi.scd.time=<giây> → cut/phút = số dòng ÷ thời lượng × 60; gộp các cut cách nhau < 0.4s
```

## Đọc biểu đồ retention (YouTube Studio — theo trang trợ giúp chính thức)
(nguồn: support.google.com/youtube/answer/9314415, đọc 12/2026 — tin cậy: cao)
- "Key moments" chỉ hiện khi video ≥ 60s và ≥ 100 view; dữ liệu trễ 1–2 ngày; chỉ xem theo từng video.
- **Intro** = % người còn xem sau 30s. Thấp → sửa thumbnail/tiêu đề hoặc 30s đầu cho khớp lời hứa.
- **Top moments** = đoạn gần như không ai rời. Nằm muộn → đưa kiểu nội dung đó lên sớm hơn (khán giả luôn giảm dần).
- **Spike** = xem lại / tua lại / chia sẻ: đoạn hay → làm nhiều hơn; hoặc khó hiểu → làm rõ.
- **Dip** = bỏ qua / rời đi: xem đoạn đó (intro thừa, quảng cáo, đoạn chậm, lặp ý) → cắt hoặc đặt re-hook ngay trước.
- **Đường phẳng** = xem liền mạch; **dốc đều** = mất hứng dần → tăng mật độ thông tin mới (đường luôn giảm nhẹ là bình thường).
- **Typical retention** = so với 10 video gần nhất cùng độ dài của kênh → thước đo chính.
- Đọc % xem cùng tổng phút xem: video 30 phút giữ 35% có thể cho nhiều watch time hơn video 5 phút giữ 70%. (nguồn: vidiq.com 07/2026, tin cậy: trung bình)

## Đọc retention trên Shorts / Reels
- **YouTube Shorts:** "Stayed to watch" = % lượt ở lại qua vài giây đầu (chi tiết + mốc ở hook-engineering); AVD của Shorts tính trên engaged views. (nguồn: support.google.com/youtube/answer/9314415, đọc 12/2026 — cao)
- **Instagram Reels:** biểu đồ retention từng giây + **Skip rate** = % lượt xem bỏ trong 3s đầu (thay View rate từ 08/2025). Average watch time có tính xem lại nên có thể dài hơn chính Reel. Instagram không công bố mốc "tốt" → so với 90 ngày của tài khoản. (nguồn: socialmediatoday.com 08/2025 dẫn Instagram, sociality.io 2026 — trung bình–cao)
- Skip rate cao → sửa 3s đầu (xem hook-engineering); skip thấp nhưng rơi giữa → sửa nhịp thông tin như video dài.

## Checklist rà soát timeline
- [ ] Không có đoạn nào > 5s không đổi hình/âm (Shorts) hoặc > 30s không có beat (video dài).
- [ ] Mỗi phần có mục đích: hiểu / cảm / mong đợi.
- [ ] Loudness đồng đều giữa các clip (xem kỹ năng sound-design).
- [ ] Có ít nhất 1 open loop được trả lời ở nửa sau.
- [ ] Video dài: có re-hook quanh 2:00–2:30 và trước mỗi dip đã biết từ video trước.
- [ ] Không có 2 khoảnh khắc "không tiến triển" (đùa/recap/meme) liền nhau.
- [ ] Kết thúc dứt khoát, có CTA ngắn hoặc chuyển end screen.
- [ ] Short: cut đầu (hoặc đổi khung/chữ) trong ~2.5s; video có lời thì lời bắt đầu ≤ 2s; đã đo cut/phút bằng `scdet` và so với bảng kênh lớn.

## Áp dụng vào dự án này
- `auto_edit/scripts/cut.py` + faster-whisper: tự động cắt khoảng lặng > 0.35s, giữ đệm 80ms.
- `analyze.py`: xuất danh sách đoạn "đứng hình" (không đổi cảnh > N giây) để gợi ý chèn B-roll/zoom — đề xuất dùng `scdet=threshold=8` như nghiên cứu 11/2026 để số cut/phút so được với bảng ở trên (chỉ đề xuất, phiên học không sửa code).
- Remotion: dùng `@remotion/transitions` cho punch-in/whip, tránh lạm dụng transition hoa mỹ.

## Câu hỏi mở
- Mẫu cắt (cutting patterns) cụ thể theo niche: giáo dục, review, phim AI kể chuyện. (12/2026: CSV của nghiên cứu 167 video có cột niche → có thể tự tách số theo niche)
- Benchmark % xem theo độ dài có công bố phương pháp/mẫu (12/2026: đã có quso.ai 508K Shorts + socialinsider 9,8M Reels nhưng đều là bên bán công cụ, không chia theo độ dài).
- Kiểm quy tắc re-hook mục 7 bằng Dips của video dài đầu tiên của dự án.

## Lưu trữ
- (đến 1.0) Mục tiêu retention tham khảo: đa số kênh nhắm 40–50% trung bình; top creator giữ 75–85% ở 30s đầu. (descript.com; coconote — tin cậy thấp) → thay bằng "so với typical retention của kênh".
- (đến 1.0) Re-hook tại ≈30% và ≈60% thời lượng → thay bằng quy tắc thống nhất mục 7.

## CHANGELOG
- 1.2 (2026-12-12): thêm mục "Nhịp cắt đo được ở kênh lớn" (167 video, 11/2026) + lệnh `scdet` tự đo; benchmark Shorts/Reels có cỡ mẫu (quso.ai, vidIQ, socialinsider); mục đọc retention Shorts/Reels (Stayed to watch, Skip rate); checklist short-form. Lý do: phiên tuần (chạy tay) làm vòng B sớm + research_queue "mẫu cắt theo niche", "benchmark có phương pháp".
- 1.1 (2026-12-01): mục đọc biểu đồ viết lại theo trang trợ giúp YouTube (Intro 30s, Top moments, Spike, Dip, typical retention, điều kiện ≥60s/≥100 view); thêm "nhịp = thông tin mới" (Mario Joos); thay benchmark cũ bằng cảnh báo + dải tham khảo thô; hợp nhất mốc re-hook giữa 3 kỹ năng. Lý do: lịch T3 + mục research_queue về re-hook.
- 1.0 (2026-11-27): bản đầu.
