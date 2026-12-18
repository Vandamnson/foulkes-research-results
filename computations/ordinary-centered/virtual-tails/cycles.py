"""Compare root evaluation via power sums against direct monomial recurrences."""
from math import comb,prod,factorial as fact
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
from itertools import product
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'mixed-center'))
from mixed import perms
from cycle import part
assert __debug__


def dim(r,k,extend=False):
    if k<0 and not extend: return 0
    return prod(k+i for i in range(1,r))//fact(r-1)


def centralizer(mu):
    return prod(l**mu.count(l)*fact(mu.count(l)) for l in set(mu))


@cache
def chi(beta,mu):
    if sum(beta)!=sum(mu): return 0
    counts={(0,)*len(beta):1}
    for k in mu:
        new={}
        for v,c in counts.items():
            for i in range(len(v)):
                u=v[:i]+(v[i]+k,)+v[i+1:]
                new[u]=new.get(u,0)+c
        counts=new
    return sum(e*counts.get(tuple(x+y for x,y in zip(beta,shift)),0)
               for shift,e in perms(len(beta)))


@cache
def powers(cycles,mu,r):
    # Each p_j of the subtracted letters is -r at X=1.
    a={(0,)*len(cycles):1}
    for j in mu:
        b={}
        for v,c in a.items():
            b[v]=b.get(v,0)-r*c
            for i,l in enumerate(cycles):
                if j%l: continue
                u=v[:i]+(v[i]+j//l,)+v[i+1:]
                b[u]=b.get(u,0)+l*c
        a=b
    return tuple(a.items())


@cache
def root_table(n,r,beta):
    data={}
    for pi in part(n,n):
        row={}
        for mu in part(sum(beta),sum(beta)):
            k=Q(chi(beta,mu),centralizer(mu))
            if not k: continue
            for v,c in powers(pi,mu,r):
                row[v]=row.get(v,0)+c*k
        assert all(c.denominator==1 for c in row.values())
        data[pi]=tuple((v,int(c)) for v,c in row.items() if c)
    return data


def roots(n,d,r,beta,tau,eps,extend=False):
    total=Q(0)
    for pi,row in root_table(n,r,beta).items():
        z=sum(c*prod(dim(r,d+tau*k,extend and l==1) for k,l in zip(v,pi))
              for v,c in row)
        total+=Q(z*eps**(n-len(pi)),centralizer(pi))
    return total


@cache
def mono(n,d,r,tau,eps,v):
    if n==0: return int(sum(v)==0)
    a=0
    for l in range(1,n+1):
        for w in product(*(range(x//l+1) for x in v)):
            rem=tuple(sorted((i-l*j for i,j in zip(v,w)),reverse=True))
            a+=eps**(l-1)*dim(r,d+tau*sum(w))*mono(n-l,d,r,tau,eps,rem)
    assert a%n==0
    return a//n


def direct(n,d,r,beta,tau,eps):
    total=0
    for shift,sign in perms(len(beta)):
        goal=tuple(x+y for x,y in zip(beta,shift))
        for sub in product(*(range(min(v,r)+1) for v in goal)):
            v=tuple(sorted((x-y for x,y in zip(goal,sub)),reverse=True))
            total+=sign*(-1)**sum(sub)*prod(comb(r,x) for x in sub)*mono(n,d,r,tau,eps,v)
    return total


def run():
    checks=full=odd=cut=sign=0
    for n,r in [(4,3),(5,3),(6,3),(6,4),(7,4)]:
        for m in range(8):
            for beta in part(m,m):
                if len(beta)>n-r: continue
                for d in (1,3,5):
                    for tau,eps in [(-1,1),(1,1),(1,-1)]:
                        value=direct(n,d,r,beta,tau,eps)
                        assert value==roots(n,d,r,beta,tau,eps)
                        checks+=1
                        full+=int(len(beta)==n-r)
                        odd+=int(eps<0)
                        if eps<0: sign+=int(value!=roots(n,d,r,beta,tau,1))
                        if tau<0 and beta and beta[0]>d:
                            cut+=int(value!=roots(n,d,r,beta,tau,eps,True))
        powers.cache_clear()
        root_table.cache_clear()
    assert cut and sign
    print('Cycle identities:',checks,'full lower height:',full,'odd sign:',odd)
    print('Ignoring the cap correction changes',cut,'values, changing parity changes',sign)


if __name__=='__main__':
    run()

