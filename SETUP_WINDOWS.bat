@echo off
setlocal DisableDelayedExpansion
cd /d "%~dp0" || goto folder_error

set "VENV_PYTHON=.venv\Scripts\python.exe"
set "RUNTIME_CHECK=import platform, struct, sys; sys.exit(not (sys.platform == 'win32' and sys.version_info[:2] == (3, 14) and struct.calcsize('P') == 8 and platform.machine().upper() == 'AMD64'))"

if exist ".venv" goto verify_venv

py -3.14 -I -c "%RUNTIME_CHECK%" >nul 2>&1
if not errorlevel 1 goto create_with_py
python -I -c "%RUNTIME_CHECK%" >nul 2>&1
if errorlevel 1 goto no_python
python -I -m venv ".venv" || goto create_failed
goto verify_venv

:create_with_py
py -3.14 -I -m venv ".venv" || goto create_failed

:verify_venv
if not exist "%VENV_PYTHON%" goto invalid_venv
"%VENV_PYTHON%" -I -c "%RUNTIME_CHECK%" || goto invalid_venv
"%VENV_PYTHON%" -I -c "import pathlib, sys; sys.exit(pathlib.Path(sys.prefix).resolve() != pathlib.Path('.venv').resolve() or sys.prefix == sys.base_prefix)" || goto invalid_venv

echo Installing pinned ChurnGuard packages. Keep your internet connection on.
"%VENV_PYTHON%" -I -m pip --require-virtualenv install -r "requirements.txt" || goto install_failed
"%VENV_PYTHON%" -I -m pip check || goto install_failed
"%VENV_PYTHON%" "check_backup.py" || goto smoke_failed

echo Setup complete. Run START_OFFLINE.bat to open ChurnGuard.
pause
exit /b 0

:no_python
echo ERROR: Install Python 3.14 for Windows x64 from https://www.python.org/downloads/ and rerun setup.
goto failed

:create_failed
echo ERROR: Could not create .venv. Check that the folder is writable. Rename any partial .venv before retrying.
goto failed

:invalid_venv
echo ERROR: The existing .venv is not a working Windows x64 Python 3.14 environment.
echo Rename .venv to keep it as a backup, then rerun setup in this folder while online.
goto failed

:install_failed
echo ERROR: Dependency setup failed. Check the pip output and internet connection, then rerun setup.
goto failed

:smoke_failed
echo ERROR: The backup check failed. See the details above and verify the ZIP was fully extracted.
goto failed

:folder_error
echo ERROR: Cannot open the project folder. Extract the whole ZIP to a local folder first.

:failed
pause
exit /b 1
