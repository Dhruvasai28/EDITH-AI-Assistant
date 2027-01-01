@echo off
setlocal
cd /d "%~dp0"
".venv\Scripts\python.exe" -m pip install numpy sounddevice vosk faster-whisper
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -c "from faster_whisper import WhisperModel; WhisperModel('tiny.en',device='cpu',compute_type='int8')"
if errorlevel 1 goto failed
echo Dictation ready. Restart EDITH. See README for the optional wake word model.
pause
exit /b 0
:failed
echo Voice setup failed. Check the error above.
pause
exit /b 1
