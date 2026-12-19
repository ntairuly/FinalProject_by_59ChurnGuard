@echo off
setlocal DisableDelayedExpansion
cd /d "%~dp0" || goto folder_error

if not exist ".venv\Scripts\python.exe" goto setup_needed
".venv\Scripts\python.exe" "start_offline.py"
if errorlevel 1 goto launch_failed
exit /b 0

:setup_needed
echo ERROR: Local environment missing. Run SETUP_WINDOWS.bat while online.
goto failed

:launch_failed
echo ERROR: ChurnGuard could not run. See the details above and docs\backup.md.
goto failed

:folder_error
echo ERROR: Cannot open the project folder. Extract the whole ZIP first.

:failed
pause
exit /b 1
