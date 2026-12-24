# 🎬 BỘ PROMPTS CHUẨN ĐIỆN ẢNH CHO AKOOL CANVAS & SEEDANCE 2.5
> Các prompt dưới đây được thiết kế sẵn để dán trực tiếp vào Node Video trên Akool Canvas sau khi đã liên kết với các ảnh tham chiếu `@man_char`, `@woman_char`, `@sea_monster`, `@patrol_boat`, `@halong_env`.

---

### THIẾT LẬP THÔNG SỐ RENDER (GLOBAL SETTINGS)
- **Engine Model**: `Seedance 2.5`
- **Resolution**: `720p` (cho bản nháp thử nghiệm) hoặc `1080p` (cho bản chính thức)
- **Duration**: `30s` (hoặc chia nhỏ thành 10s-15s cho từng camera cut)
- **Aspect Ratio**: `16:9`
- **Seed**: `Random` hoặc cố định seed nếu muốn giữ cùng hạt nhiễu ánh sáng
- **Camera Movement Mode**: `Prompt-driven` (kết hợp thanh trượt nhẹ nhàng)

---

### 🟢 SCENE 1 (SHOT 1): BÌNH MINH TRÊN VỊNH & ĐIỀM BÁO NƯỚC SÂU (00:00 - 00:30)

#### Visual Prompt (Copy & Paste vào Node Video):
```text
Cinematic medium tracking shot moving alongside @patrol_boat speeding smoothly across turquoise emerald waters in Ha Long Bay @halong_env. Inside the boat, @man_char is steering with confidence, wearing dark navy windbreaker, wind blowing through hair. Beside him, @woman_char in sand-beige jacket smiles with awe and gazes at the towering limestone islands surrounded by morning mist. Camera smoothly cranes upward into an epic aerial drone sweep revealing the vast majestic bay, then rapidly plunges down toward the water surface behind the boat. Beneath the rippling waves, a colossal dark shadow of @sea_monster with glowing turquoise bioluminescent ridges slowly glides under the keel, causing a massive ominous whirlpool. Volumetric god rays, photorealistic 8k, Panavision anamorphic lens, IMAX cinematic aesthetic, highly consistent character appearance.
```

#### Thành tố kỹ thuật phân rã:
- **Camera Motion**: `Medium tracking alongside -> High crane drone sweep -> Plunge down to water surface`.
- **Nhân vật & Hành động**: `@man_char steering confidently`, `@woman_char gazing in awe`, `@sea_monster gliding beneath water`.
- **Môi trường & Ánh sáng**: `Turquoise emerald water, limestone karsts, morning mist, volumetric god rays`.
- **Continuity**: Giữ nguyên trang phục và nhận diện khuôn mặt hai nhân vật.

---

### 🟡 SCENE 2 (SHOT 2): THỦY QUÁI TRỖI DẬY & CUỘC RƯỢT ĐUỔI SINH TỬ (00:30 - 01:00)

#### Visual Prompt (Copy & Paste vào Node Video):
```text
Dramatic dynamic action shot, intense water explosion behind @patrol_boat. A gigantic towering @sea_monster erupts out of the ocean, roaring fiercely into the stormy sky, massive serrated tentacles thrashing furiously and sending huge tidal waves crashing forward. Massive water cascades pouring down its obsidian and emerald scaled armor. Camera cuts to a low-angle handheld tracking shot right next to the cockpit: @man_char aggressively turns the steering wheel with intense focused expression, water splashing across his face, while @woman_char clings tightly to the boat rail screaming in terror looking back at the colossal monster. @patrol_boat revs twin outboard engines, carving sharp white foam wake between towering limestone cliffs of Ha Long Bay @halong_env. Intense motion blur, splash droplets on camera lens, photorealistic CGI VFX, Hollywood blockbuster action realism, 8k resolution.
```

#### Thành tố kỹ thuật phân rã:
- **Camera Motion**: `Dramatic dynamic wide explosion -> Low-angle handheld cockpit tracking -> Fast pursuit chase`.
- **Nhân vật & Hành động**: `@sea_monster erupting and roaring`, `@man_char sharp turning steering wheel`, `@woman_char screaming and clinging to rail`, `@patrol_boat carving white foam wake`.
- **Hiệu ứng VFX**: `Water explosion, tidal waves, droplets on camera lens, motion blur`.

---

### 🔴 SCENE 3 (SHOT 3): NÉ TRÁNH XÚC TU & CỬA HANG THOÁT HIỂM (01:00 - 01:30)

#### Visual Prompt (Copy & Paste vào Node Video):
```text
High-octane obstacle avoidance tracking shot. A colossal tentacle of @sea_monster slams violently into a limestone karst of Ha Long Bay @halong_env, shattering boulders and spraying dust. @patrol_boat swerves at maximum speed, barely dodging the falling rocks, racing toward the dark entrance of a massive sea cave arch. Camera tracks smoothly ahead of the boat in a forward-facing tracking shot showing @man_char with jaw clenched pointing forward and @woman_char breathing heavily in relief. As the boat glides inside the shadowy cave, the camera slowly tilts back toward the bright cave entrance: in the turbulent water outside, @sea_monster slowly submerges beneath the foam, its ominous glowing amber eyes staring deep into the cave before vanishing into the abyss. Dark moody cinematic lighting, silhouette framing, eerie quietude, epic cinematic climax, 8k resolution.
```

#### Thành tố kỹ thuật phân rã:
- **Camera Motion**: `Forward leading tracking shot -> Tilt back toward cavern entrance -> Slow zoom out into mist`.
- **Hành động**: `Tentacle smashing karst boulders -> Boat swerving into cave arch -> Sea monster submerging with glowing eyes`.
- **Ánh sáng**: `High contrast cave silhouette, glowing amber eyes in dark water, moody cinematic atmosphere`.

---

### 💡 MẸO TỐI ƯU KHI DÙNG TRÊN AKOOL CANVAS
1. **Liên kết dây nối (Connectors)**: Luôn đảm bảo dây nối từ node ảnh `@man_char`, `@woman_char`, `@sea_monster`, `@patrol_boat` được cắm chính xác vào cổng Input của Node Video tương ứng.
2. **Tránh nhiễu prompt**: Không cần lặp lại mô tả quá dài về ngoại hình chi tiết nếu ảnh tham chiếu đã rõ nét, Seedance 2.5 sẽ tự động trích xuất đặc trưng khuôn mặt và trang phục từ node ảnh được tag.
3. **Upscale**: Sau khi render xong video ở 720p hoặc 1080p, nếu cần chiếu màn hình lớn hoặc nộp bài thi chất lượng cao nhất, dùng tính năng **Video Upscaler (4K)** trên Akool.
