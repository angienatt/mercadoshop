@echo off
title Instalador MercadoShop MVP
color 0b

:: Asegurar que el directorio de trabajo es el directorio donde se ubica el script
cd /d "%~dp0"

echo ==========================================================
echo       MERCADOSHOP MVP - INSTALADOR PARA WINDOWS
echo ==========================================================
echo.

:: Verificar si Python está instalado y en el PATH
python --version >nul 2>&1
if %errorlevel% neq 0 (
    py --version >nul 2>&1
    if %errorlevel% neq 0 (
        color 0c
        echo [ERROR] Python no esta instalado o no se encuentra en el PATH.
        echo.
        echo Abriendo la pagina de descarga oficial de Python...
        start https://www.python.org/downloads/
        echo.
        echo Instale Python - asegurese de marcar la casilla "Add Python to PATH"
        echo y luego vuelva a ejecutar este instalador.
        echo.
        pause
        exit /b
    ) else (
        set PY_CMD=py
    )
) else (
    set PY_CMD=python
)

echo [OK] Python detectado en el sistema.
echo.

:: Crear entorno virtual si no existe
if not exist "venv" (
    echo [INFO] Creando entorno virtual 'venv'...
    %PY_CMD% -m venv venv
    if %errorlevel% neq 0 (
        color 0c
        echo [ERROR] No se pudo crear el entorno virtual.
        echo Intente ejecutar este script como Administrador - Clic derecho: Ejecutar como administrador.
        pause
        exit /b
    )
    echo [OK] Entorno virtual creado.
) else (
    echo [INFO] El entorno virtual 'venv' ya existe.
)

:: Instalar requerimientos
echo.
echo [INFO] Instalando dependencias (mysql-connector-python)...
rem Detectar python del venv en Windows (Scripts) o en entornos POSIX
if exist "%~dp0venv\Scripts\python.exe" (
    set "VENV_PY=%~dp0venv\Scripts\python.exe"
    echo [INFO] Usando ejecutable venv\Scripts\python.exe
) else if exist "%~dp0venv\bin\python" (
    color 0e
    echo [ADVERTENCIA] El entorno 'venv' parece tener layout POSIX (contenedor 'bin/').
    echo Esto suele ocurrir si el venv fue creado en Linux/WSL o en otro sistema.
    echo En Windows debe recrear el entorno virtual para tener 'Scripts\python.exe'.
    echo Para recrearlo, elimine la carpeta 'venv' y ejecute:
    echo   %PY_CMD% -m venv venv
    echo Luego ejecute de nuevo este instalador.
    pause
    exit /b
) else (
    color 0c
    echo [ERROR] No se encontro el ejecutable de Python dentro de 'venv'.
    echo Cree el entorno virtual con:
    echo   %PY_CMD% -m venv venv
    pause
    exit /b
)
"%VENV_PY%" -m pip install --upgrade pip >nul 2>&1
"%VENV_PY%" -m pip install -r "%~dp0requirements.txt"
if %errorlevel% neq 0 (
    color 0c
    echo [ERROR] Error instalando dependencias.
    echo Asegurese de tener conexion a internet y privilegios.
    echo Intente ejecutar manualmente:
    echo   !VENV_PY! -m pip install -r "%~dp0requirements.txt"
    pause
    exit /b
)
echo [OK] Dependencias instaladas.

:: Poblar la base de datos
echo.
echo [INFO] Creando tablas y poblando la base de datos...
%VENV_PY% "%~dp0api\database\seed.py"
if %errorlevel% neq 0 (
    echo.
    echo [ADVERTENCIA] No se pudo poblar la base de datos automaticamente.
    echo Asegurese de que su servidor MySQL local este corriendo en el puerto 3306,
    echo con usuario 'root' y sin contrasena, luego ejecute:
    echo.
    echo   venv\Scripts\python api\database\seed.py
    echo.
) else (
    echo [OK] Base de datos configurada con exito.
)

echo.
echo ==========================================================
echo        INSTALACION COMPLETADA SATISFACTORIAMENTE
echo ==========================================================
echo.
echo Para iniciar el sistema en Windows, ejecute en consolas separadas:
echo   1. API Backend:   "%~dp0venv\Scripts\python.exe" "%~dp0api\main.py"
echo   2. Servidor Web:  "%~dp0venv\Scripts\python.exe" "%~dp0web\web_server.py"
echo   3. Panel Desktop: "%~dp0venv\Scripts\python.exe" "%~dp0desktop\main.py"
echo.
pause
