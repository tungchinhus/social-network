# 💻 HƯỚNG DẪN LÀM PHIM AI CỤC BỘ BẰNG GPU (LOCAL WORKFLOW GUIDE)

> **Cập nhật 2026-12-06:** sinh ảnh/video nay chạy trên **máy host GPU 24GB** — xem [HOST_24GB_SETUP.md](HOST_24GB_SETUP.md) (cài bằng `tools/setup_host_24gb.ps1`, bạn tự bật `tools/start_host_comfyui.ps1` khi GPU host rảnh). Nội dung bên dưới là cấu hình laptop RTX 4050 6GB, giữ lại làm phương án dự phòng.
> Tối ưu hóa 100% cho cấu hình: **NVIDIA GeForce RTX 4050 Laptop GPU (6GB VRAM) + 32GB RAM**

---

## 🚀 KẾT QUẢ ĐÃ THỰC THI THÀNH CÔNG TRÊN MÁY BẠN

Hệ thống đã kiểm tra phần cứng và chạy sinh tự động toàn bộ 8 file lồng tiếng tiếng Việt chuẩn điện ảnh ngay tại:
📁 Thư mục: `d:\projects\social_media\video_general\projects\2026-11-21_halong-thuy-quai\05_audio_and_voice\generated_voices\`

| File âm thanh | Nhân vật | Lời thoại | Trạng thái |
|---|---|---|---|
| `sc1_01_dan_dep_phet.mp3` | Dân (Nam) | *"Đẹp phết đấy! Em thấy sao?"* | ✅ Đã sẵn sàng (20 KB) |
| `sc1_02_linh_chua_tung_thay.mp3` | Linh (Nữ) | *"Em chưa từng thấy nơi nào đẹp như thế này..."* | ✅ Đã sẵn sàng (19 KB) |
| `sc1_03_linh_cai_gi_vay.mp3` | Linh (Nữ) | *"Anh Dân, cái gì dưới nước vậy?!"* | ✅ Đã sẵn sàng (18 KB) |
| `sc2_01_dan_bam_chat.mp3` | Dân (Nam) | *"Bám chặt lấy thành thuyền! Mau lên!"* | ✅ Đã sẵn sàng (22 KB) |
| `sc2_02_linh_re_phai.mp3` | Linh (Nữ) | *"Nó đang đuổi theo ngay sau lưng! Rẽ phải đi anh!"* | ✅ Đã sẵn sàng (27 KB) |
| `sc3_01_dan_hang_dau_go.mp3` | Dân (Nam) | *"Phía trước có vòm hang đá! Ta phải chui vào đó!"* | ✅ Đã sẵn sàng (27 KB) |
| `sc3_02_linh_no_lan_roi.mp3` | Linh (Nữ) | *"Nó lặn xuống rồi... Nó đâu rồi anh?"* | ✅ Đã sẵn sàng (23 KB) |
| `sc3_03_dan_ngay_duoi_chan.mp3` | Dân (Nam) | *"Nó đang ở ngay dưới chân chúng ta..."* | ✅ Đã sẵn sàng (17 KB) |

---

## 🛠️ CÀI ĐẶT COMFYUI ĐỂ TẠO VIDEO & ẢNH NHÂN VẬT TRÊN RTX 4050

ComfyUI chính là phiên bản cục bộ (Local Offline) mạnh mẽ nhất tương đương với **Akool Canvas** trong video.

### Bước 1: Tải ComfyUI Portable (Standalone) hoặc ComfyUI Desktop
Bạn có 3 lựa chọn cài đặt cực kỳ thuận tiện:

- **Cách 1: Tải trực tiếp file Portable 7z mới nhất từ Comfy-Org (Đã cập nhật link chuẩn)**:
  - 👉 [ComfyUI_windows_portable_nvidia.7z (Bản mới nhất)](https://github.com/Comfy-Org/ComfyUI/releases/latest/download/ComfyUI_windows_portable_nvidia.7z) *(Khoảng 1.9 GB)*
  - Dự phòng bản cu126: [ComfyUI_windows_portable_nvidia_cu126.7z](https://github.com/Comfy-Org/ComfyUI/releases/latest/download/ComfyUI_windows_portable_nvidia_cu126.7z)
  - Giải nén vào thư mục: `D:\ComfyUI_windows_portable`.

- **Cách 2: Dùng ComfyUI Desktop (Khuyên dùng - Cài như app thông thường, tự cập nhật)**:
  - Trang chủ tải chính thức: 👉 [https://comfy.org/download](https://comfy.org/download)
  - Bấm tải bản Windows Installer (`.exe`), cài đặt và chọn vị trí lưu trên ổ `D:\`.

- **Cách 3: Chạy trực tiếp từ Git (Máy bạn đã có sẵn Python 3.10 + PyTorch CUDA 12.1)**:
  - Mở PowerShell và chạy lệnh:
    ```powershell
    cd D:\
    git clone https://github.com/comfyanonymous/ComfyUI.git
    cd ComfyUI
    pip install -r requirements.txt
    python main.py
    ```

### Bước 2: Tải 2 Model Video nhẹ nhất chạy mượt trên 6GB VRAM
Với card RTX 4050 6GB VRAM, hãy tải 2 model sau và đặt vào thư mục `D:\ComfyUI_windows_portable\ComfyUI\models\checkpoints\`:

1. **LTX-Video (0.9.1 / 0.9.5)**:
   - *Đặc điểm*: Tốc độ siêu nhanh, chỉ ngốn khoảng 4.5 GB VRAM, sinh video 24fps mượt mà.
   - *Link tải*: [HuggingFace - Lightricks/LTX-Video](https://huggingface.co/Lightricks/LTX-Video/tree/main)
2. **Wan 2.1 (Bản 1.3B FP8 hoặc GGUF)**:
   - *Đặc điểm*: Model mới nhất của Alibaba, khả năng hiểu ngôn ngữ và chuyển động điện ảnh cực đỉnh, bản 1.3B FP8 chỉ cần ~5.5 GB VRAM.
   - *Link tải*: [HuggingFace - Wan-AI/Wan2.1-T2V-1.3B](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B)

### Bước 3: Khóa khuôn mặt nhân vật (Consistent Character)
- Cài Custom Node **ComfyUI-IPAdapter-Plus** hoặc **ComfyUI-PuLID**:
  - Cho phép đưa 1 ảnh mặt của bạn vào, model sẽ giữ nguyên diện mạo của bạn trên mọi khung hình và góc máy.

### Bước 4: Khởi động & Nạp Prompt
1. Nhấp đúp vào file `run_nvidia_gpu.bat` trong thư mục ComfyUI.
2. Trình duyệt tự mở tại: `http://127.0.0.1:8188`.
3. Copy các prompt trong file [canvas_prompts_seedance25.md](projects/2026-11-21_halong-thuy-quai/03_prompts/canvas_prompts_seedance25.md) vào ô Prompt.
4. Bấm **Queue Prompt** để bắt đầu sinh video.

---

## 🎬 HƯỚNG DẪN DỰNG PHIM TRÊN CAPCUT NGAY BÂY GIỜ

Bạn đã có sẵn đầy đủ 8 file giọng thoại tiếng Việt. Hãy thực hiện ngay bước hậu kỳ:
1. Mở **CapCut PC**.
2. Kéo các video clip (sinh từ ComfyUI hoặc Akool Canvas) vào Timeline.
3. Kéo thả 8 file âm thanh từ thư mục [generated_voices](projects/2026-11-21_halong-thuy-quai/05_audio_and_voice/generated_voices) vào đúng vị trí tương ứng theo [Timeline Cue Sheet](projects/2026-11-21_halong-thuy-quai/05_audio_and_voice/voiceover_and_sfx_script.md).
4. Thêm hiệu ứng âm thanh (tiếng cano rồ ga, tiếng quái vật gầm, tiếng sóng biển) từ thư mục âm thanh của CapCut.
5. Xuất phim hoàn thiện chất lượng cao!
