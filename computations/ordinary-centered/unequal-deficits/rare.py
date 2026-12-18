"""Test fixed-group extraction and the highest terms of the products as polynomials in N."""
from itertools import product
from math import factorial,prod,comb
from fractions import Fraction
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import perms,mixed,mixed_weight,direct
assert __debug__


def hook(lam):
    return prod(lam[i]-j+sum(x>j for x in lam[i+1:])
                for i in range(len(lam)) for j in range(lam[i]))


def table(N,p,K,eps):
    # Exact ring truncated in total degree. Extra contraction factors
    # (1-Z_i)^2 and a cross factor 1-2Z_i for a fixed preceding radius 1/2.
    result={(0,)*p:1}
    for t in product(range(K+1),repeat=p):
        mass=sum(t)
        if not 1<=mass<=K: continue
        k=K//mass
        local=[comb(max(0,N+j-1),j) if eps==1 else comb(N,j) for j in range(k+1)]
        if mass==1:
            for factor in [1,1,2]:
                for j in range(k,0,-1):
                    local[j]-=factor*local[j-1]
        for w,x in list(result.items()):
            for j in range(1,(K-sum(w))//mass+1):
                z=tuple(u+j*v for u,v in zip(w,t))
                result[z]=result.get(z,0)+x*local[j]
    return result


def extract(data,lam):
    return sum(s*data.get(tuple(x+i for x,i in zip(lam,v)),0)
               for v,s in perms(len(lam)))


def bounded():
    counts=ties=0
    for p in [1,2,3]:
        K=7
        for eps in (1,-1):
            tables=[table(N,p,K,eps) for N in range(K+2)]
            for lam in product(range(1,K+1),repeat=p):
                m=sum(lam)
                if m>K or any(u<v for u,v in zip(lam,lam[1:])): continue
                vals=[extract(t,lam) for t in tables]
                for j in range(m):
                    vals=[v-u for u,v in zip(vals,vals[1:])]
                assert set(vals)=={factorial(m)//hook(lam)}
                counts+=1
                ties+=len(set(lam))<p
    print('Exact leading terms of small deficit coefficients:',counts,'with ties:',ties)
    lam=(3,2,2)
    for eps in (1,-1):
        nums=[]
        for N in [50,500,5000,50000]:
            val=extract(table(N,3,7,eps),lam)
            nums.append(Fraction(val*hook(lam),N**sum(lam)))
        assert abs(nums[-1]-1)<Fraction(1,1000)
        print('Sign %+d. Normalized coefficient at N = 50, 500, 5000, 50000:'%eps,
              ' '.join('%.6f'%v for v in nums))


def examples():
    tests=positive=directs=strict=0
    for a in [5,6,7]:
        b=a+1
        for c in range(2,min(5,a)+1):
            d=a-c
            for beta in [(1,1),(2,1),(2,2)]:
                n=a*(d+1)+sum(beta)
                for k in (0,n//4):
                    x=tuple((n-k)//3+(i<(n-k)%3)+(i==0)*k for i in range(3))
                    S=mixed(a,d+1,(-1)**c,x,beta)
                    T=mixed(b,d,(-1)**c,x,(c,)+beta)
                    assert 0<=S<=T,(a,c,x,beta,S,T)
                    if a==5 and c==4:
                        lam=tuple(c+u for u in x)+tuple(c-u for u in beta[::-1])
                        assert S==direct(a,b,lam) and T==direct(b,a,lam)
                        directs+=2
                    tests+=1
                    positive+=S>0
                    strict+=S<T
        mixed_weight.cache_clear()
    print('Three upper rows, two deficits:',tests,'positive sources:',positive,'strict gains:',strict)
    print('Unshifted checks:',directs)


if __name__=='__main__':
    bounded()
    examples()

