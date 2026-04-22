#!/usr/bin/env python3
"""
Script para limpiar caracteres no-ASCII (emojis, box-drawing) en archivos
Uso: python clean_archived_nonascii.py
"""

import os
import re
from pathlib import Path

def clean_nonascii_file(filepath):
    """Reemplaza caracteres no-ASCII con equivalentes ASCII seguros."""
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return False
    
    original_content = content
    
    # Reemplazos específicos de emojis y símbolos
    replacements = {
        '✓': '[OK]',
        '✅': '[OK]',
        '❌': '[FAIL]',
        '❓': '[?]',
        '📌': '[*]',
        '🚀': '[ROCKET]',
        '🗑️': '[TRASH]',
        '🎯': '[TARGET]',
        '⚙️': '[GEAR]',
        '📊': '[CHART]',
        '🔧': '[TOOL]',
        '📋': '[LIST]',
        '💾': '[DISK]',
        '📚': '[BOOKS]',
        '🐛': '[BUG]',
        '📁': '[FOLDER]',
        '📄': '[FILE]',
        '🖥️': '[DESKTOP]',
        '📱': '[MOBILE]',
        '🌐': '[WEB]',
        'ú': 'u',  # Acentos comunes
        'á': 'a',
        'é': 'e',
        'í': 'i',
        'ó': 'o',
        'Ú': 'U',
        'Á': 'A',
        'É': 'E',
        'Í': 'I',
        'Ó': 'O',
        'ñ': 'n',
        'Ñ': 'N',
    }
    
    for old, new in replacements.items():
        content = content.replace(old, new)
    
    # Remover box-drawing characters (mantener como espacios)
    content = re.sub(r'[┌┐└┘├┤┬┴─│═║╔╗╚╝╠╣╦╩]', '', content)
    
    # Si cambió, guardar
    if content != original_content:
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Cleaned: {filepath}")
            return True
        except Exception as e:
            print(f"Error writing {filepath}: {e}")
            return False
    else:
        print(f"No changes: {filepath}")
        return False

def main():
    """Limpia archivos non-ASCII en archived_unused."""
    base_path = Path('archived_unused')
    if not base_path.exists():
        print(f"Folder {base_path} not found.")
        return
    
    # Extensiones a procesar
    extensions = ['.py', '.md', '.txt']
    
    count = 0
    for ext in extensions:
        for file in base_path.glob(f'*{ext}'):
            if clean_nonascii_file(file):
                count += 1
    
    print(f"\nCleaning complete. {count} files modified.")

if __name__ == '__main__':
    main()
