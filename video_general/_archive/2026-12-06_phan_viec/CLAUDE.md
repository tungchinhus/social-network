# CLAUDE.md — video_general

Dự án làm phim AI và dựng video tự động bằng Claude + 2 máy (từ 2026-12-06):
- **Máy host GPU 24GB** (RTX PRO 4000 Blackwell 24GB, 96GB RAM): sinh ảnh/video bằng ComfyUI. **Người dùng tự bật khi GPU host rảnh** (`tools/start_host_comfyui.ps1`); cài một lần bằng `tools/setup_host_24gb.ps1`; hướng dẫn: `HOST_24GB_SETUP.md`.
- **Laptop RTX 4050 6GB, 32GB RAM, Windows**: dựng, Whisper, ffmpeg, Remotion; gửi job sang host qua `tools/comfy_client.py` (địa chỉ ở `tools/comfy_host.txt` hoặc biến `COMFY_HOST`).

## Bộ kỹ năng
- Kỹ năng chuyên môn: `skills/<tên>/SKILL.md` — đọc kỹ năng liên quan trước khi viết kịch bản, prompt AI, dựng hay mix.
- Danh mục + lịch học: `skills_lab/SKILL_INDEX.md`
- Nhật ký học / hàng đợi nghiên cứu / nguồn: `skills_lab/learning_log.md`, `research_queue.md`, `sources.md`
- Phiên học tự động hằng ngày theo `skills/video-skill-learning/SKILL.md`.

## Cấu trúc dự án
Đây là dự án mẫu để chạy tạo video: **mỗi video một thư mục riêng** trong `projects/<ngày>_<tên>/` (danh sách: `projects/README.md`).
- Tạo video mới: `python tools/new_project.py "Tên"` (thêm `--phim-ai` cho phim AI). Đọc `README.md` của video trước khi làm.
- Phim AI: `01_scripts_and_blueprints/` kịch bản · `02_characters_and_assets/` reference sheet · `03_prompts/` prompt Seedance/ComfyUI · `04_raw_generations/` clip thô · `05_audio_and_voice/` thoại/SFX · `06_final_cut/` bản dựng
- Dựng từ footage: `input/` (chỉ đọc) · `data/` lời và mốc thời gian · `work/` file trung gian · `output/` bản cuối
- Cả hai loại có `scripts/` (script riêng của video) và `work/`
- Đường dẫn `0x_*/`, `input/`, `work/`, `data/`, `output/` ghi trong kỹ năng được hiểu là **tính từ thư mục của video đang làm**
- Dùng chung: `skills/` · `tools/` · `auto_edit/` (script dựng chung, model Whisper, Remotion; code hiệu ứng từng video ở `auto_edit/remotion/src/videos/<tên>/`)

## Hệ thống đơn hàng (thử nghiệm, chưa bán)
- Web nhận yêu cầu viết bài/dựng video (không thu tiền) → chủ xưởng duyệt → Claude (gói Pro, `claude -p` không công cụ) điều phối và viết → worker host (GPU trong khung giờ rảnh) / laptop (việc nhẹ) làm.
- Code: `tools/orders/` (orchestrator.py, worker.py, handlers.py, common.py — danh sách loại việc `TASK_TYPES`, mock_server.py, demo_order.py). Tài liệu + đặc tả API: `ORDER_SYSTEM.md`.
- Thêm loại việc mới: khai báo trong `TASK_TYPES` + viết handler; không bao giờ cho worker chạy lệnh lấy từ nội dung đơn.

## Gemini giảm tải Claude (từ 2026-12-06)
- `tools/gemini_client.py` (khoá ở biến môi trường `GEMINI_API_KEY`, model trong `tools/gemini_config.json`): giao Gemini các việc viết
  khối lượng lớn — nháp bài, kịch bản nháp, prompt hàng loạt, dịch, tóm tắt; Claude điều phối, viết brief, duyệt và sửa bản cuối.
- Phiên Claude Code chạy trên máy Windows của bạn gọi được: `python tools/gemini_client.py --prompt-file brief.md --out draft.md`.
  (Máy ảo/cloud của Claude chưa ra được mạng tới Google → ở đó vẫn do Claude làm.)
- Gói miễn phí: không gửi dữ liệu cá nhân/khách hàng. Đơn hàng: bật theo từng loại việc bằng `gemini_tasks` (ORDER_SYSTEM.md).

## Quy ước
- Không để file của riêng một video ở thư mục gốc hay trong `tools/`, `auto_edit/scripts/`.
- Phiên học chỉ ghi vào `skills/` và `skills_lab/`; không sửa code hay dữ liệu sản xuất.
- Không xoá file; nội dung cũ chuyển xuống mục "Lưu trữ".
- Claude không tự khởi động hay lên lịch job GPU trên máy host: chỉ chuẩn bị script/lệnh để người dùng tự chạy khi GPU rảnh.
- Viết tiếng Việt, giữ thuật ngữ kỹ thuật tiếng Anh.

## Cho Claude Code tự nạp kỹ năng (tuỳ chọn)
Chạy một lần trong PowerShell tại thư mục dự án:
`New-Item -ItemType Junction -Path .claude\skills -Target skills` (tạo thư mục `.claude` trước nếu chưa có).
