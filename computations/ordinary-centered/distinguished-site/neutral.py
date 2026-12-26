"""Check the even, equal-list projection step directly and at large widths."""
from pathlib import Path
from runpy import run_path
base=Path(__file__).resolve().parents[1]
mon=run_path(str(base/'split-quadratic'/'monomials.py'))
diagonal=mon['diag']


def torus(a):
    cnt=equal=0
    for N in range(5,a+1):
        for cols in mon['profiles'](a,N):
            val=diagonal(cols,a)
            assert val>=0
            assert (val==0)==(max(x+y for x,y in cols)>a),(cols,val)
            cnt+=1
            if all(x==y for x,y in cols):equal+=1
    print('a',a,'direct word tests',cnt,'equal lists',equal)


def large():
    exact=extra=0
    for M in range(3,31):
        for N in range(256*M,256*M+25):
            a=N*M-(N*M)%2
            assert not a%2
            d=[M]*(N-1)+[a-M*(N-1)]
            i=s=0
            while s<a:
                s+=2*d[i]
                i+=1
            c=s-a
            assert c%2==0 and 0<=c<2*M and i>c
            if c: extra+=1
            else: exact+=1
            for p in range(0,c,2):
                x,y=d[p],d[p+1]
                assert 2*x*(x-1)*y*(y-1)-2*x*x*y*y<0
            assert sum(d[:i])-c==sum(d[i:])
    print('large equal lists','exact',exact,'with reductions',extra)


if __name__=='__main__':
    for a in (10,12,14,16):torus(a)
    large()
