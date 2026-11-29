@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto install
where py >nul 2>&1
if errorlevel 1 goto fallback
py -3.11 -m venv .venv
if not errorlevel 1 goto install
:fallback
python -m venv .venv
if errorlevel 1 goto fail
:install
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto fail
".venv\Scripts\python.exe" -c "from panda3d.core import PandaSystem; print(PandaSystem.getVersionString())"
if errorlevel 1 goto fail
echo Setup complete. Run PLAY.bat.
pause
exit /b 0
:fail
echo Setup failed. Install 64-bit Python 3.11 and try again.
pause
exit /b 1
