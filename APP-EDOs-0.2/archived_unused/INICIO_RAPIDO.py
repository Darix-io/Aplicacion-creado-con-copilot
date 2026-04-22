"""
GUIA DE INICIO RAPIDO - APP-EDOs v0.2
=====================================

Inicio rapido en 5 pasos para ejecutar la aplicacion
"""

# ============================================================================
# PASO 1: PREPARAR ENTORNO (Primera vez)
# ============================================================================

"""
Windows PowerShell:

1. Navegar a la carpeta del proyecto:
   cd "Estructura de Datos Tercer Nivel\APP-EDOs-0.2"

2. Crear entorno virtual:
   python -m venv venv

3. Activar entorno:
   .\venv\Scripts\Activate.ps1

4. Instalar dependencias:
   pip install -r requirements.txt

Si hay error de permisos en PowerShell:
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
"""

# ============================================================================
# PASO 2: EJECUTAR PRUEBAS (Verificar que todo funciona)
# ============================================================================

"""
Con entorno activado:

python test_app.py

Esperar que muestre:
[OK] TODAS LAS PRUEBAS COMPLETADAS
[OK] APLICACION LISTA
"""

# ============================================================================
# PASO 3: EJECUTAR LA APLICACION
# ============================================================================

"""
python main.py

Se abrira una ventana con la interfaz de la aplicacion
"""

# ============================================================================
# PASO 4: USAR LA APLICACION
# ============================================================================

"""
EJEMPLO 1 - EDO de Primer Orden:
---------------------------------
1. Seleccionar "Primer Orden"
2. Campo ecuacion: y' + 2*y = 0
3. Clic en "[ROCKET] RESOLVER"
4. Ver resultado

EJEMPLO 2 - EDO de Segundo Orden:
----------------------------------
1. Seleccionar "Segundo Orden"
2. Coeficientes: a=1, b=0, c=1, f=0
3. Clic en "[*] Cargar Ejemplo"
4. Clic en "[ROCKET] RESOLVER"
5. Ver resultado con raices
"""

# ============================================================================
# PASO 5: DISTRIBUIR (Crear ejecutable)
# ============================================================================

"""
Opcion A - Flet Pack (Recomendado):
------------------------------------
pip install flet-pack
flet pack main.py --product-name "Differential Solver"
Resultado: dist/main.exe (distribuible a otros usuarios)

Opcion B - PyInstaller:
-----------------------
pip install pyinstaller
pyinstaller --onefile --windowed main.py
Resultado: dist/main.exe
"""

# ============================================================================
# ARCHIVOS IMPORTANTES
# ============================================================================

"""
ARCHIVOS DE CODIGO:
  [OK] main.py         - Punto de entrada
  [OK] ui.py           - Interfaz grafica
  [OK] solvers.py      - Motor de resolucion
  [OK] utils.py        - Utilidades

DOCUMENTACION:
  [OK] README.md       - Guia completa
  [OK] INSTRUCCIONES.md - Pasos detallados
  [OK] DISTRIBUCION.md - Empaquetamiento
  [OK] CHANGELOG.md    - Cambios

CONFIGURACION:
  [OK] requirements.txt - Dependencias
  [OK] pyproject.toml   - Configuracion del proyecto
  [OK] .gitignore       - Archivos a ignorar en Git

PRUEBAS:
  [OK] test_app.py     - Script de validacion
"""

# ============================================================================
# SOLUCION DE PROBLEMAS
# ============================================================================

"""
[FAIL] "ModuleNotFoundError: No module named 'flet'"
   → pip install flet

[FAIL] "No se abre la ventana"
   → Asegurar que venv esta activado: (venv) debe aparecer
   → Ejecutar: python main.py

[FAIL] "La ecuacion no resuelve"
   → Verificar formato: y' + 2*y = x (con *)
   → No: y' + 2y = x

[FAIL] "Permission denied" en PowerShell
   → Ejecutar: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
"""

# ============================================================================
# CONTACTO Y SOPORTE
# ============================================================================

"""
📧 Email: dev@example.com
💬 GitHub Issues: https://github.com/example/repo/issues
📖 Documentacion: Ver README.md y INSTRUCCIONES.md
"""

# ============================================================================

if __name__ == "__main__":
    print("""
    
      DIFFERENTIAL EQUATIONS SOLVER v0.2 - INICIO RAPIDO    
    

    1️⃣  PREPARAR ENTORNO:
        python -m venv venv
        .\venv\Scripts\Activate.ps1
        pip install -r requirements.txt

    2️⃣  VERIFICAR:
        python test_app.py

    3️⃣  EJECUTAR:
        python main.py

    4️⃣  CREAR EJECUTABLE:
        pip install flet-pack
        flet pack main.py --product-name "Differential Solver"

    📖 Para mas informacion, ver README.md

    """)
