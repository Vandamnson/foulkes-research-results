"""Optional extension of the orbit computation. Run with --python to omit C++."""
import ctypes as ct
from argparse import ArgumentParser
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import full_ideal

def run():
    print('prime',full_ideal.P)
    print('p y ambient centered ideal higher expected-at-N gain-at-N witness')
    for p in (6,7,8):
        for y in (p-2,p-1):full_ideal.check(p,y)

def accelerated(folder):
    src=Path(__file__).resolve().with_name('reduction.cpp')
    so=Path(folder)/'reduction.so'
    subprocess.run(['c++','-std=c++17','-O3','-shared','-fPIC',str(src),'-o',str(so)],check=True)
    lib=ct.CDLL(str(so))
    lib.new_basis.restype=None
    ints=ct.POINTER(ct.c_int)
    lib.insert_row.argtypes=(ct.c_int,ints,ints)
    class Eliminate:
        def __init__(self):
            lib.new_basis()
            self.rows=[]
        def add(self,row):
            n=len(row)
            vec=ct.c_int*n
            result=lib.insert_row(n,vec(*row),vec(*(x%full_ideal.P for x in row.values())))
            if result<0:raise ValueError('Column outside the tested range')
            if result:self.rows.append(None)
            return result
    previous=full_ideal.Eliminate
    try:
        full_ideal.Eliminate=Eliminate
        run()
    finally:
        full_ideal.Eliminate=previous

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--python',action='store_true')
    if parser.parse_args().python:run()
    else:
        with TemporaryDirectory() as folder:accelerated(folder)
