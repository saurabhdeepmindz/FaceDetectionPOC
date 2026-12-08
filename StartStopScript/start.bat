@echo off
rem start the FaceDetectAPI demo. Double-click, or run from a terminal.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0start.ps1"
if "%1"=="" pause
