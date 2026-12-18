"""Exact binary character tests of the odd-row comparison and support."""
from collections import Counter
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'binary-holes'))
from holes import character,raw,colored,mixed,corrections,exterior,tensor,add
assert __debug__


def data(a,q,c,rho,beta,target):
    n,f,eta=((a+q,a-c,(c,)*q+beta) if target else (a,a+q-c,beta))
    E=sum(rho)+sum(eta)
    h=f+1-n+E
    return (n,f,eta,E,h)


def lengths(f,h,rho,eta):
    # The three hook formulas give numerator and denominator lengths.
    assert h>=0
    N=list(range(f+2-h,f+2))
    H=list(range(1,h+1))
    for m,p in ((f,rho),(f+2,eta)):
        for i,w in enumerate(p):
            for j in range(w):
                N.append(m+i-j)  # contents in transpose
                H.append(w-j+sum(v>j for v in p[i+1:]))
    assert len(N)==len(H) and min(N+H,default=1)>0
    return N,H


def multiply(v,j):
    for i in range(len(v)-1,j-1,-1):
        v[i]-=v[i-j]


def divide(v,j):
    for i in range(j,len(v)):
        v[i]+=v[i-j]


def schur(N,H,end=None,infinite=False):
    M=sum(N)-sum(H)
    assert M>=0
    v=[1]+[0]*(M if end is None else end)
    if not infinite:
        for j in N:
            multiply(v,j)
    for j in H:
        divide(v,j)
    assert min(v)>=0
    if end is None and not infinite:
        assert v==v[::-1] and sum(v)*prod(H)==prod(N)
    return v


def grouped(n,f,p,y):
    # Independent losses in the full Newton expansion before taking differences.
    E=sum(p)+sum(y)
    out=[Counter() for _ in range(E+1)]
    for u,v,k,sg in corrections(p,y):
        for j in range(max(0,n-f-1),min(n,sum(u+v))+1):
            add(out[E-j],tensor(colored(f,j,u,v),exterior(f,f+1-n+j)),sg,k)
    return out


def run(a,q,c,rho,beta,tally):
    size=a*(a+q-c)+sum(beta)-sum(rho)
    both=[]
    for target in (False,True):
        n,f,eta,E,h=data(a,q,c,rho,beta,target)
        chars=grouped(n,f,rho,eta)
        total=Counter()
        for v,g in enumerate(chars):
            assert all(t==g[-k] and (not t or (size-k)%2==0) for k,t in g.items())
            total.update(g)
            if v>h:
                assert not any(g.values())
        mult=character(n,f,rho,eta)
        assert all(m==total[k]-total[k+2] for k,m in mult.items())
        if h<0:
            assert not any(mult.values())
            both.append((mult,-10**9,[],[],[]))
            continue
        N,H=lengths(f,h,rho,eta)
        D=h+E
        assert len(N)==D
        M=sum(N)-sum(H)
        val=schur(N,H)
        assert chars[0]==Counter({M-2*j:x for j,x in enumerate(val)})
        tally['leading products']+=1
        assert (M-size)%2==0
        for v,g in enumerate(chars[1:],1):
            top=max((k for k,t in g.items() if t),default=None)
            if top is not None:
                tally['nonzero lower groups']+=1
                # A loose, explicit finite version of the O(D) displacement.
                assert top<=M-2*v*(a-10*(D+c+q+1))
                if top<=M-2*v*(a-2*(D+c+q)):
                    tally['stronger support checks']+=1
                if a>=6*(D+c+q):
                    assert top<=M-v*a
                    tally['support loss at least va']+=1
        both.append((mult,M,N,H,val))
        raw.cache_clear()
        colored.cache_clear()
    (S,M0,N0,H0,F0),(T,M,N,H,F)=both
    if c==1:
        assert M0==M
        l=sum(beta)
        p=sum(rho)
        assert M==(2*(p+l)+q)*a-(p+l)**2-2*p-sum(i*(i-1) for i in rho)
        if p:
            top=3*a//2
            G=schur(N,H,top,True)
            Z=schur(N0,H0,top,True)
            gap=[x-y for x,y in zip(G,Z)]
            multiply(gap,1)
            assert all((x>0 if i>l else x==0) for i,x in enumerate(gap))
            m=l+min(p,q)
            HH=H+[l+max(p,q)+1]
            HH.remove(1)
            HH.remove(abs(p-q)+1)
            last=schur([sum(HH)],HH,top,True)
            assert all(gap[i]>=last[i-m] for i in range(m,len(gap)))
            tally['last step coefficients']+=top-m+1
        # Test the exact character ratio after clearing both denominators.
        def content(row):
            return [row+i-j for i,d in enumerate(rho) for j in range(d)]
        for x in (2,3):
            def ev(F):
                r=0
                for v in reversed(F):
                    r=x*r+v
                return r
            def fac(R):
                return prod(x**j-1 for j in R)
            assert (ev(F0)*fac(range(l+p+1,l+p+q+1))*fac(content(a-1))==
                    ev(F)*fac(range(l+1,l+q+1))*fac(content(a+q-1)))
            tally['ratios']+=1
    for k,s in S.items():
        B=(size-k)//2
        if B<max(rho,default=0):
            continue
        t=T[k]
        assert 0<=s<=t,(a,q,c,rho,beta,k,s,t)
        tally['weights']+=1
        tally['positive sources']+=int(s>0)
        tally['strict']+=int(t>s)
        tally['ties of first two rows']+=int(k==0)
        J=(M-k)//2
        if c==1 and a>=4*(len(N)+q):
            if 0<=J<a/2:
                assert t-s==gap[J]
                tally['short exact interval']+=1
            if len(N)>3:
                assert (t==s)==(J<=l)
                tally['equality criterion']+=1
        if c>=3 and s>0 and a>=4*len(N):
            assert t>s
            tally['odd above one strict']+=1
        if a<=6 and q==1 and k<=3 and sum(rho+beta)<=2 and c<=3:
            label=(size-B,B)+rho
            assert s==mixed(a,a+q-c,-1,label,beta)
            assert t==mixed(a+q,a-c,-1,label,(c,)+beta)
            tally['full mixed comparisons']+=2
    tally['groups']+=1


if __name__=='__main__':
    tally=Counter()
    for c,options in [(1,[((1,),()),((2,),()),((2,1),()),((2,2),()),
                           ((1,),(1,)),((1,1),(1,)),((3,),(1,1))]),
                      (3,[((),()),((1,),()),((2,),()),((),(1,)),
                          ((1,),(1,)),((),(2,)),((1,1),())]),
                      (5,[((),()),((1,),()),((2,),()),((),(2,))])]:
        for rho,beta in options:
            for q in (1,2,3):
                if (q>1 and c==5) or (q>1 and c==3 and (sum(rho+beta)>1 or q==3)):
                    continue
                if c==1 and len(beta)+q>3:
                    continue
                for a in (6,10,18,36,54):
                    if a<max(2*c,c+max(rho,default=0),2+len(rho+beta)) or (a>=36 and q>1 and c>=3):
                        continue
                    run(a,q,c,rho,beta,tally)
    for name,count in sorted(tally.items()):
        print(name,count)
    assert all(tally[k] for k in ['odd above one strict','full mixed comparisons',
                                  'support loss at least va','equality criterion'])
