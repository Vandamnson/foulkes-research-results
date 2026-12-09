"""Compile both residue checks from the byte-identified upstream header."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
from sys import argv
from tempfile import TemporaryDirectory

header = Path(argv[1]).read_bytes()
assert sha256(header).hexdigest() == '5378c9e8478382b3d469dfca3090bb2fb353c15b5662c4093e8b9e3bd2318022'
original = header.decode()
old = 'constexpr Count residue_modulus=(Count(1)<<107)-1;'
assert original.count(old) == 1
with TemporaryDirectory() as temp:
    for bits in (107, 31):
        h = Path(temp) / 'plethysm.hpp'
        h.write_text(original.replace(old,old.replace('107',str(bits))))
        run(['clang++','-std=c++17','-O3','-mcpu=native','-I'+str(h.parent),
             'raw_verify.cpp','-o','raw'+str(bits)],check=True)
