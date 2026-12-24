# Thủy Quái Vịnh Hạ Long

Phim AI 90 giây (dự án mẫu), dựng theo [WORKFLOW_GUIDE.md](../../WORKFLOW_GUIDE.md) và [LOCAL_GPU_SETUP.md](../../LOCAL_GPU_SETUP.md).

| Thư mục | Nội dung |
|---|---|
| `01_scripts_and_blueprints/` | Kịch bản |
| `02_characters_and_assets/` | Reference sheet nhân vật, đạo cụ |
| `03_prompts/` | Prompt Seedance / ComfyUI; bắt đầu từ `scene1_realism_pack.md` |
| `04_raw_generations/` | Ảnh khung và clip thô |
| `05_audio_and_voice/` | Thoại, nhạc, cue sheet |
| `06_final_cut/` | Bản dựng |
| `scripts/` | Script riêng của phim này |
| `work/` | File trung gian (demo dựng thử) |

## Lệnh (chạy từ thư mục này)
```powershell
python scripts\comfy_keyframes.py          # ảnh khung qua ComfyUI
python scripts\local_voice_generator.py    # lời thoại
python scripts\make_score_halong.py        # nhạc nền tạm
python scripts\build_demo_test.py          # cảnh demo 15s -> work\demo_test\
python scripts\render_test_image.py        # ảnh thử nhân vật Dân
```
