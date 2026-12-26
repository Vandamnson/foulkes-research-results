"""Exact local binary coefficients and the obstruction for unadjusted lists."""
from math import comb,factorial
from itertools import product
from pathlib import Path
from runpy import run_path
base=Path(__file__).resolve().parents[1]
diag=run_path(str(base/'one-deficit'/'projection.py'))['diagonal']


def nonzero(d,h,e,g,k):
    lo=max(0,k-d,k-g)
    hi=min(h,e,k)
    if lo>hi: return False
    i=lo
    w=k-i
    term=comb(d,w)*comb(h,i)*comb(e,i)*comb(g,w)*factorial(i)*factorial(w)
    ans=term
    while i<hi:
        num=term*(k-i)*(h-i)*(e-i)
        den=(d-k+i+1)*(g-k+i+1)*(i+1)
        term,rem=divmod(-num,den)
        assert rem==0
        ans+=term
        i+=1
    return bool(ans)


def check():
    direct=run_path(str(base/'one-deficit'/'coupling.py'))['coefficient']
    cnt=zeros=pairs=0
    for d,h,e,g in product(range(13),repeat=4):
        if not min(d+h,e+g): continue
        pairs+=1
        prev=True
        for k in range(1+min(d+h,e+g,d+e,h+g)):
            b=nonzero(d,h,e,g,k)
            assert b==bool(direct(d,h,e,g,k))
            assert b or prev
            if d==h and e==g: assert b==(k%2==0)
            prev=b
            cnt+=1
            zeros+=not b
    print('pairs',pairs,'orders',cnt,'zeros',zeros)


def obstruction():
    for N in (6,7,8,9,12,15,20):
        m=N-2
        a=N*m
        d=[m]*N
        h=[1]*(N-1)+[a-m-1]
        assert sum(h)==a and d!=h and max(x+y for x,y in zip(d,h))==a-1
        assert diag(list(zip(d,h)),a)==0
        d[:4]=[m-1,m-1,m+1,m+1]
        assert sum(d)==a and diag(list(zip(d,h)),a)>0
        print('N a',N,a,'balanced zero, adjusted nonzero')


if __name__=='__main__':
    check()
    obstruction()
