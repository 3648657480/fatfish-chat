@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
setlocal
cd /d "%~dp0"
where ollama >nul 2>nul
if errorlevel 1 (
  echo Ollama is required: https://ollama.com/download
  pause
  exit /b 1
)
echo Ensuring fatfish-chat is the v16 model...
ollama rm fatfish-chat >nul 2>&1
ollama create fatfish-chat -f Modelfile
if errorlevel 1 (
  echo Model import failed. Check the GGUF and Modelfile files.
  pause
  exit /b 1
)
if exist "%~dp0fatfish_guard.exe" (
  "%~dp0fatfish_guard.exe" --model fatfish-chat --memory-path memory.json
  pause
  exit /b 0
)
where python >nul 2>nul
if errorlevel 1 (
  echo Python 3.11+ is required, or use fatfish_guard.exe.
  pause
  exit /b 1
)
python runtime\chat_ollama.py --model fatfish-chat --memory-path memory.json
pause