@echo off
set "VENV_DIR=venv"
if exist "env" (
    set "VENV_DIR=env"
)

echo Checking for virtual environment (%VENV_DIR%)...
if exist "%VENV_DIR%" (
    echo Found virtual environment.
    call "%VENV_DIR%\Scripts\activate.bat"
) else (
    echo Creating virtual environment (%VENV_DIR%)...
    python -m venv "%VENV_DIR%"
    if errorlevel 1 (
        echo Failed to create venv. Falling back to system Python.
    ) else (
        echo venv created successfully.
        call "%VENV_DIR%\Scripts\activate.bat"
    )
)

echo Installing requirements...
pip install -r requirements.txt
if errorlevel 1 (
    echo WARNING: Failed to install requirements. Attempting to continue...
)

echo Migrating database...
python manage.py migrate
if errorlevel 1 (
    echo WARNING: Migration failed.
)

echo Starting server...
echo Please open http://127.0.0.1:8000 in your browser
python manage.py runserver
if errorlevel 1 (
    echo Server crashed.
    pause
)
pause
