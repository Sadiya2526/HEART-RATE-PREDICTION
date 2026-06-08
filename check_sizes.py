from pathlib import Path
for p in ['main.py','cnn/efficientphys.py','processing/blink_detector.py','processing/filter.py','processing/bpm.py','detection/facemesh_detector.py']:
    q = Path(p)
    print(p, 'exists', q.exists(), 'size', q.stat().st_size)
