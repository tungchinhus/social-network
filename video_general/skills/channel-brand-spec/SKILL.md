---
name: channel-brand-spec
description: Khóa quy chuẩn thương hiệu & thiết kế kênh trước khi dựng video (phương pháp Grill Me của Matt Pocock + trích xuất phong cách từ 3 video/6 khung hình mẫu). Dùng khi khởi tạo kênh mới, trước khi render video code-driven (HyperFrames/Remotion) để tránh lỗi "slide PowerPoint nhồi chữ".
---

# Channel Brand Spec & Grill Me (Pre-Flight)

## Trạng thái
- version: 1.0 · last_updated: 2026-12-09 · confidence: cao (đúc kết từ quy trình Grill Me / Matt Pocock & hệ thống xưởng video AI)

## Tại sao cần kỹ năng này?
Nếu giao thẳng cho AI câu lệnh *"hãy làm cho tôi một video thật ngầu"* khi chưa có bộ quy chuẩn thiết kế, AI sẽ tự sinh ra **những khung chữ đứng im như slide PowerPoint**, sai font tiếng Việt (vỡ dấu), chèn icon hoạt hình rẻ tiền, và mỗi tập một kiểu.

Giải pháp: **Phỏng vấn khóa quy chuẩn một lần duy nhất (Grill Me)** rồi lưu thành file sống `CHANNEL_SPEC.md` (hoặc `brand_spec.json`) để dùng xuyên suốt 100+ tập sau.

---

## Phần 1: Phỏng vấn Grill Me (5 câu hỏi bắt buộc trước khi code)

Khi người dùng yêu cầu dựng kênh mới hoặc phong cách video mới (đặc biệt với HyperFrames / Remotion / explainer), **DỪNG LẠI** và hỏi lần lượt 5 câu ngắn gọn trước khi viết code:

1. **Nền & Bảng màu (Theme & Palette):**
   - Nền tối (dark `#0B0F17`, accent neon/vàng/xanh) hay nền sáng màu kem ấm (`#FAF7F2`, chữ than `#18181B`, accent đỏ/cam)?
2. **Typography tiếng Việt (Vietnamese-safe Fonts):**
   - Dùng font nào không vỡ dấu tiếng Việt? (Mặc định dự án đã có `BeVietnamPro` trong `auto_edit/remotion/public/fonts/`; các lựa chọn khác: `Inter`, `Plus Jakarta Sans`, `Space Grotesk` cho số/tiêu đề).
3. **Mật độ chữ & Anti-PowerPoint (Text Density & Layout):**
   - Tối đa bao nhiêu chữ trên một cảnh/thẻ? (Khuyến nghị: ≤ 8–12 từ/cảnh cho video ngắn hoặc explainer động; **cấm** nhồi đoạn văn dài vào slide tĩnh).
4. **Quy tắc đồ họa & Cấm kỵ (Visual Rules & Taboos):**
   - Có **cấm** dùng icon hoạt hình xanh đỏ rẻ tiền / emoji mặc định / clipart không? Thay bằng gì? (ví dụ: UI mockup thật cuộn mượt, biểu đồ dữ liệu động, ảnh/clip thật, Three.js 3D, hoặc icon nét mảnh monochrome Lucide/SVG).
5. **Giọng đọc & Nhịp điệu (Voice & Pacing):**
   - Khóa cứng **1 Voice ID** duy nhất cho kênh là gì? Nhịp cắt trung bình (ví dụ 2–4s đổi góc/trạng thái UI, sync theo từng từ của `faster-whisper`)?

> **Quy tắc lưu trữ:** Sau khi người dùng trả lời xong, ghi ngay vào `CHANNEL_SPEC.md` (ở thư mục gốc kênh hoặc `projects/<video>/CHANNEL_SPEC.md`). Các tập sau chỉ cần đọc file này, **không hỏi lại**.

---

## Phần 2: Tự chế phong cách riêng (Reference Style Extractor)

Khi muốn làm kênh theo một ngách bất kỳ (tài chính cá nhân, kinh tế, tóm tắt sách, lịch sử...) mà chưa biết thiết kế ra sao:
1. Tìm **3 video** (nước ngoài hoặc kênh chuẩn) có phong cách đồ họa mà bạn thích nhất.
2. Trích **6 khung hình mẫu** (keyframes đại diện: hook, thẻ giải thích, biểu đồ/số liệu, chuyển cảnh, UI callout, kết bài).
3. Giao 6 khung hình đó cho AI (hoặc Gemini Vision) phân tích 4 yếu tố:
   - **Bảng màu hex** (nền, chữ chính, chữ phụ, màu nhấn/cảnh báo).
   - **Phân cấp chữ** (tỉ lệ kích thước tiêu đề / nội dung, viết hoa/thường, khoảng cách dòng).
   - **Loại chuyển động** (easing, trượt cửa sổ, zoom vào vùng UI, highlight từng chữ).
   - **Nhịp chuyển cảnh** (trung bình bao nhiêu giây đổi bố cục).
4. Đóng gói kết quả vào `CHANNEL_SPEC.md` để tạo thành khuôn riêng độc bản.

---

## Phần 3: Quy tắc tần suất kênh mới
- Kênh YouTube mới **không** đăng dồn dập 2–3 video AI/ngày (dễ bị thuật toán bóp phân phối).
- Nhịp khuyến nghị: **2 video dài (> 8 phút) / tuần** + **2 video Shorts cắt ra mở phễu / tuần**, giữ đều đặn và đồng nhất theo `CHANNEL_SPEC.md`.

---

## Áp dụng vào dự án này
- Template chuẩn: `projects/_template/CHANNEL_SPEC.example.md`.
- Khi khởi tạo video mới bằng `tools/new_project.py`, copy `CHANNEL_SPEC.md` của kênh vào thư mục dự án (hoặc tham chiếu bản chung của kênh) trước khi giao brief cho Gemini hoặc chạy HyperFrames/Remotion.
