@echo off
chcp 65001 >nul
cd /d "%~dp0BepInEx\patchers\DatabaseDetectiveLoc" 2>nul || goto missing
echo.
echo   1  Українська
echo   2  Русский
echo   3  English
echo.
choice /c 123 /n /m "Мова / Язык / Language (1, 2, 3): "
if errorlevel 3 (>language.txt echo en) else if errorlevel 2 (>language.txt echo ru) else (>language.txt echo uk)
echo.
echo Готово. Перезапусти игру.  /  Готово. Перезапусти гру.  /  Done. Restart the game.
pause
exit /b
:missing
echo Перевод не найден: этот файл должен лежать в папке игры, рядом с copOS.exe.
echo Переклад не знайдено: цей файл має лежати в папці гри, поруч із copOS.exe.
echo The translation was not found: keep this file in the game folder, next to copOS.exe.
pause
