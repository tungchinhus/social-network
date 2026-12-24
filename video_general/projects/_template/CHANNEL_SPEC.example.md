# CHANNEL SPEC — <Tên Kênh / Series>

> File quy chuẩn sống được khóa từ phiên **Grill Me** (xem `skills/channel-brand-spec/SKILL.md`).
> Mọi tập video của kênh phải tuân thủ tuyệt đối file này để giữ đồng nhất thương hiệu.

## 1. Nền & Bảng màu (Palette)
- **Theme:** Dark / Warm Cream *(chọn 1)*
- **Background:** `#0B0F17`
- **Surface / Card:** `#141A26`
- **Text Primary:** `#F8FAFC`
- **Text Muted:** `#94A3B8`
- **Accent Primary:** `#38BDF8`
- **Warning / Alert:** `#EF4444`

## 2. Typography (Tiếng Việt chuẩn dấu)
- **Display / Hook:** `BeVietnamPro-Black` (`auto_edit/remotion/public/fonts/BeVietnamPro-Black.ttf`)
- **Heading:** `BeVietnamPro-ExtraBold`
- **Body / Subtitle:** `BeVietnamPro-Bold`
- **Mono / Code / Số liệu:** `JetBrains Mono`

## 3. Mật độ chữ & Anti-PowerPoint
- **Tối đa chữ / cảnh:** ≤ 10 từ (không biến màn hình thành slide thuyết trình).
- **Quy tắc chuyển động:** Không khung hình nào đứng yên quá 2.5s; dùng chuyển động cuộn UI thật, highlight theo word-timestamp, hoặc biểu đồ/3D.
- **Cấm kỵ:**
  - Cấm icon hoạt hình màu mè rẻ tiền / clipart / emoji mặc định.
  - Cấm chuyển cảnh PowerPoint mặc định.

## 4. Giọng đọc & Âm thanh (Khóa cứng)
- **Voice ID cố định:** `<Tên / ID giọng ElevenLabs / TTS>` *(không đổi giọng giữa tập hoặc giữa các tập)*
- **Lấy hơi & Ngắt nghỉ:** Có thẻ nghỉ tự nhiên đầu câu chuyện; **cấm** dùng bộ lọc ép tốc độ (`atempo > 1.0`) làm bẹp âm sắc.
- **Loudness master:** `-14 LUFS`, True Peak `≤ -1 dBTP` (2-pass loudnorm, `-ar 48000`).

## 5. Nhịp xuất bản kênh
- **Video dài (> 8 phút):** 2 tập / tuần.
- **Shorts mở phễu (9:16):** 2 tập / tuần (cắt từ điểm cao trào của video dài).

## 6. Tham khảo phong cách gốc (nếu có)
- 3 video tham khảo: `<URL 1>`, `<URL 2>`, `<URL 3>`
- Ghi chú nhịp & look: `<tóm tắt 6 khung hình mẫu>`
