"""Integer checks of both finite increments and their shifted replacements."""
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'singleton-count'))
from increments import coef, M, shifts, powers
assert __debug__


@cache
def rectangle(n,f,d):
    # coefficients through d of the n by f Gaussian polynomial
    w=[1]+[0]*d
    for i in range(1,min(n,f)+1):
        r=max(n,f)+i
        for h in range(d,r-1,-1):
            w[h]-=w[h-r]
        for h in range(i,d+1):
            w[h]+=w[h-i]
    return w


def two(n,f,m):
    # For the third row 2 separate the cases of two transverse letters
    # at the same site or at different sites before Weyl extraction.
    def conv(poly,B):
        return sum(q*poly[B-i] for i,q in enumerate(weights) if 0<=B-i<len(poly))
    def at(j,B):
        nonlocal weights
        if j==0: return rectangle(n,f,m+1)[B]
        if j==1:
            weights=[1]*f
            return conv(rectangle(n-1,f,m+1),B)
        weights=[1]*(f-1)
        one=conv(rectangle(n-1,f,m+1),B)
        weights=rectangle(2,f-1,m+1)
        return one+conv(rectangle(n-2,f,m+1),B)
    weights=[]
    def wy(B):
        return at(2,B)-at(1,B)-at(1,B+1)+at(0,B+1)
    return wy(m)-wy(m-1)


def two_approximations(a,m):
    limit=m-a
    w=[1]+[0]*limit
    for i in range(2,limit+1):
        for h in range(i,limit+1): w[h]+=w[h-i]
    # [Y^2] P(1,u,Y) is the pure product times
    # 1/(1-u) + u^2/((1-u)(1-u^2)).
    layer=sum((1+i//2)*w[limit-1-i] for i in range(limit))
    return layer+w[-1],layer


def large():
    print('a m  count cap  shifted-count shifted-cap  relative difference error')
    for a,m in [(8,14),(10,19),(20,55),(40,120),(80,240),(160,480),(320,960),(640,1920)]:
        base=two(a,a,m)
        K=two(a+1,a,m)-base
        T=two(a,a+1,m)-base
        if a<=10:
            mu=(m,2)
            assert K==coef(mu,1,a,a+1)
            assert T==M(mu,a,a+1)-M(mu,a,a)
        A,B=two_approximations(a,m)
        assert K>T and A>B
        print(a,m,K,T,A,B,format(((K-T)-(A-B))/(A-B),'.4e'))


@cache
def stable(w):
    if min(w)<0:return 0
    u=tuple(sorted((j for j in w if j),reverse=True))
    if not u:return 1
    return sum(powers(2,sum(w),j,u) for j in range(1,sum(w)//2+1))


def shifted(nu,lost):
    # Directly form the two shifted products before cancelling D and W.
    # lost is m-j. A mode of u-exponent zero can lower that exponent
    # by one for each marked occurrence. All caps below follow by degree.
    def weight(goal,which):
        p=sum(goal[1:])
        @cache
        def rec(i,w):
            if i==len(modes):
                return int(not any(w))
            h,e=modes[i]
            cap=min((w[j+1]//q for j,q in enumerate(e) if q),
                    default=(w[0]+sum(w[1:]))//max(h,1))
            total=0
            for k in range(cap+1):
                u=(w[0]-h*k,)+tuple(j-k*b for j,b in zip(w[1:],e))
                if u[0]+sum(u[1:])<0:break
                total+=rec(i+1,u)
            return total
        modes=[]
        for y in product(*(range(i+1) for i in goal[1:])):
            if which=='A':
                modes.extend((j-1,y) for j in range(max(0,1-sum(y)),goal[0]+p+2)
                             if (j,y)!=(1,(0,)*len(y)))
            else:
                modes.extend((j,y) for j in range(max(0,1-sum(y)),goal[0]+p+1))
                if sum(y)==1:modes.append((-1,y))
        modes.sort(key=lambda x:x[0])
        return rec(0,goal)
    # shifts with W includes the cross Weyl factor D. Ensure that no
    # negative first exponents are discarded in this invocation.
    assert lost>=1
    A,B=(sum(sign*weight(w,which) for w,sign in shifts((lost,)+nu,True))
         for which in ('A','B'))
    @cache
    def residual(j,w):
        # Multiply by the nonempty part of the secondary product.
        return sum(powers(2,sum(w),l,tuple(sorted((b for b in w if b),reverse=True)))*
                   stable((lost+l,)+tuple(i-k for i,k in zip(j,w)))
                   for l in range(1,sum(w)//2+1))
    L=sum(sign*residual(j,w) for j,sign in shifts(nu,False)
          for w in product(*(range(i+1) for i in j)))
    assert A-B==L>=0,(A,B,L,nu,lost)
    if nu[0]==1:
        assert L==0
    return L


def checks():
    rows=0
    for nu in [(1,),(2,),(3,),(1,1),(2,1),(2,2),(3,1),(3,2),(2,1,1)]:
        for r in (1,3,5):
            L=shifted(nu,r)
            if nu[0]>=2:
                # Pick the two-box strip greedily.
                left=2
                eta=[]
                for i,j in zip(nu,nu[1:]+(0,)):
                    take=min(i-j,left)
                    left-=take
                    if i>take:eta.append(i-take)
                assert left==0
                lower=sum(sign*stable((r+1,)+w) for w,sign in shifts(tuple(eta) or (0,),False))
                assert L>=lower>=0
            rows+=1
    print('Exact tests of shifted cancellation, nonnegativity and the strip bound',rows)


if __name__=='__main__':
    checks()
    large()

