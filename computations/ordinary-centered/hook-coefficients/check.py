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

def original(t,x,y):
    a=product(gaussian(y+t+1,x),gaussian(t+1,y-1))
    b=product(gaussian(x+t+1,y),gaussian(t+1,x-1))
    assert len(a)==len(b)
    for i,v in enumerate(b):a[i]-=v
    assert a[:x]==[0]*x and a==a[::-1]
    return a[x:(len(a)+1)//2]

def verify(report):
    triples=checks=0
    for x in range(3,200):
        for y in range(x+1,397-x,2):
            for t in range(3,400-x-y):
                D=x*y+y-x-1+t*(x+y-1)
                triples+=1
                checks+=D//2+1
    assert report.splitlines()[-1].startswith(
        f"through 400 triples {triples} coefficients {checks} ties ")
    samples=losses=0
    for line in report.splitlines():
        if line.startswith("sample "):
            t,x,y,digest=map(int,line.split()[1:])
            d=0
            for a in original(t,x,y):d=(257*d+a)%(1<<64)
            assert d==digest
            samples+=1
        if line.startswith("loss "):
            assert line=="loss 4 5 6 0"
            losses+=1
    assert samples==15 and losses==1
    c=original(4,5,6)
    assert c[-1]-c[-2]==-1 and c[-2]-c[-3]==73
    print(report,end="")
    print("independent samples",samples,"exception at weights 0, 2:",-1,73)

if __name__=="__main__":
    with TemporaryDirectory() as td:
        exe=Path(td)/"verify"
        run([os.environ.get("CXX","c++"),"-O3","-std=c++17","check.cpp","-o",str(exe)],check=True)
        verify(check_output([str(exe)],text=True))
