"""Compare logarithmic Taylor moments computed by two exact methods."""
from itertools import permutations,product
from functools import cache
from math import comb,factorial as fact,prod
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'rectangular-labels'))
from cycle import part
assert __debug__


def mul(f,g):
    h=Counter()
    for i,a in f.items():
        for j,b in g.items():
            h[i+j]+=a*b
    return h


def add(f,g,sign=1):
    for v,x in g.items(): f[v]+=sign*x


@cache
def laurent(shape,P,T):
    # Jacobi-Trudi evaluated at signed alphabets of powers of a variable.
    h=[Counter({0:1})]+[Counter() for _ in range(sum(shape))]
    for y in P:
        for j in range(1,len(h)): add(h[j],mul(h[j-1],{y:1}))
    for b in T:
        for j in reversed(range(1,len(h))): add(h[j],mul(h[j-1],{b:1}),-1)
    val=Counter()
    for p in permutations(range(len(shape))):
        ii=[u-i+p[i] for i,u in enumerate(shape)]
        if any(i<0 or i>=len(h) for i in ii): continue
        z={0:1}
        for i in ii: z=mul(z,h[i])
        add(val,z,(-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:]))
    return {k:t for k,t in val.items() if t}


@cache
def contents(shape,n):
    if not n: return Counter({():1}) if not shape else Counter()
    q=Counter()
    for u in product(*(range(v,z+1) for v,z in zip(shape[1:]+(0,),shape))):
        for c,t in contents(tuple(i for i in u if i),n-1).items():
            q[c+(sum(shape)-sum(u),)]+=t
    return q


def moments(shape,M,T,mu,end):
    F=M+len(T)
    out=[0]*(end+1)
    # L has mass 2 at 1 and -1 at 2. Its mean is zero.
    for j in range(F+1):
        P=(1,)*(F-j)+(2,)*j
        coeff=comb(F,j)*2**(F-j)*(-1)**j
        for k,c in laurent(shape,P,T).items():
            z=k-mu*(sum(P)-sum(T))
            for h in range(end+1): out[h]+=coeff*c*z**h
    return out


@cache
def assignment(js,M,T):
    # Symmetrized distinct choices. Negative assignments can collide.
    F=M+len(T)
    result=0
    for choices in product(range(len(T)+1),repeat=len(js)):
        k=choices.count(0)
        val=prod(F-i for i in range(k))
        for i,p in enumerate(choices):
            val*=2-2**js[i] if not p else -T[p-1]**js[i]
        val*=prod(fact(choices.count(t)) for t in range(1,len(T)+1))
        result+=val
    return Q(result,prod(M-i for i in range(len(js))))


def by_tableau(shape,M,T,mu):
    ans=[0]*(M+1)
    table=contents(shape,M)
    for js in product(range(M+1),repeat=M):
        k=sum(js)
        if k>M: continue
        h=assignment(tuple(x for x in js if x),M,T)
        if not h: continue
        ans[k]+=h*sum(c*prod((i-mu)**j for i,j in zip(v,js)) for v,c in table.items())*Q(
            fact(k),prod(fact(i) for i in js))
    return ans


def main():
    checks=over=above=diag=0
    for M in (1,2,3,4,5):
        for k in range(8):
            for shape in part(k,k):
                if len(shape)>5: continue
                T=(-1,0,1)
                mu=Q(k,M+3)
                lhs=moments(shape,M,T,mu,M+2)
                rhs=by_tableau(shape,M,T,mu)
                assert lhs[:M+1]==rhs,(shape,M,lhs,rhs)
                checks+=M+1
                if len(shape)>M:
                    over+=M+1
                    above+=int(any(lhs[M+1:]))
                else:
                    tab=contents(shape,M)
                    J=sum(tab.values())
                    quad=sum(c*sum((j-mu)**2 for j in v) for v,c in tab.items())
                    # Direct expectation of the centered sum of squares.
                    size=sum(shape)
                    if M>=2:
                        p=shape+(0,)*(M-len(shape))
                        var=Q(sum((i-Q(size,M))**2 for i in p)+
                              sum(u-v for i,u in enumerate(p) for v in p[i+1:]),M*M-1)
                        assert quad==J*((M-1)*var+M*(Q(size,M)-mu)**2)
                        diag+=1
    assert above
    print('Exact logarithmic moments through rank:',checks,'oversize zeros:',over)
    print('Nonzero oversize higher moments:',above,'quadratic moment checks:',diag)


if __name__=='__main__':
    main()

