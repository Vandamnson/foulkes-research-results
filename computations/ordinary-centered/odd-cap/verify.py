"""Check Cap.md in three character models and against exact feasibility."""
from pathlib import Path
from itertools import product, combinations, combinations_with_replacement
from collections import Counter
from functools import cache
from math import factorial
import sys
from criterion import data,strip,possible,cheapest,excludes,dot
base=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(base/'centered-flags'),str(base/'mixed-center')]
from check import trace,cycledata
from mixed import corrections,direct
assert __debug__


def compact(x):
    return tuple(sorted((v for v in x if v),reverse=True))


def invariants(n,nu):
    t=sum(number*trace(cyc,nu) for cyc,number in cycledata(n))
    assert t>=0 and t%factorial(n)==0
    return t//factorial(n)


def reduce_degree(x,t,l):
    return compact(j-l*k for j,k in zip(x,t))


@cache
def weight(n,f,x,y):
    """Distinct monomials, via the exterior Newton recurrence."""
    if n==0:
        return int(not x and not y)
    if sum(x)+sum(y)+1<n: return 0
    if n==1: return int(sum(x)-sum(y)<=f)
    if sum(x)<=f and f!=999: return weight(n,999,x,y)
    v=0
    for l in range(1,n+1):
        for t in product(*(range(h//l+1) for h in x+y)):
            u,w=t[:len(x)],t[len(x):]
            if sum(u)-sum(w)<=f:
                v+=(-1)**(l-1)*weight(n-l,f,reduce_degree(x,u,l),reduce_degree(y,w,l))
    assert v>=0 and v%n==0
    return v//n


@cache
def shifts(mu,eta):
    # Weyl alternants times the mixed contraction factor; now include
    # factors from the leading positive letter in both alphabets.
    C=Counter()
    for u,v,sgn in corrections(len(mu),len(eta)):
        h=tuple(i+j for i,j in zip(mu+eta,u+v))
        if h and min(h)<0: continue
        for sub in product(*(range(1+(j>0)) for j in h)):
            z=tuple(i-j for i,j in zip(h,sub))
            C[compact(z[:len(mu)]),compact(z[len(mu):])]+=sgn*(-1)**sum(sub)
    return tuple((x,y,c) for (x,y),c in C.items() if c)


def extract(n,f,mu,eta):
    assert sum(mu)<999
    t=sum(c*weight(n,f,x,y) for x,y,c in shifts(mu,eta))
    assert t>=0
    return t


def exact(a,b,c,lam):
    mu,eta,theta,M=data(a,b,lam,c)
    beta=eta[b-a:]
    nu=compact(lam[1:])
    A,B=invariants(a,nu),invariants(b,nu)
    S,T=extract(a,b-c,mu,beta),extract(b,a-c,mu,eta)
    assert A==extract(a,999,mu,beta) and B==extract(b,999,mu,eta)
    assert S<=A<=B and S<=T<=B,(a,b,lam,S,A,T,B)
    return S,A,T,B


def independent():
    tests=prices=0
    for d in (1,2,3):
        for v in combinations_with_replacement(range(4),d):
            box=list(product(*(range(i+1) for i in v)))
            if len(box)>19: continue
            for n in range(1,min(6,len(box)+2)):
                brute=any(all(i<=j for i,j in zip(map(sum,zip(*ss)),v))
                          for ss in combinations(box,n))
                assert possible(n,v)==brute,(v,n)
                tests+=1
    for d in range(1,4):
        for p in product(range(1,5),repeat=d):
            for n in range(1,8):
                val,v,unique=cheapest(n,p)
                z=sorted((dot(p,t),t) for t in product(range(n+1),repeat=d))
                assert val==sum(t[0] for t in z[:n])
                assert unique==(z[n-1][0]!=z[n][0])
                assert v==tuple(map(sum,zip(*(t[1] for t in z[:n]))))
                prices+=1
    print('Exhaustive small boxes:',tests,'price lists with cardinality:',prices)


def labels():
    for a in range(3,8):
        for q in (1,2):
            b=a+q
            for c in (1,3):
                for beta in ((),(1,),(c,) if c==3 else (1,1)):
                    if len(beta)+q>3 or q>1 and c==3 and beta: continue
                    for d in range(min(2,a-len(beta)-1)+1):
                        for rev in combinations_with_replacement(range(1,min(10,a+4)),d):
                            mu=tuple(reversed(rev))
                            nu=tuple(c+x for x in mu)+(c,)*(a-1-len(beta)-d)+tuple(c-x for x in reversed(beta))
                            lam=(a*b-sum(nu),)+nu
                            if lam[0]>=lam[1]:
                                yield a,b,c,lam


def check():
    C=Counter()
    samples={}
    for a,b,c,lam in labels():
        S,A,T,B=exact(a,b,c,lam)
        C['labels']+=1
        if a<=4 or (a==5 and b==6 and lam[-1]==0):
            shape=compact(lam)
            assert (S,T)==(direct(a,b,shape),direct(b,a,shape))
            C['direct pairs']+=1
        mu,eta,theta,M=data(a,b,lam,c)
        if theta is None:
            C['automatic']+=1
            assert B==T
            continue
        C['losses']+=int(B>T)
        full=possible(b-1,compact(theta+eta))
        pure=possible(M,compact(theta))
        assert not full or pure
        if not full:
            assert T==B
            C['excluded']+=1
            C['excluded positive source']+=int(S>0)
            if S>0: samples.setdefault('excluded with source',(a,b,c,lam,(S,A,T,B)))
        elif T==B and S:
            samples.setdefault('feasible without loss',(a,b,c,lam,(S,A,T,B)))
        for w in combinations_with_replacement(range(1,4),len(theta)):
            if excludes(M,theta,w):
                assert not pure
                C['pure price certificates']+=1
            for y in ((1,)*len(eta),(2,)*len(eta),(3,)*len(eta)):
                if excludes(b-1,theta+eta,w+y):
                    assert not full
                    C['joint price certificates']+=1
    for key,val in sorted(C.items()): print(key,val)
    for key,val in sorted(samples.items()): print(key,val)
    assert C['losses'] and C['excluded positive source'] and len(samples)==2


if __name__=='__main__':
    independent()
    check()
