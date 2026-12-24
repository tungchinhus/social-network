# 🎬 AI Film Production Suite - Akool Canvas & Seedance 2.5 Workflow

Dự án dựng phim AI điện ảnh chuyên nghiệp dựa trên nghiên cứu và phân tích chuyên sâu từ video hướng dẫn của **Phan Đông Giang** (*"Hướng Dẫn Làm Phim Bằng AI Chất Lượng Cao (Từng bước)"*).

---

## 🌟 Tổng Quan Về Phương Pháp & Công Nghệ

Quy trình trong dự án này giải quyết bài toán lớn nhất của việc làm phim bằng AI: **Tính nhất quán của nhân vật, bối cảnh và đạo cụ (Visual Consistency) xuyên suốt các tập phim**.

Thay vì chỉ gõ prompt đơn lẻ và phụ thuộc vào sự ngẫu nhiên của AI, phương pháp sử dụng **Mô hình Node-based Canvas (trên Akool AI)** kết hợp với model thế hệ mới **Seedance 2.5** và **Kỹ thuật Tagging Tham chiếu (`@character`, `@object`)**.

```
[ Ý tưởng / Kịch bản ] 
       │
       ▼
[ Movie Blueprint & Storyboard ] 
       │
       ▼
[ Master Reference Sheet & Model Sheets (Ảnh đa góc) ]
       │
       ▼
[ Akool Canvas Workspace ] ──► Nạp ảnh tham chiếu & Gán Tag (@nam_chinh, @nu_chinh, @quai_vat...)
       │
       ▼
[ Seedance 2.5 Video Engine ] ──► Prompt chuẩn điện ảnh (Góc máy, Ánh sáng, Hành động, Dialogue)
       │
       ▼
[ Voice, SFX & Post-Production ] ──► Đồng bộ âm thanh, Lồng tiếng tiếng Việt & Dựng hoàn thiện
```

---

## 📁 Cấu Trúc Thư Mục Dự Án

```
video_general/
├── README.md                          # Tài liệu tổng quan dự án
├── WORKFLOW_GUIDE.md                  # Hướng dẫn quy trình 6 bước làm phim AI chi tiết từ video
├── 01_scripts_and_blueprints/         # Kịch bản, Movie Blueprint và phân cảnh phân cảnh mẫu
│   └── sample_halong_sea_monster.md   # Dự án mẫu: "Thủy Quái Vịnh Hạ Long" (90s)
├── 02_characters_and_assets/          # Bảng tham chiếu đối tượng & Prompt tạo ảnh Character Turnaround
│   └── reference_sheet.md             # Đặc tả chi tiết nhân vật & đạo cụ cần cố định
├── 03_prompts/                        # Bộ prompts kỹ thuật điện ảnh chuẩn hóa cho Canvas
│   ├── canvas_prompts_seedance25.md   # Prompt văn bản từng cảnh (Scene 1, 2, 3)
│   └── canvas_prompts_seedance25.json # Dữ liệu JSON cấu hình để nạp vào automation tool
├── 04_raw_generations/                # Thư mục lưu trữ hình ảnh & video clips thô do AI tạo ra
├── 05_audio_and_voice/                # Kịch bản lồng tiếng tiếng Việt, SFX và nhạc nền BGM
│   └── voiceover_and_sfx_script.md    # Timeline âm thanh, cue lời thoại & hiệu ứng
├── 06_final_cut/                      # Dự án dựng hoàn chỉnh (CapCut / Premiere / Resolve)
└── tools/                             # Bộ công cụ tự động hóa kịch bản & prompt AI
    └── film_generator.py              # Tool Python tự động sinh Blueprint, Reference Sheet & Prompts
```

---

## 🚀 Hướng Dẫn Bắt Đầu Nhanh (Quick Start)

### 1. Xem kịch bản mẫu & bộ prompt có sẵn
- Mở [01_scripts_and_blueprints/sample_halong_sea_monster.md](file:///d:/projects/social_media/video_general/01_scripts_and_blueprints/sample_halong_sea_monster.md) để xem kịch bản mẫu chuẩn từ video.
- Mở [03_prompts/canvas_prompts_seedance25.md](file:///d:/projects/social_media/video_general/03_prompts/canvas_prompts_seedance25.md) để copy ngay bộ prompt đã gắn tag sẵn cho Akool Canvas.

### 2. Sử dụng công cụ tự động sinh kịch bản cho đề tài mới
Nếu bạn muốn tạo một bộ phim với ý tưởng khác (Cyberpunk, Cổ trang kiếm hiệp, Anime, Kinh dị...):
```powershell
# Chạy bộ công cụ CLI tương tác để sinh toàn bộ kịch bản, bảng tham chiếu và prompts
python tools/film_generator.py
```

### 3. Thực hiện trên nền tảng Akool AI Canvas
1. Đăng ký/đăng nhập tài khoản tại [Akool](https://akool.com).
2. Vào tính năng **Canvas** (Node-based editor).
3. Tải các ảnh tham chiếu trong thư mục `02_characters_and_assets/` lên Canvas và đặt tên nhãn (`@man_char`, `@woman_char`, `@sea_monster`, `@patrol_boat`).
4. Thêm node **Video**, nối các ảnh tham chiếu vào node Video.
5. Chọn model **Seedance 2.5**, độ phân giải **720p / 1080p / 4K**, thời lượng 10s - 30s.
6. Dán prompt tương ứng từ `03_prompts/canvas_prompts_seedance25.md` vào và bấm **Generate**.
7. Tải các clip hoàn thành về thư mục `04_raw_generations/`.

### 4. Hậu kỳ & Lồng tiếng
- Sử dụng tài liệu `05_audio_and_voice/voiceover_and_sfx_script.md` để tạo giọng đọc AI (ElevenLabs / CapCut) và ghép SFX/BGM vào CapCut hoặc Premiere.

---

## 💰 Cơ Hội Tham Gia "Akool Film Challenge"
- Theo chia sẻ trong video, Akool có chương trình cuộc thi làm phim AI:
  - **Phần thưởng nộp bài hợp lệ**: 100$ cho mỗi video đạt tiêu chuẩn.
  - **Giải thưởng xếp hạng cuộc thi**: Lên đến 500.000$.
  - Xem hướng dẫn chi tiết cách thức nộp bài trong [WORKFLOW_GUIDE.md](file:///d:/projects/social_media/video_general/WORKFLOW_GUIDE.md).
