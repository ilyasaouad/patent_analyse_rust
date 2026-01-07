@echo off
REM Activate virtual environment and run Streamlit app

echo ====================================
echo Patent Analysis Dashboard
echo ====================================
echo.

REM Run Streamlit app directly with full path
echo Starting Streamlit dashboard...
echo.
echo Dashboard will open in your browser automatically.
echo Press Ctrl+C to stop the server.
echo.

venv\Scripts\streamlit.exe run app.py

pause
