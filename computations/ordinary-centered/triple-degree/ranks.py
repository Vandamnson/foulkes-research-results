"""Check the derivative and symmetric-square predictions at L=3a."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from argparse import ArgumentParser
import ctypes as ct
import subprocess

parent=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(parent/'cap-separation'))
import steps
import two_donors as two

def run():
    print('prime',two.P)
    print('map n excess y columns source kernel rank',flush=True)
    for n in range(9,13):
        for y in (n,n+(n-3)//2):two.check(n,n-3,y,False)
    for n,y in [(9,2),(9,3),(9,4),(10,2),(10,3),(11,2),(9,9)]:
        two.check(n,n-3,y,True)

def native(directory):
    # Same sparse elimination as the extended check in the previous package.
    so=Path(directory)/'reduce.so'
    src=parent/'next-derivative'/'reduction.cpp'
    subprocess.run(['c++','-O3','-std=c++17','-shared','-fPIC',str(src),'-o',str(so)],check=True)
    lib=ct.CDLL(str(so))
    lib.new_basis.restype=None
    ptr=ct.POINTER(ct.c_int)
    lib.insert_row.argtypes=(ct.c_int,ptr,ptr)
    class Basis:
        def __init__(self):
            lib.new_basis()
            self.rows=[]
        def add(self,row):
            n=len(row)
            vec=ct.c_int*n
            result=lib.insert_row(n,vec(*row.keys()),vec(*row.values()))
            if result<0:raise ValueError('Column outside the supported range')
            if result:self.rows.append(None)
            return result
    two.Eliminate=Basis
    run()

if __name__=='__main__':
    args=ArgumentParser()
    args.add_argument('--python',action='store_true')
    if args.parse_args().python:run()
    else:
        with TemporaryDirectory() as d:native(d)
