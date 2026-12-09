"""Exact primitive expansion in the total degree N, including virtual inner degrees."""
from itertools import product,permutations
from check_occupied_ternary import slicez
from functools import cache
from check_three_height_one import G, plus, mul, neg, genuine,bracket as B
from collections import Counter
@cache
def f(m,w,i):
 if not i:return {0:1} if not w else {}
 if w<i:return {}
 v=Counter()
 for k in range(1,i+1):
    for s in range(1,(w-i)//k+2):
        z=f(m,w-k*s,i-k)
        if not z:continue
        H={k*e:v for e,v in B(m-s+1).items()}
        v.update(mul(H,z))
 assert all(not a%i for a in v.values())
 return {j:a//i for j,a in v.items() if a}
def g(m,w,i):
 return plus(f(m,w,i),neg(mul(B(2),f(m,w-1,i))),f(m,w-2,i))
def val(w,N,a):
 def side(m):return plus(*(mul(G(N-i,m),g(m,w,i)) for i in range(w+1)))
 return plus(side(a),neg(side(N-a)))
def P(N,a,j):return plus(G(N-2*j-2,a-j),neg(G(N-2*j-2,a-j-2)))
def coeff(w,N):
 out=[]
 for a in range(w):
    T=val(w,N,a)
    out.append(plus(T,*(neg(mul(P(N,a,j),v)) for j,v in enumerate(out))))
 assert all(plus(*(mul(P(N,a,j),v) for j,v in enumerate(out)))==val(w,N,a) for a in range(w,N//2+1))
 return out
@cache
def rawmulti(m,i,alpha):
    if not i:return {0:1} if not any(alpha) else {}
    if min(alpha)<0 or sum(alpha)<i:return {}
    res=Counter()
    for k in range(1,i+1):
        for beta in product(*(range(a//k+1) for a in alpha)):
            if not any(beta):continue
            prev=tuple(sorted((a-k*b for a,b in zip(alpha,beta)),reverse=True))
            if sum(prev)<i-k:continue
            res.update(mul({k*j:v for j,v in B(m+1-sum(beta)).items()},rawmulti(m,i-k,prev)))
    assert all(v%i==0 for v in res.values())
    return {j:v//i for j,v in res.items() if v}

@cache
def cross(m,i,alpha):
    if len(alpha)==1:return g(m,alpha[0],i)
    acc=Counter()
    for beta in product(*(range(min(2,a)+1) for a in alpha)):
        prev=tuple(sorted((a-b for a,b in zip(alpha,beta)),reverse=True))
        if sum(prev)<i:continue
        acc.update(mul(*([neg(B(2))]*beta.count(1)),rawmulti(m,i,prev)))
    return {j:v for j,v in acc.items() if v}

@cache
def F(tau,m,i):
    acc=Counter()
    for p in permutations(range(len(tau))):
        alpha=tuple(sorted((v+j-k for k,(v,j) in enumerate(zip(tau,p))),reverse=True))
        if min(alpha)<0:continue
        s=(-1)**sum(a>b for k,a in enumerate(p) for b in p[k+1:])
        acc.update({j:s*v for j,v in cross(m,i,alpha).items()})
    return {j:v for j,v in acc.items() if v}

def gap(tau,N,a):
    def side(m):return plus(*(mul(G(N-i,m),F(tau,m,i)) for i in range(sum(tau)+1)))
    return plus(side(a),neg(side(N-a)))

def test():
    import runpy
    from pathlib import Path
    top=runpy.run_path(str(Path(__file__).with_name('newton-top-check.py')))
    cnt=Counter()
    for w in range(2,9):
        for N in [2*w,2*w+1,2*w+5,2*w+8]:
            row=coeff(w,N)
            for a in range(w-1,N//2+1):
                assert val(w,N,a)==plus(slicez(N-a,a,w),neg(slicez(a,N-a,w)))
                cnt['ordinary ternary comparisons']+=1
            for tau in top['partitions'](w,w):
                if len(tau)>3 and w>6:continue
                out=[]
                for a in range(w):
                    T=gap(tau,N,a)
                    out.append(plus(T,*(neg(mul(P(N,a,j),v)) for j,v in enumerate(out))))
                if tau==(w,):assert row==out
                for a in range(w,N//2+1):
                    assert plus(*(mul(P(N,a,j),v) for j,v in enumerate(out)))==gap(tau,N,a)
                    cnt['Newton identities']+=1
                L=w*(w-1)//2+sum(v*(v-1)//2-i*v for i,v in enumerate(tau))
                assert mul(B(w),out[-1])==mul(B(L),top['fake'](tau),G(N-w,w-1)),(tau,N)
                cnt['exact top coefficients']+=1
    print(dict(cnt))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use assertions')
    test()
