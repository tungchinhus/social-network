# start_host_comfyui.ps1 — Bật ComfyUI trên MÁY HOST GPU 24GB khi GPU rảnh.
# Bạn tự chạy script này; không có gì tự khởi động hay lên lịch.
#
#   powershell -ExecutionPolicy Bypass -File tools\start_host_comfyui.ps1            # mở cho máy khác trong LAN gửi job
#   powershell -ExecutionPolicy Bypass -File tools\start_host_comfyui.ps1 -LocalOnly # chỉ dùng ngay trên máy host
# Tắt ComfyUI: đóng cửa sổ hoặc Ctrl+C — GPU được trả lại ngay.

param(
    [string]$ComfyRoot = "D:\ComfyUI_windows_portable",
    [int]$Port = 8188,
    [switch]$LocalOnly,
    [switch]$Force
)

$Py = Join-Path $ComfyRoot "python_embeded\python.exe"
if (-not (Test-Path $Py)) { Write-Host "Không thấy $Py — chạy tools\setup_host_24gb.ps1 trước." -ForegroundColor Red; exit 1 }

# Kiểm tra GPU có đang bận không
$busy = $false
foreach ($line in (nvidia-smi --query-gpu=index,name,utilization.gpu,memory.used,memory.total --format=csv,noheader,nounits)) {
    $i, $n, $u, $used, $tot = ($line -split ",") | ForEach-Object { $_.Trim() }
    $usedGB = [math]::Round([double]$used / 1024, 1); $totGB = [math]::Round([double]$tot / 1024, 1)
    $state = if ([double]$u -ge 10 -or $usedGB -ge 2) { $busy = $true; "ĐANG BẬN" } else { "RẢNH" }
    Write-Host "GPU $i ${n}: tải $u% · VRAM $usedGB/$totGB GB → $state"
}
if ($busy -and -not $Force) {
    nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv,noheader
    if ((Read-Host "GPU đang có việc khác. Vẫn bật ComfyUI? [y/N]").Trim().ToLower() -ne "y") { exit 0 }
}

$listen = if ($LocalOnly) { "127.0.0.1" } else { "0.0.0.0" }
if (-not $LocalOnly) {
    $ips = Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -notlike "127.*" -and $_.IPAddress -notlike "169.254.*" } | ForEach-Object { $_.IPAddress }
    Write-Host "`nTrên laptop, đặt địa chỉ host (chọn IP cùng mạng LAN):" -ForegroundColor Cyan
    foreach ($ip in $ips) { Write-Host "   $ip`:$Port   → ghi vào tools\comfy_host.txt hoặc: setx COMFY_HOST $ip`:$Port" }
    Write-Host "Nếu Windows Firewall hỏi, chỉ cho phép mạng Private (không mở ra Internet)." -ForegroundColor Yellow
}
Set-Location $ComfyRoot
& $Py -s ComfyUI\main.py --windows-standalone-build --listen $listen --port $Port
