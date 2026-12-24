@echo off
setlocal EnableExtensions
chcp 65001 >nul
set "PYTHONIOENCODING=utf-8"
rem ============================================================
rem  setup_gemini.bat - gan Gemini API key cho du an video_general
rem  Chay: nhap dup file nay (hoac: tools\setup_gemini.bat)
rem  Khoa KHONG duoc luu trong file nay; chi luu vao bien moi truong
rem  GEMINI_API_KEY cua tai khoan Windows (setx).
rem ============================================================
cd /d "%~dp0.."

echo.
echo === CAI DAT GEMINI API CHO video_general ===
echo.

where python >nul 2>nul
if errorlevel 1 (
  echo [LOI] Khong thay Python trong PATH. Cai Python 3.10+ roi chay lai.
  goto :end
)

rem ---- 1. Nhap khoa (go an) -------------------------------------------
if defined GEMINI_API_KEY (
  echo Da co GEMINI_API_KEY tren may nay.
  echo Nhan Enter de giu khoa cu, hoac dan khoa moi roi Enter.
) else (
  echo Dan Gemini API key ^(lay o aistudio.google.com - Get API key^) roi Enter.
)
echo ^(Khi go se khong hien ky tu - binh thuong.^)
set "NEWKEY="
for /f "usebackq delims=" %%K in (`powershell -NoProfile -Command "$s = Read-Host -AsSecureString 'Key'; $b = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($s); try { [Runtime.InteropServices.Marshal]::PtrToStringBSTR($b) } finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($b) }"`) do set "NEWKEY=%%K"

if defined NEWKEY (
  set "GEMINI_API_KEY=%NEWKEY%"
  setx GEMINI_API_KEY "%NEWKEY%" >nul
  if errorlevel 1 (
    echo [LOI] setx khong luu duoc khoa.
    goto :end
  )
  echo Da luu khoa vao bien moi truong GEMINI_API_KEY ^(tai khoan Windows hien tai^).
) else (
  if not defined GEMINI_API_KEY (
    echo [LOI] Chua nhap khoa.
    goto :end
  )
  echo Giu khoa cu.
)
set "NEWKEY="

rem ---- 2. Kiem tra khoa + chon model ------------------------------------
echo.
echo === Kiem tra khoa va chon model ===
python tools\gemini_client.py --setup-models
if errorlevel 1 (
  echo.
  echo [LOI] Khoa khong dung, het han, bi chan vung, hoac khong co mang toi Google.
  echo Kiem tra lai khoa o aistudio.google.com roi chay lai file nay.
  goto :end
)

rem ---- 3. Chay thu --------------------------------------------------------
echo.
echo === Chay thu 1 cau ===
python tools\gemini_client.py --prompt "Viet 3 tieu de ngan bang tieng Viet co dau cho video ve mua nuoc noi mien Tay thap nien 80."
if errorlevel 1 (
  echo [LOI] Goi thu that bai - xem thong bao o tren.
  goto :end
)

rem ---- 4. Bat cho he thong don hang (tuy chon) ---------------------------
echo.
echo Luu y: goi MIEN PHI - Google co the dung noi dung gui len de cai thien san pham.
echo Khong bat neu don hang co thong tin ca nhan cua khach.
set "ANS="
set /p "ANS=Bat Gemini cho viec viet trong he thong don hang? (y/N): "
if /i "%ANS%"=="y" python tools\gemini_client.py --enable-orders

echo.
echo === XONG ===
echo - Mo cua so PowerShell/cmd MOI de cac chuong trinh khac thay GEMINI_API_KEY.
echo - Dung thu: python tools\gemini_client.py --prompt "noi dung"
echo - Doi model: chay lai file nay ^(Enter de giu khoa cu^).

:end
echo.
pause
endlocal
