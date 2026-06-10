@echo off
set "VENV_PY=C:\Users\angie\OneDrive\Documentos\ANGIE UDI\PROYECTOANGIEFINAL\venv\Scripts\python.exe"
echo VENV_PY=%VENV_PY%
if exist "%VENV_PY%" (
  echo FOUND
) else (
  echo NOTFOUND
)
pause
