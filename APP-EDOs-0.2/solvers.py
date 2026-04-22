"""
Módulo de Solvers para Ecuaciones Diferenciales Ordinarias (EDOs)
Proporciona funciones para resolver EDOs de primer y segundo orden
usando SymPy.
"""

import sympy as sp
from sympy import symbols, Function, Eq, dsolve, exp, sin, cos
from typing import Tuple, Dict, Any, Optional
import re
import logging

logger = logging.getLogger('solvers')


class EDOSolver:
    """
    Clase para resolver Ecuaciones Diferenciales Ordinarias.
    Soporta EDOs lineales de primer y segundo orden.
    """
    
    def __init__(self):
        """Inicializa el solucionador con variables simbólicas."""
        self.x = symbols('x')
        self.y = Function('y')
        self.C1, self.C2 = symbols('C1 C2')
    
    def resolver_edo_primer_orden(self, ecuacion_str: str) -> Dict[str, Any]:
        """
        Resuelve una EDO lineal de primer orden.
        
        Formato esperado: y' + P(x)*y = Q(x)
        Ejemplo: y' + 2*y = x
        
        Args:
            ecuacion_str: String de la ecuación diferencial
            
        Returns:
            Dict con la solución y información adicional
        """
        try:
            # Procesar la ecuación (ahora devuelve también P(x) y Q(x) cuando corresponde)
            processed = self._procesar_ecuacion_primer_orden(ecuacion_str)
            if isinstance(processed, tuple):
                ecuacion, P_expr, Q_expr = processed
            else:
                ecuacion = processed
                P_expr = None
                Q_expr = None

            # Resolver la EDO
            solucion = dsolve(ecuacion, self.y(self.x))

            pasos = [
                'Se identificó como EDO lineal de primer orden',
                'Se aplicó el método de factor integrante',
                f'Solución general: {solucion}'
            ]

            pasos_detallados = []
            try:
                if P_expr is not None:
                    # Factor integrante
                    integral_P = sp.integrate(P_expr, self.x)
                    mu = sp.exp(integral_P)
                    pasos_detallados.append(f"1) Identificar p(x) = {sp.simplify(P_expr)}")
                    pasos_detallados.append(f"2) Calcular factor integrante: μ(x) = exp(∫p(x)dx) = exp({sp.simplify(integral_P)}) = {sp.simplify(mu)}")
                    pasos_detallados.append("3) Multiplicar la ecuación por μ(x) y reconocer la derivada del producto:")
                    pasos_detallados.append(f"   d/dx(μ(x)·y) = μ(x)·y' + μ(x)·p(x)·y = {sp.simplify(mu*Q_expr) if Q_expr is not None else '0'}")
                    pasos_detallados.append("4) Integrar ambos lados: ∫ d/dx(μ·y) dx = ∫ μ·Q(x) dx")
                    if Q_expr is not None:
                        RHS_int = sp.integrate(mu * Q_expr, self.x)
                        pasos_detallados.append(f"   ⇒ μ(x)·y = ∫ μ·Q(x) dx = {sp.simplify(RHS_int)} + C")
                        pasos_detallados.append(f"5) Despejar y: y(x) = (1/μ(x))·({sp.simplify(RHS_int)} + C)")
                    else:
                        pasos_detallados.append("   ⇒ μ(x)·y = C")
                        pasos_detallados.append(f"5) Despejar y: y(x) = C / μ(x)")
            except Exception:
                # Si algo falla al generar pasos detallados, no detener el solver
                pasos_detallados = []

            return {
                'exito': True,
                'solucion': str(solucion),
                'solucion_obj': solucion,
                'tipo': 'Primer Orden',
                'metodo': 'dsolve de SymPy',
                'pasos': pasos,
                'pasos_detallados': pasos_detallados,
                'error': None
            }
        except Exception as e:
            logger.exception('Error resolviendo EDO de primer orden: %s', ecuacion_str)
            return {
                'exito': False,
                'solucion': None,
                'tipo': 'Primer Orden',
                'metodo': 'dsolve de SymPy',
                'pasos': [],
                'error': str(e)
            }
    
    def resolver_edo_segundo_orden(self, a: str, b: str, c: str, f_x: str = '0') -> Dict[str, Any]:
        """
        Resuelve una EDO lineal de segundo orden con coeficientes constantes.
        
        Formato: a*y'' + b*y' + c*y = f(x)
        
        Args:
            a: Coeficiente de y'' (como string)
            b: Coeficiente de y' (como string)
            c: Coeficiente de y (como string)
            f_x: Función del lado derecho f(x)
            
        Returns:
            Dict con la solución y información adicional
        """
        try:
            # Convertir a valores numéricos/simbólicos
            a_val = sp.sympify(a)
            b_val = sp.sympify(b)
            c_val = sp.sympify(c)
            f_val = sp.sympify(f_x)
            
            # Construir la EDO
            edo = Eq(a_val * self.y(self.x).diff(self.x, 2) + 
                    b_val * self.y(self.x).diff(self.x) + 
                    c_val * self.y(self.x), 
                    f_val)
            
            # Resolver
            solucion = dsolve(edo, self.y(self.x))
            
            # Extraer información de la ecuación característica
            ecuacion_caracteristica = a_val * sp.Symbol('r')**2 + b_val * sp.Symbol('r') + c_val
            raices = sp.solve(ecuacion_caracteristica, sp.Symbol('r'))
            
            pasos = [
                f'EDO: {a_val}*y\'\' + {b_val}*y\' + {c_val}*y = {f_val}',
                f'Ecuación característica: {ecuacion_caracteristica} = 0',
                f'Raíces: {raices}',
                f'Solución general: {solucion}'
            ]

            # Pasos detallados para segundo orden (más didáctico)
            pasos_detallados = []
            try:
                pasos_detallados.append(f"1) Formar la ecuación característica: {ecuacion_caracteristica} = 0")
                pasos_detallados.append(f"2) Resolver para r: raíces = {raices}")
                # Clasificar raíces
                if len(raices) == 2 and raices[0] != raices[1]:
                    pasos_detallados.append("3) Raíces distintas reales ⇒ solución general: y = C1·e^{r1 x} + C2·e^{r2 x}")
                elif len(raices) == 1 or (len(raices) >=2 and raices[0] == raices[1]):
                    pasos_detallados.append("3) Raíz doble ⇒ solución general: y = (C1 + C2·x)·e^{r x}")
                else:
                    pasos_detallados.append("3) Raíces complejas ⇒ solución general con senos y cosenos")
                pasos_detallados.append(f"4) Construir solución general y simplificar: {solucion}")
            except Exception:
                pasos_detallados = []
            
            return {
                'exito': True,
                'solucion': str(solucion),
                'solucion_obj': solucion,
                'tipo': 'Segundo Orden',
                'metodo': 'Ecuación Característica',
                'pasos': pasos,
                'raices': [str(r) for r in raices],
                'error': None
            }
        except Exception as e:
            logger.exception('Error resolviendo EDO de segundo orden: a=%s b=%s c=%s f=%s', a, b, c, f_x)
            return {
                'exito': False,
                'solucion': None,
                'tipo': 'Segundo Orden',
                'metodo': 'Ecuación Característica',
                'pasos': [],
                'raices': [],
                'error': str(e)
            }
    
    def aplicar_condiciones_iniciales(self, 
                                     solucion_str: str,
                                     condiciones: Dict[str, float],
                                     orden: int = 1) -> Dict[str, Any]:
        """
        Aplica condiciones iniciales a la solución.
        
        Args:
            solucion_str: String de la solución general
            condiciones: Dict con y(0)=valor, y'(0)=valor
            orden: Orden de la EDO (1 o 2)
            
        Returns:
            Dict con la solución particular
        """
        try:
            # Aceptar tanto objetos SymPy (Eq, Expr, dsolve result) como strings
            solucion_input = solucion_str
            solucion_expr = None

            # Si es un objeto Eq o tiene atributo rhs (resultado de dsolve), extraer la parte derecha
            if isinstance(solucion_input, sp.Equality):
                solucion_expr = solucion_input.rhs
            elif hasattr(solucion_input, 'rhs') and getattr(solucion_input, 'rhs') is not None:
                # Algunos objetos devueltos por dsolve tienen .rhs
                try:
                    solucion_expr = solucion_input.rhs
                except Exception:
                    solucion_expr = None

            # Si es string, intentar sympify con un namespace seguro
            if solucion_expr is None:
                try:
                    namespace = {
                        'x': self.x,
                        'y': self.y,
                        'sin': sp.sin,
                        'cos': sp.cos,
                        'tan': sp.tan,
                        'exp': sp.exp,
                        'log': sp.log,
                        'sqrt': sp.sqrt,
                        'C1': self.C1,
                        'C2': self.C2,
                    }

                    if isinstance(solucion_input, str):
                        s = solucion_input.strip()
                        # Si viene en formato Eq(y(x), expr)
                        if s.startswith('Eq(') and s.endswith(')'):
                            # Intentar evaluar con sympify directamente
                            eq_obj = sp.sympify(s, locals=namespace)
                            if isinstance(eq_obj, sp.Equality):
                                solucion_expr = eq_obj.rhs
                        elif '=' in s:
                            partes = s.split('=', 1)
                            solucion_expr = sp.sympify(partes[1].strip(), locals=namespace)
                        else:
                            solucion_expr = sp.sympify(s, locals=namespace)
                    else:
                        # último recurso: intentar sympify directamente
                        solucion_expr = sp.sympify(solucion_input, locals=namespace)
                except Exception as e:
                    raise ValueError(f"No se pudo parsear la solución: {e}")
            
            # Aplicar condiciones iniciales
            constantes = self._calcular_constantes(solucion_expr, condiciones, orden)
            
            if not constantes:
                return {
                    'exito': False,
                    'solucion_particular': None,
                    'constantes': {},
                    'error': 'No se pudieron calcular las constantes de integración'
                }
            
            # Reemplazar en la solución
            solucion_particular = solucion_expr.subs(constantes)
            
            return {
                'exito': True,
                'solucion_particular': str(solucion_particular),
                'constantes': {str(k): str(v) for k, v in constantes.items()},
                'error': None
            }
        except Exception as e:
            logger.exception('Error aplicando condiciones iniciales: %s', e)
            return {
                'exito': False,
                'solucion_particular': None,
                'constantes': {},
                'error': str(e)
            }
    
    def _procesar_ecuacion_primer_orden(self, ecuacion_str: str) -> Eq:
        """
        Procesa un string de ecuación para EDO de primer orden.
        
        Args:
            ecuacion_str: String con la ecuación (ej: "y' + 2*y = x")
            
        Returns:
            Eq de SymPy
        """
        try:
            # Dividir por '='
            if '=' in ecuacion_str:
                izq, der = ecuacion_str.split('=', 1)
            else:
                izq = ecuacion_str
                der = '0'

            izq = izq.strip()
            der = der.strip()

            # Caso común: y' + P(x)*y = Q(x)
            if "y'" in izq:
                # Remover el término de la derivada y conservar el resto para extraer P(x)
                left_rem = izq.replace("y'", "")
                # Reemplazar ocurrencias aisladas de y por 1 para obtener P(x)
                left_for_P = re.sub(r"\by\b", "1", left_rem)
                # Evaluar P(x) con sympy (usa x como símbolo)
                try:
                    P_expr = sp.sympify(left_for_P, locals={'x': self.x})
                except Exception:
                    P_expr = sp.sympify(0)

                # Evaluar Q(x)
                try:
                    Q_expr = sp.sympify(der, locals={'x': self.x, 'exp': sp.exp, 'sin': sp.sin, 'cos': sp.cos})
                except Exception:
                    Q_expr = sp.sympify(der)

                # Construir la ecuación en forma simbólica
                # Devolver también P(x) y Q(x) para permitir verificación explícita
                return Eq(self.y(self.x).diff(self.x) + P_expr * self.y(self.x), Q_expr), P_expr, Q_expr

            # Fallback: intentar parsear expresiones más generales
            izq_limpio = re.sub(r"\by\b", "y(x)", izq)
            der_limpio = re.sub(r"\by\b", "y(x)", der)

            namespace = {
                'x': self.x,
                'y': self.y,
                'exp': sp.exp,
                'sin': sp.sin,
                'cos': sp.cos,
                'tan': sp.tan,
                'log': sp.log,
                'sqrt': sp.sqrt,
                'Derivative': sp.Derivative,
            }

            izq_expr = sp.sympify(izq_limpio, locals=namespace)
            der_expr = sp.sympify(der_limpio, locals=namespace)

            return Eq(izq_expr, der_expr)
        except Exception as e:
            logger.exception('Error procesando ecuación primer orden: %s', ecuacion_str)
            raise ValueError(f"Error al procesar ecuación: {str(e)}")
    
    def _calcular_constantes(self, solucion: sp.Expr, 
                            condiciones: Dict[str, float], 
                            orden: int) -> Dict[sp.Symbol, sp.Basic]:
        """
        Calcula las constantes de integración usando condiciones iniciales.
        
        Args:
            solucion: Expresión de la solución general
            condiciones: Condiciones iniciales
            orden: Orden de la EDO
            
        Returns:
            Dict con los valores de las constantes
        """
        constantes = {}
        
        try:
            if orden == 1:
                # Para EDO de primer orden: usar y(0) = valor
                if 'y0' in condiciones:
                    try:
                        # Evaluar en x=0
                        solucion_en_cero = solucion.subs(self.x, 0)
                        # Resolver para C1
                        C1_val = sp.solve(Eq(solucion_en_cero, condiciones['y0']), self.C1)
                        if C1_val and len(C1_val) > 0:
                            try:
                                constantes[self.C1] = float(C1_val[0])
                            except (TypeError, ValueError):
                                constantes[self.C1] = C1_val[0]
                    except Exception as e:
                        # Fallar silenciosamente si no se puede resolver
                        pass
            
            elif orden == 2:
                # Para EDO de segundo orden: usar y(0) y y'(0)
                if 'y0' in condiciones and 'y_prime0' in condiciones:
                    try:
                        solucion_en_cero = solucion.subs(self.x, 0)
                        derivada_solucion = sp.diff(solucion, self.x)
                        derivada_en_cero = derivada_solucion.subs(self.x, 0)
                        
                        eq1 = Eq(solucion_en_cero, condiciones['y0'])
                        eq2 = Eq(derivada_en_cero, condiciones['y_prime0'])
                        
                        resultado = sp.solve([eq1, eq2], [self.C1, self.C2])
                        if resultado and len(resultado) > 0:
                            if isinstance(resultado, dict):
                                for k, v in resultado.items():
                                    try:
                                        constantes[k] = float(v)
                                    except (TypeError, ValueError):
                                        constantes[k] = v
                            elif isinstance(resultado, (list, tuple)) and len(resultado) > 0:
                                # Si devuelve tupla de valores
                                if len(resultado) >= 2:
                                    constantes[self.C1] = resultado[0]
                                    constantes[self.C2] = resultado[1]
                    except Exception as e:
                        # Fallar silenciosamente si no se puede resolver
                        pass
        except Exception as e:
            logger.exception('Error calculando constantes: %s', e)
            pass  # Si no puede calcular, devuelve vacío
        
        return constantes


def obtener_ejemplos() -> Dict[str, str]:
    """
    Proporciona ejemplos de EDOs para demostración.
    
    Returns:
        Dict con ejemplos nombrados
    """
    return {
        'primer_orden_simple': 'y\' + 2*y = 0',
        'primer_orden_no_homogenea': 'y\' + 2*y = x',
        'segundo_orden_simple': {'a': '1', 'b': '0', 'c': '1', 'f': '0'},
        'segundo_orden_amortiguada': {'a': '1', 'b': '2', 'c': '1', 'f': '0'},
    }
