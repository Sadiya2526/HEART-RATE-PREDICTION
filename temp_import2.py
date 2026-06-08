import importlib, sys
sys.path.insert(0, r'C:\Users\sksum\OneDrive\Desktop\DA\HEART RATE PREDICTION')
import importlib.util
importlib.invalidate_caches()
try:
    import processing.filter as pf
    print('module', pf.__file__)
    print('has bandpass_filter', hasattr(pf, 'bandpass_filter'))
    print('dir has bandpass_filter', 'bandpass_filter' in dir(pf))
    if hasattr(pf, 'bandpass_filter'):
        print(pf.bandpass_filter)
except Exception as e:
    import traceback; traceback.print_exc()
try:
    import processing.blink_detector as bd
    print('blink_detector', bd.__file__, hasattr(bd,'calculate_ear'))
except Exception as e:
    import traceback; traceback.print_exc()