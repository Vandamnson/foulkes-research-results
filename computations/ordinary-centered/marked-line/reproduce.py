"""Recalculate the recorded evidence, with assertions enabled in each child."""
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Use Python without -O.")
here=Path(__file__).resolve().parent
for name,dest in [('verify','audit'),('full','full'),('constant','constant'),('projected','projected')]:
    output=subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=here)
    if output.splitlines()!=(here/(dest+'.txt')).read_bytes().splitlines():
        raise RuntimeError('changed output for '+name)
    print('verified',name,'against',dest+'.txt',flush=True)
