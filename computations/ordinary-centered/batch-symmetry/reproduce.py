"""Check the manifest and replay the recorded tests."""
from pathlib import Path
from hashlib import sha256
import subprocess
import sys

if not __debug__:
    sys.exit('Assertions must be enabled.')

root=Path(__file__).resolve().parent
rows=(root/'SHA256SUMS').read_text().splitlines()
for row in rows:
    h,rel=row.split('  ')
    assert sha256((root.parent/rel).read_bytes()).hexdigest()==h,rel
print('Verified',len(rows),'files',flush=True)
tests=['batch_check','projection_check','tableau_check','rectangle_check','marker_check']
for test in tests:
    out=subprocess.check_output([sys.executable,'-B',test+'.py'],cwd=root)
    assert out==(root/(test+'.txt')).read_bytes(),(test,out)
    print(out.decode(),end='',flush=True)
if '--height' in sys.argv and '--inherited' not in sys.argv:
    for folder in ['growing-height','quadratic-scale','polynomial-height','short-suffix','mixed-deletions','binary-absorption']:
        subprocess.run([sys.executable,'-B','reproduce.py'],cwd=root.parent/folder,check=True)
if '--inherited' in sys.argv:
    subprocess.run([sys.executable,'-B','reproduce.py','--inherited']+
                   (['--numeric'] if '--numeric' in sys.argv else []),
                   cwd=root.parent/'binary-absorption',check=True)

