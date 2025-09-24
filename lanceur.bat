@echo off
REM Script de lancement pour Windows

echo Vérification de l'installation de Python...
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo Erreur: Python n'est pas installé ou n'est pas dans le PATH.
    echo Veuillez installer Python depuis https://www.python.org/downloads/
    echo Assurez-vous de cocher "Add Python to PATH" pendant l'installation.
    pause
    exit /b 1
)

:: Vérifier la version de Python
for /f "tokens=2" %%a in ('python -c "import sys; print('.'.join(map(str, sys.version_info[:2])))"') do set PYTHON_VERSION=%%a
if "%PYTHON_VERSION:"=="" set PYTHON_VERSION=0.0

if %PYTHON_VERSION% LSS 3.8 (
    echo Erreur: Python 3.8 ou supérieur est requis. Version détectée: %PYTHON_VERSION%
    pause
    exit /b 1
)

echo Python %PYTHON_VERSION% détecté.

:: Vérifier si l'environnement virtuel existe
if not exist "venv\" (
    echo Création de l'environnement virtuel...
    python -m venv venv
    if %ERRORLEVEL% NEQ 0 (
        echo Erreur lors de la création de l'environnement virtuel.
        pause
        exit /b 1
    )
)

call venv\Scripts\activate
if %ERRORLEVEL% NEQ 0 (
    echo Erreur lors de l'activation de l'environnement virtuel.
    pause
    exit /b 1
)

echo Installation des dépendances...
pip install --upgrade pip
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo Erreur lors de l'installation des dépendances.
    pause
    exit /b 1
)

echo Lancement de l'application...
python src/main.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Une erreur est survenue lors du lancement de l'application.
    echo Assurez-vous que toutes les dépendances sont correctement installées.
)

pause
