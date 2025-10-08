@echo off
echo ================================
echo RICHELIEU DEMO
echo ================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo.

REM Install dependencies
echo Installing dependencies...
pip install -q -r requirements.txt
echo.

REM Run the demo
echo Starting demo...
echo The app will open in your browser automatically at http://localhost:8501
echo Press Ctrl+C to stop the server.
echo.
streamlit run richelieu_demo.py

pause