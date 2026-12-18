"""Check the local review manifest and compare all stored outputs."""
from pathlib import Path
from hashlib import sha256
from subprocess import check_output
from sys import executable

here=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError('Use Python without -O')
for line in (here/'SHA256SUMS').read_text().splitlines():
    digest,name=line.split(None,1)
    if sha256((here/name).read_bytes()).hexdigest()!=digest:
        raise ValueError('hash mismatch '+name)
print('hashes match',flush=True)
for script in ('operators','zeros','partition_shift','tail_profile','hooks','collapse','moments','dense','proportional','bridge','coefficients'):
    output=check_output([executable,'-B',script+'.py'],cwd=here)
    if output!=(here/(script+'.txt')).read_bytes():
        raise ValueError('output mismatch '+script)
    print(script,'matches',flush=True)

