"""Exact binary coefficient arrays from monomial counts, without a marked-set expansion."""
from functools import cache
from itertools import product,permutations
from math import comb,factorial as fac
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "binary-asymptotics"))
from operators import strips, full_weyl, evaluate, Q
from coefficients import gaussian_table, geometric

assert __debug__
# Extend binary-asymptotics/coefficients.py through and past degree a.


def weyl_table(n,c,tails):
    m=max(map(sum,tails))
    # Whole monomial dimension times the two exterior sums and Weyl terms.
    h=max(map(len,tails))
    bound=comb(comb(c+h+1,h+1)+n-1,n)*fac(h)*4**h
    width=(bound.bit_length()+9)//8
    bits=8*width
    table=gaussian_table(n,c,m,width)
    table[0]=1

    @cache
    def monomial(l,mu):
        if not mu:return table[l]
        part=sum(mu)
        value=0
        for k in range(1,min(mu[0],l)+1):
            for gamma in product(*(range(v//k+1) for v in mu)):
                j=sum(gamma)
                if not 1 <= j <= c:continue
                rest=tuple(sorted((v-k*h for v,h in zip(mu,gamma) if v>k*h),reverse=True))
                value+=j*geometric(c-j+1,bits*k)*monomial(l-k,rest)
        q,rem=divmod(value,part)
        assert not rem
        return q

    @cache
    def schur(nu):
        out=0
        for perm in permutations(range(len(nu))):
            alpha=[v+j-i for i,(v,j) in enumerate(zip(nu,perm))]
            if min(alpha,default=0)<0:continue
            inv=sum(i>j for h,i in enumerate(perm) for j in perm[h+1:])
            out+=(-1)**inv*monomial(n,tuple(sorted(filter(None,alpha),reverse=True)))
        assert out>=0
        return out

    for nu in tails:
        pol=0
        for v,i in strips(nu):
            for u,j in strips(v):
                pol+=(-1)**(i+j)*(schur(u)<<(bits*(m-j)))
        # digit at index m+B equals the coefficient at q^B
        length=n*c-sum(nu)+1+2*m
        mid=1<<(bits-1)
        raw=(pol+int.from_bytes((mid.to_bytes(width,'little'))*length,'little')).to_bytes(length*width,'little')
        vals=[int.from_bytes(raw[h:h+width],'little')-mid for h in range(0,len(raw),width)]
        assert vals==vals[::-1] and max(map(abs,vals))<=bound
        yield nu,vals
    monomial.cache_clear()
    schur.cache_clear()


def tails(p, limit, h):
    if not p:
        yield ()
    elif h:
        for i in range(min(limit,p),(p+h-1)//h-1,-1):
            for v in tails(p-i,i,h-1):
                yield (i,)+v


def run():
    print("a b height-limit profiles total at-a past-a positive-source ties positive-ties")
    checks=0
    for a,b,h in ((5,6,3),(6,8,3),(7,8,3),(8,9,3),(10,11,2),(12,15,2),(15,16,2),
                  (18,19,1),(22,24,1)):
        sample=[v for p in range(a,2*a) for v in tails(p,p,h)
                if 2*v[0]+p <= a*b]
        m=max(map(sum,sample))
        profiles=total=equal=past=positive=ties=both=0
        for (nu,t),(mu,s) in zip(weyl_table(b,a,sample), weyl_table(a,b,sample)):
            assert nu==mu
            p=sum(nu)
            if a<=6 and p<=8:
                q=Q(2,3)
                assert evaluate(t,q)==q**m*full_weyl(b,a,nu,q)
                assert evaluate(s,q)==q**m*full_weyl(a,b,nu,q)
                checks+=2
            profiles+=1
            for B in range(nu[0],(a*b-p)//2+1):
                i=B+m
                T,S=t[i]-t[i-1],s[i]-s[i-1]
                assert T>=S>=0,(a,b,B,nu,S,T)
                total+=1
                equal+=p==a
                past+=p>a
                positive+=S>0
                ties+=T==S
                both+=T==S and S>0
        assert total==equal+past
        print(a,b,h,profiles,total,equal,past,positive,ties,both,flush=True)
    print("cycle character checks at q=2/3",checks)


if __name__=="__main__":
    run()
