"""Schur-Weyl count from characters versus tagged multisets and a degree cap."""
from collections import Counter
from functools import cache
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import prod, factorial, comb
from characters import parts, mult, trace, dim


@cache
def weyl(shape):
    return [(tuple(x+y-i for i,(x,y) in enumerate(zip(shape,p))),
             (-1)**sum(x>y for x,y in combinations(p,2)))
            for p in permutations(range(len(shape)))
            if all(x+y>=i for i,(x,y) in enumerate(zip(shape,p)))]


@cache
def fixed(pi,wt,cap):
    if not pi:
        return int(not any(wt))
    k=pi[0]
    return sum(fixed(pi[1:],tuple(x-k*t for x,t in zip(wt,v)),cap)
               for v in product(*(range(x//k+1) for x in wt))
               if (sum(v)==1 if cap==-1 else sum(v)<=cap))


@cache
def schur(pi,shape,cap):
    return sum(sign*fixed(pi,w,cap) for w,sign in weyl(shape))


@cache
def labeled(n,wt,k,L):
    # Direct multiset calculation, including the empty Y monomial.
    table={(0,(0,)*len(wt)):1}
    for v in product(*(range(d+1) for d in wt)):
        if sum(v)>k:
            continue
        layers=Counter()
        for (s,w),c in table.items():
            for i in range(n-s+1):
                t=tuple(x+i*y for x,y in zip(w,v))
                if any(x>y for x,y in zip(t,wt)):
                    break
                layers[s+i,t]+=comb(i+L-1,i)*c
        table=layers
    return table[n,wt]


def test():
    restrictions=signs=bounds=direct=losses=0
    for n in range(3,8):
        identity=(1,)*n
        data=[(pi,mult(pi)) for pi in parts(n)]
        types=list(parts(n))
        coeff={theta:[c*schur(pi,theta,-1) for pi,c in data] for theta in types}
        dims={theta:schur(identity,theta,-1) for theta in types}
        assert sum(x*x for x in dims.values())==factorial(n)
        for p in range(1,9):
            for nu in parts(p):
                if len(nu)>3:
                    continue
                full=dim(n,nu)
                assert trace(n,nu)==full
                assert all(schur(pi,nu,p)==trace(n,nu,pi) for pi,c in data)
                for k in sorted({2,3,max(2,p)}):
                    if k*n<p:
                        continue
                    v=[schur(pi,nu,k) for pi,c in data]
                    raw={theta:sum(x*y for x,y in zip(v,c)) for theta,c in coeff.items()}
                    assert all(x>=0 and x%factorial(n)==0 for x in raw.values())
                    decomp={theta:x//factorial(n) for theta,x in raw.items()}
                    size=schur(identity,nu,k)
                    assert size==sum(decomp[t]*dims[t] for t in types)
                    assert (full-size)*comb(n+2,3)*comb(k+1,3)<=full*n*comb(p,3)
                    losses+=int(size<full)
                    restrictions+=1
                    for j in range(1,n+1):
                        sign=sum((-1)**(j-len(pi))*mult(pi)*trace(n,nu,pi)
                                 for pi in parts(j))//factorial(j)
                        bad=sum(decomp[t]*dims[t] for t in types if len(t)>=j)
                        assert 0<=bad<=comb(n,j)*sign
                        signs+=1
                        for L in [2*j,2*j+1]:
                            value=sum(decomp[t]*dim(L,t) for t in types)
                            assert value*factorial(n)==sum(x*c*L**len(pi)
                                                        for x,(pi,c) in zip(v,data))
                            assert value*factorial(n)>=(size-comb(n,j)*sign)*F(L,2)**n
                            bounds+=1
                            if n<=5 and p<=5 and L in (2,5):
                                actual=sum(x*labeled(n,w,k,L) for w,x in weyl(nu))
                                assert value==actual
                                direct+=1
    print("Capped restrictions:",restrictions,"with strict loss:",losses)
    print("Alternating bounds on excluded Specht dimensions:",signs)
    print("Scalar label lower bounds:",bounds)
    print("Independent multiset counts after Weyl extraction:",direct)


if __name__=="__main__":
    test()
