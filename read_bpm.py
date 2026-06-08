from pathlib import Path
p = Path('processing/bpm.py')
print('exists', p.exists())
print('size', p.stat().st_size)
text = p.read_text()
print('len text', len(text))
print('start repr', repr(text[:200]))
