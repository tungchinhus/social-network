---
name: color-grading-look
description: Chỉnh màu và tạo "look" điện ảnh nhất quán cho footage quay thật và clip AI — color correction, grading, LUT, khớp màu giữa các shot AI khác model. Dùng khi chỉnh màu, khớp màu cảnh, chọn tông phim.
---

# Color Grading & Look

## Trạng thái
- version: 1.1 · last_updated: 2026-11-28 · confidence: trung bình (quy trình khớp màu clip AI: trung bình; thông số giao hàng Rec.709/gamma: cao)

## Nguyên tắc
- **Correction trước, grading sau:** cân trắng → phơi sáng → tương phản → bão hoà, rồi mới tạo look.
- **Một look cho cả phim:** clip AI từ các model/lượt sinh khác nhau lệch màu rất dễ → khớp màu (shot matching) là bước bắt buộc.
- **Da người là mốc:** giữ tông da trên đường skin-tone line của vectorscope, kể cả khi grade teal & orange.
- **Ít hơn là nhiều hơn:** bão hoà quá và crush đen quá là dấu hiệu "nghiệp dư"; nền tảng nén lại càng làm hỏng.
- **Correction và grading là 2 lượt riêng,** không làm chung một node/lớp. LUT sáng tạo là "lớp sơn phủ, không phải lớp lót": không sửa được cân trắng hay tương phản lệch. (nguồn: hackernoon.com 08/2026 — tin cậy: trung bình)
- **Đọc bằng scope, không bằng mắt:** đen chạm ~0 và trắng ~100 trên waveform nhưng không tràn; đỉnh R/G/B bằng nhau ở vùng trắng trung tính; da nằm ở phần trên-giữa waveform và trên skin-tone line; màu không vượt mép vectorscope. (nguồn: blog.frame.io 2019/sửa 2023, 1of10.com 10/2026 — tin cậy: cao)

## Các look phổ biến
| Look | Đặc điểm | Hợp với |
|---|---|---|
| Teal & Orange | bóng tối ngả xanh mòng két, da/highlight cam | hành động, phiêu lưu |
| Bleach bypass | giảm bão hoà, tương phản cao | chiến tranh, u tối |
| Soft pastel | đen nâng nhẹ, màu mềm | vlog, lifestyle |
| Neon/Cyberpunk | magenta-cyan, đen sâu | sci-fi |
| Vintage film | grain, halation, đen hơi nâng | hoài niệm, kể chuyện |

## Quy trình với clip AI (cập nhật 2026-11-28)
**Trước khi sinh (giảm việc khớp màu):**
- Ghi nhiệt độ màu bằng **số Kelvin** trong prompt (vd. `3200K tungsten practicals`, `6500K overcast daylight`) và lặp lại **cùng một dòng palette 3–5 màu** ở mọi prompt của cảnh. (nguồn: hackernoon.com 07/2026 — tin cậy: trung bình)
- Sinh **shot toàn cảnh (establishing) trước**, dùng nó làm ảnh reference màu cho các shot còn lại của cảnh.

**Sau khi sinh:**
1. Upscale **trước** khi khớp màu (khớp trên bản cuối cùng, không khớp trên bản 480p rồi mới upscale).
2. Project một không gian màu duy nhất: **Rec.709** cho web; clip AI coi như Rec.709 gamma 2.4, không qua CST log.
3. Chọn 1 "hero frame" mỗi cảnh → correction từng clip về **điểm đen + cân trắng** của hero bằng waveform/vectorscope.
4. Khớp shot: DaVinci Shot Match (chuột phải vào clip chuẩn → shot match) làm lượt đầu, **sau đó luôn kiểm lại da và vùng sáng đèn/lửa** vì Shot Match hay sai ở đó; ffmpeg dùng `colorbalance`, `eq`, `lut3d`.
5. Look chung ở cấp timeline/adjustment layer: **LUT sáng tạo 30–60%** (100% gần như luôn quá tay; LUT chuyển đổi kỹ thuật mới để 100%). Không đặt LUT sáng tạo ở output LUT của project.
6. Film grain nhẹ (che artifact AI, đồng nhất nguồn).
7. Lưu grade của cảnh khớp tốt nhất thành LUT dự án → điểm xuất phát cho lô clip mới.
8. Xuất thử ~20s, xem trên điện thoại ngoài trời/ánh sáng ngày trước khi xuất toàn bộ.
(nguồn: hackernoon.com 07–08/2026, 1of10.com 10/2026 — tin cậy: trung bình; thay khuyến nghị cũ "LUT 60–80%")

**Node tree DaVinci gợi ý (4 node):** CST/chuyển đổi (nếu có footage log) → Primaries correction → Qualifier da (tuỳ chọn) → Look ở timeline node. (nguồn: 1of10.com 10/2026)

## Giao hàng web & điện thoại
- Grade cho web/điện thoại: nhiều colorist khuyên nhắm **sRGB gamma 2.2** thay vì gamma TV 2.4/BT.1886 vì gần với màn hình điện thoại/laptop hơn; nếu grade ở 2.4 thì kiểm lại vùng tối trên điện thoại (dễ bị nhạt/xám). (nguồn: blog.frame.io, Cullen Kelly — tin cậy: cao)
- Gắn đúng metadata: YouTube SDR khuyên BT.709 cho primaries/transfer/matrix; tránh cờ Rec.2020 trên nội dung Rec.709. ffmpeg: `-color_primaries bt709 -color_trc bt709 -colorspace bt709`. (nguồn: 1of10.com 10/2026, YouTube Help — tin cậy: cao)
- Grade trong phòng sáng ổn định, độ sáng màn hình bình thường, tắt night mode/Night Light của Windows.

```bash
# look 50% (trộn bản gốc và bản LUT) + grain nhẹ + gắn tag BT.709
ffmpeg -i in.mp4 -filter_complex "[0:v]split[a][b];[b]lut3d=look.cube[l];[a][l]blend=all_mode=normal:all_opacity=0.5,noise=alls=6:allf=t" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v h264_nvenc -cq 19 out.mp4
```

## Áp dụng vào dự án này
- Prompt Seedance/LTX/Wan nên ghi cùng một mô tả tông màu ("teal and orange, moody overcast") để giảm khối lượng khớp màu sau.
- Lưu LUT dự án tại `02_characters_and_assets/luts/` (tạo khi có).

## Công cụ (11/2026)
- DaVinci Resolve 21 (06/2026) bản free vẫn đủ cho grade; Studio (295 $) thêm bộ AI: CineFocus, Motion Deblur, UltraSharpen, Blemish Removal, Face Reshaper/Age, Magic Mask Render in Place. Color page có MultiMaster trim, node stack tới 8 lớp. (nguồn: cgchannel.com 06/2026 — tin cậy: cao)
- Resolve 21.1 (08/09/2026, miễn phí): thêm color transform cho GoPro/Leica/DJI D-Log2/Vivo log, thêm ACES transform, trim HDR đa định dạng; tích hợp trợ lý AI (Claude, Claude Code, Codex) cho việc sắp media, dựng highlight, render hàng loạt. (nguồn: blackmagicdesign.com 09/2026 — tin cậy: cao)

## Câu hỏi mở
- Look đang thịnh hành ở các kênh phim AI và kênh cinematic lớn cuối 2026.
- Script hoá Shot Match ngoài Resolve (ffmpeg/OpenCV histogram matching) cho auto_edit — chỉ đề xuất.

## CHANGELOG
- 1.1 (2026-11-28): tách correction/grade, mốc scope, prompt Kelvin + palette, upscale trước khi khớp, LUT sáng tạo 30–60% (thay 60–80%), giao hàng gamma 2.2/tag BT.709, ffmpeg blend 50%, tin Resolve 21/21.1.
