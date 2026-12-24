# Miền Tây mùa nước nổi thập niên 80

## Trạng thái (2026-12-06)
- Bài viết: `01_scripts_and_blueprints/bai_viet.md` (~950 chữ, có nguồn). Blueprint + shot list: `blueprint.md`.
- Prompt bản AI thật (7 shot, 48s, look analog thập niên 80): `03_prompts/shots_prompts.json` — chưa render (host ComfyUI/cloud chưa chạy).
- Bản dựng thử minh họa (vẽ bằng code, 9:16, 48s, -14 LUFS): `06_final_cut/ban_dung_thu_minh_hoa.mp4` — dùng để duyệt nhịp, chữ, look, âm thanh.

## Lệnh
```
python scripts/render_draft.py --still 1 3.0      # xem 1 khung
python scripts/render_draft.py --scenes 1 2 3 4 5 6 7
python scripts/render_draft.py --audio --final
```
## Bản người thật (v2) — `scripts/gen_real.py`, prompt `03_prompts/real_shots.json`
Nhân vật: ông Tư (ngư dân 65 tuổi), cô Ba, bé Út. Bật ComfyUI trên host trước (`tools\start_host_comfyui.ps1`), đặt `COMFY_HOST` trên laptop.
```
python scripts/gen_real.py keyframes                # 4 ảnh/shot (RealVisXL) + tờ chọn ảnh _chon_anh.jpg
python scripts/gen_real.py i2v --pick s01=2 s02=4   # Wan 2.2 I2V 14B, 5s/shot (số theo tờ chọn ảnh, mặc định 1)
python scripts/gen_real.py assemble                 # -> 06_final_cut/mien_tay_nguoi_that.mp4 (~28s)
```
Đã thử bước assemble bằng clip giả (2026-12-06). Bước keyframes/i2v chưa chạy với ComfyUI thật.

## Thư mục
| Thư mục | Nội dung |
|---|---|
| `01_scripts_and_blueprints/` | Kịch bản |
| `02_characters_and_assets/` | Reference sheet nhân vật, đạo cụ |
| `03_prompts/` | Prompt Seedance / ComfyUI |
| `04_raw_generations/` | Ảnh khung và clip thô |
| `05_audio_and_voice/` | Thoại, SFX, nhạc |
| `06_final_cut/` | Bản dựng |
| `scripts/` | Script riêng của phim này |
| `work/` | File trung gian |

Ví dụ đầy đủ: [Thủy Quái Vịnh Hạ Long](../2026-11-21_halong-thuy-quai/README.md).
