@echo off
setlocal enabledelayedexpansion
title TV Chile Live Ops - Dashboard

:: ====================================================
:: 1. Obtener ruta del proyecto
:: ====================================================
set "ROOT_DIR=%~dp0"
cd /d "%ROOT_DIR%"

:: Ruta del entorno virtual
set "VENV_PATH=%ROOT_DIR%env\Scripts\activate.bat"

echo ====================================================
echo      INICIANDO DASHBOARD DE TV ABIERTA CHILE
echo ====================================================

:: ====================================================
:: 2. Verificar entorno virtual
:: ====================================================
if not exist "%VENV_PATH%" (
    echo [ERROR] No se encontro el entorno virtual en:
    echo %VENV_PATH%
    echo.
    echo [SOLUCION] Ejecuta:
    echo python -m venv env
    pause
    exit /b
)

echo [OK] Entorno virtual encontrado.

:: ====================================================
:: 3. Activar entorno virtual
:: ====================================================
call "%VENV_PATH%"

:: ====================================================
:: 4. Verificar Python (del venv)
:: ====================================================
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python no esta disponible en el entorno virtual.
    pause
    exit /b
)

:: ====================================================
:: 5. Verificar / instalar dependencias
:: ====================================================
python -m streamlit --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [INFO] Instalando dependencias...
    python -m pip install --upgrade pip
    python -m pip install streamlit requests beautifulsoup4
)

echo [OK] Entorno listo.
echo ----------------------------------------------------
echo [INFO] Iniciando servidor Streamlit...
echo [INFO] URL esperada: http://localhost:8501
echo [INFO] No cierres esta ventana mientras uses la app.
echo ----------------------------------------------------

:: ====================================================
:: 6. Ejecutar aplicación
:: ====================================================
python -m streamlit run "%ROOT_DIR%app.py" ^
    --browser.gatherUsageStats false ^
    --server.port 8501

:: ====================================================
:: 7. Manejo de errores
:: ====================================================
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Hubo un problema al iniciar la aplicacion.
)

pause
endlocal