import processing.filter as pf
import inspect
print('file', pf.__file__)
print('names', [n for n in dir(pf) if not n.startswith('__')])
print('has bandpass_filter', hasattr(pf, 'bandpass_filter'))
try:
    print('source:\n', inspect.getsource(pf))
except Exception as e:
    print('inspect failed', e)
