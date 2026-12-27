"""Exact ordinary tests on (ab-m-2a+4,m,2^(a-2)).

At full height the source loses two determinant columns, leaving a binary
multiplicity. For the difference use both orientations of the earlier
two-column-tail formula. Small tests use full Newton extraction as well.
"""
from pathlib import Path
from runpy import run_path
from functools import cache

assert __debug__
root=Path(__file__).resolve().parents[1]
rows=run_path(str(root/'two-column-tails'/'rows.py'))
pleth=run_path(str(root/'linear-output'/'characters.py'))['pleth']
expand=rows['first_differences']


def source(a,b,m):
    assert 2*m+2*(a-2)<=a*b
    # (1-q) Gaussian(a,b-2) at m-2
    return expand([(a,b-2)],[],[],m-2)[-1]


def difference(a,b,m,name):
    total=terms=0
    for k,r,x,y in rows[name](a,b,a-2,a-2):
        if k<=m:
            total+=expand(r,x,y,m-k)[-1]
            terms+=1
    return total,terms


@cache
def check(a,b,m,small=False):
    S=source(a,b,m)
    D,t=difference(a,b,m,'original')
    D2,u=difference(a,b,m,'reflected')
    assert D==D2 and min(D,S)>=0
    T=S+D
    if small:
        lam=(a*b-m-2*(a-2),m)+(2,)*(a-2)
        assert S==pleth(a,b,lam,0) and T==pleth(b,a,lam,0)
    return S,T,(t,u)


def main():
    tests=0
    for a in range(4,9):
        for b in range(a+1,a+4):
            for m in range(a+1,min((a*b-2*a+4)//2,3*a)+1):
                check(a,b,m,True)
                tests+=1
    print('checks against full-label Newton recursion',tests)
    for a,g,m in [(256,1,257),(576,2,2*576+3),(1296,3,3*1296+31),
                  (2304,4,2*2304+8)]:
        h=a
        c=a//4
        d=m+2*(a-2)
        P=min(h-1,(m-2)//(c-1))
        assert 64*P<=a and 144*g*g<=a and m>=a+g
        S0=T0=source(a,a,m)
        print('a',a,'height',h,'m',m,'P',P,'area',d,
              'area test',256*d<=a*a,'square',S0)
        for i in range(a+1,a+g+1):
            S,T,nums=check(a,i,m)
            C,K=S-S0,T-T0
            assert 0<C and 5*K>=6*C
            print(' b',i,'terms',nums,'S',S,'T',T,'C',C,'K',K)
            S0,T0=S,T

if __name__=='__main__':
    main()
