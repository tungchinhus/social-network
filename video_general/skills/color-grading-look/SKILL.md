---
name: color-grading-look
description: Chỉnh màu và tạo "look" điện ảnh nhất quán cho footage quay thật và clip AI — color correction, grading, LUT, khớp màu giữa các shot AI khác model. Dùng khi chỉnh màu, khớp màu cảnh, chọn tông phim.
---

# Color Grading & Look

## Trạng thái
- version: 1.3 · last_updated: 2026-12-12 · confidence: trung bình (quy trình khớp màu clip AI: trung bình; tag BT.709: cao; gamma xem theo phòng + bản giao web 2.2: trung bình–cao — đã đọc bài gốc Cullen Kelly và hướng dẫn Adobe)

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
- **Khối style màu cố định** ở đầu mọi prompt của phim: đặt tên cho tông (vd. `TONE: mua-bao`), ghi mã hex cho vùng tối / trung / sáng, nguồn sáng chính và tỉ lệ sáng–tối bằng số; giữ nguyên tên và câu chữ qua mọi model (Seedance/Kling/Wan). Thử khối style trên 4–6 khung ảnh trước khi sinh cả phim. (nguồn: invideo.io 06–07/2026 — bên bán công cụ, tin cậy: thấp–trung bình; cùng hướng với "palette 3–5 màu lặp lại" ở trên)
```
TONE mua-bao: shadows #1E2A30 teal-slate, mids #7A6A58 muted clay, highlights #E8C9A0 warm tungsten;
key light 3200K practical lamp, fill 5600K window, contrast ratio ~4:1, soft film grain
```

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
- **Gamma xem khi grade chọn theo phòng làm việc, không theo nơi giao hàng** (sửa 2026-12-05): phòng tối/kiểm soát → xem ở 2.4; phòng sáng vừa có đèn/cửa sổ (trường hợp laptop của dự án) → xem ở 2.2. Grade 2.2 trong phòng tối sẽ ra file nhìn sai khi xem ở phòng sáng và ngược lại. Cài đặt gamma xem (Premiere: Viewing Gamma 2.4/2.2/1.96) **không đổi file xuất**. (nguồn: community.adobe.com FAQ R Neil Haugen 04/2024; mixinglight.com Patrick Inhofer 08/2017 — tin cậy: trung bình–cao)
- Nếu grade ở 2.4 mà muốn bản web sáng vùng tối hơn: giữ master 2.4, thêm 1 node/CST đổi 2.4 → 2.2 ở cấp timeline khi render bản web rồi trim từng shot nếu cần — không sửa lại toàn bộ grade. (nguồn: mixinglight.com 2017 — tin cậy: trung bình)
- Thực tế hiển thị lệch nhau: đa số trình phát coi video Rec.709 ~2.4; Mac không bật Reference Mode qua ColorSync hiển thị ~1.96 → vùng tối sáng hơn, nhạt hơn; YouTube được báo cáo gắn lại tag 1-1-1 cho file tải lên; trình phát có quản lý màu (QuickTime, Safari) và không (VLC, Firefox) luôn lệch nhẹ. → Không có một gamma "đúng cho mọi màn hình"; kiểm bản thử trên điện thoại + 1 màn Windows (+ Mac nếu có). (nguồn: community.adobe.com 04/2024, forum.blackmagicdesign.com 2020 — tin cậy: trung bình)
- **Rec.709-A** (Resolve ≥16.2.2) chỉ là cách xuất tag 1-1-1 cho khớp QuickTime trên Mac; bị chỉ trích là tương đương grade ~1.96 → dự án làm trên Windows **không dùng**, giữ Rec.709 Gamma 2.4 + tag BT.709. (nguồn: forum.blackmagicdesign.com 05–06/2020 — tin cậy: trung bình)
- **Gamma xem khi grade ≠ gamma của bản giao web — hai việc khác nhau, không mâu thuẫn** (rà 2026-12-12): bài gốc Cullen Kelly (frame.io 10/2019) khuyên grade master trong môi trường kiểm soát rồi **mã hoá bản giao web nhắm sRGB gamma 2.2** bằng color management (mỗi nơi giao một file có tag đúng) — chính là cách "master 2.4 + node 2.4→2.2 khi render bản web" ở trên. Còn gamma **xem** chọn theo phòng: hướng dẫn của Lars Borg (Adobe) qua R Neil Haugen: 2.2 phòng sáng/văn phòng, 2.4 phòng kiểm soát kiểu TV, 2.6 phòng tối kiểu rạp. (nguồn: blog.frame.io 14/10/2019; community.adobe.com 03/2018 — tin cậy: trung bình–cao)
- Không "sửa" chuyện ảnh nhạt/tối bằng cách đổi tag màu (Rec.2020, gamma 2.2 tag 1-13-1…) — sai tag gây lệch còn tệ hơn.
- Gắn đúng metadata: YouTube SDR khuyên BT.709 cho primaries/transfer/matrix; tránh cờ Rec.2020 trên nội dung Rec.709. ffmpeg: `-color_primaries bt709 -color_trc bt709 -colorspace bt709`. (nguồn: 1of10.com 10/2026, YouTube Help — tin cậy: cao)
- Grade trong phòng sáng ổn định, độ sáng màn hình bình thường, tắt night mode/Night Light của Windows.

```bash
# look 50% (trộn bản gốc và bản LUT) + grain nhẹ + gắn tag BT.709
ffmpeg -i in.mp4 -filter_complex "[0:v]split[a][b];[b]lut3d=look.cube[l];[a][l]blend=all_mode=normal:all_opacity=0.5,noise=alls=6:allf=t" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v h264_nvenc -cq 19 out.mp4
```

## Khớp màu tự động bằng histogram (đề xuất cho auto_edit — chưa làm)
- `skimage.exposure.match_histograms(src, ref, channel_axis=-1)` khớp phân bố từng kênh của khung nguồn theo hero frame; OpenCV đọc/ghi khung. Chỉ đúng khi hai shot có nội dung/ánh sáng gần giống (cùng cảnh, cùng đèn) — khác nội dung (vd. shot cận mặt vs toàn cảnh trời) sẽ kéo màu sai. (nguồn: pyimagesearch.com 02/2021 — tin cậy: trung bình)
- Cách dùng an toàn: tính khớp trên **1 khung đại diện**, xuất ra LUT/hệ số rồi áp cho cả clip (không khớp từng khung → nhấp nháy); trộn 50–70% với bản gốc; kiểm da trên vectorscope như với Shot Match. (suy luận từ quy trình trên — tin cậy: thấp, cần thử)

## Áp dụng vào dự án này
- Laptop dự án dùng trong phòng sáng → đặt gamma xem 2.2 khi grade (Resolve: timeline/output Rec.709 Gamma 2.4 vẫn giữ cho file; chỉ trình xem/kiểm tra theo phòng), xuất tag BT.709, luôn xem bản thử 20s trên điện thoại.
- Prompt Seedance/LTX/Wan nên ghi cùng một mô tả tông màu ("teal and orange, moody overcast") để giảm khối lượng khớp màu sau.
- Lưu LUT dự án tại `02_characters_and_assets/luts/` (tạo khi có).

## Công cụ (11/2026)
- DaVinci Resolve 21 (06/2026) bản free vẫn đủ cho grade; Studio (295 $) thêm bộ AI: CineFocus, Motion Deblur, UltraSharpen, Blemish Removal, Face Reshaper/Age, Magic Mask Render in Place. Color page có MultiMaster trim, node stack tới 8 lớp. (nguồn: cgchannel.com 06/2026 — tin cậy: cao)
- Resolve 21.1 (08/09/2026, miễn phí): thêm color transform cho GoPro/Leica/DJI D-Log2/Vivo log, thêm ACES transform, trim HDR đa định dạng; tích hợp trợ lý AI (Claude, Claude Code, Codex) cho việc sắp media, dựng highlight, render hàng loạt. (nguồn: blackmagicdesign.com 09/2026 — tin cậy: cao)

- **Premiere 27.0** (11/2026): **Color Mode** — trang grade riêng (Clip Grid xem cả sequence, Color Management, Color Monitor) thay **panel** Lumetri Color; hiệu ứng Lumetri vẫn còn nhưng Adobe khuyên không trộn với Color Mode trong project mới, project cũ dựa nhiều vào Lumetri nên làm xong ở 26.x. Mặc định Direct Rec.709 (SDR). Phản hồi cộng đồng trái chiều (đổi cách làm lớn). Dự án grade bằng Resolve → không cần đổi; chỉ lưu ý nếu mở project Premiere cũ. (nguồn: community.adobe.com 10/11/2026, provideocoalition.com 11/2026 — tin cậy: cao)
- **Resolve 21.2** (04/11/2026): hỗ trợ LUT Blackmagic Gen 6 Color Science, MacBook Pro cảm ứng; 21.2.1 (02/12) chủ yếu Fairlight/AI assistant — không có công cụ màu mới đáng kể. (nguồn: newsshooter.com 11–12/2026 — trung bình–cao)
- Resolve 21 Color page (trang whatsnew chính thức, đọc 12/2026): MultiMaster Trim Manager (nhiều bản trim HDR/SDR từ một timeline), Magic Mask Render in Place (cache mask thành matte node, nhẹ máy), **Layer List View** (xem node dạng hàng — dễ bật/tắt/khoá), **Group Color Grade Versions** (nhiều phiên bản grade cho cả nhóm clip — hợp để thử 2–3 look cho một cảnh AI). Không thấy tính năng AI color match mới. (nguồn: blackmagicdesign.com 12/2026 — tin cậy: cao)

## Câu hỏi mở
- A/B thực tế trong dự án: cùng đoạn 20s grade ở gamma xem 2.2 vs 2.4 → xem trên điện thoại sau khi YouTube nén.
- Look đang thịnh hành ở các kênh phim AI và kênh cinematic lớn cuối 2026. (12/2026: vẫn chỉ có hướng dẫn của bên bán công cụ — cần quan sát trực tiếp kênh)
- ~~Đọc bài gốc Cullen Kelly "Grading for Mixed Delivery"~~ (2026-12-12: đã đọc — thống nhất với quy trình hiện tại, xem mục Giao hàng)
- Script hoá Shot Match ngoài Resolve (ffmpeg/OpenCV histogram matching) cho auto_edit — chỉ đề xuất.

## CHANGELOG
- 1.3 (2026-12-12): làm rõ gamma xem (theo phòng) vs gamma bản giao web (2.2, Cullen Kelly 2019 — đã đọc bài gốc) — hết mâu thuẫn với dòng Lưu trữ; thêm khối style màu cố định cho prompt (hex + tỉ lệ sáng); Premiere 27.0 Color Mode thay panel Lumetri, Resolve 21.2/21.2.1. Lý do: phiên tuần (vòng B) + research_queue "đọc bài Cullen Kelly".
- 1.2 (2026-12-05): sửa khuyến nghị "nhắm sRGB 2.2 cho web" → chọn gamma xem theo phòng (2.4 phòng tối / 2.2 phòng sáng), chuyển 2.4→2.2 bằng node timeline khi cần; ghi chú Mac 1.96, Rec.709-A (không dùng trên Windows); thêm đề xuất khớp màu bằng histogram; tính năng Color page Resolve 21. Lý do: research_queue "gamma 2.2 vs 2.4" + lịch T7. Dòng cũ ở mục Lưu trữ.
- 1.1 (2026-11-28): tách correction/grade, mốc scope, prompt Kelvin + palette, upscale trước khi khớp, LUT sáng tạo 30–60% (thay 60–80%), giao hàng gamma 2.2/tag BT.709, ffmpeg blend 50%, tin Resolve 21/21.1.

## Lưu trữ
- (đến 1.1, thay 2026-12-05) "Grade cho web/điện thoại: nhiều colorist khuyên nhắm sRGB gamma 2.2 thay vì gamma TV 2.4/BT.1886… (nguồn: blog.frame.io, Cullen Kelly — tin cậy: cao)" — bị thay vì nguồn colorist khác nhấn mạnh gamma xem phụ thuộc phòng làm việc chứ không phụ thuộc nơi giao hàng.
