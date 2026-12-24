# setup_host_24gb.ps1 — Cài ComfyUI + custom node + model cho MÁY HOST có GPU 24GB.
# Chạy MỘT LẦN trên máy host, khi bạn rảnh tay (không cần GPU rảnh để cài, chỉ cần khi chạy).
# Script hỏi trước mỗi bước tải lớn. Không xoá gì.
#
# Cách dùng (PowerShell trên máy host, tại thư mục dự án đã chép sang):
#   powershell -ExecutionPolicy Bypass -File tools\setup_host_24gb.ps1
#   powershell -ExecutionPolicy Bypass -File tools\setup_host_24gb.ps1 -InstallDir E:\
# Yêu cầu: Windows 10/11, driver NVIDIA mới, Git (https://git-scm.com), 7-Zip (khuyên dùng), ổ trống >= 150GB.

param(
    [string]$InstallDir = "D:\",
    [switch]$SkipModels
)

$ErrorActionPreference = "Stop"
$ComfyRoot = Join-Path $InstallDir "ComfyUI_windows_portable"
$Py = Join-Path $ComfyRoot "python_embeded\python.exe"
$Nodes = Join-Path $ComfyRoot "ComfyUI\custom_nodes"
$Here = $PSScriptRoot

function Ask($q) { (Read-Host "$q [y/N]").Trim().ToLower() -eq "y" }

Write-Host "==================================================" -ForegroundColor Cyan
Write-Host " CÀI COMFYUI CHO MÁY HOST GPU 24GB" -ForegroundColor Yellow
Write-Host " Thư mục: $ComfyRoot" -ForegroundColor Green
Write-Host "==================================================" -ForegroundColor Cyan

# 1. Kiểm tra GPU
if (-not (Get-Command nvidia-smi -ErrorAction SilentlyContinue)) {
    Write-Host "Không thấy nvidia-smi. Cài driver NVIDIA trước rồi chạy lại." -ForegroundColor Red; exit 1
}
$gpu = (nvidia-smi --query-gpu=name,memory.total --format=csv,noheader,nounits) -split "`n" | Select-Object -First 1
$name, $memMB = $gpu -split ","
$memGB = [math]::Round([double]$memMB.Trim() / 1024, 1)
Write-Host "GPU: $($name.Trim()) · $memGB GB VRAM"
if ($memGB -lt 20) { Write-Host "Cảnh báo: GPU dưới 20GB — cấu hình 24GB có thể OOM." -ForegroundColor Yellow }
$ramGB = [math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB)
Write-Host "RAM: $ramGB GB"
if ($ramGB -lt 64) {  # host hiện tại 96GB RAM → không cần page file lớn
    Write-Host "Lưu ý: LTX-2 fp8 dùng tới ~45GB RAM khi nạp. Với RAM < 64GB hãy đặt page file 32GB+ trên ổ SSD." -ForegroundColor Yellow
}

# 2. ComfyUI portable
if (Test-Path $Py) {
    Write-Host "Đã có ComfyUI portable, bỏ qua bước tải." -ForegroundColor Green
} else {
    $url = "https://github.com/Comfy-Org/ComfyUI/releases/latest/download/ComfyUI_windows_portable_nvidia.7z"
    $archive = Join-Path $InstallDir "ComfyUI_windows_portable_nvidia.7z"
    Write-Host "`nSẽ tải ComfyUI portable (~2GB) từ: $url"
    if (-not (Ask "Tải và giải nén vào $InstallDir?")) { Write-Host "Dừng."; exit 0 }
    curl.exe -L -C - -o $archive $url
    $sevenZip = @("$env:ProgramFiles\7-Zip\7z.exe", "${env:ProgramFiles(x86)}\7-Zip\7z.exe") | Where-Object { Test-Path $_ } | Select-Object -First 1
    if ($sevenZip) { & $sevenZip x $archive "-o$InstallDir" -y | Out-Null }
    else {
        Write-Host "Không thấy 7-Zip, thử tar của Windows..." -ForegroundColor Yellow
        tar.exe -xf $archive -C $InstallDir
    }
    if (-not (Test-Path $Py)) { Write-Host "Giải nén chưa thành công. Cài 7-Zip (https://7-zip.org) rồi chạy lại." -ForegroundColor Red; exit 1 }
    Write-Host "Đã giải nén. File $archive có thể tự xoá sau khi kiểm tra." -ForegroundColor Green
}

# 2b. Kiểm tra PyTorch hỗ trợ GPU (RTX PRO 4000 Blackwell cần PyTorch build CUDA >= 12.8)
$torchInfo = & $Py -s -c "import torch;print(torch.__version__, torch.version.cuda, torch.cuda.is_available(), torch.cuda.get_device_capability() if torch.cuda.is_available() else '')"
Write-Host "PyTorch: $torchInfo"
if ($torchInfo -notmatch "True") {
    Write-Host "PyTorch không thấy GPU. Với card Blackwell (RTX PRO 4000/RTX 50xx): cập nhật driver NVIDIA (R570+) và dùng bản ComfyUI portable mặc định (cu128/cu130), KHÔNG dùng bản cu126." -ForegroundColor Red
}

# 3. Custom node
$repos = @(
    "https://github.com/Comfy-Org/ComfyUI-Manager",              # quản lý node/model
    "https://github.com/city96/ComfyUI-GGUF",                    # model GGUF (dự phòng khi thiếu VRAM)
    "https://github.com/kijai/ComfyUI-KJNodes",                  # tiện ích video
    "https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite",   # nạp/xuất video
    "https://github.com/Lightricks/ComfyUI-LTXVideo",            # LTX-2
    "https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler"      # upscale SeedVR2
)
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "`nKhông thấy Git — bỏ qua cài node. Cài Git rồi chạy lại, hoặc cài các node trên qua ComfyUI-Manager." -ForegroundColor Yellow
} elseif (Ask "`nCài/cập nhật $($repos.Count) custom node (ComfyUI-Manager, GGUF, KJNodes, VideoHelperSuite, LTXVideo, SeedVR2)?") {
    foreach ($r in $repos) {
        $dir = Join-Path $Nodes ($r.Split("/")[-1])
        if (Test-Path $dir) { Write-Host "  có rồi: $dir"; continue }
        git clone --depth 1 $r $dir
        $req = Join-Path $dir "requirements.txt"
        if (Test-Path $req) { & $Py -s -m pip install -r $req }
    }
    & $Py -s -m pip install "gguf>=0.13.0"
}

# 4. Model
if (-not $SkipModels) {
    Write-Host "`nTải model cho card 24GB (script hỏi từng nhóm, in dung lượng trước khi tải)."
    & $Py (Join-Path $Here "setup_models.py") --comfy (Join-Path $ComfyRoot "ComfyUI") --profile host24
}

Write-Host "`nXong. Mỗi khi GPU rảnh: powershell -ExecutionPolicy Bypass -File tools\start_host_comfyui.ps1" -ForegroundColor Cyan
