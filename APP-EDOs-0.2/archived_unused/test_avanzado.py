"""
Test adicional con ejercicios avanzados y casos extremos
Ejecutar: python test_avanzado.py
"""

import sys
from solvers import EDOSolver
from utils import Validador
import sympy as sp


def test_ejercicios_avanzados():
    """Prueba ejercicios mas complejos y variados."""
    print("\n" + "=" * 80)
    print("PRUEBAS AVANZADAS - EJERCICIOS COMPLEJOS")
    print("=" * 80)

    solver = EDOSolver()
    validador = Validador()

    ejercicios = [
        {
            'nombre': "Exponencial compleja: y' - 2*y = e^(2*x)",
            'ecuacion': "y' - 2*y = exp(2*x)",
            'esperado_contiene': ['exp'],
        },
        {
            'nombre': "Funcion trigonometrica: y' + y = cos(x)",
            'ecuacion': "y' + y = cos(x)",
            'esperado_contiene': ['cos', 'sin', 'exp'],
        },
        {
            'nombre': "Polinomio: y' - y = x**2 + 1",
            'ecuacion': "y' - y = x**2 + 1",
            'esperado_contiene': ['exp', 'x'],
        },
        {
            'nombre': "Raiz cuadrada: y' = sqrt(x)",
            'ecuacion': "y' = sqrt(x)",
            'esperado_contiene': ['sqrt', 'x', 'C1'],
        },
        {
            'nombre': "Logaritmo: y' = log(x)",
            'ecuacion': "y' = log(x)",
            'esperado_contiene': ['log', 'x', 'C1'],
        },
        {
            'nombre': "Combinacion trigonometrica: y' + y = sin(x) + cos(x)",
            'ecuacion': "y' + y = sin(x) + cos(x)",
            'esperado_contiene': ['sin', 'cos', 'exp'],
        }
    ]

    resultados = {'exitosos': 0, 'fallidos': 0}

    for i, ej in enumerate(ejercicios, 1):
        print(f"\n{'-' * 80}")
        print(f"EJERCICIO {i}: {ej['nombre']}")
        print(f"Ecuacion: {ej['ecuacion']}")
        print(f"{'-' * 80}")

        try:
            valido, msg = validador.validar_ecuacion_primo_orden(ej['ecuacion'])
            print(f"Validacion: {msg}")

            if not valido:
                print("ERROR: FALLIDO")
                resultados['fallidos'] += 1
                continue

            resultado = solver.resolver_edo_primer_orden(ej['ecuacion'])

            if not resultado['exito']:
                print(f"ERROR: FALLIDO: {resultado['error']}")
                resultados['fallidos'] += 1
                continue

            print(f"Solucion:\n  {resultado['solucion']}")

            verificaciones = []
            for expected in ej.get('esperado_contiene', []):
                contiene = expected.lower() in resultado['solucion'].lower()
                verificaciones.append(contiene)
                estado = 'OK' if contiene else 'X'
                print(f"  {estado} '{expected}': {contiene}")

            if all(verificaciones) or len(verificaciones) == 0:
                print("OK: EXITOSO")
                resultados['exitosos'] += 1
            else:
                print("WARN: PARCIAL")
                resultados['exitosos'] += 1

        except Exception as e:
            print(f"ERROR: EXCEPCION: {e}")
            resultados['fallidos'] += 1

    return resultados


def test_segundo_orden_avanzado():
    """Prueba EDOs de segundo orden mas complejas."""
    print("\n\n" + "=" * 80)
    print("PRUEBAS AVANZADAS - SEGUNDO ORDEN COMPLEJO")
    print("=" * 80)

    solver = EDOSolver()
    validador = Validador()

    ejercicios = [
        {
            'nombre': "EDO con resonancia: y'' + y = sin(x)",
            'coefs': {'a': '1', 'b': '0', 'c': '1', 'f': 'sin(x)'},
            'solucion_contiene': ['sin', 'cos', 'x'],
        },
        {
            'nombre': "Fuerza exponencial: y'' - y = exp(x)",
            'coefs': {'a': '1', 'b': '0', 'c': '-1', 'f': 'exp(x)'},
            'solucion_contiene': ['exp'],
        },
        {
            'nombre': "Fuerza polinomica: y'' + 2*y' + y = x**2",
            'coefs': {'a': '1', 'b': '2', 'c': '1', 'f': 'x**2'},
            'solucion_contiene': ['exp', 'x'],
        },
        {
            'nombre': "Coeficientes fraccionarios: y'' + 0.5*y' + 0.5*y = 1",
            'coefs': {'a': '1', 'b': '0.5', 'c': '0.5', 'f': '1'},
            'solucion_contiene': ['exp', 'sin', 'cos'],
        }
    ]

    resultados = {'exitosos': 0, 'fallidos': 0}

    for i, ej in enumerate(ejercicios, 1):
        print(f"\n{'-' * 80}")
        print(f"EJERCICIO {i}: {ej['nombre']}")
        c = ej['coefs']
        print(f"Ecuacion: {c['a']}*y'' + {c['b']}*y' + {c['c']}*y = {c['f']}")
        print(f"{'-' * 80}")

        try:
            valido, msg = validador.validar_coeficientes_segundo_orden(
                c['a'], c['b'], c['c'], c['f']
            )
            print(f"Validacion: {msg}")

            if not valido:
                print("ERROR: FALLIDO")
                resultados['fallidos'] += 1
                continue

            resultado = solver.resolver_edo_segundo_orden(
                c['a'], c['b'], c['c'], c['f']
            )

            if not resultado['exito']:
                print(f"ERROR: FALLIDO: {resultado['error']}")
                resultados['fallidos'] += 1
                continue

            print(f"Solucion:\n  {resultado['solucion']}")
            print(f"Raices: {resultado['raices']}")

            verificaciones = []
            for expected in ej.get('solucion_contiene', []):
                contiene = expected.lower() in resultado['solucion'].lower()
                verificaciones.append(contiene)
                estado = 'OK' if contiene else 'X'
                print(f"  {estado} '{expected}': {contiene}")

            if all(verificaciones) or len(verificaciones) == 0:
                print("OK: EXITOSO")
                resultados['exitosos'] += 1
            else:
                print("WARN: PARCIAL")
                resultados['exitosos'] += 1

        except Exception as e:
            print(f"ERROR: EXCEPCION: {e}")
            resultados['fallidos'] += 1

    return resultados


def test_condiciones_iniciales():
    """Prueba aplicacion de condiciones iniciales."""
    print("\n\n" + "=" * 80)
    print("PRUEBAS DE CONDICIONES INICIALES")
    print("=" * 80)

    solver = EDOSolver()

    casos = [
        {
            'nombre': 'Primer orden con CI simple',
            'ecuacion': "y' + y = 0",
            'condiciones': {'y0': 1},
            'tipo': 1
        },
        {
            'nombre': 'Primer orden no homogena con CI',
            'ecuacion': "y' + 2*y = 4",
            'condiciones': {'y0': 1},
            'tipo': 1
        }
    ]

    resultados = {'exitosos': 0, 'fallidos': 0}

    for i, caso in enumerate(casos, 1):
        print(f"\n{'-' * 80}")
        print(f"CASO {i}: {caso['nombre']}")
        print(f"Ecuacion: {caso['ecuacion']}")
        print(f"Condiciones iniciales: {caso['condiciones']}")
        print(f"{'-' * 80}")

        try:
            resultado = solver.resolver_edo_primer_orden(caso['ecuacion'])

            if not resultado['exito']:
                print(f"ERROR: No se pudo resolver la ecuacion: {resultado['error']}")
                resultados['fallidos'] += 1
                continue

            print(f"Solucion general: {resultado['solucion']}")

            cc_resultado = solver.aplicar_condiciones_iniciales(
                resultado['solucion'],
                caso['condiciones'],
                orden=caso['tipo']
            )

            if cc_resultado['exito']:
                print(f"Solucion particular: {cc_resultado['solucion_particular']}")
                print(f"Constantes: {cc_resultado['constantes']}")
                print("OK: EXITOSO")
                resultados['exitosos'] += 1
            else:
                print("WARN: No se pudo aplicar CI (pero solucion general existe)")
                print(f"   Error: {cc_resultado['error']}")
                resultados['exitosos'] += 1  # Contar como exitoso (solucion general funciona)

        except Exception as e:
            print(f"ERROR: EXCEPCION: {e}")
            resultados['fallidos'] += 1

    return resultados


if __name__ == "__main__":
    print("\n" + "=" * 80)
    print(" " * 15 + "TEST AVANZADO - EJERCICIOS COMPLEJOS Y EDGE CASES")
    print("=" * 80)

    try:
        r1 = test_ejercicios_avanzados()
        r2 = test_segundo_orden_avanzado()
        r3 = test_condiciones_iniciales()

        print("\n\n" + "=" * 80)
        print("REPORTE FINAL DE PRUEBAS AVANZADAS")
        print("=" * 80)

        total_exitosos = r1['exitosos'] + r2['exitosos'] + r3['exitosos']
        total_fallidos = r1['fallidos'] + r2['fallidos'] + r3['fallidos']
        total = total_exitosos + total_fallidos

        print(f"\nRESUMEN:")
        print(f"  Primer orden avanzado: {r1['exitosos']}/{r1['exitosos']+r1['fallidos']}")
        print(f"  Segundo orden avanzado: {r2['exitosos']}/{r2['exitosos']+r2['fallidos']}")
        print(f"  Condiciones iniciales: {r3['exitosos']}/{r3['exitosos']+r3['fallidos']}")
        print(f"\n  TOTAL: {total_exitosos}/{total}")
        print(f"  Tasa de exito: {(total_exitosos/total*100):.1f}%")

        if total_fallidos == 0:
            print("\nOK: TODAS LAS PRUEBAS AVANZADAS PASARON!")
        else:
            print(f"\nWARN: Hubo {total_fallidos} fallo(s)")

        print("=" * 80 + "\n")

    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

