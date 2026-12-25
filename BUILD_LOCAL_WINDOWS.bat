@echo off
chcp 65001 >nul
echo === Calculator - Python Flet Android Build ===
pip install -r requirements.txt
flet build apk --org com.pchm --project myapp --product "Calculator" --build-version 1.0.0
pause
