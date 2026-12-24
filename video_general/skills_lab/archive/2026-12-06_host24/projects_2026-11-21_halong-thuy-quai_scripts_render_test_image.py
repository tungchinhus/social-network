import urllib.request
import json
import time
import os

prompt_data = {
    "prompt": {
        "3": {
            "inputs": {
                "seed": 123456,
                "steps": 25,
                "cfg": 7.5,
                "sampler_name": "euler_ancestral",
                "scheduler": "karras",
                "denoise": 1,
                "model": ["4", 0],
                "positive": ["6", 0],
                "negative": ["7", 0],
                "latent_image": ["5", 0]
            },
            "class_type": "KSampler"
        },
        "4": {
            "inputs": {
                "ckpt_name": "DreamShaper_8_pruned.safetensors"
            },
            "class_type": "CheckpointLoaderSimple"
        },
        "5": {
            "inputs": {
                "width": 768,
                "height": 512,
                "batch_size": 1
            },
            "class_type": "EmptyLatentImage"
        },
        "6": {
            "inputs": {
                "text": "Cinematic portrait of a 29-year-old handsome Vietnamese athletic man named Dan, short black hair, wearing dark navy blue technical windbreaker jacket, standing on a high-speed boat in Ha Long Bay, breathtaking limestone karsts in the background, misty atmosphere, golden hour sun rays, photorealistic 8k, detailed facial features, highly detailed",
                "clip": ["4", 1]
            },
            "class_type": "CLIPTextEncode"
        },
        "7": {
            "inputs": {
                "text": "ugly, deformed, bad anatomy, bad hands, blurry, low quality, cartoon, 3d render, watermark, text",
                "clip": ["4", 1]
            },
            "class_type": "CLIPTextEncode"
        },
        "8": {
            "inputs": {
                "samples": ["3", 0],
                "vae": ["4", 2]
            },
            "class_type": "VAEDecode"
        },
        "9": {
            "inputs": {
                "filename_prefix": "Dan_character_sample",
                "images": ["8", 0]
            },
            "class_type": "SaveImage"
        }
    }
}

req = urllib.request.Request(
    "http://127.0.0.1:8188/prompt",
    data=json.dumps(prompt_data).encode("utf-8"),
    headers={"Content-Type": "application/json"}
)

try:
    print("🚀 Gửi lệnh render ảnh nhân vật Dân lên ComfyUI (GPU RTX 4050)...")
    with urllib.request.urlopen(req) as resp:
        res = json.loads(resp.read().decode("utf-8"))
        prompt_id = res.get("prompt_id")
        print(f"✅ Đã xếp hàng thành công! Prompt ID: {prompt_id}")
        
    print("⏳ Đang đợi GPU xử lý...")
    for _ in range(60):
        time.sleep(2)
        history_req = urllib.request.Request(f"http://127.0.0.1:8188/history/{prompt_id}")
        with urllib.request.urlopen(history_req) as h_resp:
            h_data = json.loads(h_resp.read().decode("utf-8"))
            if prompt_id in h_data:
                print("🎉 GPU đã render xong 100%!")
                outputs = h_data[prompt_id].get("outputs", {}).get("9", {}).get("images", [])
                for img in outputs:
                    fn = img.get("filename")
                    sub = img.get("subfolder", "")
                    full_p = os.path.join(r"D:\ComfyUI\output", sub, fn)
                    print(f"🖼️ Ảnh thành phẩm đã lưu tại: {full_p}")
                break
except Exception as e:
    print("Error:", e)
