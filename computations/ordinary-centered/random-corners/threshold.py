"""Check the interlacing estimates in Threshold.md with rational arithmetic."""
from pathlib import Path
from math import prod
from fractions import Fraction as Q
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-compression'))
from polynomial import pts,smaller,ordered
assert __debug__


def shifted(x):
    return tuple(a+len(x)-1-i for i,a in enumerate(x))


def residues(a,b):
    return [prod(r-y for y in b)/prod(r-z for z in a if z!=r)
            for r in a]


def pos(x):
    return max(0,x)


def run():
    parents=steps=cuts=active=tests=0
    for j in range(3,9):
        for d in range(1,min(6,25//j+1)):
            for x in pts(j*d,j*d,j):
                if x[-1]: continue
                parents+=1
                a=tuple(Q(z) for z in shifted(x))
                p=[prod(1+1/(z-y) for y in a if y!=z)/j for z in a]
                assert min(p)>=0 and sum(p)==1
                assert sum(q*z for q,z in zip(p,a))==d+j-1
                assert all(sum(p[:k])>=Q(k,j) for k in range(1,j))
                for A in a:
                    # Sharp form of the one-sided bound with L=1 and f=(x-A)_+.
                    r=sum(z>A for z in a)
                    err=sum((q-Q(1,j))*pos(z-A) for z,q in zip(a,p))
                    assert 0<=err<=Q(r*(r-1),2*j)+Q(r*(j-r),j)
                    cuts+=1
                mean=[Q(0)]*j
                for y in smaller(x,d):
                    steps+=1
                    mass=Q(ordered(y,d),ordered(x,d))
                    b=tuple(Q(z) for z in shifted(y))
                    W=residues(a,b)
                    assert min(W)>=0 and sum(W)==1
                    assert sum(q*z for q,z in zip(W,a))==d+j-1
                    mean=[t+mass*q for t,q in zip(mean,W)]
                    # Small scales stress the deterministic inequalities even outside
                    # the analytic regime F large, j >= C M.
                    F=Q(7,2)
                    s=j*F
                    u=[z/(s+z) for z in a]
                    v=[z/(s+z) for z in b]+[Q()]
                    D=[r-t for r,t in zip(u,v)]
                    U=residues(u,v[:-1])
                    weights=[q*(1-z) for q,z in zip(W,u)]
                    assert U==[t/sum(weights) for t in weights]
                    assert min(D)>=0
                    left=right=Q()
                    for e,z,q in zip(D,u,U):
                        left+=e
                        right+=z*q
                        assert left<=right
                        tests+=1
                    assert left==right
                    alpha=Q(1,4)
                    h=Q(1,100)
                    g=[2*pos(z-alpha) for z in u]
                    active+=int(any(g))
                    assert sum(t for z,t in zip(g,D) if z)<=Q(d+sum(z>0 for z in g),s)
                    B=sum(q*(h+z*(1-z)/j) for q,z in zip(g,u))
                    Z=(1+Q(2,j))*sum(q*t for q,t in zip(g,D))
                    T=sum(t*t for t in g)/4
                    child=sum(pos(z/(1-(1-z)/j)-alpha+h)**2 for z in v)
                    assert child>=T+B-Z
                assert mean==p
    print('Expected residues:',parents,'parents and',steps,'balanced steps')
    print('Localized inequalities:',cuts,'cuts and',tests,'partial trace tests')
    print('Moving tangent checks:',steps,'steps,',active,'with active terms')


if __name__=='__main__':
    run()

