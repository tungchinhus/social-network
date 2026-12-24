# CLAUDE.md — video_general

Dự án làm phim AI và dựng video tự động bằng Claude + 2 máy (từ 2026-12-06):
- **Máy host GPU 24GB** (RTX PRO 4000 Blackwell 24GB, 96GB RAM): sinh ảnh/video bằng ComfyUI. **Người dùng tự bật khi GPU host rảnh** (`tools/start_host_comfyui.ps1`); cài một lần bằng `tools/setup_host_24gb.ps1`; hướng dẫn: `HOST_24GB_SETUP.md`.
- **Laptop RTX 4050 6GB, 32GB RAM, Windows**: dựng, Whisper, ffmpeg, Remotion; gửi job sang host qua `tools/comfy_client.py` (địa chỉ ở `tools/comfy_host.txt` hoặc biến `COMFY_HOST`).
- Cả 2 máy có **Claude Pro** (điều phối/phân tích/viết) và khoá **Gemini** (việc viết tốn token) — xem mục "Phân việc".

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

## Phân việc: Claude điều phối — Gemini viết khối lượng lớn — công cụ nội bộ làm việc nặng (từ 2026-12-06)
Cả **host và laptop đều có Claude Pro** (Claude Code). Mục tiêu: dành hạn mức Claude cho phân tích, quyết định và duyệt.

| Ai làm | Việc |
|---|---|
| **Claude Pro** (host hoặc laptop) | Lập kế hoạch video/đơn, chia việc, chọn công cụ; viết **brief** ngắn; duyệt + sửa bản của Gemini (dữ kiện, giọng, độ dài); viết đoạn ngắn cần chất lượng cao (hook, câu chốt, tiêu đề chốt); chọn ảnh/take; đọc kết quả QC; sửa script |
| **Gemini** (`tools/gemini_client.py`) | Nháp bài dài, kịch bản nháp, mô tả/caption/hashtag, prompt shot hàng loạt + biến thể, dịch, tóm tắt tài liệu/transcript dài, liệt kê ý tưởng |
| **Công cụ nội bộ** | Ảnh/video AI: ComfyUI trên host (RealVisXL, Wan 2.2, SeedVR2) · ASR: faster-whisper · dựng/hậu kỳ/âm thanh: ffmpeg, Remotion, `auto_edit/`, `scripts/` · QC: ebur128, blackdetect, freezedetect |

Cách giao Gemini (phiên Claude Code trên máy Windows):
1. Claude ghi brief vào file, ví dụ `projects/<video>/03_prompts/brief_<viec>.md`: mục tiêu, dữ kiện được dùng, định dạng đầu ra, độ dài, điều cấm.
2. `python tools/gemini_client.py --prompt-file <brief> --out <file kết quả>` (thêm `--json` khi cần JSON, `--system-file` cho vai trò).
3. Claude đọc kết quả, soát dữ kiện với nguồn và kỹ năng, sửa thành bản cuối `<tên>_final.md`; giữ bản Gemini để đối chiếu. **Không viết lại từ đầu** bản dài nếu chỉ cần sửa.
4. Gemini lỗi/hết hạn mức → Claude viết thay (ngắn gọn hơn) và ghi chú lại.
- Mỗi máy chạy `tools\setup_gemini.bat` một lần (khoá lưu riêng từng máy). Cùng một Google project = chung hạn mức.
- Dự án video là **dự án cá nhân**, dùng Gemini (gói miễn phí) thoải mái. Quy tắc duy nhất: **không đưa dữ liệu công ty** vào dự án này.
- Máy ảo/cloud của Claude chưa ra được mạng tới Google → phiên chạy ở đó (ví dụ phiên học tự động) vẫn do Claude làm.
- Hệ thống đơn hàng: `gemini_tasks` trong `tools/orders/config.json` (ORDER_SYSTEM.md).

## Quy ước
- Không để file của riêng một video ở thư mục gốc hay trong `tools/`, `auto_edit/scripts/`.
- Phiên học chỉ ghi vào `skills/` và `skills_lab/`; không sửa code hay dữ liệu sản xuất.
- Không xoá file; nội dung cũ chuyển xuống mục "Lưu trữ".
- Claude không tự khởi động hay lên lịch job GPU trên máy host: chỉ chuẩn bị script/lệnh để người dùng tự chạy khi GPU rảnh.
- Viết tiếng Việt, giữ thuật ngữ kỹ thuật tiếng Anh.

## Cho Claude Code tự nạp kỹ năng (tuỳ chọn)
Chạy một lần trong PowerShell tại thư mục dự án:
`New-Item -ItemType Junction -Path .claude\skills -Target skills` (tạo thư mục `.claude` trước nếu chưa có).
