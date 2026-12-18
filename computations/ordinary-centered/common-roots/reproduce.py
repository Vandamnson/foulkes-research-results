"""Run in a fresh extraction with Python 3.10 or newer. Standard library only."""
from pathlib import Path
from hashlib import sha256
from subprocess import check_output
from sys import executable

base=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
for line in (base/'SHA256SUMS').read_text().splitlines():
    h,name=line.split(None,1)
    if h!=sha256((base/name).read_bytes()).hexdigest():
        raise ValueError('bad hash for '+name)
print('hashes match',flush=True)
for name in ('slots','odd','weights','small','mixed','euler','compare'):
    actual=check_output([executable,'-B',name+'.py'],cwd=base)
    if actual!=(base/(name+'.txt')).read_bytes():
        raise ValueError('output mismatch in '+name)
    print(name,'matches',flush=True)

