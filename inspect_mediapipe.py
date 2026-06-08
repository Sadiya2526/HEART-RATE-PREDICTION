import mediapipe as mp, pkgutil, inspect
print('mediapipe file', getattr(mp,'__file__', None))
print('has solutions', hasattr(mp,'solutions'))
print('attrs sample', [k for k in dir(mp) if 'sol' in k.lower() or 'face' in k.lower()][:50])
try:
    print('submodules', [m.name for m in pkgutil.iter_modules(mp.__path__)])
except Exception as e:
    print('pkgutil error', e)
