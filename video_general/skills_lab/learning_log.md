# 📓 Learning Log

## 2026-11-27 — Khởi tạo bộ kỹ năng
- Đã học: hook 1.5–3s quyết định giữ chân; retention editing = cắt bỏ thời gian không giúp hiểu/cảm/mong đợi, tránh over-edit; không có model AI video thắng mọi shot — chọn theo shot (Seedance: nhất quán nhân vật, Veo: thoại có âm thanh, Kling: chuyển động/multi-shot); Kling 4.0 (10/2026) sinh tới 30s.
- File đã tạo: 11 kỹ năng trong `skills/`, `skills_lab/*`, `CLAUDE.md`.
- Câu hỏi mở: xem `research_queue.md`.

## 2026-11-27 (phiên 2) — pro-editing-craft, ai-footage-realism
- Đã học: Rule of Six của Murch (cảm xúc 51% > câu chuyện 23% > nhịp 10% > eye trace > 2D > 3D; hy sinh từ dưới lên); continuity editing (cut on action, eyeline, 180°, 30°); J/L-cut; quy tắc shutter 180° và không trộn fps; speed ramp phải có ease, optical flow so với frame blend; dialogue editing với room tone; thông số upload YouTube chính thức; quy trình làm clip AI như thật theo thứ tự upscale → grade → blur → grain + âm nền.
- File đã sửa: skills/pro-editing-craft (mới), skills/ai-footage-realism (mới), sound-design-music 1.1, auto-edit-pipeline 1.1, SKILL_INDEX, sources, research_queue.
- Câu hỏi mở: kiểm chứng quy trình realism bằng nguồn độc lập; upscaler local cho 6GB.

## 2026-11-27 (phiên 3) — Thử nghiệm thực tế
- Đã tạo `tools/realism_test.py` (upscale → grade → blur → grain, nội suy 16→24fps, xuất bản so sánh) và `tools/build_demo_test.py` (demo 15s từ ảnh Dân + thoại sc1, bản hard cut so với J-cut, room tone, -14 LUFS).
- Kết quả: chạy được trên máy (CPU), xuất 1080p24, loudness -13.8 LUFS. Bản "như thật" giảm bão hoà, mềm cạnh, có vignette và grain; J-cut giúp chuyển cảnh liền hơn.
- Lưu ý: ảnh so sánh nên lấy khung giữa shot, không lấy ngay điểm cắt; khi lia máy trong shot phải tránh để vật thể ngoài ý muốn lọt vào khung.

## 2026-11-28 — ai-video-generation (2 mục [ưu tiên]) + tin mới gắn nhãn AI
- Đã học: Seedance 2.5 sinh 4–30s, 1080p tối đa, ref 30 ảnh/10 video/10 audio, audio gốc kèm giá (~0.27 $/s 720p API); ref ảnh/audio miễn phí, ref video tốn tiền → khoá nhân vật bằng ảnh. Seedance 2.5 Flash (12/11) cho nháp rẻ.
- Kling 4.0: 30s, 10 keyframe, 15 Omni ref, API ~0.16/0.24 $/s (720p/1080p); audio gốc chưa rõ. Veo 3.1 vẫn 8s; bậc Lite 0.05–0.08 $/s hợp làm nháp; Sora API được báo ngừng 09/2026.
- Local 6GB: Wan 2.2 TI2V-5B GGUF + lightx2v 4-step cho B-roll; LTX-2 distilled GGUF Q4 + Gemma GGUF có người chạy trên 6GB (RAM ≥32GB) và có audio gốc — sửa nhận định cũ "LTX-2 không hợp 6GB".
- Tin mới: TikTok siết nhãn AI (11/2026), ra Likeness Detection toàn cầu (23/11), công cụ kiểm tra AI dựa C2PA/watermark, cho người xem lọc bớt AI trong For You; YouTube vẫn yêu cầu khai báo nội dung AI trông như thật.
- File đã sửa: skills/ai-video-generation/SKILL.md (1.1→1.2), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md.
- Câu hỏi mở: credit Akool thực tế; đo Wan 5B / LTX-2 GGUF trên RTX 4050; Kling 4.0 audio/API.

## 2026-11-28 (phiên 2, chạy bù lịch T7) — color-grading-look + story-structure-scripting + tin Resolve 21.1
- Đã học: correction và grading là 2 lượt riêng; đọc bằng scope (đen ~0, trắng ~100, R/G/B cân ở vùng trắng, da trên skin-tone line); upscale trước rồi mới khớp màu; Shot Match chỉ là lượt đầu, phải kiểm lại da + vùng đèn/lửa.
- Prompt màu: ghi nhiệt độ màu bằng Kelvin + 1 dòng palette 3–5 màu lặp lại; sinh shot toàn cảnh trước làm reference màu. LUT sáng tạo 30–60% (sửa khuyến nghị cũ 60–80%); web/điện thoại nên nhắm gamma 2.2, gắn tag BT.709.
- Kịch bản (phim AI đoạt giải 2026): ý tưởng 1 câu; 1 nhân vật + vết thương rõ, kết trả lời vết thương; chọn điểm cảm xúc cuối trước; tiền đề là câu hỏi/mâu thuẫn; chủ đề trừu tượng → 1 luật hình ảnh; dồn thời gian vào kịch bản và phong cách hình; phim đoạt giải thường dài 5–8 phút.
- Tin mới: DaVinci Resolve 21.1 (09/2026, free) thêm transform log mới, ACES, trim HDR, tích hợp trợ lý AI (Claude/Codex); Resolve 21 Studio có bộ AI CineFocus/UltraSharpen/Motion Deblur.
- File đã sửa: skills/color-grading-look/SKILL.md (1.0→1.1), skills/story-structure-scripting/SKILL.md (1.0→1.1), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md.
- Câu hỏi mở: look màu của kênh phim AI lớn (chưa có nguồn dữ liệu); thử gamma 2.2 vs 2.4 trên điện thoại.

## 2026-11-29 — Tổng kết tuần (CN): auto-edit-pipeline + rà soát mâu thuẫn + tin CapCut/Remotion
- Đã học: faster-whisper int8 dùng ~2.9GB VRAM (so với ~4.5GB fp16) mà không chậm hơn; batched nhanh ~3.7× nhưng thêm ~1.5GB. large-v3-turbo = decoder 4 lớp, nhanh, giảm chất lượng nhẹ → dùng làm nháp. PhoWhisper (VinAI, 844h tiếng Việt, VIVOS WER 4.67) có bản CT2 cho faster-whisper nhưng chưa so trực tiếp với Whisper gốc → cần A/B.
- FFmpeg 8.x có filter `whisper` (whisper.cpp) nhưng chỉ mốc theo câu → hợp SRT nháp/QC, không thay caption từng chữ. Loudnorm phải 2-pass + `linear=true` + `-ar 48000`.
- Tin mới: Remotion v4.0.464 có `@remotion/effects` (50+ hiệu ứng), Studio tương tác + Agent Skills (11/2026), Media Parser → Mediabunny; CapCut World London 26/11/2026: EditPilot, plugin ChatGPT, agentic editing thử nghiệm, công cụ kiểm tra nội dung AI tạo bằng CapCut/Dreamina.
- Rà soát tuần: lệnh ffmpeg trong ai-footage-realism chạy blur trước LUT và LUT 100% (mâu thuẫn thứ tự của chính nó và color-grading-look 30–60%) → đã sửa; SKILL_INDEX ghi ai-footage-realism 1.0 trong khi file là 1.1 → đã đồng bộ (nay 1.2). Không thấy kỹ năng trùng lặp cần gộp; chưa cần kỹ năng mới.
- Mục [ưu tiên] đo credit Akool: chưa làm được (cần người dùng chạy thử) — giữ nguyên trong queue.
- File đã sửa: skills/auto-edit-pipeline/SKILL.md (1.1→1.2), skills/ai-footage-realism/SKILL.md (1.1→1.2), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-11-29/.
- Câu hỏi mở: A/B ASR tiếng Việt trên audio dự án; ffmpeg trên máy có filter whisper chưa; thử @remotion/effects cho grain.

## 2026-11-30 (T2) — hook-engineering + thumbnail-title-packaging + tin mới model AI video
- Đã học: YouTube Test & Compare cho tối đa 3 phương án tiêu đề/thumbnail/cặp, chỉ desktop + video dài (Shorts không test được), chọn thắng theo watch time chứ không theo CTR, chạy tới ~2 tuần; test tiêu đề mở toàn cầu từ 12/2025.
- Thumbnail bứt phá 06/2026 (vidIQ, 500 video): 69% có mặt (top 50: 80%) nhưng chỉ ~5% mặt phóng đại; 72% có chữ, trung vị 5 từ; 89% có mặt hoặc tương phản cao. Dữ liệu 1of10 (>300k video) cho thấy mặt không tự động thắng — tuỳ niche → phải tự test.
- Hook: TikTok khuyên nêu nội dung trong 3s, điểm hook trong 6s, chữ 5–10 từ/giây; Shorts dùng Viewed vs Swiped away để chẩn đoán hook. Metricool (~800k video): thời lượng xem TB Shorts ~16s, video dài ~2.5 phút (giảm mạnh so với 2025) → giao lời hứa sớm hơn + re-hook quanh phút 2.
- Tin mới (nguồn thứ cấp, tin cậy thấp–trung bình): Gemini Omni 1.2 Flash (05/11/2026, audio gốc, ~0.07 $/s 720p); Kling 4.0 được báo có audio stereo + 4K/HDR qua API (19/11); MiniMax H3 (768p) và LTX-2.5 có trọng số mở; Wan 3.0 chỉ cloud; Veo 3.1 preview ID trên Gemini API ngừng 22/10. Chưa sửa ai-video-generation — để phiên T4 kiểm chứng bằng trang chính thức.
- Mục [ưu tiên] đo credit Akool: vẫn cần người dùng chạy thử — giữ nguyên.
- File đã sửa: skills/hook-engineering/SKILL.md (1.0→1.1), skills/thumbnail-title-packaging/SKILL.md (1.0→1.1), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-11-30/.
- Câu hỏi mở: ngưỡng Viewed vs Swiped away tốt cho kênh phim AI; hook/caption hiệu quả với khán giả VN; open weights mới có chạy 6GB không.

## 2026-11-30 (phiên 2, theo yêu cầu) — story-structure-scripting + shortform-vertical
- Đã học: quy trình viết kiểu Kurzgesagt (nghiên cứu → bảng nguồn → ~12 bản → phác hình → voice trước, dựng sau); kiểm "nhưng/vì vậy" bằng cách viết mỗi beat 1 dòng; tài liệu MrBeast rò rỉ: chốt tiêu đề trước, phút đầu đáp thumbnail, cài đoạn hấp dẫn ở phút 3 và 6 (tin cậy thấp–trung bình).
- Hài ngắn: 1 "game", điều lạ đầu tiên sớm, leo thang ~3 lần, kết bằng cú đảo. Phim AI: shot list → storyboard → animatic rồi mới sinh video; 8–15 shot/phút; 1 chủ thể + 1 hành động + 1 chuyển động máy.
- Nền tảng: Shorts ≤ 3 phút từ 15/10/2024, Shorts > 1 phút dính claim bị chặn toàn cầu; Instagram (30/04/2026) không đề xuất tài khoản chủ yếu đăng lại, chỉ thêm phụ đề không tính là gốc.
- Hạn chế: đa số nguồn kỹ thuật là blog; chưa có nguồn gốc tốt về kênh Việt Nam và unboxing.
- File đã sửa: skills/story-structure-scripting/SKILL.md (1.1→1.2), skills/shortform-vertical/SKILL.md (1.0→1.1), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-11-30/ (đuôi _SKILL và _truoc-phien2).
- Câu hỏi mở: mốc re-hook lệch giữa 3 kỹ năng; xem research_queue.

## 2026-11-30 (phiên 3, theo yêu cầu) — comedy-writing (mới)
- Đã học: buồn cười khi "sai mà an toàn"; từ gây cười đặt cuối, cắt chữ, câu chốt hỏng thì sửa phần dựng; nhại thể loại thì giữ giọng nghiêm; tag và callback.
- Chơi chữ tiếng Việt: từ chung tiếng nghĩa chọi nhau, đồng âm, tách từ ghép, trái nghĩa, đảo trật tự, nói lái (lái thử để tránh nghĩa tục).
- Nhịp dựng: cắt nhanh sang phản ứng hoặc giữ thêm nhịp cho khoảng ngượng; "ngắt trước câu chốt" không phải luật (nghiên cứu lệch nhau).
- Trêu bạn bè: cần tín hiệu "đùa thôi", người bị trêu khó chịu hơn người trêu tưởng; chọc việc làm, không chọc ngoại hình; xin đồng ý trước khi đăng.
- Hạn chế: một số điểm chỉ đọc qua tóm tắt tìm kiếm; chưa có nguồn thực hành hài tiếng Việt; chưa kiểm bằng số liệu kênh.
- File đã sửa: skills/comedy-writing/SKILL.md (mới, 1.0), skills/story-structure-scripting/SKILL.md (1.2→1.3), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-11-30/ (đuôi _truoc-phien3).
- Câu hỏi mở: khuôn hài nào hợp khán giả Việt; A/B nhịp ngắt trước câu chốt.

## 2026-12-01 — retention-editing (+ tin mới AI video)
- Đã học: trang trợ giúp YouTube định nghĩa key moments (Intro = % còn xem sau 30s, Top moments, Spike, Dip, typical retention so với 10 video gần nhất cùng độ dài; cần ≥60s và ≥100 view).
- Không có benchmark retention công khai có phương pháp; bảng của vidIQ/Lenos không công bố dữ liệu → chỉ tham khảo thô, thước đo chính là typical retention của kênh.
- Mario Joos: nhịp = tốc độ đưa thông tin mới, không phải tốc độ cắt; không xếp liền các khoảnh khắc không tiến triển; xen năng lượng cao/thấp.
- Hợp nhất mốc re-hook: mỗi 60–120s, chắc chắn ở 2:00–2:30, thêm phút 3/6 cho video ≥8 phút, rồi chỉnh theo Dips; bỏ mốc 30%/60%.
- Tin mới: Gemini Omni 1.2 Flash (05/11, 15s 720p ~0.07 $/s), MAGI-2 (24/11, 30s 1080p có tiếng, trọng số chưa ra), Kling 4.0 có audio stereo + 4K HDR, LTX-2.5 (08/2026) là bản LTX mới nhất, Sora API dự kiến tắt 24/09/2026; DaVinci Resolve 21.2 (04/11) chủ yếu sửa lỗi + AI assistant xuất khung/thumbnail dạng lưới, 21.1 (08/09) thêm AI assistant và đưa Python scripting sang bản Studio.
- Hạn chế: kỹ năng phụ pro-editing-craft chưa nghiên cứu hôm nay; tin model chủ yếu từ tracker + Wikipedia, chưa từ trang hãng.
- File đã sửa: skills/retention-editing/SKILL.md (1.0→1.1), skills/ai-video-generation/SKILL.md (1.2→1.3), skills/hook-engineering/SKILL.md và skills/story-structure-scripting/SKILL.md (chỉ thêm tham chiếu re-hook, không tăng version), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-12-01/.
- Câu hỏi mở: kiểm quy tắc re-hook bằng Dips của video dài đầu tiên; ngày ra trọng số MAGI-2; AI assistant của Resolve làm được gì cho dựng.

## 2026-12-02 (T4) — ai-footage-realism (+ ai-video-generation, tin mới)
- Đã học: colorist độc lập (Frame.io) cũng làm blur nhẹ trước grain để grain là thứ sắc nhất; chỉnh grain ở opacity 100% rồi hạ về ~30%, áp một lần cho cả timeline. Grain đơn sắc, chỉ ở vùng trung tính ít bị nén vỡ hơn (tin cậy thấp).
- Giao hàng: YouTube nén lại mọi file; một bài test 2021 cho thấy bản tải lên 4K được VP9 ~8 Mbps so với ~1 Mbps cho 1080p → video dài có grain nên thử xuất 4K, nhưng phải upscale trước rồi mới grade/blur/grain.
- SeedVR2 local: 3B GGUF + offload CPU + blocks_to_swap 32 + VAE tiling; batch_size 4n+1, ≥5 để ổn định theo thời gian. README không có số cho 6GB → cần đo.
- Tin mới: Google Flow ngừng Veo 3.1 Fast/Quality + Omni Flash 1.1 ngày 05/12/2026 (trang Google, tin cậy cao), chỉ còn Veo 3.1 Lite + Omni Flash 1.2; Vertex vẫn có Veo 3.1 tới ≥05/2027; Gemini API chuyển Omni 1.1 → 1.2 từ 03/12. Wan3.0 (07/08) 30s, nhiều loại đầu vào, chỉ cloud beta. MiniMax H3 base có trọng số; Magic Hour ghi Seedance 2.5 có 4K (chưa xác nhận).
- Mục [ưu tiên] đo credit Akool: vẫn cần người dùng chạy thử — giữ nguyên.
- File đã sửa: skills/ai-footage-realism/SKILL.md (1.2→1.3), skills/ai-video-generation/SKILL.md (1.3→1.4), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-12-02/.
- Câu hỏi mở: đo SeedVR2 trên RTX 4050; A/B grain 1080p vs 4K sau nén; Seedance 4K thật hay upscale; chưa tìm được nguồn VFX độc lập về lens distortion cho clip AI.

## 2026-12-02 (phiên 2, 09:07) — captions-subtitles (+ auto-edit-pipeline, tin mới)
- Lý do chọn: phiên T4 sáng nay đã làm ai-video/realism; mục [ưu tiên] Akool vẫn cần người dùng → chọn kỹ năng cũ nhất chưa từng cập nhật (captions-subtitles 1.0, 27/11).
- Đã học: chuẩn phụ đề tiếng Việt của Netflix (12/2025): ≤42 ký tự/dòng, ≤2 dòng, 17 ký tự/giây (trẻ em 13), mỗi phụ đề 0,83–7s, ngắt dòng kim tự tháp, quy tắc số/dấu …/gạch hội thoại.
- Vùng an toàn có nguồn: TikTok template (trên 240, dưới 660 — tới ~1014 khi caption 4 dòng + anchor, cột nút phải 180px); Meta gộp Reels+Stories từ 03/2026 (14% trên, tới 35% dưới, 6% hai bên); YouTube chỉ có overlay PNG. → hộp chung x 120–900, y 270–1250; vị trí cũ 60–70% chiều cao bị đưa vào Lưu trữ vì chạm vùng nút/caption.
- Remotion createTikTokStyleCaptions: breakOnSilenceAfterMilliseconds (4.0.514) và pageBreakAfter (4.0.517) — dự án đang ở 4.0.547 nên dùng được ngay.
- Tin mới: CapCut plugin ChatGPT/Codex chạy từ 30/11/2026 (chỉ Mỹ); Premiere 27.0 (10/11/2026) — AI Assistant beta, Generate Music/SFX/Soundscape, Separate Crosstalk, Color Mode; không có tính năng caption mới.
- Hạn chế: số Meta và TikTok lấy qua bài tổng hợp có dẫn template gốc, chưa đọc trực tiếp trang Meta; chưa có dữ liệu kiểu caption cho khán giả VN.
- File đã sửa: skills/captions-subtitles/SKILL.md (1.0→1.1), skills/auto-edit-pipeline/SKILL.md (1.2→1.3), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-12-02_phien2/.
- Câu hỏi mở: số px chính thức cho Shorts; tốc độ đọc cho caption karaoke; caption kiểu nào hợp khán giả Việt.

## 2026-12-04 (T6) — shortform-vertical (+ sound-design-music, tin mới nền tảng)
- Lý do chọn: lịch T6; mục [ưu tiên] Akool vẫn cần người dùng chạy thử; phụ chọn sound-design-music vì cũ nhất (27/11) và có câu hỏi mở về loudness Shorts.
- Đã học: YouTube giảm đề xuất Shorts reup của creator khác từ 01/10/2026 (sửa nhỏ/template/lồng tiếng tả cảnh không tính; cắt từ video của mình không ảnh hưởng); làm rõ 3 nhóm "inauthentic" không kiếm tiền (16/07/2026); YPP từ 01/02/2027: kênh mới 8.000 giờ hoặc 20 triệu view Shorts/90 ngày, doanh thu quảng cáo Shorts cần ≥10 triệu view/90 ngày (blog.youtube, tin cậy cao).
- TikTok (newsroom 03/2026): bắt buộc nhãn cho AI trông như thật, thêm watermark ẩn + C2PA, thử thanh trượt giảm nội dung AI trên For You. Các bài "thuật toán TikTok 2026" không có nguồn chính thức → ghi tin cậy thấp.
- Instagram: 3 tín hiệu Reels Mosseri xác nhận — thời gian xem, likes/reach, sends/reach; "giữ 3 giây" không phải tín hiệu chính thức.
- Loudness: không nền tảng nào công bố mục tiêu cho TikTok/Reels; YouTube ≈ -14 LUFS chỉ hạ không tăng → bỏ dải -14 đến -12, chốt master -14 LUFS / -1 dBTP.
- Tin mới: Made on YouTube 2026 — Shorts series (mùa/tập cho microdrama), trợ lý dựng AI dạng chat dùng Gemini Omni (chưa có ngày).
- Hạn chế: luật reup đọc qua bài tóm tắt (ppc.land, androidauthority), chưa mở thread gốc; số thời lượng là khảo sát tự khai; chưa có số đo loudness thật.
- File đã sửa: skills/shortform-vertical/SKILL.md (1.1→1.2), skills/sound-design-music/SKILL.md (1.1→1.2), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-12-04/.
- Câu hỏi mở: luật nội dung gốc của TikTok; ngày ra Shorts series; tự đo loudness Shorts lớn.

## 2026-12-05 (T7) — color-grading-look (+ tin mới AI video)
- Lý do chọn: lịch T7; mục [ưu tiên] Akool vẫn cần người dùng chạy thử; color-grading-look cũ nhất (28/11) và có câu hỏi gamma 2.2/2.4 trong hàng đợi. Phụ story/comedy không làm hôm nay để giữ chất lượng.
- Đã học: gamma xem khi grade chọn theo **phòng làm việc** (tối → 2.4, sáng vừa → 2.2), không theo nơi giao hàng; cài đặt gamma xem không đổi file xuất; cần bản web sáng hơn thì thêm node 2.4→2.2 ở timeline khi render. Sửa dòng cũ "nhắm sRGB 2.2 cho web" (chuyển xuống Lưu trữ).
- Mac không Reference Mode hiển thị ~1.96; YouTube được báo cáo gắn lại tag 1-1-1; Rec.709-A chỉ để khớp QuickTime → dự án Windows không dùng.
- Khớp màu tự động: skimage match_histograms chỉ hợp khi hai shot cùng nội dung/ánh sáng; đề xuất tính trên 1 khung rồi áp cả clip, trộn 50–70% (tin cậy thấp, cần thử).
- Tin mới: MiniMax H3 base mở trọng số chỉ 768p (2K là module API), giấy phép loại trừ Mỹ/Anh/EU/Hàn; Pika H3 Flex (05/11, 33B, open, ComfyUI, 5–15s, audio 32kHz) + Pika Enact (19/11) — đều quá lớn cho RTX 4050. Resolve 21 Color page: Layer List View, Group Color Grade Versions, Magic Mask Render in Place.
- Hạn chế: nguồn gamma là forum/FAQ colorist (2017–2024), chưa có dữ liệu đo trên điện thoại; chưa đọc lại bài Cullen Kelly gốc; không tìm được tin Resolve 21.3/22.
- File đã sửa: skills/color-grading-look/SKILL.md (1.1→1.2), skills/ai-video-generation/SKILL.md (1.4→1.5), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-12-05/.
- Câu hỏi mở: A/B gamma 2.2 vs 2.4 trên điện thoại sau nén; thử histogram match vs Shot Match; look màu kênh phim AI.

## 2026-12-06 — chuyển cấu hình GPU sang máy host 24GB (theo yêu cầu người dùng, không phải phiên học)
- Máy host GPU 24GB thành nơi chạy ComfyUI chính; người dùng tự bật khi GPU rảnh, không có job tự chạy/lên lịch. Laptop RTX 4050 6GB: dựng, Whisper, Remotion, dự phòng ComfyUI.
- Code mới/sửa (theo yêu cầu): tools/setup_host_24gb.ps1, start_host_comfyui.ps1, gpu_idle_check.py, comfy_client.py, comfy_host.txt, setup_models.py (profile host24/laptop6: wan14b_i2v/t2v, ltx2, seedvr2), 2 script ComfyUI của video Hạ Long; HOST_24GB_SETUP.md; ghi chú đầu LOCAL_GPU_SETUP.md, tools/setup_comfyui_local.ps1, CLAUDE.md.
- Skills: ai-video-generation 1.6, ai-footage-realism 1.4, auto-edit-pipeline 1.4, video-skill-learning (nguyên tắc 5). Tên file model đối chiếu trang Hugging Face 12/2026; thông số 24GB chưa đo trên máy thật.
- Bản sao trước khi sửa: skills_lab/archive/2026-12-06_host24/.
- Bổ sung 2026-12-06: host = RTX PRO 4000 Blackwell 24GB + 96GB RAM → ghi yêu cầu driver R570+/PyTorch cu128 (setup_host_24gb.ps1 tự kiểm tra), bỏ cảnh báo page file, ước tính tốc độ thấp hơn RTX 3090, gợi ý thử FP4. Bản trước: skills_lab/archive/2026-12-06_host24/truoc_rtxpro4000/.
- Bổ sung 2026-12-06: thêm hệ thống đơn hàng thử nghiệm tools/orders/ + ORDER_SYSTEM.md (theo yêu cầu người dùng); đã chạy thử với máy chủ giả lập trên máy người dùng (Claude giả lập), sửa lỗi ghép audio với ffmpeg 4.4.

## 2026-12-06 (CN) — tổng kết tuần + auto-edit-pipeline (+ tin mới LTX)
- Lý do chọn: lịch CN; 2 mục [ưu tiên] (credit Akool, đo trên host) cần người dùng chạy thử → làm mục queue tự nghiên cứu được: phiên bản faster-whisper, LTX-2.3/2.5 cho ComfyUI.
- Đã học: faster-whisper mới nhất vẫn 1.2.1 (31/10/2025), cần CUDA 12 + cuDNN 9. FFmpeg 9.1 (20/11/2026) là bản mới nhất; 9.0 xoá tuỳ chọn NVENC cũ (lệnh trong skills đã đúng cú pháp p1–p7); 9.1 có `fruc_vulkan` nội suy khung bằng NVIDIA Optical Flow — ứng viên thay RIFE, chưa thử.
- Tin mới: LTX-2.3 (22B) có checkpoint fp8 all-in-one cho ComfyUI; LTX-2.5 (22B) dùng int8 convrot trong ComfyUI, repo có bản nvfp4 hợp Blackwell của host; VAE diffusion rất nặng → có VAE conv dự phòng; giấy phép miễn phí < 10 triệu USD doanh thu. Tracker 01–06/12 không có model video mới. YouTube: mọi creator đổi được thumbnail Shorts (12/2026, nguồn thứ cấp).
- Rà mâu thuẫn tuần: LUFS (-14/-1) và model ASR thống nhất giữa sound-design-music, captions-subtitles, auto-edit-pipeline; AAC 384k vs 320k không mâu thuẫn thực chất. Không gộp kỹ năng; chưa cần kỹ năng mới.
- Hạn chế: không có số VRAM chính thức cho LTX-2.3/2.5; yêu cầu GPU của `fruc_vulkan` chưa có tài liệu gốc; tin YouTube từ nguồn thứ cấp.
- File đã sửa: skills/auto-edit-pipeline/SKILL.md (1.4→1.5), skills/ai-video-generation/SKILL.md (1.6→1.7), skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-12-06_cn/.
- Câu hỏi mở: fruc_vulkan vs RIFE; LTX-2.5 nvfp4 trên host; xác nhận thumbnail Shorts bằng trang YouTube.

## 2026-12-06 — visual-style-trends (kỹ năng mới, theo yêu cầu người dùng)
- Đã học: xu hướng lớn là "bằng chứng có con người" — lo-fi flash, grain, analog, ảnh tiết chế; "cinematic" chung chung giảm (Envato 15,7% → 9,1%), chỉ đạo bằng thuật ngữ máy ảnh tăng. Bố cục cô lập trung tâm + khoảng trống, góc 3/4, tỉ lệ 3:4 tăng; màu Earthen Glow.
- Hiệu ứng video: speed ramp, beat sync, glitch chỉ ở giây đầu, retro film, VHS, kinetic type, collage giấy, loop, kính mờ — nguồn không có số liệu → tin cậy thấp–trung bình. Hài siêu thực + nội dung đời thường/bản địa được Adobe, TikTok, Dreamstime cùng nhắc.
- Đặt "ngân sách hiệu ứng" của dự án (hiệu ứng mạnh chỉ ở hook và ≤1 lần/15–20s; phim AI không glitch) — quy tắc tự đặt, cần A/B.
- 5 lệnh ffmpeg (glitch, film, VHS, chớp trắng, speed ramp) đã chạy thử trên ffmpeg 6.1 với clip giả lập.
- Hạn chế: chưa có Pinterest/TikTok/Adobe bản 2027; chưa quan sát trực tiếp kênh VN.
- File: tạo skills/visual-style-trends/SKILL.md (1.0); sửa skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-12-06_visual/.

## 2026-12-12 (T7, phiên tuần đầu tiên — vòng A) — thumbnail-title-packaging, hook-engineering, shortform-vertical, pro-editing-craft (+ tin mới AI video, captions, giao thức)
- Lý do chọn: lịch đổi sang 1 phiên sâu mỗi thứ 7 → vòng A gồm 4 kỹ năng cũ nhất (27–30/11); dồn các mục của phiên 07/12 (đã sao lưu vào archive/2026-12-07/ nhưng không ghi được vì máy mất kết nối). 2 mục [ưu tiên] cũ (credit Akool, đo trên host) vẫn chờ người dùng chạy thử.
- Đã học:
  - Thumbnail tuỳ chỉnh Shorts: YPP từ 24/07/2026 (blog.youtube), mọi creator ~23/11, app điện thoại ~27/11 (thứ cấp); trang trợ giúp: 9:16 2160×3840, Shorts dọc dùng ảnh 16:9 bị thay bằng 4:5 tự sinh; vẫn không A/B thumbnail Shorts (cao/trung bình).
  - Shorts series đã phát hành: serial/non-serial, chỉ Shorts ≤ 180s, nút Watch series, lên Search/Recommended shows/Continue watching (cao).
  - Video A/B ≤ 3 bản dựng (Shorts trước, so retention, 7 ngày tự chọn) + dynamic thumbnails (3 ảnh, YouTube chọn theo người xem): công bố 23/09, blog 16/11, chưa phát hành; 80.lv ghi 2027 (trung bình).
  - Metric Shorts đổi tên "Stayed to watch" (cao); mốc 70–90% từ Galloway 2023 (cũ); Get feedback trong luồng tải Short + Ask Studio góp ý bản nháp (trung bình–cao).
  - Nhãn AI: YouTube overlay trên Shorts + tự gắn + nhãn vĩnh viễn với C2PA (05/2026); Instagram 02/12: thiếu nhãn AI chân thực (cả ảnh) → mất đề xuất, tái phạm mất cả hồ sơ (cao); TikTok: Manage topics AI vẫn "đang thử", nội dung không gốc không vào FYF (cao).
  - Nội suy khung: ComfyUI có template FILM/RIFE gốc; GIMM-VFI cho chuyển động nhanh; `fruc_vulkan` cần Ampere+ (laptop 4050 + host đều đủ), không chạy trong WSL (trung bình–cao).
- Tin mới của tuần: FLUX 3.1 Video (09/12, 8 ref, 5–20s có audio); Seed Audio 1.5 (30/11, video→audio, lồng tiếng 30+ ngôn ngữ, tách track); pi-H3 1.5 (02/12, H3 I2V 2/4 bước, số đo trên RTX 3090 24GB → ứng viên cho host); ComfyUI 0.47.0–0.48.2 (Seed Audio, OmniHuman 2.0, LTX Shot Edit/Compositing, Wan HappyWan, FLUX 3.1 Video); MAGI-2 flagship vẫn chưa mở trọng số; Kling 4.0 4K ~0,44–0,55 $/s (nhà bán lại); Resolve 21.2.1 (02/12); Premiere 27.0 (Color Mode, AI Assistant, yêu cầu VRAM tối thiểu); Remotion đang chuẩn bị v5 (breaking) — chưa phát hành.
- Rà soát chéo: đổi tên metric Viewed vs Swiped away → Stayed to watch ở hook-engineering + shortform-vertical; luật nhãn AI thống nhất giữa shortform-vertical, ai-video-generation (dòng Meta/YouTube sửa theo nguồn 05 & 12/2026) và captions-subtitles (vùng nhãn đè lên video); ví dụ "làm 100% trên laptop 6GB" trong hook-engineering lỗi thời sau khi có host → đã sửa. Không gộp kỹ năng, không tạo kỹ năng mới.
- Hạn chế: mốc "mọi creator"/app điện thoại của thumbnail Shorts từ nguồn thứ cấp; ngày Video A/B không chắc; giá FLUX 3.1 Video chưa đọc; số pi-H3 là của tác giả trên 3090; chưa đọc bài gốc Instagram; tin công cụ (Resolve/Premiere/Remotion) mới ghi vào queue, sẽ vào auto-edit-pipeline ở vòng C. ~30 lượt tìm kiếm/đọc, không dùng subagent.
- File đã sửa: video-skill-learning 1.1→2.0, thumbnail-title-packaging 1.1→1.2, hook-engineering 1.1→1.2, shortform-vertical 1.2→1.3, pro-editing-craft 1.0→1.1, ai-video-generation 1.7→1.8, captions-subtitles 1.1→1.2; skills_lab/SKILL_INDEX.md (lịch tuần + vòng 4 tuần), sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-12-12_tuan/.
- Câu hỏi mở: thử Video A/B ngay khi mở; baseline Stayed to watch; pi-H3 1.5 trên host; so RIFE/FILM/GIMM/fruc_vulkan; Seed Audio 1.5 cho clip câm; CLAUDE.md còn ghi "hằng ngày" (người dùng sửa).

## 2026-12-12 (T7, phiên chạy tay — vòng B làm sớm) — retention-editing, color-grading-look, story-structure-scripting, comedy-writing (+ tin mới, shortform, visual-style)
- Lý do chọn: phiên vòng A đã chạy sáng cùng ngày (giao thức 2.0, mục dồn 07/12 đã xong) → lần chạy tay này không lặp vòng A mà làm 4 kỹ năng có last_updated cũ nhất (30/11, 30/11, 01/12, 05/12) = vòng B; lịch lùi: 19/12 làm vòng C. Mục [ưu tiên] còn lại đều chờ người dùng chạy thử (credit Akool, đo host, Video A/B).
- Đã học:
  - Nhịp cắt kênh lớn (167 video, 21 creator, 11/2026, scdet + Whisper): cut đầu median ~2.5s, shot median 2.2s Reels / 2.3s Shorts / 3.1s TikTok, ~25 cut/phút (TikTok ~17), 84% video có lời nói trong 2s đầu, 58% có chữ ở khung đầu, 13% không có cut nào (trung bình — mô tả, không nhân quả).
  - Benchmark có cỡ mẫu: Shorts % xem median ~45% (quso 508K), Reels skip rate median 60–65% (socialinsider 9,8M) — đều bên bán công cụ (thấp–trung bình). Instagram Skip rate = bỏ trong 3s đầu.
  - Mosseri: lời trích trực tiếp 01/2025 xác nhận watch time, likes/reach, sends/reach (cao); 11/2026: sends per reach quan trọng nhất cho tài khoản mới, IG dựa vào watch time ít hơn đối thủ, tài khoản nhân vật AI phải tự gắn nhãn (trung bình).
  - Màu: bài gốc Cullen Kelly 2019 nói về **gamma bản giao web 2.2**, không mâu thuẫn gamma xem theo phòng (Lars Borg/Adobe: 2.2 phòng sáng, 2.4 kiểm soát, 2.6 rạp) → đóng câu hỏi. Khối style màu (hex + tỉ lệ sáng) trong prompt (thấp–trung bình). Premiere 27.0 Color Mode thay panel Lumetri (cao).
  - Kịch bản: Johnny Harris — kịch bản 2 cột lời|hình, viết liền 3–4 ngày, radio edit → khoá hình (trung bình); Zaidan (MIT OCW 2015) — phép thử lớp 8/tiến sĩ, hình bổ sung không lặp lời, ngộ nhận → lật (cao). Khung microdrama 60–120s: 1 cú đảo/tập, cliffhanger không giải trong tập (trung bình). Khung unboxing/review 6 nhịp (thấp–trung bình).
  - Hài: callback 1–2 lần, lần cuối "đóng sách" (trung bình); 3 công cụ Vorhaus — quy tắc 3, phản ứng lạc chỗ, cặp đối lập (trung bình).
- Tin mới của tuần: HappyWan (Alibaba, 07–08/12) 45s/lần, ≤1080p, 70 ref, ~0,10 $/s 720p trên fal.ai; tin đồn Seedance 2.6 (45s, 70 ref) / Seedance 3.0 lùi 02/2027 / Kling 4.5 (thấp); Agnes Video 3.0 Preview 15s 1080p 0,08 $/s (PR); TikTok newsroom 04/12: Likeness Detection tung toàn cầu + công cụ kiểm nội dung AI của TikTok (cao); TikTok Next 2027 (10/12): lore drops, fluency, sống chậm; Resolve 21.2 (Gen 6 LUT), Premiere 27.0 Color Mode. ComfyUI: không thấy bản sau 0.48.2 trên changelog.
- Rà soát chéo: gamma 2.2/2.4 (color-grading-look) hết mâu thuẫn giữa dòng hiện hành và dòng Lưu trữ; nhịp "1–3s" của retention-editing khớp số đo mới và được nối với "2–6s/shot" của story-structure-scripting (phim AI là ngoại lệ có chủ đích); mốc Likeness Detection trong ai-video-generation sửa theo nguồn chính thức; series (story) trỏ sang Shorts series (shortform). Không gộp, không tạo kỹ năng mới.
- Hạn chế: không dùng subagent; ~30 lượt tìm/đọc; trang newsroom TikTok lỗi khi đọc (dùng đoạn trích trang chính thức trong kết quả tìm kiếm); benchmark retention đều từ bên bán công cụ; khung unboxing chưa có số liệu; nguồn hài Việt vẫn chưa có; Veritasium chưa có nguồn gốc (bài MIT là của George Zaidan).
- File đã sửa: retention-editing 1.1→1.2, color-grading-look 1.2→1.3, story-structure-scripting 1.3→1.4, comedy-writing 1.0→1.1, ai-video-generation 1.8→1.9, shortform-vertical 1.3→1.4, visual-style-trends 1.0→1.1; skills_lab/SKILL_INDEX.md (bảng + lịch lùi 1 vòng), sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-12-12_tuan2/.
- Câu hỏi mở: tự đo cut/phút video của dự án bằng scdet; HappyWan cho cảnh 45s một take; thử Shorts series 3–5 tập; khối style màu trên video phim AI kế tiếp; nguồn hài Việt; Veritasium.

## 2026-12-19 (T7, phiên tuần — vòng C) — sound-design-music, captions-subtitles, ai-footage-realism, auto-edit-pipeline (+ tin mới AI video)
- Lý do chọn: lịch vòng C (đã dời lên 19/12 vì vòng B làm sớm); ai-footage-realism và auto-edit-pipeline cũ nhất (06/12). Giao thức 2.0 + lịch thứ 7 đã đổi từ 12/12; các mục dồn của phiên 07/12 (thumbnail Shorts, Shorts series, Video A/B, pi-H3 1.5, ComfyUI 0.47) đã xong ở phiên 12/12 → không lặp. Mục [ưu tiên] còn lại (credit Akool, đo host, Video A/B) vẫn chờ người dùng.
- Đã học:
  - Loudness: kiểm lại — chưa nền tảng nào công bố LUFS (cao); lệnh loudnorm mẫu trong sound-design-music thiếu offset/linear/-ar 48000 → sửa, trỏ về auto-edit-pipeline.
  - Âm thanh AI: Seed Audio 1.5 lồng tiếng sang 30 ngôn ngữ có tiếng Việt, API BytePlus, tách track (trung bình–cao; giá bán lại thấp); ElevenLabs v4 90+ ngôn ngữ (cao); quy tắc mới: âm gốc model video là nháp, thoại thay bằng Voice ID khoá.
  - Vùng an toàn: Meta Ads Guide đọc trực tiếp 14/35/6% (cao, số cho quảng cáo); YouTube Shorts đo từ overlay: trên 288, dưới 672, phải 192px (trung bình) → hộp chung đổi x 120–888 / y 288–1248.
  - Tốc độ đọc karaoke: không có chuẩn; nghiên cứu phụ đề cho thấy hiểu giảm khi tăng cps, người khiếm thính thích dòng 6–12 từ → quy tắc tạm (thấp).
  - Realism: node SeedVR2 cần bản sửa VRAM cho PyTorch 2.9+; FlashVSR Full 12–16GB / Tiny 8–12GB; `fruc_vulkan` cần `VK_NV_optical_flow` (tài liệu FFmpeg, cao) — lệnh mẫu chưa chạy.
  - Công cụ: Remotion 5 chưa ra (4.0.548), 6 package bị bỏ, telemetry chỉ cho license công ty (cao); Resolve 21.2.2 + AI Assistant MCP chỉ Studio/16GB VRAM; Premiere 27.0 cần Win 11 24H2; faster-whisper vẫn 1.2.1, WhisperX 3.8.6, PhoASR có dấu câu (trung bình).
- Tin mới của tuần: Kling 4.5 Preview (14/12, 3–45s, Draft 480p, API doanh nghiệp); Seedance 2.6/2.6 Flash (16/12, 4K gốc, bảng giá BytePlus ~0,24/0,60/0,97 $/s; 30s/50 ref theo Dreamina — bác tin đồn 45s/70 ref; API mở hay chưa còn lệch nguồn); ComfyUI 0.48.3–0.49.0 (Kling 4.5, ACE Music V1 Flash); giá FLUX 3.1 Video chính thức; Instagram "Captured with a camera" + cảnh báo trước khi đăng; YouTube/TikTok không có thay đổi lớn trong tuần (Video A/B vẫn chưa phát hành, TechCrunch ghi 2027).
- Rà soát chéo: lệnh loudnorm (sound vs auto-edit) thống nhất; yêu cầu GPU `fruc_vulkan` (auto-edit "RTX 20+" vs pro-editing-craft "Ampere+") → theo tài liệu FFmpeg; ai-video-generation tự mâu thuẫn "H3 33B quá lớn cho 24GB" vs dòng pi-H3 → sửa (FL2VA int8 vừa khi offload TE); hộp an toàn ở captions + đề xuất Captions.tsx trong research_queue cập nhật cùng số. Không gộp, không tạo kỹ năng mới.
- Hạn chế: dùng 3 subagent song song (nền tảng/captions, công cụ/âm thanh, model AI) + ~10 lượt tìm/đọc tự làm (~70 lượt tổng); trang changelog docs.comfy.org chỉ đọc được bản cache cũ; số px YouTube là số đo của bên thứ ba; VRAM tối thiểu Premiere 27.0 chưa đọc được; giá Seedance 2.6 lệch giữa nguồn; chưa đọc trang Blackmagic gốc.
- File đã sửa: sound-design-music 1.3→1.4, captions-subtitles 1.2→1.3, ai-footage-realism 1.4→1.5, auto-edit-pipeline 1.5→1.6, ai-video-generation 1.9→2.0; skills_lab/SKILL_INDEX.md, sources.md, research_queue.md, learning_log.md. Bản sao trước khi sửa: skills_lab/archive/2026-12-19_tuan/ (kèm script sửa edit_week_2026-12-19.py).
- Câu hỏi mở: giá/API Seedance 2.6 trên Akool; Kling 4.5 nói tiếng Việt; H3 FL2VA + offload trên host; FlashVSR vs SeedVR2; PhoASR A/B; chụp màn hình kiểm hộp an toàn mới. Vòng D (26/12): visual-style-trends, channel-brand-spec, youtube-research, hyperframes-motion.
