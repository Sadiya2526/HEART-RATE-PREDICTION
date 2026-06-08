from pathlib import Path
p = Path('processing/filter.py')
print('exists', p.exists())
print('size', p.stat().st_size)
print('text repr', repr(p.read_text()))
print('first 200 chars:', repr(p.read_text()[:200]))
