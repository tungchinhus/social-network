# Workflow ComfyUI cho worker GPU

Worker chạy `wan_i2v`, `ltx2`, `upscale` bằng file workflow **dạng API** đặt ở đây: `wan_i2v.json`, `ltx2.json`, `upscale.json`.

Cách tạo (trên host, một lần):
1. Mở ComfyUI → Templates → chọn mẫu (Wan 2.2 14B Image to Video / LTX-2 / SeedVR2), chạy thử 1 lần cho tới khi ra kết quả đẹp.
2. Ở các ô cần thay mỗi job, gõ placeholder: `{{prompt}}` (prompt chuyển động), `{{negative}}`, `{{image}}` (ô LoadImage), `{{seed}}`, `{{width}}`, `{{height}}`, `{{frames}}`, `{{resolution}}`.
   Với ô số (seed, width…), placeholder nằm nguyên trong dấu nháy (`"{{seed}}"`) sẽ được thay bằng số.
3. Menu Workflow → Export (API) → lưu đúng tên ở thư mục này.
4. Chưa có file → việc báo lỗi "chưa có wan_i2v.json" và không thử lại.
