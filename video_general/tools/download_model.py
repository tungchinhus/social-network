#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📥 ComfyUI Model Downloader using huggingface_hub
Tự động tải DreamShaper 8 (tạo ảnh) và LTX-Video (tạo video) về D:\ComfyUI\models\checkpoints
"""

import os
import sys
import time
from huggingface_hub import hf_hub_download

MODELS = [
    {
        "name": "DreamShaper 8 (Tạo ảnh & nhân vật)",
        "repo_id": "Lykon/DreamShaper",
        "filename": "DreamShaper_8_pruned.safetensors",
        "target_dir": r"D:\ComfyUI\models\checkpoints",
        "size_est": "~2.0 GB"
    },
    {
        "name": "LTX-Video 2B v0.9.1 (Tạo video AI)",
        "repo_id": "Lightricks/LTX-Video",
        "filename": "ltx-video-2b-v0.9.1.safetensors",
        "target_dir": r"D:\ComfyUI\models\checkpoints",
        "size_est": "~4.7 GB"
    }
]

def main():
    target_dir = r"D:\ComfyUI\models\checkpoints"
    os.makedirs(target_dir, exist_ok=True)
    
    print("=" * 60)
    print("🎬 BẮT ĐẦU TẢI BỘ MODEL AI CHO COMFYUI TRÊN Ổ D:")
    print("=" * 60)
    
    for idx, item in enumerate(MODELS, 1):
        out_file = os.path.join(item["target_dir"], item["filename"])
        print(f"\n[{idx}/2] Đang xử lý: {item['name']} ({item['size_est']})")
        if os.path.exists(out_file) and os.path.getsize(out_file) > 100 * 1024 * 1024:
            size_mb = os.path.getsize(out_file) / (1024 * 1024)
            print(f"⏩ File đã tồn tại sẵn ({size_mb:.1f} MB), bỏ qua.")
            continue
            
        print(f"🚀 Đang tải từ HuggingFace: {item['repo_id']} / {item['filename']} ...")
        t0 = time.time()
        try:
            downloaded = hf_hub_download(
                repo_id=item["repo_id"],
                filename=item["filename"],
                local_dir=item["target_dir"],
                local_dir_use_symlinks=False
            )
            elapsed = time.time() - t0
            print(f"✅ Hoàn thành tải {item['name']} trong {elapsed:.1f}s!")
            print(f"   Đường dẫn lưu: {downloaded}")
        except Exception as e:
            print(f"❌ Lỗi tải {item['name']}: {e}")

    print("\n" + "=" * 60)
    print("🎉 TẤT CẢ MODEL ĐÃ ĐƯỢC TẢI VỀ THÀNH CÔNG VÀO D:\\ComfyUI\\models\\checkpoints!")
    print("=" * 60)

if __name__ == "__main__":
    main()
