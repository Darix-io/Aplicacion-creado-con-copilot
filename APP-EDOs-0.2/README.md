# Differential Equations Solver - APP-EDOs v0.2

Aplicación web completa desarrollada en Python con **Flet** y **SymPy** para la resolución de Ecuaciones Diferenciales Ordinarias (EDOs).

## ✨ Características

### Tipos de EDOs Soportadas

- ✅ **EDOs Lineales de Primer Orden**: $y' + P(x)y = Q(x)$
- ✅ **EDOs Lineales de Segundo Orden (Homogéneas)**: $ay'' + by' + cy = f(x)$

### Funcionalidades

- Interfaz intuitiva y limpia inspirada en diseño moderno
- Cálculo simbólico usando SymPy
- Visualización de raíces de ecuaciones características
- Aplicación de condiciones iniciales automática
- Visualización de pasos de solución
- Ejemplos precargados para demostración

## 📁 Estructura del Proyecto

```
APP-EDOs-0.2/
├── main.py              # Archivo principal - punto de entrada
├── ui.py                # Módulo de interfaz (Flet)
├── solvers.py           # Módulo de resolución (SymPy)
├── utils.py             # Utilidades y configuración
├── requirements.txt     # Dependencias del proyecto
├── README.md            # Este archivo
└── INSTRUCCIONES.md     # Instrucciones detalladas
```

## Instalación y Configuración

### Requisitos Previos

- Python 3.8 o superior
- pip (administrador de paquetes de Python)

### Paso 1: Clonar/Descargar el Proyecto

```bash
# Navegar a la carpeta del proyecto
cd "Estructura de Datos Tercer Nivel\APP-EDOs-0.2"
```

### Paso 2: Crear Entorno Virtual (Recomendado)

**En Windows (PowerShell/CMD):**

```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

**En Windows (CMD - si lo anterior no funciona):**

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**En macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Paso 3: Instalar Dependencias

```bash
pip install -r requirements.txt
```

Esta comando instalará:

- **flet** (0.23.1): Framework UI multiplataforma
- **sympy** (1.12): Librería de matemática simbólica

## Ejecución de la Aplicación

### Desde Terminal/PowerShell

**Con entorno virtual activado:**

```bash
python main.py
```

**En Windows (sin necesidad de activar venv):**

```bash
venv\Scripts\python main.py
```

La aplicación se abrirá en una ventana del navegador o en la ventana de la aplicación Flet.

## Ejecutar tests

Se incluyen tests básicos para el solver usando `pytest`.

Instalar dependencias y ejecutar tests:

```powershell
pip install -r requirements.txt
python -m pytest -q
```

Los tests comprueban resolución de EDOs de primer y segundo orden y la aplicación de condiciones iniciales.

## 📖 Guía de Uso

### 1. Seleccionar Tipo de EDO

- Elegir entre **Primer Orden** o **Segundo Orden**

### 2. Ingresar Ecuación/Coeficientes

#### Para EDO de Primer Orden:

- **Campo**: "Ecuación (ej: y' + 2\*y = x)"
- **Formato**: `y' + P(x)*y = Q(x)`
- **Ejemplos válidos**:
  - `y' + 2*y = 0` (homogénea)
  - `y' + 2*y = x` (no homogénea)
  - `y' - y = exp(x)` (exponencial)

#### Para EDO de Segundo Orden:

- **Campos**: a, b, c, f(x)
- **Formato**: `a*y'' + b*y' + c*y = f(x)`
- **Ejemplos**:
  - Oscilador: a=1, b=0, c=1, f=0 → $y'' + y = 0$
  - Amortiguado: a=1, b=2, c=1, f=0 → $y'' + 2y' + y = 0$

### 3. Condiciones Iniciales (Opcional)

- Activar el switch "Aplicar Condiciones Iniciales"
- Ingresar valores iniciales:
  - **Primer Orden**: y(0) = valor
  - **Segundo Orden**: y(0) = valor, y'(0) = valor

### 4. Resolver

-- Clickear botón "RESOLVER"

- La solución aparecer en el área de resultados

### 5. Resultado

La solución muestra:

- ✅ Tipo de ecuación
- 📐 Solución general/particular
- 📊 Raíces de ecuación característica (segundo orden)
- 📋 Pasos de la solución

## 📦 Distribución y Empaquetamiento

### Crear Ejecutable Standalone con Flet Pack

#### Paso 1: Instalar Flet Pack

```bash
pip install flet-pack
```

#### Paso 2: Crear Ejecutable (Windows)

```bash
flet pack main.py --product-name "Differential Solver" --org-name "EDOs"
```

**Opciones útiles:**

- `--icon` especificar ícono personalizado
- `--hidden-import` para importaciones ocultas
- `--onefile` crear un único archivo ejecutable

#### Paso 3: Resultado

Se generará:

- **Windows**: `dist/main.exe`
- **macOS**: `dist/main.app`
- **Linux**: ejecutable en `dist/main`

#### Distribución:

Los ejecutables pueden distribuirse directamente sin requerir Python instalado.

### Alternativa: Usar PyInstaller

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon=icon.ico main.py
```

## 🧪 Ejemplos Prácticos

### Ejemplo 1: EDO de Primer Orden Homogénea

**Ecuación**: $y' + 2y = 0$

**Entrada**: `y' + 2*y = 0`

**Solución esperada**: $y(x) = C_1 e^{-2x}$

---

### Ejemplo 2: EDO de Primer Orden No Homogénea

**Ecuación**: $y' + 2y = x$

**Entrada**: `y' + 2*y = x`

**Solución esperada**: $y(x) = C_1 e^{-2x} + \frac{x}{2} - \frac{1}{4}$

**Con CI**: $y(0) = 1$

**Solución particular**: $y(x) = \frac{5}{4}e^{-2x} + \frac{x}{2} - \frac{1}{4}$

---

### Ejemplo 3: EDO de Segundo Orden (Oscilador)

**Ecuación**: $y'' + y = 0$

**Entrada**:

- a = 1
- b = 0
- c = 1
- f = 0

**Solución esperada**: $y(x) = C_1\cos(x) + C_2\sin(x)$

**Con CI**: $y(0) = 1$, $y'(0) = 0$

**Solución particular**: $y(x) = \cos(x)$

---

### Ejemplo 4: EDO de Segundo Orden (Amortiguada)

**Ecuación**: $y'' + 2y' + y = 0$

**Entrada**:

- a = 1
- b = 2
- c = 1
- f = 0

**Ecuación característica**: $r^2 + 2r + 1 = 0$

**Raíces**: $r = -1$ (doble)

**Solución esperada**: $y(x) = (C_1 + C_2 x)e^{-x}$

## 🛠️ Estructura Modular del Código

### `solvers.py`

Módulo de resolución matemática:

- `EDOSolver`: Clase principal para resolver EDOs
- `resolver_edo_primer_orden()`: Resuelve EDOs de primer orden
- `resolver_edo_segundo_orden()`: Resuelve EDOs de segundo orden
- `aplicar_condiciones_iniciales()`: Calcula soluciones particulares

### `ui.py`

Interfaz gráfica:

- `InterfazPrincipal`: Clase principal de la UI
- `_crear_entrada_primer_orden()`: UI para primer orden
- `_crear_entrada_segundo_orden()`: UI para segundo orden
- `_resolver()`: Maneja la lógica de resolución

### `utils.py`

Utilidades:

- `Validador`: Valida entradas del usuario
- `Formateador`: Formatea salidas
- `ConversorEcuaciones`: Convierte formatos (LaTeX ↔ SymPy)
- `Configuracion`: Gestiona colores y configuración UI

## 🐛 Solución de Problemas

### Error: "ModuleNotFoundError: No module named 'flet'"

**Solución**: Instalar dependencias

```bash
pip install -r requirements.txt
```

### Error: "No module named 'sympy'"

**Solución**: Asegurar que el entorno virtual está activado

```bash
pip install sympy
```

### La ventana no se abre

**En Windows**: Verificar que no hay otro puerto bloqueado

```bash
# Cambiar puerto en main.py si es necesario
flet.app(target=main, port=8550)
```

### Error de ecuación inválida

- Verificar formato de entrada
- Usar `*` para multiplicación explícita
- No dejar espacios en operaciones

## 📚 Referencias Matemáticas

### EDOs de Primer Orden

**Forma general**: $\frac{dy}{dx} + P(x)y = Q(x)$

**Método de solución**: Factor integrante $\mu(x) = e^{\int P(x)dx}$

### EDOs de Segundo Orden Lineal Homogénea

**Forma general**: $ay'' + by' + cy = 0$

**Ecuación característica**: $ar^2 + br + c = 0$

**Casos según discriminante**:

- $\Delta > 0$: Raíces reales distintas → $y = C_1 e^{r_1 x} + C_2 e^{r_2 x}$
- $\Delta = 0$: Raíz real doble → $y = (C_1 + C_2 x)e^{r x}$
- $\Delta < 0$: Raíces complejas → $y = e^{\alpha x}(C_1\cos(\beta x) + C_2\sin(\beta x))$

## 📝 Notas de Desarrollo

- Código completamente comentado y modularizado
- Sigue PEP 8 de estándares Python
- Compatible con Python 3.8+
- UI responsiva y escalable

## 🤝 Contribuciones

Para mejoras o reportar bugs, contacte al equipo de desarrollo.

## 📄 Licencia

Proyecto académico - Estructura de Datos, Tercer Nivel

---

**Versión**: 0.2  
**Última actualización**: Noviembre 2025  
**Estado**: ✅ Producción
