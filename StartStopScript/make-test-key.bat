@echo off
rem make-test-key (real-database mode). Double-click, or run from a terminal.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0make-test-key.ps1" %*
if "%1"=="" pause
