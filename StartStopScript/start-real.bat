@echo off
rem start-real (real-database mode). Double-click, or run from a terminal.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0start-real.ps1" %*
if "%1"=="" pause
