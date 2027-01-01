@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto deps
echo Creating an isolated Python environment...
py -3 -m venv .venv
if errorlevel 1 goto pythonerror
:deps
".venv\Scripts\python.exe" -c "import ollama,psutil,pypdf,PIL,pyttsx3,tkinter" 2>nul
if not errorlevel 1 goto model
".venv\Scripts\python.exe" -m pip install -r edith-requirements.txt
if errorlevel 1 goto fail
:model
ollama list >nul 2>&1
if errorlevel 1 goto ollamaerror
ollama list | findstr /i /c:"qwen2.5:1.5b" >nul
if not errorlevel 1 goto install
echo Downloading Qwen 2.5 1.5B via Ollama ...
ollama pull qwen2.5:1.5b
if errorlevel 1 goto fail
:install
".venv\Scripts\python.exe" edith_start.pyw --install
if errorlevel 1 goto fail
pause
exit /b 0
:pythonerror
echo Install 64-bit Python 3.12 or newer with the Python launcher. Try again.
goto fail
:ollamaerror
echo Install and open Ollama. Reopen this setup after Ollama is running.
:fail
echo Setup incomplete. Read the message above.
pause
exit /b 1
