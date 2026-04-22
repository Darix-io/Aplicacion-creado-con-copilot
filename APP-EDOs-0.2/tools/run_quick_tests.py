import sys
import os

# Asegurar que el directorio raíz del proyecto esté en sys.path
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from solvers import EDOSolver

solver = EDOSolver()

print('--- Primer orden: y\' + 2*y = x')
res1 = solver.resolver_edo_primer_orden("y' + 2*y = x")
print('exito:', res1['exito'])
print('solucion:', res1.get('solucion'))
print('error:', res1.get('error'))

print('\n--- Segundo orden: a=1,b=2,c=1,f=0')
res2 = solver.resolver_edo_segundo_orden('1','2','1','0')
print('exito:', res2['exito'])
print('solucion:', res2.get('solucion'))
print('raices:', res2.get('raices'))
print('error:', res2.get('error'))

print('\n--- Aplicar CI a primer orden (y(0)=1)')
if res1['exito']:
    cc = solver.aplicar_condiciones_iniciales(res1.get('solucion_obj', res1['solucion']), {'y0':1}, orden=1)
    print('cc exito:', cc['exito'])
    print('sol_part:', cc.get('solucion_particular'))
else:
    print('No se pudo resolver primer orden para probar CI')
