"""Sample the first unclassified partial detection kernel on two letters."""
from tempfile import TemporaryDirectory
from argparse import ArgumentParser
import ctypes as ct
from pathlib import Path
import subprocess
import sys
parent=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(parent/'next-derivative'))
from detect import P,Eliminate,high_profiles,ideal,orbit,distribute,Z

def make_native(tmp):
    so=Path(tmp)/'reduce.so'
    subprocess.run(['c++','-std=c++17','-O3','-shared','-fPIC',str(parent/'next-derivative'/'reduction.cpp'),'-o',str(so)],check=True)
    lib=ct.CDLL(str(so))
    lib.new_basis.restype=None
    ptr=ct.POINTER(ct.c_int)
    lib.insert_row.argtypes=(ct.c_int,ptr,ptr)
    class Matrix:
        def __init__(self):
            self.n=0
            lib.new_basis()
        def add(self,row):
            n=len(row)
            vec=ct.c_int*n
            ok=lib.insert_row(n,vec(*row),vec(*(x%P for x in row.values())))
            if ok<0:raise ValueError('Too many columns')
            self.n+=ok
    return Matrix

def check(Matrix,p,y):
    L=2*p-2
    r=p-2
    labels=sorted((a,(b,h)) for b in range(1,p+1) for h in range(b+1)
                  for a in high_profiles(r,L-b,y-h))
    lookup={v:i for i,v in enumerate(labels)}
    A=Matrix()
    def add(row):
        A.add({lookup[t]:x for t,x in row.items() if x})
    def rank():
        return len(A.rows) if Matrix is Eliminate else A.n
    for row in ideal(r,L,y):add(row)
    d=rank()
    for shape in high_profiles(p,L,y):add(orbit(shape))
    expected=sum(Z(p,(L-i,i) if i else (L,)) for i in range(y+1))
    actual=rank()-d
    print(p,y,len(labels),d,expected,actual,expected-actual,flush=True)
    distribute.cache_clear()

if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--python',action='store_true')
    print('p y columns ideal Z gain loss')
    with TemporaryDirectory() as tmp:
        Matrix=Eliminate if parser.parse_args().python else make_native(tmp)
        for p in range(6,11):
            for y in range(2,p):check(Matrix,p,y)
