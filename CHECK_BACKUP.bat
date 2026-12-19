@echo off
setlocal DisableDelayedExpansion
cd /d "%~dp0" || goto folder_error

if not exist ".venv\Scripts\python.exe" goto setup_needed
".venv\Scripts\python.exe" "check_backup.py"
if errorlevel 1 goto check_failed
pause
exit /b 0

:setup_needed
echo FAIL: Local environment missing. Run SETUP_WINDOWS.bat while online.
goto failed

:check_failed
echo FAIL: See the details above. Verify the full ZIP was extracted and run SETUP_WINDOWS.bat while online to repair dependencies.
goto failed

:folder_error
echo FAIL: Cannot open the project folder. Extract the whole ZIP first.

:failed
pause
exit /b 1
