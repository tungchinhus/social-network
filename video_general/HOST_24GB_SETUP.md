# Máy host GPU 24GB — cài đặt và chạy (từ 2026-12-06)

**Máy host hiện tại:** NVIDIA **RTX PRO 4000 Blackwell** — 24GB GDDR7 ECC, băng thông 672 GB/s, công suất tối đa 145W, có Tensor Core thế hệ 5 hỗ trợ FP4 — kèm **96GB RAM**. (nguồn: nvidia.com, đọc 12/2026)
- Blackwell cần driver NVIDIA R570+ và PyTorch build CUDA ≥ 12.8 → dùng bản ComfyUI portable mặc định (cu128/cu130), **không dùng bản cu126**. `setup_host_24gb.ps1` tự kiểm tra PyTorch có thấy GPU.
- 96GB RAM: LTX-2 fp8 (~45GB RAM khi nạp) chạy thoải mái, không cần page file lớn. ComfyUI giữ model đã offload trong RAM nên đổi qua lại giữa Wan high/low-noise nhanh hơn.
- Card 145W với băng thông 672 GB/s thấp hơn RTX 3090 (936 GB/s, 350W) → **ước tính** chậm hơn số đo RTX 3090 ở dưới khoảng 1,5–2 lần. Đây là suy luận, chưa đo: hãy ghi số thật sau lần chạy đầu.
- FP4 phần cứng: có thể thử `ltx-2-19b-dev-fp4` (20GB) + `gemma_3_12B_it_fp4_mixed` (9,45GB) để còn dư VRAM cho 1080p. Bản này chưa có trong setup_models.py: thử sau khi bản fp8 chạy ổn.

Phân công: **máy host 24GB** sinh ảnh/video (ComfyUI). **Laptop RTX 4050 6GB** lo dựng, Whisper, ffmpeg, Remotion và gửi job sang host.
Không có gì tự chạy trên host: **bạn tự bật ComfyUI khi GPU host rảnh**, tắt cửa sổ là trả GPU lại ngay.

## Cài một lần (trên máy host, Windows)
1. Chép thư mục dự án (ít nhất `tools/`) sang host. Cài Git và 7-Zip, cập nhật driver NVIDIA.
2. `powershell -ExecutionPolicy Bypass -File tools\setup_host_24gb.ps1` (thêm `-InstallDir E:\` nếu muốn cài ổ khác)
   - Tải ComfyUI portable (~2GB) → `D:\ComfyUI_windows_portable`
   - Cài node: ComfyUI-Manager, GGUF, KJNodes, VideoHelperSuite, LTXVideo, SeedVR2
   - Gọi `setup_models.py --profile host24`, hỏi từng nhóm, mỗi nhóm in dung lượng trước khi tải:

| Nhóm | Nội dung | Dung lượng |
|---|---|---|
| keyframe | RealVisXL V5.0 (ảnh khung photoreal) | ~6.5GB |
| wan14b_i2v | Wan 2.2 I2V-A14B fp8 high+low + LoRA lightx2v 4 bước + UMT5 + VAE 2.1 | ~37GB |
| ltx2 | LTX-2 19B distilled fp8 + upscaler x2 + Gemma 3 12B fp8 (có audio) | ~41GB |
| seedvr2 | SeedVR2 7B sharp fp16 + VAE (upscale) | ~17GB |
| wan14b_t2v | Wan 2.2 T2V-A14B (tuỳ chọn) | ~37GB |

   Cần ổ trống ≥150GB, nên là SSD NVMe (model 14–27GB nạp từ ổ mỗi lần bật ComfyUI). Host 96GB RAM nên không cần chỉnh page file.

## Mỗi lần GPU host rảnh
1. Trên host: `python tools\gpu_idle_check.py` (tuỳ chọn) để xem GPU đang rảnh hay bận.
2. `powershell -ExecutionPolicy Bypass -File tools\start_host_comfyui.ps1`. Script kiểm tra GPU, hỏi lại nếu đang có việc khác, in IP LAN rồi bật ComfyUI ở cổng 8188. Thêm `-LocalOnly` nếu chỉ dùng ngay trên host.
3. Trên laptop: ghi `IP:8188` của host vào `tools\comfy_host.txt` (hoặc `setx COMFY_HOST 192.168.x.x:8188`).
4. Chạy script của video, vd. `python scripts/comfy_keyframes.py`. Script in tên GPU, VRAM trống và số job đang chờ, rồi tải kết quả về thư mục video trên laptop.
   Hoặc mở `http://<IP host>:8188` trên trình duyệt laptop để dùng workflow mẫu (Templates → Wan 2.2 / LTX-2).

## Thông số gợi ý cho 24GB (điểm xuất phát, cần đo rồi ghi vào skills_lab/model_matrix.md)
- **Wan 2.2 I2V 14B fp8:** 1280×720, 81 khung (~5s @16fps), LoRA lightx2v 4 bước (CFG 1). Nạp lần lượt high-noise rồi low-noise, mỗi model ~14GB.
- **LTX-2 19B distilled fp8:** chạy thử ở 1280×720, bản cuối 1920×1088, 121 khung (5s @24fps), CFG 1.0, euler_ancestral; 2 pass (nửa độ phân giải 8 bước → upscale x2 → 3 bước). Một người dùng đo trên RTX 3090: ~96s/clip 720p, ~198s/clip 1080p khi model đã nạp; VRAM đỉnh 23.3GB, RAM ~45GB. Audio LTX-2 chất lượng kém → làm tiếng riêng.
- **SeedVR2:** fp16, offload none, blocks_to_swap 0, tắt tiling, batch_size 21 (theo dạng 4n+1), resolution 1080. Bản 7B có thể cần bật tile khi lên 4K.
- **Ảnh khung SDXL:** 1344×768 hoặc 1216×832, có thể chạy batch 4.
- Không chạy Whisper hay render Remotion trên host cùng lúc với ComfyUI.

## Bảo mật
ComfyUI không có mật khẩu. Chỉ cho Firewall mở ở mạng Private, không port-forward ra Internet. Tắt ComfyUI khi xong việc.
