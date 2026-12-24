# CLAUDE.md — video_general

Dự án làm phim AI và dựng video tự động bằng Claude + GPU local (RTX 4050 6GB, 32GB RAM, Windows).

## Bộ kỹ năng
- Kỹ năng chuyên môn: `skills/<tên>/SKILL.md` — đọc kỹ năng liên quan trước khi viết kịch bản, prompt AI, dựng hay mix.
- Danh mục + lịch học: `skills_lab/SKILL_INDEX.md`
- Nhật ký học / hàng đợi nghiên cứu / nguồn: `skills_lab/learning_log.md`, `research_queue.md`, `sources.md`
- Phiên học tự động hằng ngày theo `skills/video-skill-learning/SKILL.md`.

## Cấu trúc dự án
- `01_scripts_and_blueprints/` kịch bản · `02_characters_and_assets/` reference sheet · `03_prompts/` prompt Seedance/ComfyUI
- `04_raw_generations/` clip thô · `05_audio_and_voice/` thoại/SFX · `06_final_cut/` bản dựng
- `auto_edit/` pipeline dựng tự động (faster-whisper, ffmpeg, Remotion) · `tools/` script hỗ trợ

## Quy ước
- Phiên học chỉ ghi vào `skills/` và `skills_lab/`; không sửa code hay dữ liệu sản xuất.
- Không xoá file; nội dung cũ chuyển xuống mục "Lưu trữ".
- Viết tiếng Việt, giữ thuật ngữ kỹ thuật tiếng Anh.

## Cho Claude Code tự nạp kỹ năng (tuỳ chọn)
Chạy một lần trong PowerShell tại thư mục dự án:
`New-Item -ItemType Junction -Path .claude\skills -Target skills` (tạo thư mục `.claude` trước nếu chưa có).
