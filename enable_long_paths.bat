@echo off
echo ============================================================
echo ENABLE WINDOWS LONG PATH SUPPORT
echo ============================================================
echo.
echo This script will enable Long Path support on Windows.
echo You need ADMINISTRATOR privileges to run this.
echo.
echo After running this script, you need to RESTART your computer.
echo.
pause

echo.
echo Enabling Long Path support in Registry...
reg add "HKLM\SYSTEM\CurrentControlSet\Control\FileSystem" /v LongPathsEnabled /t REG_DWORD /d 1 /f

if %errorlevel% equ 0 (
    echo.
    echo ============================================================
    echo SUCCESS! Long Path support has been enabled.
    echo ============================================================
    echo.
    echo IMPORTANT: You MUST RESTART your computer now!
    echo.
    echo After restart, run these commands:
    echo   pip install tensorflow
    echo   python app.py
    echo.
) else (
    echo.
    echo ============================================================
    echo ERROR: Could not enable Long Path support.
    echo ============================================================
    echo.
    echo Make sure you run this script as Administrator:
    echo   1. Right-click on enable_long_paths.bat
    echo   2. Select "Run as Administrator"
    echo.
)

pause


