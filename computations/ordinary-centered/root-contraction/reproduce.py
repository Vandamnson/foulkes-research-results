"""Verify hashes and rerun the calculations with the bundled prior dependencies."""
from pathlib import Path
from hashlib import sha256
from subprocess import check_output
from sys import executable


base=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
for line in (base/"SHA256SUMS").read_text().splitlines():
    h,name=line.split(None,1)
    if sha256((base/name).read_bytes()).hexdigest()!=h:
        raise ValueError("bad hash for "+name)
print("hashes match",flush=True)
for name in ("../super-characters/four","../super-characters/three","../super-characters/adjacent","../super-characters/shifted","../super-characters/one_two",
             "exchange","involution","placement","width_three","split","checks","probe","parity","width_four"):
    actual=check_output([executable,"-B",name+".py"],cwd=base)
    if actual!=(base/(name+".txt")).read_bytes():
        raise ValueError("output mismatch in "+name)
    print(name,"matches",flush=True)
