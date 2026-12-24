# emNhi

Video dọc cảnh văn phòng vui (nguồn 29.8s, 720x1280), bong thoại có mũi tên bám theo người nói.

## Trạng thái
- Bản 4 "Bắt quả tang Việt giả bộ làm việc" (kịch bản đã duyệt 2026-11-30): bản xem trước `work/preview_emNhi_v4.mp4` chờ duyệt.
- Giữ để so sánh: bản 2 (`work/emNhi_v2.mp4`, `data/emnhi_v2.json`, `work/v2/`), bản 3 (`work/preview_emNhi_v3.mp4`, `data/emnhi_v3.json`, `work/v3/`). Muốn quay lại: chép file `data/emnhi_v<số>.json` đè lên `data/emnhi.json` rồi dựng.
- Chưa xuất bản cuối.
- Người trong video: Việt = anh áo xám đang ngồi, Nhi = nữ áo đen (người dùng xác nhận 2026-11-27). "Áo đỏ" là tên tạm, chưa xác nhận.

## Thư mục
| Thư mục | Nội dung |
|---|---|
| `input/` | `123.mp4` — bản sao của `Downloads\emNhi\123.mp4` (chỉ đọc) |
| `data/` | `emnhi.json` (đang dùng: bản 4 — lời, mốc, hiệu ứng), `emnhi_v2.json`, `emnhi_v3.json`, `emnhi_tracks.json` (vị trí mũi tên) |
| `scripts/` | `track_emnhi.py`, `build_emnhi.py` |
| `work/` | Kịch bản, âm thanh, bản xem trước |
| `output/` | Bản cuối |

Code Remotion: `auto_edit/remotion/src/videos/emnhi/`.

## Lệnh (chạy từ thư mục này)
```powershell
python scripts\track_emnhi.py              # chỉ khi đổi mốc KEYS
python scripts\build_emnhi.py preview
python scripts\build_emnhi.py final        # chỉ sau khi duyệt; không ghi đè
```
