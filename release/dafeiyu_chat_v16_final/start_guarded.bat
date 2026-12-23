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
echo Ensuring dafeiyu-chat is the v16 model...
ollama rm dafeiyu-chat >nul 2>&1
ollama create dafeiyu-chat -f Modelfile
if errorlevel 1 (
  echo Model import failed. Check the GGUF and Modelfile files.
  pause
  exit /b 1
)
if exist "%~dp0dafeiyu_guard.exe" (
  "%~dp0dafeiyu_guard.exe" --model dafeiyu-chat --memory-path memory.json
  pause
  exit /b 0
)
where python >nul 2>nul
if errorlevel 1 (
  echo Python 3.11+ is required, or use dafeiyu_guard.exe.
  pause
  exit /b 1
)
python runtime\chat_ollama.py --model dafeiyu-chat --memory-path memory.json
pause