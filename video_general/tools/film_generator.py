#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎬 AI Film Production Generator (Akool Canvas & Seedance 2.5 Workflow)
Dựa trên phương pháp làm phim AI chuẩn điện ảnh của Phan Đông Giang.
"""

import os
import sys
import json
import argparse

PRESET_GENRES = {
    "1": {
        "name": "Quái vật biển & Sinh tồn (Monster Survival / Thriller)",
        "topic": "Một cặp đôi thám hiểm trên cano cao tốc đối đầu với thủy quái khổng lồ ở Vịnh Hạ Long",
        "env": "Ha Long Bay, limestone karsts, mist, emerald water",
        "chars": [
            ("@man_char", "Vietnamese athletic man, navy blue windbreaker jacket"),
            ("@woman_char", "Vietnamese woman, sand-beige expedition jacket, ponytail"),
            ("@sea_monster", "Colossal prehistoric sea leviathan, bioluminescent turquoise ridges"),
            ("@patrol_boat", "Modern offshore high-speed boat in gloss white with neon orange trim")
        ]
    },
    "2": {
        "name": "Khoa học viễn tưởng Cyberpunk (Cyberpunk Neo-Saigon)",
        "topic": "Một đặc vụ ngầm và nữ hacker chạy trốn khỏi robot truy sát trên nóc các tòa nhà chọc trời Neo-Saigon 2088",
        "env": "Futuristic Neo-Saigon cyberpunk city, towering holographic billboards, neon rain",
        "chars": [
            ("@detective", "Cynical Asian cyborg detective with trench coat and cybernetic arm"),
            ("@hacker", "Female tech specialist with neon hair streaks and holographic visor"),
            ("@hunter_drone", "Lethal quad-rotor security mech with red laser scanning eye"),
            ("@hover_car", "Matte black flying hover-cruiser with blue exhaust flame")
        ]
    },
    "3": {
        "name": "Cổ trang Tiên hiệp / Huyền huyễn (Ancient Fantasy / Mythological)",
        "topic": "Một kiếm khách trẻ bảo vệ ngọc thần trước giao long hộ sơn tại đỉnh Fansipan huyền ảo",
        "env": "Sacred misty mountain peaks of Fansipan, ancient stone pagodas above floating sea of clouds",
        "chars": [
            ("@swordsman", "Young martial artist in flowing white and cyan robes with ancient jade sword"),
            ("@priestess", "Ethereal temple guardian maiden holding glowing spiritual lantern"),
            ("@sky_dragon", "Magnificent emerald oriental dragon spiraling through thunder clouds"),
            ("@ancient_altar", "Ancient moss-covered stone altar radiating golden sacred light")
        ]
    },
    "4": {
        "name": "Hoạt hình 3D Pixar / Phiêu lưu vũ trụ (3D Stylized Animation)",
        "topic": "Chú bé robot nhỏ bé đi tìm nguồn năng lượng cuối cùng trên hành tinh cát để cứu người bạn cơ khí",
        "env": "Colorful alien desert planet with double suns and floating crystalline rocks",
        "chars": [
            ("@little_bot", "Adorable round tin robot with big glowing expressive blue optical eyes"),
            ("@companion_drone", "Floating spherical pet drone with cheerful blinking antenna"),
            ("@sand_crawler", "Giant whimsical steampunk sand vehicle with oversized treads")
        ]
    }
}

from new_project import create_project

def generate_project(title, genre_info, duration_sec=90, output_dir=None):
    if output_dir is None:
        output_dir = str(create_project(title, "phim-ai"))  # mỗi phim một thư mục trong projects/
    
    chars = genre_info["chars"]
    env = genre_info["env"]
    topic = genre_info["topic"]
    
    # 1. Blueprint
    blueprint_content = f"""# 🎬 MOVIE BLUEPRINT: {title.upper()}
> Tự động sinh bởi AI Film Production Suite (Seedance 2.5 Engine)

## I. THÔNG TIN ĐẠO DIỄN
- **Tiêu đề**: {title}
- **Thể loại**: {genre_info['name']}
- **Chủ đề chính**: {topic}
- **Thời lượng dự kiến**: {duration_sec} giây (3 Scenes / 3 Acts)
- **Tỷ lệ khung hình**: 16:9 Cinematic Widescreen
- **Bối cảnh chủ đạo**: {env}

## II. DANH SÁCH THỰC THỂ CỐ ĐỊNH (MASTER REFERENCE TAGS)
"""
    for tag, desc in chars:
        blueprint_content += f"- `{tag}`: {desc}\n"

    blueprint_content += f"""
## III. CẤU TRÚC 3 HỒI ĐIỆN ẢNH (3-ACT CINEMATIC STRUCTURE)
- **Hồi 1 (00:00 - {duration_sec//3:02d})**: Thiết lập thế giới, giới thiệu nhân vật và bước ngoặt bất ngờ.
- **Hồi 2 ({duration_sec//3:02d} - {duration_sec*2//3:02d})**: Xung đột dâng trào, cuộc chạm trán đối đầu căng thẳng cao độ.
- **Hồi 3 ({duration_sec*2//3:02d} - {duration_sec:02d})**: Đỉnh điểm kịch tính, pha hành động quyết định và kết thúc mở.
"""

    # 2. Prompts
    prompts_md = f"""# 🎬 PROMPT CANVAS & SEEDANCE 2.5 CHO DỰ ÁN: {title}
> Nạp các ảnh tham chiếu vào Akool Canvas, đặt tên nhãn đúng như tag `@...` dưới đây và dán prompt vào Node Video.

"""
    scenes_data = []

    scene_templates = [
        (
            1,
            "Thiết lập & Khởi đầu",
            "Smooth wide establishing shot transitioning to medium tracking shot",
            f"Cinematic wide establishing shot of {env}. Camera glides smoothly in a dynamic tracking motion alongside {chars[0][0]}, who appears focused and determined ({chars[0][1]}). Next to them, {chars[1][0]} ({chars[1][1]}) observes the breathtaking surroundings. The camera slowly cranes up into a breathtaking aerial vantage point before dipping close to ground/water level, hinting at an impending disturbance. Photorealistic 8k, volumetric atmospheric lighting, Panavision anamorphic lens, highly consistent character appearance."
        ),
        (
            2,
            "Xung đột & Cao trào",
            "Fast-paced handheld tracking pursuit shot with dramatic camera shake",
            f"High-intensity action sequence. {chars[2][0] if len(chars)>2 else chars[0][0]} aggressively enters the frame, creating sudden chaos and massive environmental reaction across {env}. Camera cuts to an intense low-angle dynamic shot tracking {chars[0][0]} making a desperate evasion maneuver alongside {chars[1][0]}. Cinematic motion blur, debris/water droplets hitting the camera lens, dramatic blockbuster lighting, hyper-realistic VFX realism, 8k resolution."
        ),
        (
            3,
            "Chuyển biến & Kết thúc mở",
            "Leading tracking shot moving into dramatic silhouette framing",
            f"High-stakes escape and resolution shot. {chars[0][0]} and {chars[1][0]} navigate at high speed through a narrow passage in {env}. Camera tracks backwards ahead of them in a cinematic forward-leading shot, framing their determined expressions. In the background distance, the silhouetted form of {chars[2][0] if len(chars)>2 else 'the adversary'} watches ominously before fading into the dense fog. Dark moody cinematic lighting, high contrast, epic film finale, 8k master quality."
        )
    ]

    for sc_id, sc_title, cam, pr in scene_templates:
        prompts_md += f"""### SCENE {sc_id}: {sc_title}
- **Camera Movement**: `{cam}`
- **Prompt**:
```text
{pr}
```

---
"""
        scenes_data.append({
            "scene_id": sc_id,
            "title": sc_title,
            "camera": cam,
            "prompt": pr
        })

    # Save files
    bp_path = os.path.join(output_dir, "01_scripts_and_blueprints", f"{title.lower().replace(' ', '_')}_blueprint.md")
    pr_path = os.path.join(output_dir, "03_prompts", f"{title.lower().replace(' ', '_')}_prompts.md")
    json_path = os.path.join(output_dir, "03_prompts", f"{title.lower().replace(' ', '_')}_config.json")

    with open(bp_path, "w", encoding="utf-8") as f:
        f.write(blueprint_content)
    with open(pr_path, "w", encoding="utf-8") as f:
        f.write(prompts_md)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({"title": title, "genre": genre_info["name"], "scenes": scenes_data}, f, ensure_ascii=False, indent=2)

    print(f"✅ Đã tạo Movie Blueprint tại: {bp_path}")
    print(f"✅ Đã tạo Canvas Prompts tại: {pr_path}")
    print(f"✅ Đã lưu cấu hình JSON tại: {json_path}")

def main():
    parser = argparse.ArgumentParser(description="AI Film Project Generator for Akool Canvas")
    parser.add_argument("--genre", choices=["1", "2", "3", "4"], default="1", help="Mã thể loại định sẵn")
    parser.add_argument("--title", default="Thủy Quái Vịnh Hạ Long", help="Tiêu đề phim")
    parser.add_argument("--duration", type=int, default=90, help="Thời lượng tổng (giây)")
    args = parser.parse_args()

    selected = PRESET_GENRES[args.genre]
    print(f"\n🎬 Đang khởi tạo dự án phim: '{args.title}'")
    print(f"   Thể loại: {selected['name']}")
    print(f"   Thời lượng: {args.duration}s\n")
    generate_project(args.title, selected, duration_sec=args.duration)
    print("\n🚀 Dự án đã sẵn sàng! Mở Akool Canvas và copy prompt để bắt đầu render.")

if __name__ == "__main__":
    main()
