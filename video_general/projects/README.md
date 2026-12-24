# Danh sách video

Mỗi video là một thư mục `<ngày bắt đầu>_<tên>`. Mở `README.md` trong thư mục để xem trạng thái và lệnh chạy.

| Thư mục | Video | Loại | Trạng thái (2026-11-30) |
|---|---|---|---|
| [2026-11-21_halong-thuy-quai](2026-11-21_halong-thuy-quai/README.md) | Thủy Quái Vịnh Hạ Long | Phim AI (dự án mẫu) | Đang sản xuất Scene 1 |
| [2026-11-26_unbox-nuoc-hoa](2026-11-26_unbox-nuoc-hoa/README.md) | Khui kiện nước hoa | Dựng từ footage | Có bản xem trước, chờ duyệt |
| [2026-11-27_emnhi](2026-11-27_emnhi/README.md) | emNhi (văn phòng vui) | Dựng từ footage | Có bản xem trước, chờ duyệt |
| [2026-12-06_mien-tay-mua-nuoc-noi-thap-nien-80](2026-12-06_mien-tay-mua-nuoc-noi-thap-nien-80/README.md) | Miền Tây mùa nước nổi thập niên 80 | Phim AI (thử nghiệm) | Có bài viết + bản dựng thử minh họa; chờ render AI |

## Tạo video mới
Chạy từ thư mục gốc dự án:
```powershell
python tools\new_project.py "Tên video"              # dựng từ footage quay sẵn
python tools\new_project.py "Tên phim" --phim-ai     # phim AI
```
Sau đó thêm một dòng vào bảng trên.

## Cái gì để ở đâu
- **Riêng của một video** (footage, prompt, lời thoại, mốc thời gian, script riêng, bản dựng) → trong thư mục video đó.
- **Dùng chung** → `skills/`, `tools/`, `auto_edit/` (script dựng chung, model Whisper, Remotion).
- **Ngoại lệ:** Remotion chỉ chạy một chỗ, nên code hiệu ứng của từng video nằm ở `auto_edit/remotion/src/videos/<tên>/`, file media trung gian ở `auto_edit/remotion/public/media/<tên>/`. Lời và mốc thời gian vẫn ở `data/` của video.
