@echo off
setlocal
cd /d "%~dp0"

rem If ChurnGuard is already running locally, just open it in the browser.
powershell -NoProfile -Command "try { $r = Invoke-WebRequest -UseBasicParsing -Uri 'http://127.0.0.1:8501/_stcore/health' -TimeoutSec 2; if ($r.StatusCode -eq 200) { Start-Process 'http://127.0.0.1:8501'; exit 0 } } catch {}; exit 1"
if not errorlevel 1 goto end

set "PYTHON_CMD="

where py >nul 2>nul
if errorlevel 1 goto try_python

py -3.12 -c "import sys" >nul 2>nul
if errorlevel 1 goto try_py3
set "PYTHON_CMD=py -3.12"
goto check_deps

:try_py3
py -3 -c "import sys" >nul 2>nul
if errorlevel 1 goto try_python
set "PYTHON_CMD=py -3"
goto check_deps

:try_python
where python >nul 2>nul
if errorlevel 1 goto no_python
python -c "import sys" >nul 2>nul
if errorlevel 1 goto no_python
set "PYTHON_CMD=python"

:check_deps
%PYTHON_CMD% -c "import streamlit, sklearn, pandas, numpy, scipy, joblib, altair" >nul 2>nul
if not errorlevel 1 goto run

echo Installing required packages. This can take a few minutes...
%PYTHON_CMD% -m pip install -r requirements.txt
if errorlevel 1 goto install_fail

:run
echo Starting ChurnGuard...
echo Keep this window open while you use the app.
echo Your browser should open automatically.
%PYTHON_CMD% -m streamlit run app.py --server.headless false
goto end

:no_python
echo.
echo Python was not found.
echo Install Python 3.12 from https://www.python.org/downloads/ and try again.
echo During installation, tick "Add python.exe to PATH".
pause
exit /b 1

:install_fail
echo.
echo Could not install the required packages.
echo Check your internet connection and try again.
pause
exit /b 1

:end
endlocal
