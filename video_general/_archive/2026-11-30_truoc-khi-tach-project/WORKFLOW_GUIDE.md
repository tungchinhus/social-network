# 📖 HƯỚNG DẪN QUY TRÌNH LÀM PHIM AI CHẤT LƯỢNG CAO (WORKFLOW SOP)
> *Được đúc kết & chuẩn hóa từ video bài giảng của Phan Đông Giang: "Hướng Dẫn Làm Phim Bằng AI Chất Lượng Cao (Từng bước)"*

---

## 🎯 VẤN ĐỀ CỐT LÕI VÀ GIẢI PHÁP

### 1. Vấn đề của cách làm phim AI truyền thống
- Gõ text-to-video đơn lẻ: Mỗi lần bấm nút ra một khuôn mặt khác nhau, trang phục biến đổi, bối cảnh không đồng nhất.
- Khó kiểm soát nhiều nhân vật cùng xuất hiện trong một khung hình tương tác với nhau.
- Thiếu chiều sâu điện ảnh (cinematic movement): Các góc máy bị giật, tĩnh hoặc chuyển động ngẫu nhiên không có ý đồ đạo diễn.

### 2. Giải pháp đột phá trong video
- **Kiến trúc Node-based Canvas**: Quản lý trực quan toàn bộ các tài nguyên thị giác (Assets) trên một mặt phẳng làm việc vô hạn.
- **Model Seedance 2.5 (trên Akool)**: Model AI video thế hệ mới hỗ trợ đa ảnh tham chiếu (Multi-Image Reference Conditioning), nhận diện tag đối tượng `@tag_name` trực tiếp trong prompt.
- **Bộ khung kịch bản 6 giai đoạn (The 6-Stage AI Film Engine)**: Đảm bảo chuyển đổi mượt mà từ ý tưởng thô -> kịch bản phân cảnh -> bộ ảnh tham chiếu -> prompts điều khiển camera điện ảnh.

---

## 📐 QUY TRÌNH 6 BƯỚC LÀM PHIM CHUẨN ĐIỆN ẢNH (A-Z)

```mermaid
flowchart TD
    A["Bước 1: Khởi tạo ý tưởng & Thể loại (Idea Generation)"] --> B["Bước 2: Lập Movie Blueprint (Kế hoạch tổng thể)"]
    B --> C["Bước 3: Moodboard & Storyboard Keyframes"]
    C --> D["Bước 4: Thiết lập Master Reference Sheet"]
    D --> E["Bước 5: Tạo ảnh Turnaround tham chiếu nhân vật/vật thể"]
    E --> F["Bước 6: Tạo Cinematography Prompt & Render trên Canvas"]
    F --> G["Bước 7: Hậu kỳ (Lồng tiếng, SFX, Dựng phim hoàn chỉnh)"]
```

---

### BƯỚC 1: KHỞI TẠO Ý TƯỞNG & THỂ LOẠI (IDEA GENERATION)
- **Cách tiếp cận**:
  - Tự động gợi ý 30 ý tưởng thuộc 10 thể loại (Cinematic, Khoa học viễn tưởng, Cổ trang thần thoại, Hoạt hình 3D, Anime, Cyberpunk, Hành động giật gân, Sinh tồn, Thế giới động vật, Kỳ ảo).
  - Hoặc nhập ý tưởng riêng của bạn với cấu trúc:
    `[Nhân vật chính] + [Xung đột/Hành động] + [Đối tượng phản diện/Thử thách] + [Địa điểm/Bối cảnh] + [Phong cách hình ảnh]`.
- **Ví dụ thực tế trong video**:
  > *"Một người đàn ông châu Á và một người phụ nữ hiện đại đang lái thuyền tốc độ cao chạy trốn khỏi một con quái vật biển khổng lồ trong bối cảnh sương mù hùng vĩ tại Vịnh Hạ Long, phong cách điện ảnh Hollywood kịch tính."*

---

### BƯỚC 2: THIẾT LẬP MOVIE BLUEPRINT (BẢN VẼ TỔNG THỂ BỘ PHIM)
- Blueprint đóng vai trò như hồ sơ tiền kỳ của đạo diễn:
  1. **Logline / Premise**: Câu tóm tắt cốt lõi 1-2 câu.
  2. **Thời lượng (Duration)**: Ví dụ 90 giây (gồm 3 màn/3 cảnh lớn, mỗi cảnh ~30 giây).
  3. **Tỷ lệ khung hình (Aspect Ratio)**: 16:9 (ngang chuẩn điện ảnh) hoặc 9:16 (dọc Reels/TikTok).
  4. **Tone & Mood**: Tông màu điện ảnh, ánh sáng (cinematic lighting, teal & orange, dramatic volumetric fog).
  5. **Cấu trúc 3 Hồi (Three-Act Structure)**:
     - *Hồi 1 (Setup/Scene 1)*: Khung cảnh bình yên trước giông bão, nhân vật chiêm ngưỡng vẻ đẹp Hạ Long thì phát hiện hiện tượng bất thường dưới nước.
     - *Hồi 2 (Confrontation/Scene 2)*: Thủy quái trồi lên tấn công, thuyền tăng tốc né tránh xúc tu khổng lồ.
     - *Hồi 3 (Climax & Resolution/Scene 3)*: Tàu tuần tra can thiệp hoặc pha thoát hiểm nghẹt thở, mở ra cái kết kịch tính.

---

### BƯỚC 3: MOODBOARD & STORYBOARD KEYFRAMES
- Tạo một ảnh poster tổng quan (Movie Key Visual) và các ảnh phác họa khung hình (Storyboard) cho từng cảnh.
- Mục đích: Định hình phong cách nghệ thuật đồng nhất trước khi bắt đầu tạo video, tránh trường hợp cảnh 1 phong cách hiện thực, cảnh 2 phong cách hoạt hình.

---

### BƯỚC 4: MASTER REFERENCE SHEET (BẢNG THAM CHIẾU CỐ ĐỊNH)
Liệt kê chi tiết danh sách tất cả các thực thể cần giữ nguyên hình dáng xuyên suốt:
1. **Nhân vật Nam chính** (`@man_char`): Khuôn mặt, kiểu tóc, trang phục, phụ kiện.
2. **Nhân vật Nữ chính** (`@woman_char`): Khuôn mặt, trang phục dã ngoại, thần thái.
3. **Thủy quái biển** (`@sea_monster`): Lớp da sần sùi phát quang sinh học, gai vây, xúc tu khổng lồ.
4. **Phương tiện di chuyển** (`@patrol_boat`): Chiếc ca nô/du thuyền hiện đại màu trắng xám với số hiệu riêng.
5. **Bối cảnh** (`@halong_env`): Các đảo đá vôi nhấp nhô đặc trưng của Vịnh Hạ Long, làn nước xanh ngọc lam và sương mù lượn lờ.

---

### BƯỚC 5: TẠO ẢNH TURNAROUND THAM CHIẾU (CHARACTER & ASSET TURNAROUND)
- Nếu bạn có ảnh thật của bản thân hoặc diễn viên: Cắt ảnh khuôn mặt rõ nét, đủ các góc (chính diện, góc nghiêng 45 độ, góc nhìn 90 độ, toàn thân).
- Nếu để AI tự tạo nhân vật hoàn toàn mới:
  Sử dụng prompt tạo bảng Model Sheet:
  > `Character turnaround model sheet, full body, front view, side view, back view, 45 degree angle, consistent facial features, cinematic lighting, 8k resolution, photorealistic, plain gray background --ar 16:9`
- Tải các file ảnh này về máy và chuẩn bị sẵn để nạp lên Canvas.

---

### BƯỚC 6: TRIỂN KHAI TRÊN AKOOL CANVAS & MODEL SEEDANCE 2.5

#### 1. Thao tác trên không gian Canvas:
- Mở [Akool.com](https://akool.com) -> Chọn mục **Canvas**.
- Bấm biểu tượng Upload tải lên các ảnh tham chiếu đã chuẩn bị ở Bước 5.
- Đổi tên (Label) cho từng ảnh đúng theo định danh quy ước:
  - `man_char`
  - `woman_char`
  - `sea_monster`
  - `patrol_boat`
- Thêm Node **Video**.
- Kéo dây nối từ các ảnh tham chiếu vào Node Video.

#### 2. Cấu hình thông số Render Seedance 2.5:
- **Model**: `Seedance 2.5` (có thể chọn thêm Wan 2.1 / Kling / Hailuo nếu muốn so sánh).
- **Resolution**: `720p` hoặc `1080p` (có thể upscale lên `4K`).
- **Duration**: `10s` - `30s` (Video của Phan Đông Giang dùng 30s/shot để có trường đoạn dài mượt mà).
- **Number of outputs**: `1` (hoặc `2` để chọn kết quả đẹp nhất).
- **Camera Movement**: Có thể điều chỉnh thanh trượt hoặc để trong prompt kỹ thuật.

#### 3. Cấu trúc Prompt chuẩn điện ảnh cho Seedance 2.5:
Mỗi prompt phân cảnh phải bao gồm 5 thành tố bắt buộc:
1. **Camera Shot & Motion**: `Wide cinematic drone shot`, `Low-angle tracking shot`, `Underwater split-view shot`.
2. **Tagging đối tượng**: `@man_char driving the boat`, `@woman_char looking back with panicked expression`, `@sea_monster emerging behind`.
3. **Môi trường & Ánh sáng**: `Ha Long Bay limestone karsts towering in mist, turquoise turbulent waves, cinematic volumetric fog, moody overcast daylight`.
4. **Hành động & Động lực học**: `Boat speeding rapidly, cutting through waves leaving white foam, huge creature rising with water pouring off its scales`.
5. **Continuity Look**: `Maintain identical appearance, clothing, boat design, cinematic color palette, high fidelity 8k realism`.

---

## 🎧 HẬU KỲ & HOÀN THIỆN (POST-PRODUCTION)

1. **Lồng tiếng tiếng Việt (Voice Acting)**:
   - Sử dụng ElevenLabs (chọn voice tiếng Việt chuẩn cảm xúc) hoặc CapCut Text-to-Speech / Minimax.
   - Bám sát kịch bản thoại:
     - *Nam chính*: *"Đẹp phết đấy, em thấy sao?"*
     - *Nữ chính*: *"Em chưa từng thấy nơi nào đẹp như thế này... Anh Dân, cái gì vậy?!"*
2. **Thiết kế hiệu ứng âm thanh (Sound Design / SFX)**:
   - Tiếng máy ca nô rồ ga xé sóng.
   - Tiếng nước biển sủi bọt, sóng va đập mạn thuyền.
   - Tiếng gầm trầm rền (sub-bass monster roar) của thủy quái từ đáy biển sâu.
3. **Dựng & Biên tập (Editing)**:
   - Nối 3 cảnh video trong CapCut / DaVinci Resolve / Premiere.
   - Cắt gọt nhịp điệu (pacing) theo tiết tấu nhạc kịch tính.
   - Chèn phụ đề cinematic (phông chữ Montserrat/Cinzel hoặc phụ đề song ngữ).
   - Xuất file 4K Ultra HD 60fps / 24fps chuẩn điện ảnh.

---

## 🏆 HƯỚNG DẪN THAM GIA "AKOOL FILM CHALLENGE" ($100 REWARD)

Theo video chia sẻ từ Phan Đông Giang, Akool đang tổ chức chương trình hỗ trợ các nhà sáng tạo phim AI:
1. **Link đăng ký & nộp bài**: Truy cập `https://akool.com/aifilmchallenge/` (hoặc từ giao diện Akool).
2. **Quy chuẩn bài nộp**:
   - Video làm từ Akool Canvas với model Seedance 2.5.
   - Độ dài: từ 60 giây đến vài phút có cốt truyện hoàn chỉnh.
   - Tải video lên YouTube (đặt chế độ Public/Unlisted) hoặc Google Drive mở quyền truy cập.
3. **Điền biểu mẫu nộp bài (Submit Film)**:
   - Dán link video YouTube/Drive.
   - Viết mô tả tóm tắt bộ phim (Synopsis), thể loại và các công cụ/model đã dùng.
   - Bấm **Submit Film**.
4. **Nhận thưởng**:
   - Akool xét duyệt tính hợp lệ của phim và chuyển khoản phần thưởng **100$** cho mỗi video đạt chuẩn.
   - Các tác phẩm xuất sắc nhất được vào vòng chung kết tranh giải thưởng lên tới **500.000$**.
