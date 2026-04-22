import sys, os, codecs
p = os.path.join(os.getcwd(), "test_exhaustivo.py")
print("Scanning", p)
try:
    with open(p, "rb") as f:
        data = f.read(1024*1024)  # read first 1 MB
except FileNotFoundError:
    print("File not found:", p)
    sys.exit(2)

if data.startswith(codecs.BOM_UTF8):
    print("BOM: UTF-8 (UTF-8 BOM) detected")

try:
    text = data.decode('utf-8')
    print("First 1MB decodes as UTF-8")
except UnicodeDecodeError as e:
    print("UTF-8 decode error:", e)
    text = data.decode('latin-1', errors='replace')

lines = text.splitlines(True)
for i, line in enumerate(lines, 1):
    nonascii = [c for c in line if ord(c) > 127]
    if nonascii:
        samples = ''.join(sorted(set(nonascii)))
        print(f"Line {i}: non-ascii chars: {samples[:200]}")

import os
try:
    size = os.path.getsize(p)
    print("File size bytes:", size)
except Exception as e:
    print("Could not get file size:", e)

print("Done.")
