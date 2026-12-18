"""Test the extractions in Radii.md and the single-degree comparison."""
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import direct,perms,monomials,weight
from fractions import Fraction as Q
from math import factorial as fact
from functools import cache
assert __debug__


def parts(r,k):
    for u in monomials(k,r):
        if tuple(sorted(u,reverse=True))==u:
            yield u


@cache
def shifts(w,s):
    table={}
    for u,g in perms(w):
        for v,h in perms(s):
            table[u,v]=g*h
    for i,j in product(range(w),range(s)):
        for (u,v),mult in list(table.items()):
            if mult:
                p=u[:i]+(u[i]+1,)+u[i+1:]
                q=v[:j]+(v[j]-1,)+v[j+1:]
                table[p,q]=table.get((p,q),0)-mult
    return [(u,v,m) for (u,v),m in table.items() if m]


def doubled(n,d,a,b):
    out=0
    for u,v,mult in shifts(len(a),len(b)):
        x=tuple(p+q for p,q in zip(a+b,u+v))
        if min(x)>=0:
            out+=mult*weight(n,d,tuple(sorted(x,reverse=True)))
    return out


def labels():
    shapes=cuts=ties=positive=0
    for n in (3,4,5,6):
        for d in (2,3,4,5):
            if d*n>24: continue
            for r in range(2,min(n,5)+1):
                for lam in parts(r,n*d):
                    if not lam[-1]: continue
                    z=direct(n,d,lam)
                    shapes+=1
                    for w in range(1,r):
                        assert doubled(n,d,lam[:w],lam[w:])==z
                        cuts+=1
                        ties+=int(lam[w-1]==lam[w])
                        positive+=int(z>0)
    print('Split alternants:',shapes,'labels,',cuts,'cuts,',ties,'through ties,',positive,'positive cuts')


def factors():
    trials=0
    for r in range(1,6):
        for d in range(1,8):
            for den in [1,2,5]:
                for l in range(1,5):
                    u=[Q(den+i,den+1)**l for i in range(r)]
                    def h(k):
                        a=[Q(1)]+[Q(0)]*k
                        for x in u:
                            for j in range(1,k+1):
                                a[j]+=x*a[j-1]
                        return a[-1]
                    s=Q()
                    for a in monomials(d,r):
                        m=Q(1)
                        for i,v in enumerate(a):
                            m*=u[i]**v
                        s+=m*sum((v+1)*u[i] for i,v in enumerate(a))
                    assert s==(d+1)*h(d+1)<=max(u)*(d+r)*h(d)
                    trials+=1
    print('Distinguished-unit identities and degree bounds:',trials)


if __name__=='__main__':
    labels()
    factors()

