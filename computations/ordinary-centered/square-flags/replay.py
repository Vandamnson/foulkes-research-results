"""Repeat the certificates with the current Python interpreter."""
from pathlib import Path
import subprocess
import sys
from hashlib import sha256

base=Path(__file__).resolve().parent
assert __debug__
for line in (base/'SHA256SUMS').read_text().splitlines():
    checksum,filename=line.split()
    assert sha256((base/filename).read_bytes()).hexdigest()==checksum,filename
for script,record in (('operators','operators'),('deform','deform'),
                       ('routing','routing'),('increments','increments'),('jets','detectors')):
    text=subprocess.check_output([sys.executable,'-B',script+'.py'],cwd=base)
    assert text==(base/(record+'.txt')).read_bytes(),script
    print('reproduced',record,flush=True)
