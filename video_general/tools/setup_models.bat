@echo off
chcp 65001 >nul
title Tai model cho pipeline photoreal + Wan 2.2
cd /d D:\projects\social_media\video_general
echo ========================================================
echo  1/2  Cai thu vien cho node ComfyUI-GGUF (gguf)
echo ========================================================
python -m pip install "gguf>=0.13.0"
echo.
echo ========================================================
echo  2/2  Tai model vao D:\ComfyUI\models (~13GB, co the tiep tuc neu bi ngat)
echo       - RealVisXL V5.0 fp16 (anh khung photoreal)
echo       - Wan 2.2 TI2V-5B GGUF Q8 + UMT5 fp8 + VAE (video local)
echo ========================================================
python tools\setup_models.py --comfy D:\ComfyUI --yes keyframe wan5b
echo.
echo Xong. Khoi dong lai ComfyUI (D:\ComfyUI\run_comfyui.bat) roi bao Claude "tai xong".
pause
