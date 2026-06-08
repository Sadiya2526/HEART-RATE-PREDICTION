import importlib, traceback
importlib.invalidate_caches()
try:
    import processing.bpm as bpm
    print('file', bpm.__file__)
    print('names', [n for n in dir(bpm) if not n.startswith('__')])
    print('has calculate_bpm', hasattr(bpm, 'calculate_bpm'))
except Exception as e:
    traceback.print_exc()
