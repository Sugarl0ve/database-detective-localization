@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist copOS.exe goto wrong
rmdir /s /q "BepInEx\patchers\DatabaseDetectiveLoc"
if exist "BepInEx\patchers\DatabaseDetectiveLoc" goto running
rem BepInEx stays when another mod uses it
dir /b "BepInEx\patchers" "BepInEx\plugins" 2>nul | findstr . >nul && goto done
rmdir /s /q BepInEx
del /q winhttp.dll doorstop_config.ini .doorstop_version 2>nul
:done
del /q "ПЕРЕВОД.txt" "Язык - Language.bat" 2>nul
echo Перевод удалён, сохранения на месте.  /  The translation is removed, saves are kept.
pause
(goto) 2>nul & del "%~f0"
:wrong
echo Этот файл должен лежать в папке игры, рядом с copOS.exe.
echo Keep this file in the game folder, next to copOS.exe.
pause
exit /b
:running
echo Сначала закрой игру.  /  Close the game first.
pause
