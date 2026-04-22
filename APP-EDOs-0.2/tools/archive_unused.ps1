# PowerShell script para mover archivos no usados a archived_unused (PowerShell)
# Ejecutar desde la raíz del proyecto: .\tools\archive_unused.ps1

$root = Get-Location
$archive = Join-Path $root 'archived_unused'
if (-not (Test-Path $archive)) { New-Item -ItemType Directory -Path $archive | Out-Null }

$files = @(
    'test_app.py',
    'test_avanzado.py',
    'test_exhaustivo.py',
    'test_exhaustivo_output.txt',
    'test_output.txt',
    'VERIFICACION.py',
    'AUDITORIA_CORRECCIONES.py',
    'INICIO_RAPIDO.py',
    'DISTRIBUCION.md',
    'ESTRUCTURA_FINAL.md',
    'INSTRUCCIONES.md',
    'RESUMEN_EJECUTIVO.md',
    'CHANGELOG.md',
    'tools\check_non_ascii.py'
)

foreach ($f in $files) {
    $src = Join-Path $root $f
    if (Test-Path $src) {
        try {
            Move-Item -LiteralPath $src -Destination $archive -Force
            Write-Host "Moved: $f"
        } catch {
            Write-Warning "Failed to move $f : $_"
        }
    } else {
        Write-Host "Not found: $f"
    }
}

# Remove __pycache__ if present
$pycache = Join-Path $root '__pycache__'
if (Test-Path $pycache) { Remove-Item -Recurse -Force $pycache; Write-Host '__pycache__ removed' }

Write-Host 'Archiving complete. Verify archived_unused folder.'