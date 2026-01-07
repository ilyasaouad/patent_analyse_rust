@echo off
REM Run main.py analysis script

echo ====================================
echo Patent Analysis - Quick Analysis
echo ====================================
echo.

REM Run with virtual environment Python
venv\Scripts\python.exe main.py

echo.
echo ====================================
echo Analysis complete!
echo Check the output/ folder for results.
echo ====================================
pause
