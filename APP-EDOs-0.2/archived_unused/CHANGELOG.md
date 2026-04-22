# Changelog

Todos los cambios notables en este proyecto seran documentados en este archivo.

El formato esta basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [0.2.0] - 2025-11-13

### ✨ Agregado

- [OK] Interfaz grafica completa en Flet
- [OK] Soporte para EDOs lineales de primer orden
- [OK] Soporte para EDOs lineales homogeneas de segundo orden
- [OK] Metodo de resolucion usando SymPy
- [OK] Aplicacion automatica de condiciones iniciales
- [OK] Validacion robusta de entrada de usuario
- [OK] Ejemplos precargados para demostracion
- [OK] Documentacion completa (README, INSTRUCCIONES)
- [OK] Guia de distribucion (flet pack, PyInstaller, etc)
- [OK] Script de pruebas (test_app.py)
- [OK] Soporte para calculo de raices de ecuacion caracteristica
- [OK] Visualizacion formateada de soluciones

### 🎨 Cambios en la UI

- Diseno moderno con tema Material Design
- Colores personalizables
- Layout responsivo
- Botones de carga de ejemplos
- Toggle para condiciones iniciales
- Area de scroll para resultados largos

### 🏗️ Arquitectura

- Codigo modularizado en 4 modulos principales:
  - `main.py`: Punto de entrada
  - `ui.py`: Interfaz grafica
  - `solvers.py`: Motor de resolucion
  - `utils.py`: Utilidades y configuracion
- Comentarios exhaustivos en todo el codigo
- Tipado de funciones (type hints)

### [BOOKS] Documentacion

- README.md con guia completa
- INSTRUCCIONES.md con pasos detallados
- DISTRIBUCION.md con opciones de empaquetamiento
- Docstrings en todas las clases y metodos
- Ejemplos matematicos con LaTeX

### 🧪 Pruebas

- Script test_app.py con 5 casos de prueba
- Validacion de entrada de usuario
- Casos de prueba para primer y segundo orden

---

## [0.1.0] - 2025-11-01

### ✨ Inicial

- Prototipo conceptual
- Especificacion de requisitos
- Diseno de arquitectura

---

## Notas de Version Futura

### [0.3.0] - Planeado

- [ ] Soporte para EDOs de orden superior (3º, 4º, etc)
- [ ] Metodo numerico (Runge-Kutta)
- [ ] Graficar soluciones con matplotlib
- [ ] Exportar soluciones a PDF
- [ ] Soporte multi-idioma
- [ ] Tema oscuro
- [ ] Base de datos de ecuaciones guardadas

### [0.4.0] - Planeado

- [ ] API REST para resolver EDOs
- [ ] Version web (FastAPI + React)
- [ ] Importar ecuaciones desde archivos
- [ ] Resolucion por pasos interactiva

---

## Politica de Cambios

Este proyecto sigue [Semantic Versioning](https://semver.org/lang/es/):

- **MAJOR** (0.x.0): Cambios incompatibles
- **MINOR** (0.0.x): Nuevas caracteristicas compatibles
- **PATCH** (0.0.x): Arreglos de bugs

---

## Como Contribuir

1. Fork del proyecto
2. Crear rama de feature (`git checkout -b feature/AmazingFeature`)
3. Commit cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir Pull Request

---

## Licencia

Proyecto academico - Estructura de Datos, Tercer Nivel

---

**Ultima actualizacion**: Noviembre 2025
