"""Check archived files, then repeat exact calculations and optional numerics."""
from hashlib import sha256
from pathlib import Path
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
tests=['conditional','flux','levels','examples','partial','survival','terminal','minors','leaders','scales','median','hazard','contour']
if '--numeric' in sys.argv:
    tests+=['reflection','pairwise','projections','tilt','allocation','cubic']
for stem in tests:
    out=subprocess.check_output([sys.executable,'-B',stem+'.py'],cwd=root)
    assert out==(root/(stem+'.txt')).read_bytes(),(stem,out)
    print(out.decode(),end='',flush=True)
if '--inherited' in sys.argv:
    flags=['--numeric'] if '--numeric' in sys.argv else []
    subprocess.run([sys.executable,'-B','reproduce.py',*flags],cwd=root.parent/'balanced-flags',
                   check=True)

