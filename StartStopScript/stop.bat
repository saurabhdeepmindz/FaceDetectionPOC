@echo off
rem stop the FaceDetectAPI demo. Double-click, or run from a terminal.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0stop.ps1"
if "%1"=="" pause
