@echo off
rem Mở giao diện đồ hoạ của P04 (bấm đúp vào tệp này).
cd /d "%~dp0"
python gui.py
if errorlevel 1 (
  echo.
  echo Khong chay duoc giao dien. Kiem tra lai Python: python --version
  pause
)
