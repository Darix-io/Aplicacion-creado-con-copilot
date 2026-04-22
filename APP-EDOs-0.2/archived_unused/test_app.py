"""
Script de prueba para verificar que la aplicacion funciona correctamente.
Ejecutar: python test_app.py
"""

import sys
from solvers import EDOSolver
from utils import Validador, Formateador, Configuracion


def test_solver():
    """Prueba el solucionador de EDOs."""
    print("=" * 60)
    print("PRUEBAS DEL SOLUCIONADOR DE EDOs")
    print("=" * 60)
    
    solver = EDOSolver()
    validador = Validador()
    formateador = Formateador()
    
    # Test 1: EDO de primer orden homogenea
    print("\n[OK] TEST 1: EDO de Primer Orden Homogenea")
    print("-" * 60)
    ecuacion1 = "y' + 2*y = 0"
    print(f"Ecuacion: {ecuacion1}")
    
    valido, msg = validador.validar_ecuacion_primo_orden(ecuacion1)
    print(f"Validacion: {msg}")
    
    if valido:
        """
        Script de prueba para verificar que la aplicacion funciona correctamente.
        Ejecutar: python test_app.py
        """

        import sys
        from solvers import EDOSolver
        from utils import Validador, Formateador, Configuracion


        def test_solver():
            """Prueba el solucionador de EDOs."""
            print("=" * 60)
            print("PRUEBAS DEL SOLUCIONADOR DE EDOs")
            print("=" * 60)
    
            solver = EDOSolver()
            validador = Validador()
            formateador = Formateador()
    
            # Test 1: EDO de primer orden homogenea
            print("\nTEST 1: EDO de Primer Orden Homogenea")
            print("-" * 60)
            ecuacion1 = "y' + 2*y = 0"
            print(f"Ecuacion: {ecuacion1}")
    
            valido, msg = validador.validar_ecuacion_primo_orden(ecuacion1)
            print(f"Validacion: {msg}")
    
            if valido:
                resultado1 = solver.resolver_edo_primer_orden(ecuacion1)
                if resultado1['exito']:
                    print("OK: Solucion encontrada:")
                    print(resultado1['solucion'])
                else:
                    print(f"ERROR: {resultado1['error']}")
    
            # Test 2: EDO de primer orden no homogenea
            print("\nTEST 2: EDO de Primer Orden No Homogenea")
            print("-" * 60)
            ecuacion2 = "y' + 2*y = x"
            print(f"Ecuacion: {ecuacion2}")
    
            valido, msg = validador.validar_ecuacion_primo_orden(ecuacion2)
            print(f"Validacion: {msg}")
    
            if valido:
                resultado2 = solver.resolver_edo_primer_orden(ecuacion2)
                if resultado2['exito']:
                    print("OK: Solucion encontrada:")
                    print(resultado2['solucion'])
                else:
                    print(f"ERROR: {resultado2['error']}")
    
            # Test 3: EDO de segundo orden - Oscilador armonico
            print("\nTEST 3: EDO de Segundo Orden - Oscilador Armonico")
            print("-" * 60)
            print("Ecuacion: y'' + y = 0")
    
            valido, msg = validador.validar_coeficientes_segundo_orden("1", "0", "1", "0")
            print(f"Validacion: {msg}")
    
            if valido:
                resultado3 = solver.resolver_edo_segundo_orden("1", "0", "1", "0")
                if resultado3['exito']:
                    print("OK: Solucion encontrada:")
                    print(resultado3['solucion'])
                    print(f"Raices: {resultado3['raices']}")
                else:
                    print(f"ERROR: {resultado3['error']}")
    
            # Test 4: EDO de segundo orden - Amortiguada
            print("\nTEST 4: EDO de Segundo Orden - Criticamente Amortiguada")
            print("-" * 60)
            print("Ecuacion: y'' + 2*y' + y = 0")
    
            valido, msg = validador.validar_coeficientes_segundo_orden("1", "2", "1", "0")
            print(f"Validacion: {msg}")
    
            if valido:
                resultado4 = solver.resolver_edo_segundo_orden("1", "2", "1", "0")
                if resultado4['exito']:
                    print("OK: Solucion encontrada:")
                    print(resultado4['solucion'])
                    print(f"Raices: {resultado4['raices']}")
                else:
                    print(f"ERROR: {resultado4['error']}")
    
            # Test 5: Validacion de entrada invalida
            print("\nTEST 5: Validacion de Entrada Invalida")
            print("-" * 60)
            ecuacion_invalida = "y + 2*y = x"
            print(f"Ecuacion: {ecuacion_invalida}")
    
            valido, msg = validador.validar_ecuacion_primo_orden(ecuacion_invalida)
            print(f"Resultado: {msg}")
            print(f"Validacion correcta: {'OK' if not valido else 'ERROR'}")
    
            # Resumen
            print("\n" + "=" * 60)
            print("\nTODAS LAS PRUEBAS COMPLETADAS")
            print("=" * 60)


        def test_ui():
            """Prueba basica de la UI (sin ejecutarla)."""
            print("\nVERIFICANDO MODULO DE UI")
            print("-" * 60)
            try:
                from ui import InterfazPrincipal
                print("OK: Modulo ui.py importado correctamente")

                interfaz = InterfazPrincipal()
                print("OK: InterfazPrincipal inicializada correctamente")

                print("OK: UI lista para ejecutarse")
            except Exception as e:
                print(f"ERROR al importar UI: {e}")


        def test_configuracion():
            """Prueba la configuracion."""
            print("\nVERIFICANDO CONFIGURACION")
            print("-" * 60)
    
            config = Configuracion()
    
            print("Colores configurados:")
            for nombre, color in config.COLORES.items():
                print(f"  - {nombre}: {color}")
    
            print("\nUI configurada:")
            for setting, valor in config.UI.items():
                print(f"  - {setting}: {valor}")
    
            print("\nOK: Configuracion correcta")


        if __name__ == "__main__":
            print("\n" + "=" * 60)
            print("PRUEBAS DE LA APLICACION EDOs v0.2")
            print("=" * 60)
    
            try:
                # Ejecutar pruebas
                test_solver()
                test_configuracion()
                test_ui()
        
                print("\n" + "=" * 60)
                print("APLICACION LISTA")
                print("Ejecutar: python main.py")
                print("=" * 60 + "\n")
        
            except Exception as e:
                print(f"\nERROR DURANTE LAS PRUEBAS: {e}")
                sys.exit(1)
