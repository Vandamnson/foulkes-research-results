"""Exterior creation and deletion in an orthonormal basis. No symbolic packages."""
from fractions import Fraction
from itertools import combinations
from math import comb
from forms import forms,wedge,parity,clean,Counter
assert __debug__


def delete(k,b):
    out=Counter()
    for I,c in k.items():
        if set(I)<=set(b):
            T=tuple(i for i in b if i not in I)
            out[T]+=parity(I+T)*c
    return clean(out)


def skew(k,u,v):
    if u==v:return 0
    return k.get((u,v),0)-k.get((v,u),0)


def test(a):
    K=forms(a)
    n=a+1
    count=0
    for b in combinations(range(n),3):
        for f in K:
            for g in K:
                h=Counter()
                for t,c in wedge(g,{b:1}).items():
                    for I,u in delete(f,t).items():
                        h[I]+=c*u
                h.subtract(wedge(g,delete(f,b)))
                expected=Counter({b:sum(c*g.get(I,0) for I,c in f.items())})
                for i,t in enumerate(b):
                    for x in range(n):
                        I=b[:i]+(x,)+b[i+1:]
                        if len(set(I))==len(b):
                            z=sum(skew(g,x,k)*skew(f,t,k) for k in range(n))
                            expected[tuple(sorted(I))]-=parity(I)*z
                assert clean(h)==clean(expected)
                count+=1
    # Convert the three monomial forms to the invariant metric and normalize.
    # The supports are disjoint anti-diagonals, so all off-diagonals vanish.
    trace=[Fraction() for _ in range(n)]
    for f in K:
        c={(i,j):Fraction(t*t,comb(a,i)*comb(a,j)) for (i,j),t in f.items()}
        for (i,j),t in c.items():
            trace[i]+=t/sum(c.values())
            trace[j]+=t/sum(c.values())
    assert trace==[Fraction(6,n)]*n
    print('a',a,'commutators on triples',count,'normalized contraction',trace[0])


def family(p):
    a=14*p-30
    M={(a-i,i,0) for i in range(a-p)}|{(a-1-i,i,1) for i in range(p)}
    assert len(M)==a
    for m in M:
        for i,j in combinations(range(3),2):
            if m[j]:
                t=list(m)
                t[j]-=1
                t[i]+=1
                assert tuple(t) in M
    b=comb(a-p,2)+comb(p,2)
    assert tuple(map(sum,zip(*M)))==(a*a-b-p,b,p)
    lam=(a*a-b-p+1,b+1,p+1)+(1,)*(a-3)
    assert sum(lam)==a*(a+1) and tuple(sorted(lam,reverse=True))==lam
    if p in (4,5,10,100):
        print('positive source a',a,'p',p,'first three rows',*lam[:3])


if __name__=='__main__':
    for a in (4,6,8,10):test(a)
    for p in range(4,101):family(p)
