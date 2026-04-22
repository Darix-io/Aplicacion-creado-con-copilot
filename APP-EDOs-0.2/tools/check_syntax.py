import py_compile
import glob
import sys

paths = glob.glob('*.py') + glob.glob('tools/*.py')
errors = 0
for p in paths:
    try:
        py_compile.compile(p, doraise=True)
        print('OK', p)
    except Exception as e:
        print('ERROR', p, '-', e)
        errors += 1

if errors:
    print('\nSyntax check completed with errors:', errors)
    sys.exit(1)
else:
    print('\nAll files compiled successfully')
