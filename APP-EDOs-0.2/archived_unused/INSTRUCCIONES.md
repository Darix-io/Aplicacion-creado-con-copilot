# INSTRUCCIONES DETALLADAS DE INSTALACION Y USO

## [DESKTOP] INSTALACION PASO A PASO

### 1. Verificar Version de Python

**Windows (PowerShell):**

```powershell
python --version
```

Si no reconoce el comando, instalar Python desde [python.org](https://www.python.org/downloads/)

[OK] Requerido: Python 3.8 o superior

### 2. Descargar/Acceder al Proyecto

Navegar a la carpeta del proyecto:

```
C:\Users\Ruben Mora\Documents\Estructura de Datos Tercer Nivel\APP-EDOs-0.2
```

### 3. Crear Entorno Virtual

**Windows (PowerShell - Recomendado):**

```powershell
# Crear entorno
python -m venv venv

# Activar entorno
.\venv\Scripts\Activate.ps1

# Verificar que esta activado (debe mostrar (venv) en la terminal)
```

**Windows (CMD):**

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

⚠️ Si hay error de permisos en PowerShell:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 4. Instalar Dependencias

Con el entorno virtual activado:

```powershell
pip install --upgrade pip  # Actualizar pip primero
pip install -r requirements.txt
```

**Que se instala:**

- flet (0.23.1) - Framework UI
- sympy (1.12) - Matematica simbolica

### 5. Ejecutar la Aplicacion

```powershell
python main.py
```

Se abrira en una nueva ventana (navegador o aplicacion Flet)

---

## [BOOKS] GUIA DE USO INTERACTIVO

### PANTALLA PRINCIPAL

```

 𝑓𝑑  DIFFERENTIAL SOLVER           
 Resolucion de Ecuaciones           
 Diferenciales Ordinarias           

 Tipo de Ecuacion:                  
 ◉ Primer Orden    ○ Segundo Orden  

 Ecuacion (ej: y' + 2*y = x)        
  
                                  
  
 [[*] Cargar Ejemplo]                
 ☐ Aplicar Condiciones Iniciales    
 Condicion inicial y(0) =: [        

 Solucion:                          
  
  La solucion aparecera aqui      
                                  
                                  
  
 [[ROCKET] RESOLVER]  [[TRASH] LIMPIAR]       

```

### EJEMPLO 1: Resolver EDO de Primer Orden

**Paso 1:** Seleccionar "Primer Orden"

**Paso 2:** Ingresar ecuacion:

```
y' + 2*y = x
```

**Paso 3:** Clicar "[ROCKET] RESOLVER"

**Resultado esperado:**

```
[OK] SOLUCION ENCONTRADA
==================================================
Tipo: Primer Orden
Metodo: dsolve de SymPy

📐 SOLUCION:
y(x) = C1*exp(-2*x) + x/2 - 1/4

[LIST] PASOS:
1. Se identifico como EDO lineal de primer orden
2. Se aplico el metodo de factor integrante
3. Solucion general: y(x) = C1*exp(-2*x) + x/2 - 1/4
```

### EJEMPLO 2: Resolver con Condiciones Iniciales

**Paso 1:** Ingresar ecuacion: `y' + 2*y = 0`

**Paso 2:** Activar "Aplicar Condiciones Iniciales"

**Paso 3:** Ingresar `y(0) = 1`

**Paso 4:** Clicar "RESOLVER"

**Resultado:**

```
[OK] SOLUCION ENCONTRADA
==================================================
Tipo: Primer Orden

📐 SOLUCION:
y(x) = exp(-2*x)

(Solucion particular con C1 = 1)
```

### EJEMPLO 3: EDO de Segundo Orden

**Paso 1:** Seleccionar "Segundo Orden"

**Paso 2:** Ingresar coeficientes:

```
a = 1
b = 2
c = 1
f(x) = 0
```

**Paso 3:** Clicar "[*] Cargar Ejemplo" (o usar los valores por defecto)

**Paso 4:** Clicar "[ROCKET] RESOLVER"

**Resultado:**

```
[OK] SOLUCION ENCONTRADA
==================================================
Tipo: Segundo Orden
Metodo: Ecuacion Caracteristica

📐 SOLUCION:
y(x) = (C1 + C2*x)*exp(-x)

[CHART] RAICES:
  r1 = -1

[LIST] PASOS:
1. EDO: 1*y'' + 2*y' + 1*y = 0
2. Ecuacion caracteristica: r**2 + 2*r + 1 = 0
3. Raices: [-1]
4. Solucion general: y(x) = (C1 + C2*x)*exp(-x)
```

---

## [TOOL] TROUBLESHOOTING

### [FAIL] Error: "Python no se encuentra"

**Solucion:**

1. Reinstalar Python desde python.org
2. [OK] Marcar "Add Python to PATH" durante instalacion
3. Reiniciar terminal/PowerShell

### [FAIL] Error: "No module named 'flet'"

**Solucion:**

```powershell
# Verificar que venv esta activado (debe mostrar (venv))
pip install flet==0.23.1
```

### [FAIL] Error: "Connection refused" al ejecutar main.py

**Solucion:**

```powershell
# Cambiar puerto en main.py linea final:
# ft.app(target=main, port=8550)
python main.py
```

### [FAIL] La ecuacion no resuelve

**Verificar formato:**

- [OK] Correcto: `y' + 2*y = x`
- [FAIL] Incorrecto: `y' + 2y = x` (sin `*`)
- [OK] Correcto: `y' + 2*y = 0`
- [OK] Correcto: `y' - y = exp(x)`

---

## 📦 EMPAQUETAMIENTO PARA DISTRIBUCION

### Opcion 1: Usando Flet Pack (Recomendado)

```powershell
# Instalar flet-pack
pip install flet-pack

# Crear ejecutable (Windows)
flet pack main.py --product-name "Differential Solver" --org-name "EDOs"

# El ejecutable estara en:
# ./dist/main.exe
```

**Ventajas:**

- Archivo ejecutable pequeno
- No requiere Python en el usuario final
- Rapido de generar

### Opcion 2: Usando PyInstaller

```powershell
pip install pyinstaller

# Crear ejecutable de una sola pieza
pyinstaller --onefile --windowed --name "DifferentialSolver" main.py

# Resultado:
# ./dist/DifferentialSolver.exe
```

### Opcion 3: Crear Instalador con InnoSetup

1. Descargar InnoSetup: https://jrsoftware.org/isdl.php
2. Crear script `.iss`:

```ini
[Setup]
AppName=Differential Solver
AppVersion=0.2
DefaultDirName={pf}\DifferentialSolver
DefaultGroupName=Differential Solver

[Files]
Source: "dist\main.exe"; DestDir: "{app}"
Source: "README.md"; DestDir: "{app}"

[Icons]
Name: "{group}\Differential Solver"; Filename: "{app}\main.exe"
```

3. Compilar con InnoSetup

---

## [ROCKET] DISTRIBUCION

### Para compartir el proyecto:

**Opcion A: Codigo fuente**

```powershell
# Crear carpeta comprimida
# APP-EDOs-0.2.zip contiene:
# - main.py
# - ui.py
# - solvers.py
# - utils.py
# - requirements.txt
# - README.md

# Usuario final ejecuta:
# pip install -r requirements.txt
# python main.py
```

**Opcion B: Ejecutable (mas comodo)**

```powershell
# Compartir dist/main.exe (si se uso flet pack)
# Usuario final solo ejecuta: main.exe
```

**Opcion C: Instalador**

```powershell
# Compartir Setup.exe
# Usuario final ejecuta instalador
# Se instala en Programas
```

---

## [CHART] COMANDOS UTILES

### Desarrollo y Debug

```powershell
# Mostrar version de librerias
pip list

# Actualizar libreria especifica
pip install --upgrade sympy

# Crear requerimientos desde ambiente actual
pip freeze > requirements.txt

# Desactivar entorno virtual
deactivate
```

### Limpiar Ambiente

```powershell
# Desactivar venv
deactivate

# Eliminar entorno virtual (opcional)
Remove-Item -Recurse -Force venv
```

---

## 💡 TIPS AVANZADOS

### Personalizar Colores

En `utils.py`:

```python
COLORES = {
    'primario': '#1E88E5',      # Cambiar color
    'secundario': '#43A047',    # Cambiar color
    'error': '#E53935',
    'advertencia': '#FB8C00',
    'fondo': '#F5F5F5',
    'superficie': '#FFFFFF',
    'texto': '#212121',
}
```

### Cambiar Dimensiones de Ventana

En `utils.py`:

```python
UI = {
    'ancho_pantalla': 500,      # Cambiar ancho
    'alto_pantalla': 800,       # Cambiar alto
    'padding': 20,
    'espaciado': 10,
    'radio_boton': 10,
}
```

### Agregar Mas Ejemplos

En `utils.py`:

```python
EJEMPLOS = {
    'mi_ejemplo': {
        'nombre': 'Mi Ejemplo',
        'descripcion': 'Descripcion',
        'ecuacion': 'y\' + ay = 0'
    },
}
```

---

## 📞 SOPORTE

Para problemas o preguntas:

1. Revisar README.md
2. Verificar ejemplos de uso
3. Contactar al equipo de desarrollo

---

**Ultima actualizacion**: Noviembre 2025  
**Version**: 0.2  
**Estado**: [OK] Listo para Produccion
