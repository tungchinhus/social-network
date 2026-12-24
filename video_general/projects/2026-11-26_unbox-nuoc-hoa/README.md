# Khui kiện nước hoa

Video dọc dựng từ footage quay sẵn (nguồn 142s, bản cắt B 38.9s, làm mờ chữ trên thùng).

## Trạng thái
- Bản xem trước chờ duyệt: `work/preview_B.mp4` (thường) và `work/preview_B_vui.mp4` (có nhạc, hiệu ứng).
- Chưa xuất bản cuối.
- File footage gốc không còn trong `input/`; xuất bản cuối chỉ cần `work/cut_B.mp4`. Muốn cắt lại thì chép file gốc (tên ghi ở `work/timeline_proposal.json`) vào `input/`.

## Thư mục
| Thư mục | Nội dung |
|---|---|
| `input/` | Footage gốc (chỉ đọc) |
| `data/` | `captions.json` (chữ trên hình), `fun.json` (mốc hiệu ứng vui) |
| `scripts/` | `build.py`, `make_captions.py` |
| `work/` | Bản cắt, âm thanh, bản xem trước, ảnh kiểm tra |
| `output/` | Bản cuối |

Code Remotion: `auto_edit/remotion/src/videos/unbox-nuoc-hoa/`.

## Lệnh (chạy từ thư mục này)
```powershell
python scripts\make_captions.py            # sửa CAPTIONS trong script trước -> data\captions.json + SRT/ASS
python scripts\build.py preview            # thêm --vui cho bản vui
python scripts\build.py final              # chỉ sau khi duyệt; không ghi đè
python ..\..\auto_edit\scripts\cut.py work\timeline_proposal.json B work\cut_B.mp4   # cắt lại (cần footage gốc; ghi đè cut_B.mp4)
```
