"""Rebuild, verify independent index counts, compare with the original two products."""
import os
from pathlib import Path
from math import comb
from tempfile import TemporaryDirectory
from subprocess import run, check_output

def gaussian(n,k):
    a=[1]+[0]*(n*k)
    for j in range(1,k+1):
        for i in range(j,len(a)):a[i]+=a[i-j]
        for i in range(n*k,n+j-1,-1):a[i]-=a[i-n-j]
    assert a==a[::-1] and sum(a)==comb(n+k,k)
    return a

def product(a,b):
    # Kronecker substitution with no carries.
    size=(sum(a)*max(b)).bit_length()//8+1
    def pack(v):
        return int.from_bytes(b''.join(i.to_bytes(size,"little") for i in v),"little")
    r=(pack(a)*pack(b)).to_bytes((len(a)+len(b)-1)*size,"little")
    return [int.from_bytes(r[i:i+size],"little") for i in range(0,len(r),size)]

def original(r,u,v):
    a=product(gaussian(r+v,u),gaussian(v-1,r) if r<=v else gaussian(r,v-1))
    b=product(gaussian(r+v+1,u-1),gaussian(v,r) if r<=v else gaussian(r,v))
    shift=(v-u+1)//2
    assert len(a)-len(b)==2*shift
    for i,w in enumerate(b):a[i+shift]-=w
    assert a==a[::-1]
    return a[:(len(a)+1)//2]

def verify(report):
    triples=checks=0
    for N in range(7,501):
        for u in range(1,(N-3)//2):
            if N>150 and u>28:break
            for v in range(u+3,N-1-u,2):
                r=N-u-v
                if N>150 and u+min(r,v)>30:continue
                triples+=1
                checks+=(u*(r+v)+r*(v-1))//2+1
    assert report.splitlines()[-1].startswith(
        f"through 500 triples {triples} coefficients {checks} scalar losses ")
    samples=0
    for line in report.splitlines():
        if line.startswith("sample "):
            r,u,v,digest=map(int,line.split()[1:])
            d=0
            for a in original(r,u,v):d=(257*d+a)%(1<<64)
            assert d==digest
            samples+=1
    assert samples==20
    print(report,end="")
    print("independent samples",samples)

if __name__=="__main__":
    with TemporaryDirectory() as td:
        exe=Path(td)/"verify"
        run([os.environ.get("CXX","c++"),"-O3","-std=c++17","check.cpp","-o",str(exe)],check=True)
        verify(check_output([str(exe)],text=True))
