from solvers import EDOSolver

solver = EDOSolver()


def test_primer_orden_simple():
    res = solver.resolver_edo_primer_orden("y' + 2*y = x")
    assert res['exito'] is True
    assert 'Eq(y(x)' in res['solucion'] or 'exp' in res['solucion']


def test_segundo_orden_simple():
    res = solver.resolver_edo_segundo_orden('1','2','1','0')
    assert res['exito'] is True
    assert 'Eq(y(x)' in res['solucion']


def test_aplicar_condiciones_primer_orden():
    res = solver.resolver_edo_primer_orden("y' + 2*y = x")
    assert res['exito'] is True
    cc = solver.aplicar_condiciones_iniciales(res.get('solucion_obj', res['solucion']), {'y0':1}, orden=1)
    assert cc['exito'] is True
    assert cc['solucion_particular'] is not None
