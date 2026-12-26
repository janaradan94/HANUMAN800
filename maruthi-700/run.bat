@echo off
setlocal
cd /d "%~dp0"
title DC SARA777 USER app - keep this window open
if not exist ".venv\Scripts\python.exe" goto nosetup
if not exist ".env" goto nosetup
echo.
echo  DC SARA777 is starting (two separate apps)...
echo.
echo    USER app  : http://localhost:8000          (customers, phones can open it)
echo    ADMIN app : http://localhost:9000          (only on this computer)
echo.
echo    Phones on the same Wi-Fi open the user app at:
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4"') do call :showip %%a
echo.
echo    The admin app runs in a second window. Keep BOTH windows open.
echo.
start "DC SARA777 ADMIN app - keep this window open" ".venv\Scripts\python.exe" -m uvicorn app.main:admin_app --host 127.0.0.1 --port 9000
start "" /min cmd /c "timeout /t 4 /nobreak >nul && start http://localhost:8000 && start http://localhost:9000"
".venv\Scripts\python.exe" -m uvicorn app.main:user_app --host 0.0.0.0 --port 8000
echo.
echo  The user app stopped. If you see an error above, take a screenshot and send it.
pause
exit /b

:showip
echo      http://%1:8000
exit /b

:nosetup
echo.
echo  Please double-click setup.bat first.
pause
