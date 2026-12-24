@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
setlocal
cd /d "%~dp0"
ollama create fatfish-chat -f Modelfile
if errorlevel 1 (
  pause
  exit /b 1
)
ollama run fatfish-chat