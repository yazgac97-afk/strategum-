@echo off
chcp 65001 >nul
title Strategum
cd /d "%~dp0"
where python >nul 2>nul && (python main.py & goto son)
where py >nul 2>nul && (py main.py & goto son)
if exist "C:\Python311\python.exe" ("C:\Python311\python.exe" main.py & goto son)
if exist "%USERPROFILE%\anaconda3\python.exe" ("%USERPROFILE%\anaconda3\python.exe" main.py & goto son)
echo Python bulunamadi. Python 3.8+ kur: https://www.python.org/downloads/
:son
pause
