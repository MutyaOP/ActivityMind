@echo off
rem ActivityMind: stop everything
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0src\scripts\stop.ps1" %*
