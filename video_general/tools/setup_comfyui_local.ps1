# 🛠️ Script Hướng Dẫn & Tải Tự Động ComfyUI cho RTX 4050
# (2026-12-06) Đây là cấu hình LAPTOP 6GB dự phòng. Máy host GPU 24GB dùng tools\setup_host_24gb.ps1.
# Chạy script này để tải và chuẩn bị môi trường ComfyUI trên ổ D:\

$targetDir = "D:\ComfyUI_windows_portable"
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "🎬 CẤU HÌNH COMFYUI LOCAL CHO CARD ĐỒ HỌA NVIDIA RTX 4050" -ForegroundColor Yellow
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "Thư mục đích: $targetDir" -ForegroundColor Green

if (Test-Path $targetDir) {
    Write-Host "✅ ComfyUI đã được cài đặt tại: $targetDir" -ForegroundColor Green
} else {
    Write-Host "💡 Để cài đặt ComfyUI Portable siêu tốc:" -ForegroundColor White
    Write-Host "1. Tải bản Portable 7z chính thức (~1.9GB) từ GitHub Comfy-Org:" -ForegroundColor Gray
    Write-Host "   https://github.com/Comfy-Org/ComfyUI/releases/latest/download/ComfyUI_windows_portable_nvidia.7z" -ForegroundColor Cyan
    Write-Host "   Hoặc bản cu126: https://github.com/Comfy-Org/ComfyUI/releases/latest/download/ComfyUI_windows_portable_nvidia_cu126.7z" -ForegroundColor Cyan
    Write-Host "2. Hoặc tải bản ComfyUI Desktop (bản cài đặt giao diện có sẵn): https://comfy.org/download" -ForegroundColor Cyan
    Write-Host "3. Giải nén vào $targetDir" -ForegroundColor Gray
    Write-Host "4. Chạy file 'run_nvidia_gpu.bat' để mở giao diện." -ForegroundColor Gray
}

Write-Host "`n📌 DANH SÁCH MODEL VIDEO KHUYÊN DÙNG CHO 6GB VRAM (RTX 4050):" -ForegroundColor Yellow
Write-Host "- LTX-Video (0.9.1 / 0.9.5): Nhanh nhất, tốn ~4.5GB VRAM. Link: https://huggingface.co/Lightricks/LTX-Video" -ForegroundColor White
Write-Host "- Wan 2.1 (1.3B FP8): Chuyển động điện ảnh mượt mà, tốn ~5.5GB VRAM. Link: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B" -ForegroundColor White
Write-Host "========================================================" -ForegroundColor Cyan
