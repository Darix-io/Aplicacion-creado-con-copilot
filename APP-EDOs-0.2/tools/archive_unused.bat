@echo off
REM Script para mover archivos no usados a la carpeta archived_unused (CMD)
SETLOCAL ENABLEDELAYEDEXPANSION






















pauseENDLOCAL
necho Archiving complete. Please verify archived_unused folder.if exist "__pycache__" rd /s /q "__pycache__"
n:: Eliminar caché Python (si existe)move /Y "tools\check_non_ascii.py" "archived_unused\" >nul 2>&1move /Y "CHANGELOG.md" "archived_unused\" >nul 2>&1move /Y "RESUMEN_EJECUTIVO.md" "archived_unused\" >nul 2>&1move /Y "INSTRUCCIONES.md" "archived_unused\" >nul 2>&1move /Y "ESTRUCTURA_FINAL.md" "archived_unused\" >nul 2>&1move /Y "DISTRIBUCION.md" "archived_unused\" >nul 2>&1move /Y "INICIO_RAPIDO.py" "archived_unused\" >nul 2>&1move /Y "AUDITORIA_CORRECCIONES.py" "archived_unused\" >nul 2>&1move /Y "VERIFICACION.py" "archived_unused\" >nul 2>&1move /Y "test_output.txt" "archived_unused\" >nul 2>&1move /Y "test_exhaustivo_output.txt" "archived_unused\" >nul 2>&1move /Y "test_exhaustivo.py" "archived_unused\" >nul 2>&1move /Y "test_avanzado.py" "archived_unused\" >nul 2>&1move /Y "test_app.py" "archived_unused\" >nul 2>&1
n:: Mover archivos (usa rutas relativas)if not exist archived_unused mkdir archived_unused:: Asegúrate de ejecutar esto desde la raíz del proyecto