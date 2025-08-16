@echo off
:: Script para subir un proyecto local a GitHub automáticamente

:: 1. Solicitar nombre del repositorio
set /p repo_name=Nombre del repositorio en GitHub: 

:: 2. Solicitar URL del repositorio remoto
set /p repo_url=URL del repositorio remoto (de GitHub): 

:: 3. Mostrar la ruta actual
echo Subiendo desde la carpeta: %cd%

:: 4. Inicializar Git si no existe
if not exist .git (
    echo Inicializando repositorio Git...
    git init
)

:: 5. Agregar todos los archivos
echo Agregando archivos...
git add .

:: 6. Hacer commit
set /p commit_msg=Escribe el mensaje del commit: 
git commit -m "%commit_msg%"

:: 7. Establecer la rama principal
git branch -M main

:: 8. Conectar repositorio remoto
git remote remove origin >nul 2>&1
git remote add origin %repo_url%

:: 9. Subir al repositorio
echo Subiendo a GitHub...
git push -u origin main

pause
