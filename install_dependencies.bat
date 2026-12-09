@echo off
setlocal
cd /d "%~dp0"

echo Installing AutoAccept.LoLClient dependencies...
py -m pip install --upgrade pip
if errorlevel 1 (
    echo.
    echo Could not run Python. Make sure Python 3.10+ is installed and available through the py launcher.
    pause
    exit /b 1
)

py -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo Dependency installation failed.
    pause
    exit /b 1
)

echo.
echo Dependencies installed successfully.
pause
