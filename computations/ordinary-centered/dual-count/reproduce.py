"""Verify the supplied sources and regenerate each saved computation."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

base=Path(__file__).resolve().parent
if __name__=='__main__':
    assert __debug__
    for line in (base/'SHA256SUMS').read_text().splitlines():
        expected,name=line.split('  ',1)
        assert sha256((base/name).read_bytes()).hexdigest()==expected,name
    print('archive hashes verified',flush=True)
    for name in ('slices','rectangle','near','small','stable'):
        run=subprocess.run([sys.executable,'-B',name+'.py'],cwd=base,
                           check=True,stdout=subprocess.PIPE)
        assert run.stdout==(base/(name+'.txt')).read_bytes(),name
        print(name,'matched',flush=True)

