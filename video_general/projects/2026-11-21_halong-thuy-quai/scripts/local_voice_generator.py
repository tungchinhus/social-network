#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎙️ Local Voice Generator for AI Film using edge-tts (Vietnamese Neural Voices)
Tự động xuất toàn bộ file audio lồng tiếng tiếng Việt cho dự án "Thủy Quái Vịnh Hạ Long".
"""

import os
import asyncio
import edge_tts

DIALOGUES = [
    {
        "filename": "sc1_01_dan_dep_phet.mp3",
        "character": "Dân (Nam)",
        "voice": "vi-VN-NamMinhNeural",
        "text": "Đẹp phết đấy! Em thấy sao?"
    },
    {
        "filename": "sc1_02_linh_chua_tung_thay.mp3",
        "character": "Linh (Nữ)",
        "voice": "vi-VN-HoaiMyNeural",
        "text": "Em chưa từng thấy nơi nào đẹp như thế này..."
    },
    {
        "filename": "sc1_03_linh_cai_gi_vay.mp3",
        "character": "Linh (Nữ)",
        "voice": "vi-VN-HoaiMyNeural",
        "text": "Anh Dân, cái gì dưới nước vậy?!"
    },
    {
        "filename": "sc2_01_dan_bam_chat.mp3",
        "character": "Dân (Nam)",
        "voice": "vi-VN-NamMinhNeural",
        "text": "Bám chặt lấy thành thuyền! Mau lên!"
    },
    {
        "filename": "sc2_02_linh_re_phai.mp3",
        "character": "Linh (Nữ)",
        "voice": "vi-VN-HoaiMyNeural",
        "text": "Nó đang đuổi theo ngay sau lưng! Rẽ phải đi anh!"
    },
    {
        "filename": "sc3_01_dan_hang_dau_go.mp3",
        "character": "Dân (Nam)",
        "voice": "vi-VN-NamMinhNeural",
        "text": "Phía trước có vòm hang đá! Ta phải chui vào đó!"
    },
    {
        "filename": "sc3_02_linh_no_lan_roi.mp3",
        "character": "Linh (Nữ)",
        "voice": "vi-VN-HoaiMyNeural",
        "text": "Nó lặn xuống rồi... Nó đâu rồi anh?"
    },
    {
        "filename": "sc3_03_dan_ngay_duoi_chan.mp3",
        "character": "Dân (Nam)",
        "voice": "vi-VN-NamMinhNeural",
        "text": "Nó đang ở ngay dưới chân chúng ta..."
    }
]

async def generate_voice(item, out_dir):
    out_path = os.path.join(out_dir, item["filename"])
    if os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        print(f"⏩ Đã có sẵn: {item['filename']}")
        return

    for attempt in range(3):
        try:
            communicate = edge_tts.Communicate(
                text=item["text"],
                voice=item["voice"]
            )
            await communicate.save(out_path)
            print(f"✅ Đã tạo [{item['character']}]: '{item['text']}' -> {item['filename']}")
            await asyncio.sleep(0.8)
            break
        except Exception as e:
            if attempt == 2:
                print(f"❌ Lỗi tạo {item['filename']}: {e}")
            await asyncio.sleep(1.5)

async def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "05_audio_and_voice", "generated_voices"))
    os.makedirs(base_dir, exist_ok=True)
    print(f"🎙️ Đang tạo toàn bộ lời thoại lồng tiếng AI cục bộ...")
    print(f"📁 Thư mục lưu: {base_dir}\n")
    for item in DIALOGUES:
        await generate_voice(item, base_dir)
    print(f"\n🎉 Hoàn thành! Toàn bộ file âm thanh đã sẵn sàng.")

if __name__ == "__main__":
    asyncio.run(main())
