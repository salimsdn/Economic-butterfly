@echo off
cd /d "%~dp0"
python -m pip install -r requirements.txt pyinstaller
python build_exe.py
pause
