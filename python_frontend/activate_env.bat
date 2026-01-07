@echo off
REM Activate Python virtual environment

echo ====================================
echo Activating Python Environment
echo ====================================
echo.

call venv\Scripts\activate.bat

echo.
echo Virtual environment activated!
echo.
echo You can now run:
echo   - streamlit run app.py  (Run dashboard)
echo   - py main.py            (Run quick analysis)
echo   - py -m pip install ^<package^>  (Install packages)
echo.
echo Type 'deactivate' to exit the virtual environment.
echo.

cmd /k
