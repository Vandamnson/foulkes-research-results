"""Run the previous case's standalone character verifier at inner degree sixteen."""
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from controls import upper

p = Path(__file__).resolve().parent.parent / 'ordinary-1015' / 'full' / 'character_audit.cpp'
source = p.read_text()
for old,new in [('max_exponent = 160','max_exponent = 170'),('limit = 15','limit = 16'),
                ('d > 15','d > 16'),('j > 15','j > 16')]:
    assert source.count(old) == 1
    source = source.replace(old,new)

with TemporaryDirectory() as tmp:
    path = Path(tmp) / 'character.cpp'
    exe = Path(tmp) / 'verify'
    path.write_text(source)
    run(['clang++','-O3','-mcpu=native','-std=c++17',str(path),'-o',str(exe)],check=True)
    for j in range(1,10):
        width=next(w for w in (1,2,4,8,16) if 8*w>=upper(j,16).bit_length()+5)
        run([exe,f'tables/h{j}-h16.bin','16',str(j),str(width)],check=True)
