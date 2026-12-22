"""Check digests and reproduce all four logs with assertions enabled."""
from pathlib import Path
from hashlib import sha256
import sys
import subprocess
if not __debug__:
    raise RuntimeError('Enable Python assertions')
base=Path(__file__).resolve().parent
for line in (base/'SHA256SUMS').read_text().splitlines():
    checksum,filename=line.split()
    assert sha256((base/filename).read_bytes()).hexdigest()==checksum,filename
for stem in ('ranks','average','omega','interpolate'):
    output=subprocess.check_output([sys.executable,'-B',stem+'.py'],cwd=base)
    assert output==(base/(stem+'.txt')).read_bytes(),stem
    print('reproduced',stem,flush=True)
