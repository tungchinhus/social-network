# -*- coding: utf-8 -*-
# Phiên học tuần 2026-12-19 (vòng C) — sửa tại chỗ bằng đọc-sửa-ghi. Mỗi thao tác phải khớp đúng 1 chỗ.
import sys, io, os
ROOT = sys.argv[1]
def P(rel): return os.path.join(ROOT, rel)
def rd(rel):
    with io.open(P(rel), encoding='utf-8') as f: return f.read()
def wr(rel, s):
    with io.open(P(rel), 'w', encoding='utf-8', newline='') as f: f.write(s)

class Doc:
    def __init__(self, rel):
        self.rel = rel; self.s = rd(rel)
        self.nl = '\r\n' if '\r\n' in self.s else '\n'
        self.lines = self.s.split(self.nl)
    def _idx(self, prefix):
        hits = [i for i, l in enumerate(self.lines) if l.startswith(prefix)]
        if len(hits) != 1: raise SystemExit('%s: prefix %r khớp %d dòng' % (self.rel, prefix, len(hits)))
        return hits[0]
    def replace_line(self, prefix, new): i = self._idx(prefix); self.lines[i:i+1] = new.split('\n')
    def append_line(self, prefix, suffix): i = self._idx(prefix); self.lines[i] = self.lines[i] + suffix
    def sub_in_line(self, prefix, old, new):
        i = self._idx(prefix)
        if self.lines[i].count(old) != 1: raise SystemExit('%s: %r không khớp 1 lần trong dòng' % (self.rel, old))
        self.lines[i] = self.lines[i].replace(old, new)
    def before(self, prefix, text): i = self._idx(prefix); self.lines[i:i] = text.split('\n')
    def after(self, prefix, text): i = self._idx(prefix); self.lines[i+1:i+1] = text.split('\n')
    def end(self, text):
        while self.lines and self.lines[-1] == '': self.lines.pop()
        self.lines += text.split('\n') + ['']
    def save(self):
        s = '\n'.join(self.lines).replace('\r\n', '\n')
        if self.nl == '\r\n': s = s.replace('\n', '\r\n')
        wr(self.rel, s)

# ---------------- sound-design-music 1.3 -> 1.4 ----------------
d = Doc('skills/sound-design-music/SKILL.md')
d.replace_line('- version: 1.3', '- version: 1.4 · last_updated: 2026-12-19 · confidence: trung bình (loudness: cao rằng TikTok/Meta chưa công bố mục tiêu; công cụ âm thanh AI: trung bình, chưa thử trong dự án)')
d.after('(nguồn: forasoft.com, 06/2026', '- Kiểm lại 19/12/2026: vẫn **không có** tuyên bố chính thức 2025–2026 nào của TikTok, Instagram hay YouTube về mục tiêu LUFS; các dải -9…-14 LUFS cho TikTok/Reels trên mạng đều là số bên thứ ba → giữ quy tắc -14/-1 bên dưới. (nguồn: forasoft.com 2026 + tìm trên trang trợ giúp chính thức 12/2026 — tin cậy: cao rằng chưa có số chính thức)')
d.replace_line('# Chuẩn hoá 2 pass bằng loudnorm', '# Chuẩn hoá 2 pass — lệnh đầy đủ (offset, linear=true, -ar 48000) chốt ở auto-edit-pipeline mục "Loudness 2-pass"')
d.replace_line('ffmpeg -i in.wav -af loudnorm=I=-14:TP=-1:LRA=11:measured_I=', 'ffmpeg -i in.wav -af "loudnorm=I=-14:TP=-1:LRA=11:measured_I=...:measured_TP=...:measured_LRA=...:measured_thresh=...:offset=...:linear=true" -ar 48000 out.wav')
d.before('## Áp dụng vào dự án này', '''## Âm thanh AI cho clip AI & lồng tiếng (cập nhật 12/2026)
- **Âm thanh gốc của model video là bản nháp, không phải bản mix.** Seedance 2.5/2.6, Kling 4.0/4.5 Preview (stereo, thoại khớp môi), HappyWan, FLUX 3.1 Video đều sinh tiếng kèm hình (xem `ai-video-generation`). Dùng lại ambience/SFX nếu khớp; **thoại thì thay bằng giọng đã khoá Voice ID** (quy tắc sắt 1) vì giọng model đổi theo từng lần sinh. Trang Kling 4.5 Preview liệt kê thêm 18 ngôn ngữ nhưng không nêu tiếng Việt trong phần chữ → thử 1 câu tiếng Việt trước khi tin khẩu hình. (nguồn: kling.ai/blog 14/12/2026 — tin cậy: trung bình–cao)
- **Seed Audio 1.5 (ByteDance, 30/11/2026)** — ứng viên làm lớp âm cho clip AI câm: video → thoại/nhạc/ambience/SFX khớp hình; tối đa 6 phút/lần, tới 6 giọng tham chiếu, trả **track riêng** (thoại, nhạc, SFX); lồng tiếng từ video gốc tiếng Anh/Trung sang 30 ngôn ngữ **có tiếng Việt**. Có trên Dreamina, CapCut (đang mở dần) và API BytePlus ModelArk (model `dola-seed-audio-1-5-261128`); không mở trọng số. Giá nhà bán lại ~0,15 $/phút lời nói, ~0,60 $/phút lồng tiếng, ~0,90 $/phút video→audio (chưa có giá ByteDance). ByteDance tự nhận track tách còn rò tiếng → vẫn đi qua bước dialogue editing + loudnorm của kỹ năng này. (nguồn: byteplus.com/blog/seedaudio 02/12/2026, seed.bytedance.com 30/11/2026 — tin cậy: trung bình–cao về tính năng, thấp về giá)
- **ElevenLabs Eleven v4 / v4 Turbo (28/09/2026):** 90+ ngôn ngữ (v3 ~70), Professional Voice Clone dùng lại được, Turbo trễ ~100 ms. Tiếng Việt có từ Turbo v2.5 nhưng trang v4 không nói về chất lượng tiếng Việt → nghe thử 30s trước khi đổi Voice ID kênh (đổi giọng giữa chừng phạm quy tắc sắt 1). (nguồn: elevenlabs.io/blog/eleven-v4 09/2026 — tin cậy: cao về tính năng)
- **Nhạc nền local:** ComfyUI v0.49.0 (14–15/12/2026) hỗ trợ model nhạc mở **ACE Music V1 Flash** → sinh nhạc nền trên host 24GB khi GPU rảnh; kiểm giấy phép thương mại của model trước khi dùng cho video đăng kênh. (nguồn: github.com/comfy-org/ComfyUI releases 12/2026 — tin cậy: trung bình–cao)
- **Công cụ dựng:** Premiere 27.0 *Separate Crosstalk* tách 2 người nói chồng tiếng ra 2 stem; hộp Speed/Duration mới có kéo giãn audio + chỉnh pitch (vẫn không dùng để ép tốc độ giọng AI — quy tắc sắt 3). Resolve 21.2.1: Fairlight tới 2.048 kênh bus, sửa Voice Isolation/Auto Sync Audio. (nguồn: helpx.adobe.com release notes 11/2026; newsshooter.com 02/12/2026 — tin cậy: cao / trung bình–cao)
''')
d.replace_line('- Mức loudness thực tế các kênh Shorts lớn đang xuất', '- Mức loudness thực tế các kênh Shorts lớn đang xuất (đo thử bằng mẫu công khai). (12/2026: chưa có số đo công khai; đã chốt -14 LUFS theo hành vi chuẩn hoá của YouTube; 19/12 kiểm lại — vẫn không có số chính thức)\n- Seed Audio 1.5 trên 1 clip AI câm: độ rò giữa các track, loudness đầu ra, giọng tiếng Việt khi lồng tiếng từ bản tiếng Anh (cần người dùng chạy).\n- Kling 4.5 Preview có nói tiếng Việt khớp môi được không (1 câu thử ở 480p Draft).')
d.before('- 1.3 (2026-12-09)', '- 1.4 (2026-12-19): thêm mục "Âm thanh AI" (âm gốc của model video là nháp, Seed Audio 1.5 — tiếng Việt, API, giá bán lại; ElevenLabs v4; ACE Music V1 Flash trong ComfyUI 0.49; Premiere 27 Separate Crosstalk; Resolve 21.2.1 Fairlight); sửa lệnh loudnorm mẫu (thiếu offset/linear=true/-ar 48000, lệch với auto-edit-pipeline) và trỏ về một chỗ; kiểm lại 19/12 — chưa nền tảng nào công bố LUFS. Lý do: vòng C + rà soát chéo.')
d.save()

# ---------------- captions-subtitles 1.2 -> 1.3 ----------------
d = Doc('skills/captions-subtitles/SKILL.md')
d.replace_line('- version: 1.2', '- version: 1.3 · last_updated: 2026-12-19 · confidence: trung bình (vùng an toàn Meta đã đọc trực tiếp Ads Guide; YouTube là số đo overlay của bên thứ ba; tốc độ đọc karaoke chưa có chuẩn; kiểu caption VN chưa có dữ liệu)')
d.after('- **Phong cách Shorts phổ biến:**', '- **Tốc độ đọc caption karaoke (1–4 từ):** không nền tảng nào công bố chuẩn và chưa thấy nghiên cứu riêng cho kiểu này. Nghiên cứu eye-tracking phụ đề (thử 12/20/28 ký tự/giây) cho thấy hiểu bài giảm khi tốc độ tăng; người khiếm thính thích dòng 6–12 từ hơn từng từ một vì phải chia mắt giữa chữ và hình. → Quy tắc dự án (tin cậy thấp): caption karaoke chỉ cho lời thoại nhanh/giải trí; câu chứa số liệu, tên riêng, ý chính → hiện cả cụm 6–10 từ đủ lâu (≤ ~15 ký tự/giây). (nguồn: Applied Psycholinguistics 12/2021 Liao/Kruger + bản lặp lại Szarkowska 2024; par.nsf.gov 2021 — tin cậy: trung bình cho nghiên cứu, thấp khi áp sang short-form)')
d.replace_line('| Instagram/Facebook Reels + Stories', '| Instagram/Facebook Reels (Stories: dưới 20%) | 14% ≈ 270px | Reels 35% ≈ 670px (Stories 20% ≈ 385px) | 6% ≈ 65px | facebook.com/business/ads-guide (Instagram Reels, đọc trực tiếp 12/2026) — cao cho quảng cáo; Meta không công bố số riêng cho bài organic |')
d.replace_line('| YouTube Shorts |', '| YouTube Shorts | 288px (15%) | 672px (35%) | trái 48px; phải 192px | đo từ overlay chính thức của Google (services.google.com universalsafezones-youtube.pdf) bởi adkit.so, 10/2026 — trung bình (Google không ghi số) |')
d.replace_line('- **Hộp an toàn chung cho cả 3 nền tảng', '- **Hộp an toàn chung cho cả 3 nền tảng (khuyến nghị dự án, từ 19/12/2026):** x 120–888, y 288–1248 — lấy cạnh chặt nhất của 3 nền tảng (trái TikTok 120, phải YouTube 192, trên YouTube 288, dưới YouTube 672). Chữ quan trọng (caption, text hook) nằm trong hộp này. Số liệu là của quảng cáo/overlay; bài đăng thường cũng có caption + nút tương tự nên dùng chung (suy luận, tin cậy trung bình).')
d.sub_in_line('5. Kiểm tra:', 'hộp an toàn chung (x 120–900, y 270–1250)', 'hộp an toàn chung (x 120–888, y 288–1248)')
d.after('- Caption tự sinh của công cụ vẫn phải soát', '- Remotion 4.0.548 (30/11/2026): chỉ thêm tài liệu caption + codemod `insertBasicCaptions()`; Remotion 5 (chưa phát hành) không đổi API `@remotion/captions` theo hướng dẫn migration → `createTikTokStyleCaptions` ở bước 3 giữ nguyên. (nguồn: github.com/remotion-dev/remotion/releases, remotion.dev/docs/5-0-migration 12/2026 — tin cậy: trung bình–cao)\n- ASR có dấu câu cho bước 1–2: PhoASR (Qualcomm AI Research, 2026) ra luôn dấu câu, viết hoa, mốc thời gian → ứng viên giảm việc sửa tay; chưa A/B (xem `auto-edit-pipeline`).')
d.replace_line('- Đọc trực tiếp trang Meta Ads Guide (Reels)', '- ~~Meta Ads Guide + overlay YouTube~~ (19/12/2026: đã chốt trong bảng). Còn mở: chụp màn hình 1 bài đăng thật trên mỗi nền tảng để kiểm vùng organic + vị trí nhãn AI.')
d.replace_line('- Tốc độ đọc tối đa cho caption kiểu karaoke', '- Tốc độ đọc tối đa cho caption kiểu karaoke 1–4 từ: (19/12/2026: không có chuẩn chính thức; đã ghi quy tắc tạm ≤ ~15 ký tự/giây ở mục Nguyên tắc) — còn mở: tự A/B caption karaoke vs cụm 6–10 từ trên 1 Short giáo dục.')
d.after('## Lưu trữ (nội dung cũ đã thay thế)', '- (1.2) Hộp an toàn chung "x 120–900, y 270–1250" và hàng Meta "gộp Reels + Stories 20–35%" theo billo.app → thay bằng số đọc trực tiếp Meta Ads Guide + số đo overlay YouTube (19/12/2026).')
d.before('- 1.2 (2026-12-12)', '- 1.3 (2026-12-19): vùng an toàn Meta đọc trực tiếp Ads Guide (Reels 14/35/6%, Stories dưới 20%); YouTube Shorts có số px đo từ overlay Google (trên 288, dưới 672, phải 192); hộp an toàn chung đổi thành x 120–888, y 288–1248; quy tắc tạm tốc độ đọc caption karaoke; tin Remotion 4.0.548/5.0 cho captions, PhoASR. Lý do: vòng C + 2 câu hỏi mở trong research_queue.')
d.save()

# ---------------- ai-footage-realism 1.4 -> 1.5 ----------------
d = Doc('skills/ai-footage-realism/SKILL.md')
d.replace_line('- version: 1.4', '- version: 1.5 · last_updated: 2026-12-19 · confidence: trung bình (khung quy trình từ invideo; blur → grain có xác nhận độc lập của colorist (Frame.io); upscaler local từ README chính thức; FlashVSR/fruc_vulkan/giao hàng 4K chưa thử trong dự án)')
d.after('   - `batch_size` phải dạng 4n+1', '''   - **Cập nhật node trên host trước khi đo:** bản 2.5.23 của node SeedVR2 sửa lỗi tốn VRAM ~3× khi chạy với PyTorch 2.9+ và thêm chặn lỗi VAE slicing — host dùng PyTorch cu128 mới nên dễ dính nếu node cũ. (nguồn: github.com/numz/ComfyUI-SeedVR2_VideoUpscaler releases, đọc 12/2026 — tin cậy: trung bình, trang không ghi năm phát hành)
   - **Lựa chọn khác trên host 24GB:** **FlashVSR** (CVPR 2026, siêu phân giải video một bước) — bản Full ~12–16GB, Tiny ~8–12GB VRAM; 4K nguyên khung cần ~45GB nên phải bật tile; tích hợp của NVIDIA ghi tối thiểu ~24GB. Ứng viên nhanh hơn SeedVR2 cho B-roll — chưa so. **Topaz Video 1.7.x** (trả phí): Starlight Precise 2.6, Hyperion 2.5 (SDR→HDR) — chỉ dùng khi cần, không vào pipeline tự động. (nguồn: huggingface.co AEmotionStudio/flashvsr-models, nvidia.github.io/flashdreams 2026; softpedia changelog Topaz 11/2026 — tin cậy: trung bình / trung bình–thấp)''')
d.replace_line('- Clip sinh ở fps thấp (16fps', '- Clip sinh ở fps thấp (16fps với một số model local) → nội suy lên 24fps: chọn công cụ theo `pro-editing-craft` mục 4b (FILM/RIFE/GIMM-VFI trong ComfyUI, hoặc filter `fruc_vulkan` của FFmpeg 9.1 — cần GPU NVIDIA có `VK_NV_optical_flow`, laptop 4050 và host đều đủ; chưa thử), rồi kiểm tra artifact ở vùng che khuất và quanh tay/mặt.')
d.after('- Hình AI kèm âm thanh thật, chi tiết', '- Model 2026 (Seedance 2.5/2.6, Kling 4.5 Preview, HappyWan, FLUX 3.1 Video) đều sinh tiếng kèm hình: giữ ambience/SFX nếu khớp không gian, còn thoại thay bằng giọng khoá Voice ID; clip câm (Wan/LTX local) có thể dựng lớp âm bằng Seed Audio 1.5 — chi tiết `sound-design-music` mục "Âm thanh AI".')
d.after('- Upscale kém (quá sắc, viền giả)', '- **Model có 4K gốc** (Seedance 2.6 Flagship ~0,97 $/s 4K theo bảng giá BytePlus 12/2026; Kling 4.0 4K/HDR ~0,44–0,59 $/s qua nhà bán lại): đắt gấp 2–4 lần 1080p → chỉ dùng cho shot hero đã duyệt; khi đã có 4K gốc thì bỏ bước upscale, làm thẳng grade → blur → grain ở 4K. (nguồn: orcarouter.ai 12/2026, json2video.com 11/2026 — tin cậy: thấp–trung bình, xem `ai-video-generation`)')
d.after('ffmpeg -i clip16.mp4 -vf "minterpolate=', '# nội suy bằng NVIDIA Optical Flow (FFmpeg 9.1 build có --enable-vulkan; CHƯA chạy thử — kiểm cú pháp bằng: ffmpeg -h filter=fruc_vulkan)\nffmpeg -init_hw_device vulkan=vk -filter_hw_device vk -i clip16.mp4 -vf "format=nv12,hwupload,fruc_vulkan=fps=24:perf=slow,hwdownload,format=nv12" -c:v h264_nvenc -preset p5 -cq 18 out24_fruc.mp4')
d.replace_line('- [ ] Gắn nhãn nội dung AI khi nền tảng yêu cầu.', '- [ ] Gắn nhãn AI — càng "như thật" càng bắt buộc khai: Instagram/Facebook từ 02/12/2026 rút bài AI chân thực không nhãn khỏi đề xuất (tái phạm: cả hồ sơ); YouTube/TikTok tự gắn khi phát hiện. Chi tiết: `ai-video-generation` mục nhãn AI.')
d.append_line('- Thử A/B grain 1080p vs 4K', '\n- FlashVSR (Full/Tiny) vs SeedVR2 3B fp16 trên host: thời gian/khung, VRAM đỉnh, độ "nhựa" ở da (1 clip 5s).\n- `fruc_vulkan` vs RIFE/FILM trên 1 clip Wan 16fps (cần build FFmpeg 9.1 có Vulkan).')
d.before('## CHANGELOG', '## Lưu trữ (nội dung cũ đã thay thế)\n- (1.4) Bước 5: "nội suy lên 24fps bằng RIFE/FILM" → nay trỏ về pro-editing-craft 4b và thêm `fruc_vulkan`.\n')
d.after('## CHANGELOG', '- 1.5 (2026-12-19): thêm cập nhật node SeedVR2 (lỗi VRAM với PyTorch 2.9+), FlashVSR + Topaz 1.7.x làm lựa chọn khác; Bước 5 trỏ về pro-editing-craft 4b + `fruc_vulkan` (lệnh mẫu chưa chạy thử); âm gốc của model 2026; model có 4K gốc (bỏ upscale, chỉ cho hero); checklist nhãn AI theo luật Instagram 02/12. Lý do: vòng C (kỹ năng chưa cập nhật từ 06/12) + rà soát chéo nội suy khung.')
d.save()

# ---------------- auto-edit-pipeline 1.5 -> 1.6 ----------------
d = Doc('skills/auto-edit-pipeline/SKILL.md')
d.replace_line('- version: 1.5', '- version: 1.6 · last_updated: 2026-12-19 · confidence: trung bình (thông số YouTube, loudnorm 2-pass, phiên bản công cụ: cao; chọn model ASR tiếng Việt: thấp–trung bình, chưa đo trên audio dự án)')
d.after('- **Tiếng Việt chuyên biệt — PhoWhisper (VinAI)', '- **PhoASR (Qualcomm AI Research, EACL 2026 Findings, 03/2026)** — cùng nhóm tác giả PhoWhisper: `PhoASR-whisper-small` huấn luyện trên ~3.000 giờ tiếng Việt, **ra luôn dấu câu, viết hoa và mốc thời gian** → giảm bước sửa tay cho caption. Bản small nhẹ, hợp laptop 6GB; chưa đọc bảng WER, chưa kiểm có bản CTranslate2 cho faster-whisper → đưa vào A/B cùng large-v3/turbo/PhoWhisper. (nguồn: arxiv.org/abs/2603.14779, huggingface.co/Qualcomm-AI-Research/PhoASR-whisper-small — tin cậy: trung bình)')
d.sub_in_line('- **Word timestamps:**', 'thì dùng WhisperX (forced alignment)', 'thì dùng WhisperX (forced alignment; bản ổn định 3.8.6 ngày 25/05/2026, 3.8.7rc1 là bản thử — pypi.org 12/2026)')
d.replace_line('## Tin công cụ (cập nhật 12/2026)', '''## Tin công cụ (cập nhật 19/12/2026)
- **Remotion 5.0 chưa phát hành** (trang migration vẫn ghi "not yet released"); bản mới nhất **4.0.548 (30/11/2026)** → dự án (4.0.547) có thể nâng 4.0.548 an toàn. Thay đổi phá vỡ đã lên kế hoạch cho 5.0: `loadFont()` phải khai `weights` + `subsets`; bỏ `getVideoMetadata()` (dùng Mediabunny); `colorSpace` mặc định bt709; `inputProps` bắt buộc cho `selectComposition()`/`getCompositions()`; media tạm dừng khi đang tải; premount mặc định 2s; `fitText()` báo lỗi với chữ rộng 0; **bỏ 6 package**: media-parser, webcodecs, whisper-web, enable-scss, light-leaks, starburst. Telemetry + license key chỉ bắt buộc với **license công ty** (dự án cá nhân/≤3 người không bị) — đóng tin "bắt buộc telemetry". (nguồn: remotion.dev/docs/5-0-migration, github.com/remotion-dev/remotion/releases 12/2026 — tin cậy: cao)
- **DaVinci Resolve 21.2.2 (~14/12/2026):** BRAW 6.1, điều khiển máy Nikon Z, DCDM, cải thiện Scripting API. AI Assistant (từ 21.2) + **AI Assistant MCP** có skills (21.2.1) là tính năng **Studio**; AI nâng cao của Studio ghi cần 16GB VRAM trên Windows → laptop 6GB không đủ; host 24GB đủ nhưng host dành cho ComfyUI → chưa đưa Resolve vào pipeline tự động. (nguồn: newsshooter.com 14/12 & 02/12/2026, digitalproduction.com 11/2026 — tin cậy: trung bình–cao, chưa đọc trang Blackmagic)
- **Premiere 27.0 (11/2026, release note Adobe):** AI Assistant, Generate Image trên timeline (tốn Firefly credit), Separate Crosstalk, 8 hiệu ứng mới, Speed/Duration mới có kéo giãn audio + pitch; **yêu cầu Windows 11 24H2**, bỏ Mac Intel; không mở được nếu GPU dưới mức VRAM tối thiểu (con số 27.0 chưa đọc được; trang cũ: tối thiểu 2–4GB, khuyên 8GB) → laptop 6GB nhiều khả năng chạy được nhưng dưới mức khuyên. (nguồn: helpx.adobe.com release notes, community.adobe.com 11/2026 — tin cậy: cao về tính năng, thấp–trung bình về VRAM)
- **CapCut (12/2026):** không có tin desktop mới trên newsroom; Seed Audio 1.5 đang mở dần trong CapCut; CapCut báo **Seedance 2.6 sẽ ra đầu tiên trên CapCut** (web/desktop/mobile, "coming soon", 16/12). (nguồn: capcut.com/tools/seed-audio-1-5, testingcatalog.com 16/12/2026 — tin cậy: trung bình)''')
d.sub_in_line('- **Remotion 4.0.4xx:**', 'tin "Remotion 5.0 bắt buộc telemetry" chưa xác minh', 'telemetry/license key ở 5.0 chỉ áp cho license công ty (xem mục 19/12 ở trên)')
d.sub_in_line('- **FFmpeg (12/2026):**', 'GPU hỗ trợ Optical Flow (RTX 20 trở lên — tin cậy thấp, chưa có tài liệu)', 'GPU NVIDIA có extension Vulkan `VK_NV_optical_flow` (tài liệu filter không nêu dòng GPU; pro-editing-craft 4b ghi Ampere+ — laptop 4050 và host đều đủ); tuỳ chọn `fps` (mặc định 60), `perf` slow/medium/fast, `grid` auto/1/2/4/8; build cần `--enable-vulkan` + trình biên dịch SPIR-V (ffmpeg-filters.html 16.9 — cao)')
d.sub_in_line('- **FFmpeg (12/2026):**', '9.1 còn cải thiện mạnh encoder AAC gốc (chưa có số đo)', '9.1 còn cải thiện mạnh encoder AAC gốc (19/12: vẫn chưa có số đo công khai → giữ AAC hiện tại)')
d.replace_line('- **Remotion:** không có bài blog mới sau 11/11/2026', '- **faster-whisper:** vẫn **1.2.1** (31/10/2025) tại 19/12/2026 — pypi.org, cao.')
d.after('- Đề xuất triển khai (11/2026, chưa sửa code)', '- Đề xuất (12/2026, chưa sửa code): trước khi lên Remotion 5, rà `auto_edit/remotion` xem có dùng `@remotion/light-leaks`, `@remotion/starburst`, `@remotion/whisper-web`, `@remotion/media-parser`, `getVideoMetadata()` hay `loadFont()` không khai weights không; thêm `phoasr` vào `--asr-model` để A/B.')
d.before('## CHANGELOG', '## Lưu trữ (nội dung cũ đã thay thế)\n- (1.5) "fruc_vulkan cần GPU hỗ trợ Optical Flow (RTX 20 trở lên — tin cậy thấp)" → thay bằng yêu cầu `VK_NV_optical_flow` theo tài liệu FFmpeg.\n- (1.5) "Remotion: không có bài blog mới sau 11/11/2026; dự án giữ 4.0.547" → thay bằng mục Remotion 19/12.\n')
d.after('## CHANGELOG', '- 1.6 (2026-12-19): tin công cụ 19/12 — Remotion 5.0 chưa ra, 4.0.548, danh sách thay đổi phá vỡ + 6 package bị bỏ, telemetry chỉ cho license công ty; Resolve 21.2.2 + AI Assistant MCP (Studio, 16GB VRAM); Premiere 27.0 theo release note Adobe (Win 11 24H2, VRAM tối thiểu); CapCut/Seedance 2.6; sửa yêu cầu GPU của `fruc_vulkan` cho khớp pro-editing-craft; faster-whisper vẫn 1.2.1, WhisperX 3.8.6, thêm PhoASR. Lý do: vòng C + research_queue mục Remotion 5/Resolve/Premiere.')
d.save()

# ---------------- ai-video-generation 1.9 -> 2.0 ----------------
d = Doc('skills/ai-video-generation/SKILL.md')
d.replace_line('- version: 1.9', '- version: 2.0 · last_updated: 2026-12-19 · confidence: trung bình (lĩnh vực thay đổi hằng tuần — ưu tiên cập nhật; giá phần lớn từ nhà bán lại/bảng giá niêm yết, kiểm lại trước khi mua gói)')
d.sub_in_line('  - **FLUX 3.1 Video**', '(nguồn: bfl.ai/blog/flux-3-1-video, unite.ai 12/2026 — tin cậy: cao về tính năng; giá chưa đọc)', 'Giá niêm yết: fast T2V/I2V 0,10 $/s (HD) · 0,20 (FHD) · 0,26 (QHD) · 0,39 (UHD); quality 0,12–0,41; reference/edit 0,11–0,44; giảm 50% tới 23/12, 25% tới 06/01/2027. (nguồn: bfl.ai/blog/flux-3-1-video, docs.bfl.ai/release-notes 12/2026 — tin cậy: cao)')
d.replace_line('  - **Tin đồn:** Seedance 2.6', '  - ~~Tin đồn Seedance 2.6 (45s, 70 ref) / Kling 4.5~~ → cả hai đã ra (khối 13–19/12 bên dưới); con số 45s/70 ref gán cho Seedance 2.6 **không đúng** theo trang Dreamina (30s, 50 ref). Seedance 3.0: Volcano Engine nhắc "đầu 2027", chưa có ngày.')
d.before('- **Wan3.0** (Alibaba, 07/08/2026)', '''- **Tin mới 13–19/12/2026:**
  - **Kling 4.5 Preview** (Kuaishou, 14/12): **3–45s một lần sinh** (chỉnh từng giây), T2V + I2V (khung đầu/cuối), prompt tới 16.000 token (mô tả cả chuỗi shot), audio stereo có thoại khớp môi + nhạc + SFX, thêm 18 ngôn ngữ (phần chữ không nêu tiếng Việt). **Draft Mode 480p** rẻ → chọn bản nháp rồi render 1080p từ `draft_id` (giữ 14 ngày; nháp và bản cuối tính tiền riêng). Mở cho thuê bao toàn cầu; API chỉ cho doanh nghiệp chọn lọc; chưa có giá chính thức (Creaa: 10 credit/s 480p, 30 credit/s 1080p). Partner node ComfyUI cùng ngày (Text/Image to Video + Draft to Final; template cần ComfyUI 0.48.3/0.49.0); Runway thêm 15/12. (nguồn: kling.ai/blog 14/12/2026, comfyui-wiki.com/news 14/12, technode.com 15/12 — tin cậy: cao)
  - **Seedance 2.6 + 2.6 Flash** (ByteDance/Volcano Engine, công bố 16/12 tại FORCE): mạnh hơn ở sửa video, nối dài, giữ reference, chuyển động ổn định. Trang Dreamina: 4–30s/lần, tới 50 ref (30 ảnh, 10 video, 10 audio), 10-bit, 4K cho tài khoản đủ điều kiện, nháp 480p. Bảng giá BytePlus ModelArk (clip 5s 16:9, không video input): Flagship ~0,24 $/s 720p · ~0,60 1080p · ~0,97 **4K gốc**; Flash ~0,16 720p · ~0,40 1080p (không 480p/4K). Ngày 16–17/12 API **chưa gọi được**; một nguồn nói đã mở trên BytePlus/Dreamina 18/12 với giá khác → kiểm lại trước khi dùng. CapCut báo sẽ có đầu tiên trên CapCut. (nguồn: pandaily.com 16/12, orcarouter.ai 12/2026, yottalabs.ai 16/12, wavespeed.ai 16/12 — tin cậy: cao về công bố, trung bình về thông số/giá)
  - **ComfyUI v0.48.3 → v0.49.0** (tag 14/12, phát hành 15/12): partner node Kling 4.5; model nhạc mở **ACE Music V1 Flash**; node Seamless Tiling; video input cho Qwen 3.x; sparse attention chạy được trên GPU dòng 16/20. Không có model video/upscale/nội suy mở mới. Bản 16/12 chỉ sửa lỗi. (Một nguồn không thấy 0.48.1/0.48.2 — nhưng template Kling 4.5 đòi 0.48.3, nên nhánh 0.48.x có thật.) (nguồn: github.com/comfy-org/ComfyUI releases, comfyui-wiki.com 12/2026 — tin cậy: cao)
  - **HappyWan:** fal gắn tên "Wan 4.0"; giá API Trung Quốc từ 0,3 tệ/s; vẫn không mở trọng số. (nguồn: alizila.com, technode.com 08/12/2026 — cao)
  - Không thấy Veo 4 (tin đồn 11/12 chưa xác nhận), Runway/Luma/Pika/MiniMax model mới; LTX-2.5 vẫn là bản LTX mới nhất. Meta "Muse Video 2" (16/12) chỉ có 1 nguồn — thấp, theo dõi. Không có model video mở mới vừa 24GB trong tuần.''')
d.replace_line('- Model 33B (MiniMax H3, Pika H3 Flex) vẫn quá lớn cho 24GB', '- Model 33B: **Pika H3 Flex** / bộ H3 đầy đủ vẫn quá lớn (bộ base ~210GB, thử trên H100 80GB) → dùng API. **Ngoại lệ: MiniMax H3 FL2VA pruned int8 / ConvRot** (file 19,5–21,9 GiB theo tài liệu tích hợp của MiniMax 11/2026) — vừa 24GB chỉ khi **offload text encoder (NVFP4) sang RAM** và RAM ≥ 64GB (host 96GB đạt); một bài đo không offload thấy đỉnh ~31,7GB VRAM → luôn bật offload. Đây là đường chạy pi-H3 1.5 ở trên. (nguồn: github.com/MiniMax-AI/awesome-minimax-h3-integration 11/2026, openclawdc.com 12/2026, medium.com 08/2026 — tin cậy: trung bình, chưa đo trên host)')
d.after('| Veo 3.1 Lite |', '| Seedance 2.6 (BytePlus, niêm yết 16/12; xác nhận API đã mở chưa) | 30s (Dreamina) | ~0.24 | ~0.60 (4K ~0.97) | có | 30 ảnh/10 video/10 audio (Dreamina) |\n| Seedance 2.6 Flash | 30s | ~0.16 | ~0.40 | ? | ? |\n| Kling 4.5 Preview (thuê bao; API doanh nghiệp) | 45s | nháp 480p | chưa có giá chính thức | có (stereo) | khung đầu/cuối |\n| FLUX 3.1 Video fast (bfl.ai) | 20s | 0.10 (HD) | 0.20 | có | 8 ref |')
d.sub_in_line('| Shot chính có người (hero) |', 'Kling 4.0 (chuyển động, ổn định) |', 'Kling 4.0 (chuyển động, ổn định); cảnh liền 30–45s: thử Kling 4.5 Preview (nháp 480p rẻ) / HappyWan / Seedance 2.6 (12/2026) |')
d.append_line('- **Meta (Instagram/Facebook, 02/12/2026):**', ' Kèm theo: Instagram cảnh báo **trước khi đăng** nếu file mang tín hiệu AI (thêm nhãn hoặc xin xem xét lại), và có nhãn **"Captured with a camera"** cho ảnh/video xác minh được là quay bằng máy, chỉnh nhẹ (cắt, độ sáng) vẫn giữ — hiện chỉ áp cho camera trong app Instagram. Thông báo gốc: cập nhật 02/12/2026 trong bài about.fb.com về nhãn AI. (nguồn: about.fb.com, techcrunch.com 02/12/2026 — cao)')
d.replace_line('- Seedance 2.5 có 4K thật (ByteDance)', '- ~~Seedance có 4K thật?~~ (19/12/2026: Seedance 2.6 Flagship có 4K gốc trên bảng giá BytePlus ~0,97 $/s; 4K của 2.5 vẫn chỉ thấy ở nền tảng trung gian)')
d.replace_line('- FLUX 3.1 Video: giá/giây chính thức', '- FLUX 3.1 Video: ~~giá/giây chính thức~~ (19/12: đã có — docs.bfl.ai); còn: có trên Akool/Dreamina chưa, giữ mặt nhân vật qua 8 ref có hơn Seedance 2.5/2.6 không.\n- Kling 4.5 Preview: thoại tiếng Việt khớp môi được không; giá API chính thức; 1 cảnh 30–45s nháp 480p so HappyWan.\n- Seedance 2.6: API mở ngày nào, giá chính thức, có trên Akool chưa (dự án dùng Akool Canvas/Seedance).')
d.before('- 1.9 (2026-12-12, phiên chạy tay)', '- 2.0 (2026-12-19): tin mới 13–19/12 — Kling 4.5 Preview (45s, Draft 480p), Seedance 2.6/2.6 Flash (4K gốc, bảng giá BytePlus, tin đồn 45s/70 ref bị bác), ComfyUI 0.48.3–0.49.0 (Kling 4.5, ACE Music V1 Flash), giá FLUX 3.1 Video chính thức, HappyWan = "Wan 4.0" trên fal; thêm 4 dòng vào bảng giá; sửa mâu thuẫn "H3 33B quá lớn cho 24GB" với dòng pi-H3 (FL2VA int8 vừa 24GB khi offload TE); nhãn "Captured with a camera" + cảnh báo trước khi đăng của Instagram. Lý do: tin mới cả tuần + rà soát chéo.')
d.save()

# ---------------- SKILL_INDEX ----------------
d = Doc('skills_lab/SKILL_INDEX.md')
d.replace_line('| sound-design-music |', '| sound-design-music | Loudness (-14 LUFS, chưa nền tảng nào công bố), mix, SFX, room tone, voice AI (3 quy tắc sắt), âm thanh AI (âm gốc model = nháp, Seed Audio 1.5, ElevenLabs v4, ACE Music) | 1.4 | 2026-12-19 | trung bình |')
d.replace_line('| captions-subtitles |', '| captions-subtitles | Phụ đề, vùng an toàn theo nền tảng (Meta Ads Guide, overlay YouTube đo px), hộp chung x 120–888 / y 288–1248, nhãn AI đè lên video, tốc độ đọc karaoke, chuẩn phụ đề Việt (Netflix), Remotion captions | 1.3 | 2026-12-19 | trung bình |')
d.replace_line('| ai-video-generation |', '| ai-video-generation | Seedance 2.5/2.6, Kling 4.0/4.5, Veo, Wan/HappyWan, LTX, H3, FLUX 3.1 Video, giá cloud, host 24GB (Wan 14B, LTX-2 fp8, H3 FL2VA int8 + offload), laptop 6GB dự phòng, nhãn AI, tin mới tuần | 2.0 | 2026-12-19 | trung bình |')
d.replace_line('| auto-edit-pipeline |', '| auto-edit-pipeline | whisper/PhoWhisper/PhoASR/ffmpeg/Remotion, loudnorm 2-pass, thông số xuất YouTube, tin công cụ (Remotion 5 chưa ra, Resolve 21.2.2, Premiere 27.0, FFmpeg 9.1 fruc_vulkan), 2 máy (host 24GB) | 1.6 | 2026-12-19 | trung bình |')
d.replace_line('| ai-footage-realism |', '| ai-footage-realism | Làm clip AI như thật: upscale (SeedVR2 fp16 host / GGUF 6GB; FlashVSR, Topaz)→grade→blur→grain, nội suy (fruc_vulkan), giao hàng 4K (4K gốc cho hero), âm nền, nhãn AI | 1.5 | 2026-12-19 | trung bình |')
d.replace_line('| C | 19/12/2026', '| C | 19/12/2026 ✔, 23/01/2027 | sound-design-music (+ Seed Audio 1.5), captions-subtitles, ai-footage-realism, auto-edit-pipeline (+ Remotion 5, Resolve 21.2) |')
d.save()

# ---------------- research_queue ----------------
d = Doc('skills_lab/research_queue.md')
d.append_line('- Seed Audio 1.5: thử video→audio', ' (2026-12-19: tính năng/tiếng Việt/API/giá bán lại → sound-design-music 1.4; còn thử thực tế — cần người dùng)')
d.append_line('- FLUX 3.1 Video: giá chính thức/giây', ' (2026-12-19: giá FLUX đã có — docs.bfl.ai → ai-video-generation 2.0; còn Akool/Dreamina + giá Kling chính thức)')
d.replace_line('- Vòng C (26/12) cho auto-edit-pipeline:', '- ~~Vòng C cho auto-edit-pipeline: Remotion 5, Resolve 21.2.x + MCP, Premiere 27.0 VRAM~~ (2026-12-19: Remotion 5 chưa ra — danh sách breaking + 6 package bị bỏ; Resolve 21.2.2, AI Assistant MCP chỉ Studio + 16GB VRAM → không dùng trên laptop; Premiere 27.0 cần Win 11 24H2, số VRAM tối thiểu 27.0 chưa đọc được → auto-edit-pipeline 1.6)')
d.append_line('- Tốc độ đọc phù hợp cho caption kiểu karaoke', ' (2026-12-19: không có chuẩn chính thức; quy tắc tạm ≤ ~15 ký tự/giây + cụm 6–10 từ cho ý chính → captions-subtitles 1.3; còn A/B thực tế)')
d.replace_line('- Đọc trực tiếp Meta Ads Guide (facebook.com/business/ads-guide, Reels)', '- ~~Đọc trực tiếp Meta Ads Guide + overlay YouTube~~ (2026-12-19: Meta 14/35/6% — đọc trực tiếp; YouTube trên 288/dưới 672/phải 192px — số đo overlay của adkit.so → captions-subtitles 1.3)')
d.append_line('- Seedance 2.5 có 4K gốc', ' (2026-12-19: Seedance 2.6 Flagship có 4K gốc trên bảng giá BytePlus; 2.5 vẫn chưa rõ)')
d.replace_line('- Theo dõi Seedance 2.6 / 3.0 và Kling 4.5', '- ~~Theo dõi Seedance 2.6 / Kling 4.5~~ (2026-12-19: Kling 4.5 Preview 14/12, Seedance 2.6 công bố 16/12 → ai-video-generation 2.0). Còn: Seedance 3.0 (đầu 2027).')
d.append_line('- Đọc release note chính thức Adobe cho Premiere 27.0', ' (2026-12-19: đã đọc phần tính năng; còn bảng VRAM tối thiểu của 27.0)')
d.append_line('- DaVinci Resolve 21.1/21.2 AI assistant', ' (2026-12-19: AI Assistant + MCP chỉ Studio, AI nâng cao cần 16GB VRAM — nguồn thứ cấp; còn đọc trang Blackmagic)')
d.append_line('- Encoder AAC gốc mới của FFmpeg 9.1', ' (2026-12-19: vẫn chưa có số đo công khai)')
d.append_line('- Captions.tsx: chuyển sang `createTikTokStyleCaptions`', ' (2026-12-19: hộp an toàn đổi thành x 120–888 / y 288–1248 — captions-subtitles 1.3)')
d.end('''
## Thêm 2026-12-19 (phiên tuần, vòng C)
- [ưu tiên] Khi Seedance 2.6 có trên Akool/BytePlus: đo credit/giá 1 clip 5s 720p, so Seedance 2.5 cùng prompt (giữ mặt, chuyển động) — cần người dùng chạy; ghi vào model_matrix.md.
- Kling 4.5 Preview: 1 cảnh thoại tiếng Việt 30–45s ở Draft 480p — khẩu hình, giọng, có giữ nhân vật không; so HappyWan (cần người dùng).
- MiniMax H3 FL2VA pruned int8 + offload text encoder trên host 24GB/96GB RAM: VRAM đỉnh, thời gian 5s 1344×768 (kèm pi-H3 1.5) — người dùng tự chạy khi GPU rảnh.
- FlashVSR (Full/Tiny) vs SeedVR2 3B fp16 trên host; cập nhật node SeedVR2 trước khi đo (lỗi VRAM với PyTorch 2.9+).
- A/B ASR: thêm PhoASR-whisper-small (có dấu câu) vào bộ large-v3 / turbo / PhoWhisper; kiểm có bản CTranslate2 không; đọc bảng WER trong arxiv 2603.14779.
- ACE Music V1 Flash (ComfyUI 0.49): giấy phép thương mại + chất lượng nhạc nền 30–60s so thư viện có sẵn.
- Ý tưởng auto_edit (chỉ đề xuất): trước khi nâng Remotion 5, rà package bị bỏ (light-leaks, starburst, whisper-web, media-parser, webcodecs, enable-scss), `getVideoMetadata()`, `loadFont()` không khai weights.
- Chụp màn hình 1 bài đăng thật/nền tảng để kiểm hộp an toàn chung mới + vị trí nhãn AI (cần người dùng).
- Instagram "Captured with a camera": khi mở cho app camera khác — có ích cho video quay thật của dự án (unbox) không.
- Veo 4 (tin đồn 11/12) và Meta Muse Video 2 (1 nguồn, 16/12): chờ trang chính thức.
- CLAUDE.md vẫn ghi "Phiên học tự động hằng ngày" — phiên học không sửa CLAUDE.md; nhờ người dùng đổi thành "hằng tuần (thứ 7)".''')
d.save()

# ---------------- sources ----------------
d = Doc('skills_lab/sources.md')
d.end('''
## Thêm 2026-12-19 (phiên tuần, vòng C + tin mới)
- [Kling 4.5 Preview is Now Live](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access) — kling.ai, 14/12/2026 — ai-video-generation, sound — cao
- [Kling 4.5 Preview in ComfyUI](https://comfyui-wiki.com/en/news/2026-12-14-kling-4-5-preview) — comfyui-wiki.com, 14/12/2026 — ai-video-generation — cao
- [Kling launches 4.5 Preview](https://technode.com/2026/12/15/kling-launches-4-5-preview-with-45-second-videos-and-lower-cost-draft-mode/) — technode.com, 15/12/2026 — ai-video-generation — cao
- [Volcano Engine launches Seedance 2.6](https://pandaily.com/bytedance-volcano-engine-seedance-2-6-video-model-editing-extension) — pandaily.com, 16/12/2026 — ai-video-generation — cao
- [Seedance 2.6: specs & price list](https://www.orcarouter.ai/blog/seedance-2-6-release-specs-pricing) — orcarouter.ai, 12/2026 — ai-video-generation, ai-footage-realism — trung bình
- [Seedance 2.6 release date, specs, API status](https://www.yottalabs.ai/post/seedance-2-6-release-date-specs-flagship-vs-flash) — yottalabs.ai, 16/12/2026 — ai-video-generation — trung bình
- [Seedance 2.6 confirmed vs unknown](https://wavespeed.ai/blog/ai-news/seedance-2-6-whats-new-and-api/) — wavespeed.ai, 16/12/2026 — ai-video-generation — trung bình
- [CapCut: Seedance 2.6 coming soon](https://testingcatalog.com/capcut-says-bytedances-seedance-2-6-is-coming-soon) — testingcatalog.com, 16/12/2026 — auto-edit-pipeline — trung bình
- [ComfyUI releases (v0.49.0)](https://github.com/comfy-org/ComfyUI/releases) — github.com, 15/12/2026 — ai-video-generation, sound — cao
- [BFL release notes (FLUX 3.1 Video pricing)](https://docs.bfl.ai/release-notes) — docs.bfl.ai, 12/2026 — ai-video-generation — cao
- [HappyWan up to 45s](https://www.alizila.com/alibabas-new-video-model-can-generate-up-to-50-longer-outputs/) — alizila.com, 12/2026 — ai-video-generation — cao
- [Run H3 locally (MiniMax integration docs)](https://github.com/MiniMax-AI/awesome-minimax-h3-integration/blob/main/docs/run-h3-locally.md) — github.com, 11/2026 — ai-video-generation — cao
- [Can I run MiniMax H3 locally?](https://openclawdc.com/blog/can-i-run-minimax-h3-locally/) — openclawdc.com, 12/2026 — ai-video-generation — trung bình
- [Meta's approach to labeling AI content (update 02/12/2026)](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/) — about.fb.com, 02/12/2026 — ai-video-generation, ai-footage-realism — cao
- [Instagram Reels ads guide (safe zone)](https://www.facebook.com/business/ads-guide/update/image/instagram-reels) — facebook.com, đọc 12/2026 — captions-subtitles — cao
- [YouTube universal safe zones overlay](https://services.google.com/fh/files/misc/universalsafezones-youtube.pdf) — services.google.com — captions-subtitles — cao (ảnh, không có số)
- [YouTube safe zone measurements](https://adkit.so/tools/safe-zones/youtube) — adkit.so, 10/2026 — captions-subtitles — trung bình
- [Why subtitle speed matters](https://www.cambridge.org/core/journals/applied-psycholinguistics/article/why-subtitle-speed-matters-evidence-from-word-skipping-and-rereading/A7DB0CBF5910353143738CF9C1721317) — Applied Psycholinguistics, 12/2021 — captions-subtitles — trung bình
- [Caption display preferences of DHH viewers](https://par.nsf.gov/servlets/purl/10253921) — par.nsf.gov, 2021 — captions-subtitles — trung bình
- [LUFS targets per platform 2026](https://www.forasoft.com/learn/audio-for-video/articles-audio/lufs-targets-per-platform-2026) — forasoft.com, 2026 — sound-design-music — trung bình
- [Seed Audio on BytePlus](https://www.byteplus.com/blog/seedaudio) — byteplus.com, 02/12/2026 — sound-design-music — trung bình–cao
- [Eleven v4](https://elevenlabs.io/blog/eleven-v4) — elevenlabs.io, 28/09/2026 — sound-design-music — cao
- [Remotion 5.0 migration](https://www.remotion.dev/docs/5-0-migration) — remotion.dev, đọc 12/2026 — auto-edit-pipeline, captions — cao
- [Remotion releases (4.0.548)](https://github.com/remotion-dev/remotion/releases) — github.com, 30/11/2026 — auto-edit-pipeline — cao
- [DaVinci Resolve 21.2.2](https://www.newsshooter.com/2026/12/14/blackmagic-design-davinci-resolve-21-2-2/) — newsshooter.com, 14/12/2026 — auto-edit-pipeline — trung bình–cao
- [DaVinci Resolve 21.2.1](https://www.newsshooter.com/2026/12/02/blackmagic-design-davinci-resolve-21-2-1/) — newsshooter.com, 02/12/2026 — auto-edit-pipeline, sound — trung bình–cao
- [Premiere release notes](https://helpx.adobe.com/ua/premiere/desktop/whats-new/release-notes.html) — helpx.adobe.com, 11/2026 — auto-edit-pipeline, sound — cao
- [FFmpeg filters — fruc_vulkan](https://ffmpeg.org/ffmpeg-filters.html) — ffmpeg.org, đọc 12/2026 — auto-edit-pipeline, ai-footage-realism — cao
- [WhisperX on PyPI](https://pypi.org/project/whisperx/) — pypi.org, đọc 12/2026 — auto-edit-pipeline — cao
- [PhoASR (arXiv 2603.14779)](https://arxiv.org/abs/2603.14779) — arxiv.org, 03/2026 — auto-edit-pipeline — trung bình
- [PhoASR-whisper-small](https://huggingface.co/Qualcomm-AI-Research/PhoASR-whisper-small) — huggingface.co, 2026 — auto-edit-pipeline, captions — trung bình
- [ComfyUI-SeedVR2 releases](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler/releases) — github.com, đọc 12/2026 — ai-footage-realism — trung bình
- [FlashVSR models](https://huggingface.co/AEmotionStudio/flashvsr-models/blob/main/README.md) — huggingface.co, 2026 — ai-footage-realism — trung bình
- [FlashVSR (NVIDIA flashdreams)](https://nvidia.github.io/flashdreams/main/models/flashvsr.html) — nvidia.github.io, 2026 — ai-footage-realism — trung bình''')
d.save()

# ---------------- learning_log ----------------
d = Doc('skills_lab/learning_log.md')
d.end('''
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
- Câu hỏi mở: giá/API Seedance 2.6 trên Akool; Kling 4.5 nói tiếng Việt; H3 FL2VA + offload trên host; FlashVSR vs SeedVR2; PhoASR A/B; chụp màn hình kiểm hộp an toàn mới. Vòng D (26/12): visual-style-trends, channel-brand-spec, youtube-research, hyperframes-motion.''')
d.save()
print('OK')
