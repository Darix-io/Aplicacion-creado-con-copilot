"""
APLICACIÓN DE RESOLUCIÓN DE ECUACIONES DIFERENCIALES ORDINARIAS
=================================================================

Aplicación web completa en Python/Flet para resolver EDOs usando SymPy.

Soporta:
- EDOs lineales de primer orden
- EDOs lineales homogéneas de segundo orden (coeficientes constantes)

Autor: Estructura de Datos - Nivel 3
Versión: 0.2
"""

import logging
import flet as ft
from ui import InterfazPrincipal

# Logging básico para depuración y diagnósticos
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s'
)
logger = logging.getLogger('app')


def main(page: ft.Page):
    """
    Función principal que inicia la aplicación.
    
    Args:
        page: Página de Flet proporcionada por el framework
    """
    logger.info('Iniciando InterfazPrincipal')
    interfaz = InterfazPrincipal()
    interfaz.correr(page)


if __name__ == "__main__":
    logger.info('Lanzando aplicación Flet')
    ft.app(target=main)
