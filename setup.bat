@echo off
REM Setup script untuk Humane AI Mental Health Companion Optimizer (Windows)
REM Author: Ary HH (aryhharyanto@proton.me)

echo ======================================================
echo Humane AI Mental Health Companion Optimizer
echo Setup Script (Windows)
echo ======================================================
echo.

REM Check Python
echo Checking Python version...
python --version
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python is not installed. Please install Python 3.9 or higher.
    pause
    exit /b 1
)

echo.
echo Creating virtual environment...
python -m venv venv

if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to create virtual environment.
    pause
    exit /b 1
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Installing dependencies from requirements.txt...
pip install -r requirements.txt

if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to install dependencies.
    pause
    exit /b 1
)

echo.
echo ======================================================
echo Setup completed successfully!
echo ======================================================
echo.
echo To run the application:
echo 1. Activate virtual environment: venv\Scripts\activate
echo 2. Run Streamlit app: streamlit run app.py
echo 3. Open browser at: http://localhost:8501
echo.
echo ======================================================
pause
