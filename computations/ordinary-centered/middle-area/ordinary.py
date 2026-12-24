"""Compare first power sum extraction with the two-leading-letter calculation."""
from collections import Counter
from functools import cache
from itertools import permutations
from math import factorial as fac
from pathlib import Path
import sys
from cycles import chi, parts
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'common-roots'))
from full import classes, ordinary
assert __debug__


def leading(m, k, d):
    if not m:
        if not d:
            yield ()
        return
    for i in range(min(d,m[0]//k)+1):
        for tail in leading(m[1:],k,d-i):
            yield (m[0]-k*i,)+tail


@cache
def sites(n, f, m, d):
    # n!d! times the exponential in leading letters and y, indexed by the
    # remaining cycle monomial. The scalar count is n, total y degree d.
    if not n:
        return {():1} if not (d or sum(m)) else {}
    assert sum(m)+d==n*f
    out=Counter()
    for j in range(1,n+1):
        for i in range(min(d//j,f)+1):
            factor=fac(n-1)//fac(n-j)*(fac(d)//fac(d-j*i))
            table=Counter(tuple(sorted(u,reverse=True)) for u in leading(m,j,f-i))
            for u,num in table.items():
                prev=sites(n-j,f,u,d-j*i)
                for nu,z in classes(i):
                    higher=tuple(j*x for x in nu if j*x>=2)
                    assert factor%z==0
                    for rho,c in prev.items():
                        out[tuple(sorted(higher+rho,reverse=True))]+=c*num*(factor//z)
    return out


@cache
def crossed(n,f,m,d):
    # exp(-sum p_l/(l v^l)) for each leading letter v.
    states=Counter({(m,()):1})
    for pos in range(len(m)):
        new=Counter()
        for (u,rho),v in states.items():
            rem=d+sum(m)-sum(u)
            for i in range(rem+1):
                w=u[:pos]+(u[pos]+i,)+u[pos+1:]
                for nu,z in classes(i):
                    r=tuple(sorted(rho+tuple(x for x in nu if x>=2),reverse=True))
                    factor=fac(rem)//fac(rem-i)
                    assert factor%z==0
                    new[w,r]+=v*(-1)**len(nu)*(factor//z)
        states=new
    out=Counter()
    for (u,rho),v in states.items():
        if min(u)<0:
            continue
        j=n*f-sum(u)
        for tau,c in sites(n,f,tuple(sorted(u,reverse=True)),j).items():
            out[tuple(sorted(rho+tau,reverse=True))]+=c*v
    return out


@cache
def projected(n,f,m,d):
    # Undo the negative staircase of V and combine it with Delta_0.
    out=Counter()
    for p in permutations(range(len(m))):
        u=tuple(x+p[i]-i for i,x in enumerate(m))
        sign=(-1)**sum(i>j for s,i in enumerate(p) for j in p[s+1:])
        for r,c in crossed(n,f,tuple(sorted(u,reverse=True)),d).items():
            out[r]+=sign*c
    return out


def extract(lam,t,n,f):
    g=lam[t:]
    d=sum(g)
    full=single=0
    for rho,c in projected(n,f,lam[:t],d).items():
        value=chi(g,rho+(1,)*(d-sum(rho)))
        full+=c*value
        if not rho:
            single+=c*value
    den=fac(n)*fac(d)
    assert full%den==0 and full>=0
    return full//den, single!=full, single<0


def main():
    cnt=Counter()
    for n,f,t,D in ((4,4,3,4),(4,5,3,5),(5,4,3,5),(5,5,3,6),
                    (5,4,4,4),(5,5,4,4),(6,4,4,4)):
        for lam in parts(n*f):
            if not t<=len(lam)<=n or sum(lam[t:])>D:
                continue
            b=lam[1]
            v=ordinary(n,f,lam[2:])
            target=v[b]-v[b-1]
            ans,diff,neg=extract(lam,t,n,f)
            assert target==ans,(n,f,lam,target,ans)
            cnt["exact ordinary comparisons"]+=1
            cnt["positive multiplicity"]+=ans>0
            cnt["empty lower diagram"]+=t==len(lam)
            cnt["four leading letters"]+=t==4
            cnt["tied later leading rows"]+=t==4 and lam[2]==lam[3]
            cnt["tail area at least outer degree"]+=sum(lam[t:])>=n
            cnt["changed by dropping longer cycles"]+=diff
            cnt["negative after dropping longer cycles"]+=neg
        crossed.cache_clear()
        sites.cache_clear()
        projected.cache_clear()
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
