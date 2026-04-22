"""
Módulo de Utilidades para la aplicación de EDOs
Proporciona funciones auxiliares y validaciones.
"""

import re
from typing import Tuple, Dict, Any, Optional
import sympy as sp


class Validador:
    """Clase para validar entradas de ecuaciones diferenciales."""
    
    @staticmethod
    def validar_ecuacion_primo_orden(ecuacion: str) -> Tuple[bool, str]:
        """
        Valida el formato de una ecuación de primer orden.
        
        Args:
            ecuacion: String de la ecuación
            
        Returns:
            Tuple (es_válido, mensaje)
        """
        if not ecuacion or not isinstance(ecuacion, str):
            return False, "La ecuación debe ser un string no vacío"
        
        # Verificar que contenga y' o dy/dx
        if "y'" not in ecuacion and "dy/dx" not in ecuacion:
            return False, "La ecuación debe contener y' o dy/dx"

        # Normalizar notación: primero proteger derivadas y luego convertir 'y' aislada en 'y(x)'
        ecu_norm = ecuacion
        # Tokens temporales para evitar conflictos al reemplazar
        ecu_norm = ecu_norm.replace("y''", "__Y2__")
        ecu_norm = ecu_norm.replace("y'", "__Y1__")

        # Reemplazar ocurrencias aisladas de y por y(x)
        ecu_norm = re.sub(r"\by\b", "y(x)", ecu_norm)

        # Restaurar derivadas en notación sympy
        ecu_norm = ecu_norm.replace("__Y2__", "Derivative(y(x), (x, 2))")
        ecu_norm = ecu_norm.replace("__Y1__", "Derivative(y(x), x)")

        # Intentar evaluar con sympy para validar la expresión
        try:
            x = sp.symbols('x')
            local_vars = {
                'x': x,
                'sin': sp.sin,
                'cos': sp.cos,
                'tan': sp.tan,
                'exp': sp.exp,
                'log': sp.log,
                'sqrt': sp.sqrt,
                'asin': sp.asin,
                'acos': sp.acos,
                'atan': sp.atan,
                'Derivative': sp.Derivative,
            }

            # Requerir presencia de '=' para formar una ecuación
            if '=' not in ecu_norm:
                return False, "La ecuación debe contener el símbolo '='"

            left, right = ecu_norm.split('=', 1)
            # Intentar convertir ambos lados
            sp.sympify(left, locals=local_vars)
            sp.sympify(right, locals=local_vars)
        except Exception as e:
            return False, f"No se pudo interpretar la ecuación: {e}"

        return True, "Ecuación válida"
    
    @staticmethod
    def validar_coeficientes_segundo_orden(a: str, b: str, c: str, f: str = '0') -> Tuple[bool, str]:
        """
        Valida los coeficientes de una ecuación de segundo orden.
        
        Args:
            a: Coeficiente de y''
            b: Coeficiente de y'
            c: Coeficiente de y
            f: Función del lado derecho
            
        Returns:
            Tuple (es_válido, mensaje)
        """
        for coef, nombre in [(a, 'a'), (b, 'b'), (c, 'c'), (f, 'f(x)')]:
            if not coef:
                return False, f"El coeficiente {nombre} no puede estar vacío"
            
            try:
                sp.sympify(coef)
            except Exception:
                return False, f"El coeficiente {nombre} tiene formato inválido: {coef}"
        
        # Verificar que a ≠ 0
        try:
            a_val = float(sp.sympify(a))
            if a_val == 0:
                return False, "El coeficiente 'a' (de y'') no puede ser cero"
        except Exception:
            pass
        
        return True, "Coeficientes válidos"
    
    @staticmethod
    def validar_condiciones_iniciales(condiciones: Dict[str, Any]) -> Tuple[bool, str]:
        """
        Valida las condiciones iniciales.
        
        Args:
            condiciones: Dict con las condiciones
            
        Returns:
            Tuple (es_válido, mensaje)
        """
        if not isinstance(condiciones, dict):
            return False, "Las condiciones deben ser un diccionario"
        
        if not condiciones:
            return True, "Sin condiciones iniciales (solución general)"
        
        for key, valor in condiciones.items():
            if key not in ['y0', 'y_prime0']:
                return False, f"Condición inicial inválida: {key}"
            
            try:
                float(valor)
            except Exception:
                return False, f"El valor de {key} debe ser numérico: {valor}"
        
        return True, "Condiciones iniciales válidas"


class Formateador:
    """Clase para formatear y presentar resultados."""
    
    @staticmethod
    def formatear_solucion(resultado: Dict[str, Any]) -> str:
        """
        Formatea el resultado para mostrar en la UI.
        
        Args:
            resultado: Dict con el resultado del solver
            
        Returns:
            String formateado
        """
        if not resultado['exito']:
            return f"ERROR: {resultado['error']}"

        texto = "SOLUCIÓN ENCONTRADA\n"
        texto += "=" * 50 + "\n"
        texto += f"Tipo: {resultado['tipo']}\n"
        texto += f"Metodo: {resultado['metodo']}\n\n"

        texto += "SOLUCIÓN:\n"
        texto += resultado['solucion'] + "\n\n"

        if resultado.get('raices'):
            texto += "RAICES:\n"
            for i, raiz in enumerate(resultado['raices'], 1):
                texto += f"  r{i} = {raiz}\n"
            texto += "\n"

        if resultado.get('pasos'):
            texto += "PASOS:\n"
            for i, paso in enumerate(resultado['pasos'], 1):
                texto += f"  {i}. {paso}\n"

        # Sección didáctica: pasos detallados si existen
        if resultado.get('pasos_detallados'):
            texto += "\nPASOS DETALLADOS (didáctico):\n"
            for i, paso in enumerate(resultado['pasos_detallados'], 1):
                texto += f"  {i}. {paso}\n"

        return texto
    
    @staticmethod
    def formatear_error(error: str) -> str:
        """
        Formatea un mensaje de error.
        
        Args:
            error: Mensaje de error
            
        Returns:
            String formateado
        """
        return f"ERROR: {error}"

    @staticmethod
    def formatear_tutorial(resultado: Dict[str, Any], ecuacion_input: str) -> str:
        """
        Genera una salida didáctica en formato LaTeX siguiendo las instrucciones del tutor.

        Args:
            resultado: dict devuelto por el solver
            ecuacion_input: string con la ecuación tal como la ingresó el usuario

        Returns:
            Texto concatenado siguiendo el formato requerido (LaTeX inline/block)
        """
        # Cabecera con la ecuación
        out = "## 🎯 Ecuación Diferencial\n"
        out += f"${ecuacion_input}$\n"
        out += "***\n"

        # Clasificación
        tipo = resultado.get('tipo', 'Desconocido')
        metodo = resultado.get('metodo', '')
        out += "## 🔍 Clasificación y Método\n"
        # Mapear tipos a descripciones más académicas
        if 'Primer Orden' in tipo:
            out += "Esta es una **Ecuación Diferencial Lineal de Primer Orden**, de la forma $y' + P(x)\\,y = Q(x)$.\n"
            # intentar extraer P y Q de pasos_detallados si existen
            P = ''
            Q = ''
            pasos_det = resultado.get('pasos_detallados') or []
            for p in pasos_det:
                if 'Identificar p(x)' in p:
                    # extraer expresión entre '='
                    try:
                        P = p.split('=')[1].strip()
                    except Exception:
                        P = ''
                if 'μ(x)·Q(x)' in p or 'μ·Q(x)' in p:
                    # no extraemos Q fácil; dejar vacío
                    pass
            if P:
                out += f"* $P(x) = {P}$\n"
            if Q:
                out += f"* $Q(x) = {Q}$\n"
            out += f"El método a aplicar es el del **Factor Integrante**.\n"
        elif 'Segundo Orden' in tipo:
            out += "Esta es una **Ecuación Diferencial Lineal de Segundo Orden con coeficientes constantes**, de la forma $a y'' + b y' + c y = f(x)$.\n"
            out += f"El método a aplicar es: **{metodo}**.\n"
        else:
            out += f"Clasificación: {tipo}. Método sugerido: {metodo}.\n"

        out += "***\n"

        # Procedimiento paso a paso
        out += "## 🪜 Procedimiento Paso a Paso\n"
        pasos = resultado.get('pasos_detallados') or resultado.get('pasos') or []
        if pasos:
            # Convertir cada paso en un bloque numerado; si el paso contiene expresiones, envolver en $$
            for i, paso in enumerate(pasos, 1):
                # si el paso contiene caracteres típicos de expresiones, los ponemos en display math
                sanitized = paso.replace('\n', ' ')
                # intentar detectar por ':' o '=' la presencia de fórmula
                if any(sym in sanitized for sym in ['=', 'exp', 'mu', '\\', '^', '*', '·', 'e^{', 'e^']):
                    out += f"### Paso {i}: {sanitized}\n"
                    # envolver posibles fragmentos matemáticos entre $$ si hay '='
                    if '=' in sanitized:
                        parts = sanitized.split('=')
                        left = parts[0].strip()
                        right = '='.join(parts[1:]).strip()
                        out += f"$$ {left} = {right} $$\n\n"
                    else:
                        out += f"$$ {sanitized} $$\n\n"
                else:
                    out += f"### Paso {i}: {sanitized}\n\n"
        else:
            out += "No se generaron pasos detallados para esta EDO.\n"

        out += "***\n"
        out += "## ✅ Solución General\n"
        solucion = resultado.get('solucion') or resultado.get('solucion_particular') or ''
        # envolver la solución en delimitadores LaTeX
        out += f"La solución general de la EDO es:\n$$ {solucion} $$\n"

        return out


class ConversorEcuaciones:
    """Clase para convertir formatos de ecuaciones."""
    
    @staticmethod
    def latex_a_sympy(ecuacion_latex: str) -> str:
        """
        Convierte notación LaTeX a SymPy.
        
        Args:
            ecuacion_latex: Ecuación en LaTeX
            
        Returns:
            Ecuación en formato SymPy
        """
        ecuacion = ecuacion_latex
        ecuacion = ecuacion.replace('\\frac{', '(')
        ecuacion = ecuacion.replace('}}{', ')/(')
        ecuacion = ecuacion.replace('}', ')')
        ecuacion = ecuacion.replace('\\cdot', '*')
        ecuacion = ecuacion.replace('\\sin', 'sin')
        ecuacion = ecuacion.replace('\\cos', 'cos')
        ecuacion = ecuacion.replace('\\exp', 'exp')
        ecuacion = ecuacion.replace('^', '**')
        
        return ecuacion
    
    @staticmethod
    def sympy_a_latex(expresion_sympy: str) -> str:
        """
        Convierte expresión SymPy a LaTeX.
        
        Args:
            expresion_sympy: Expresión en SymPy
            
        Returns:
            Expresión en formato LaTeX
        """
        try:
            expr = sp.sympify(expresion_sympy)
            return sp.latex(expr)
        except Exception:
            return expresion_sympy


class Configuracion:
    """Clase para manejar la configuración de la aplicación."""
    
    # Configuración de colores
    COLORES = {
        'primario': '#1E88E5',      # Azul
        'secundario': '#43A047',    # Verde
        'error': '#E53935',         # Rojo
        'advertencia': '#FB8C00',   # Naranja
        'fondo': '#F5F5F5',         # Gris claro
        'superficie': '#FFFFFF',    # Blanco
        'texto': '#212121',         # Gris oscuro
    }
    
    # Configuración de la UI
    UI = {
        'ancho_pantalla': 500,
        'alto_pantalla': 800,
        'padding': 20,
        'espaciado': 10,
        'radio_boton': 10,
    }
    
    # Ejemplos predefinidos
    EJEMPLOS = {
        'primer_orden_homogenea': {
            'nombre': 'y\' + 2y = 0',
            'descripcion': 'EDO lineal de primer orden homogénea',
            'ecuacion': 'y\' + 2*y = 0'
        },
        'primer_orden_no_homogenea': {
            'nombre': 'y\' + 2y = x',
            'descripcion': 'EDO lineal de primer orden no homogénea',
            'ecuacion': 'y\' + 2*y = x'
        },
        'segundo_orden_simple': {
            'nombre': 'y\'\' + y = 0',
            'descripcion': 'EDO de segundo orden oscilador armónico',
            'a': '1',
            'b': '0',
            'c': '1',
            'f': '0'
        },
        'segundo_orden_amortiguada': {
            'nombre': 'y\'\' + 2y\' + y = 0',
            'descripcion': 'EDO de segundo orden críticamente amortiguada',
            'a': '1',
            'b': '2',
            'c': '1',
            'f': '0'
        },
    }
