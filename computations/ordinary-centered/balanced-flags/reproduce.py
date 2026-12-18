"""Re-run exact checks, optionally also the numerical tests."""
from pathlib import Path
import hashlib
import subprocess
import sys

assert __debug__
root=Path(__file__).resolve().parent
files=(root/'SHA256SUMS').read_text().splitlines()
for row in files:
    h,f=row.split('  ')
    assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
print('Files verified',len(files),flush=True)
for test in ['check','blocks']+(['flow_check','modified'] if '--numeric' in sys.argv else []):
    text=subprocess.check_output([sys.executable,'-B',test+'.py'],cwd=root)
    assert text==(root/(test+'.txt')).read_bytes()
    print(text.decode(),end='',flush=True)

