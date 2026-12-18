"""Replay the finite checks. Run with Python 3.10+ and assertions enabled."""
from pathlib import Path
import subprocess
import sys
from hashlib import sha256

here=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Assertions must be active")
for line in (here/'SHA256SUMS').read_text().splitlines():
    expected,name=line.split(None,1)
    if sha256((here/name).read_bytes()).hexdigest()!=expected:
        raise ValueError('checksum mismatch for '+name)
print('all recorded hashes match',flush=True)
for folder,names in [(here.parent/'double-overlap',['bounds','identities']),
                     (here,['criterion','dual','free','short','missing','pivots','transfer'])]:
    for name in names:
        output=subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=folder)
        if output!=(folder/(name+'.txt')).read_bytes():
            raise ValueError('unexpected output from '+name)
        print(name,'matches',flush=True)

