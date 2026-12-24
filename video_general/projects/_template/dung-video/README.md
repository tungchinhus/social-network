# <Tên video>

## Trạng thái
- Mới tạo, chờ footage trong `input/`.

## Thư mục
| Thư mục | Nội dung |
|---|---|
| `input/` | Footage gốc (chỉ đọc) |
| `data/` | Chữ trên hình, mốc thời gian (JSON) |
| `scripts/` | Script riêng của video này |
| `work/` | Phân tích, bản cắt, bản xem trước |
| `output/` | Bản cuối 1080x1920 |

## Lệnh (chạy từ thư mục này)
```powershell
C:\Python310\python.exe ..\..\auto_edit\scripts\analyze.py input\<file>.mp4 work\analysis
```
Cắt, phụ đề, dựng: theo [auto-edit-pipeline](../../skills/auto-edit-pipeline/SKILL.md). Duyệt timeline trước khi cắt, duyệt phụ đề trước khi chèn, duyệt bản xem trước trước khi xuất bản cuối.
