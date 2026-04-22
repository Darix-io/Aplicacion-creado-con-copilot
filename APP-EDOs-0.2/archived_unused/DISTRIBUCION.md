# 📦 GUIA DE DISTRIBUCION - APP-EDOs v0.2

## Opciones de Distribucion

### 1️⃣ DISTRIBUCION COMO CODIGO FUENTE

**Publico objetivo**: Desarrolladores, usuarios avanzados

**Ventajas:**

- [OK] Facil de mantener y actualizar
- [OK] Facil de personalizar
- [OK] Transparencia total

**Desventajas:**

- [FAIL] Requiere Python instalado
- [FAIL] Requiere instalar dependencias

**Pasos:**

```bash
# 1. Limpiar archivos innecesarios
rm -r __pycache__ venv .venv .git

# 2. Crear archivo comprimido
# Incluir:
# - main.py
# - ui.py
# - solvers.py
# - utils.py
# - test_app.py
# - requirements.txt
# - README.md
# - INSTRUCCIONES.md

# Nombre: APP-EDOs-v0.2-source.zip
```

**Instrucciones para usuario:**

```
1. Descargar y descomprimir APP-EDOs-v0.2-source.zip
2. Abrir terminal en la carpeta
3. Ejecutar: python -m venv venv
4. Activar: venv\Scripts\Activate.ps1 (Windows)
5. Instalar: pip install -r requirements.txt
6. Ejecutar: python main.py
```

---

### 2️⃣ DISTRIBUCION COMO EJECUTABLE (Windows)

**Publico objetivo**: Usuarios finales (Recomendado)

**Ventajas:**

- [OK] No requiere Python
- [OK] Uso inmediato
- [OK] Profesional

**Desventajas:**

- [FAIL] Archivo mas grande
- [FAIL] Mas tiempo de setup inicial

#### Opcion A: Flet Pack (Mas facil)

```powershell
# 1. Instalar flet-pack
pip install flet-pack

# 2. Crear ejecutable
flet pack main.py ^
  --product-name "Differential Equations Solver" ^
  --org-name "EDOs" ^
  --version 0.2.0

# 3. Resultado: dist/main.exe
# Tamano aproximado: 100-150 MB
```

**Distribucion:**

- Copiar `dist/main.exe`
- Crear carpeta: `APP-EDOs-v0.2-Windows`
- Incluir: `main.exe` + `README.md`
- Comprimir como `APP-EDOs-v0.2-Windows.zip`

#### Opcion B: PyInstaller (Mas control)

```powershell
# 1. Instalar PyInstaller
pip install pyinstaller

# 2. Crear ejecutable
pyinstaller ^
  --onefile ^
  --windowed ^
  --name "DifferentialSolver" ^
  --icon app_icon.ico ^
  --add-data "README.md:." ^
  main.py

# 3. Resultado: dist/DifferentialSolver.exe
```

---

### 3️⃣ DISTRIBUCION COMO INSTALADOR (Windows)

**Publico objetivo**: Usuarios corporativos

**Herramientas necesarias**: InnoSetup

#### Paso 1: Crear ejecutable con PyInstaller

```powershell
pyinstaller --onefile --windowed --name "DifferentialSolver" main.py
```

#### Paso 2: Descargar InnoSetup

Desde: https://jrsoftware.org/isdl.php

#### Paso 3: Crear script .iss

Archivo: `installer.iss`

```ini
[Setup]
AppName=Differential Equations Solver
AppVersion=0.2.0
AppPublisher=Estructura de Datos - Nivel 3
AppPublisherURL=https://example.com
DefaultDirName={pf}\DifferentialSolver
DefaultGroupName=Differential Solver
OutputDir=.\output
OutputBaseFilename=DifferentialSolver-Setup-0.2.0

[Files]
Source: "dist\DifferentialSolver.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "requirements.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Differential Equations Solver"; Filename: "{app}\DifferentialSolver.exe"
Name: "{group}\Desinstalar"; Filename: "{uninstallexe}"
Name: "{commondesktop}\Differential Equations Solver"; Filename: "{app}\DifferentialSolver.exe"

[Run]
Filename: "{app}\DifferentialSolver.exe"; Description: "Ejecutar Differential Solver"; Flags: nowait postinstall skipifsilent
```

#### Paso 4: Compilar instalador

```
1. Abrir InnoSetup Compiler
2. File > Open > installer.iss
3. Build > Compile
4. Resultado: output/DifferentialSolver-Setup-0.2.0.exe
```

---

## 🐍 DISTRIBUCION PARA DIFERENTES PLATAFORMAS

### Windows

**Opcion A - Ejecutable Standalone:**

```powershell
flet pack main.py --product-name "Differential Solver"
# Resultado: dist/main.exe (~120 MB)
```

**Opcion B - Instalador MSI (Avanzado):**

```powershell
pip install cx_Freeze
cxfreeze main.py --target-dir dist
# Crear MSI con WiX Toolset
```

### macOS

**Crear aplicacion .app:**

```bash
pip install py2app

# Crear setup.py para py2app
python setup.py py2app
# Resultado: dist/DifferentialSolver.app
```

**Crear DMG para distribucion:**

```bash
# Herramienta: create-dmg
# Resultado: DifferentialSolver-0.2.0.dmg
```

### Linux

**Crear AppImage:**

```bash
pip install appimage

flet pack main.py --product-name "Differential Solver"
# Resultado: dist/main.AppImage
```

**Crear paquete .deb (Debian/Ubuntu):**

```bash
# Crear estructura de directorio
mkdir -p debian/DEBIAN
# Editar control file
# Usar dpkg-deb para crear paquete
```

---

## [CHART] COMPARATIVA DE METODOS

| Metodo               | Tamano  | Facilidad | Usuarios Finales | Instalable |
| -------------------- | ------- | --------- | ---------------- | ---------- |
| Codigo Fuente        | ~100 KB | ⭐⭐⭐    | Developers       | [FAIL]         |
| Flet Pack (.exe)     | ~120 MB | ⭐⭐⭐⭐  | Todos            | [OK]         |
| PyInstaller (.exe)   | ~100 MB | ⭐⭐      | Todos            | [OK]         |
| Instalador MSI       | ~100 MB | ⭐        | Corporativo      | [OK][OK]       |
| Instalador InnoSetup | ~100 MB | ⭐⭐      | Corporativo      | [OK][OK]       |

---

## [LIST] CHECKLIST PRE-DISTRIBUCION

### Antes de publicar:

- [ ] [OK] Todas las pruebas pasan (`python test_app.py`)
- [ ] [OK] Codigo comentado y documentado
- [ ] [OK] README.md actualizado
- [ ] [OK] INSTRUCCIONES.md completo
- [ ] [OK] requirements.txt con versiones correctas
- [ ] [OK] Sin archivos temporales (`__pycache__`, `.pyc`)
- [ ] [OK] Sin claves API o datos sensibles
- [ ] [OK] Versionado en CHANGELOG
- [ ] [OK] Licencia incluida
- [ ] [OK] Ejecutable probado en maquina limpia

---

## [ROCKET] PASOS FINALES DE DISTRIBUCION

### 1. Versionar el Codigo

```bash
git tag -a v0.2.0 -m "Release v0.2.0"
git push origin v0.2.0
```

### 2. Crear Release Notes

**Archivo: CHANGELOG.md**

```markdown
# Changelog

## [0.2.0] - 2025-11-13

### Agregado

- Interfaz completa en Flet
- Soporte para EDOs de primer orden
- Soporte para EDOs de segundo orden
- Aplicacion de condiciones iniciales
- Ejemplos precargados

### Mejorado

- Interfaz responsiva
- Validacion robusta de entradas

### Arreglado

- [Lista de bugs arreglados]
```

### 3. Publicar en Repositorio

```bash
# Subir a GitHub
git add .
git commit -m "Release v0.2.0"
git push origin main

# Crear Release en GitHub
# Incluir ejecutable descargable
```

### 4. Documentar en Web (Opcional)

Crear pagina web con:

- Descripcion de la aplicacion
- Capturas de pantalla
- Descarga de instalador
- Documentacion

---

## [DISK] ARCHIVOS PARA DISTRIBUIR

### Para Usuarios Finales (Recomendado):

```
APP-EDOs-v0.2-Windows/
 DifferentialSolver.exe    (ejecutable principal)
 README.md                  (instrucciones de uso)
 CHANGELOG.md               (cambios)
```

### Para Desarrolladores:

```
APP-EDOs-v0.2-source/
 main.py
 ui.py
 solvers.py
 utils.py
 test_app.py
 requirements.txt
 README.md
 INSTRUCCIONES.md
 DISTRIBUCION.md
 LICENSE
```

---

## 🔐 SEGURIDAD EN DISTRIBUCION

**Importante:**

- [ ] No incluir claves API
- [ ] No incluir datos personales
- [ ] Firmar ejecutables (para corporativos)
- [ ] Usar HTTPS para descargas
- [ ] Verificar integridad con checksums

**Checksum del ejecutable:**

```powershell
# Generar
(Get-FileHash "DifferentialSolver.exe").Hash

# Verificar
(Get-FileHash "DifferentialSolver.exe").Hash -eq "EXPECTED_HASH"
```

---

**Version**: 0.2.0  
**Ultima actualizacion**: Noviembre 2025
