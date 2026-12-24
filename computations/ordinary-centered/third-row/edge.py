"""Rational seminormal matrices for the long-cycle trace on a branching edge."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from hooks import parts,chi,paths
assert __debug__


@cache
def tableaux(lam):
    if not lam:
        return ((),)
    ans=[]
    for j,c in enumerate(lam):
        if j+1==len(lam) or c>lam[j+1]:
            child=lam[:j]+((c-1,) if c>1 else ())+lam[j+1:]
            ans.extend(row+(c-1-j,) for row in tableaux(child))
    return tuple(ans)


def prefix_shape(row,r):
    s=[]
    for c in row[:r]:
        i=next((j for j,t in enumerate(s) if t-j==c),len(s))
        if i==len(s):
            assert c==-i
            s.append(0)
        s[i]+=1
    return tuple(s)


def test(lam,r,tally):
    T=tableaux(lam)
    t=len(lam) and sum(lam)
    @cache
    def gen(k,row):
        b=Q(1,row[k+1]-row[k])
        a={row:b}
        if abs(b)!=1:
            key=row[:k]+(row[k+1],row[k])+row[k+2:]
            assert key in T
            a[key]=1+b
        return a

    def apply(v,word):
        for k in word:
            p=Counter()
            for row,x in v.items():
                for seq,y in gen(k,row).items():
                    p[seq]+=x*y
            v={a:b for a,b in p.items() if b}
        return v

    def central(v):
        p={}
        for row,u in v.items():
            g=prefix_shape(row,r)
            q=Q(chi(g,(r,)),paths(g,()))
            if q:
                p[row]=u*q
        return p

    # Move point t into position r. The full-cycle average on r letters
    # is diagonal in the tableau basis before undoing this conjugation.
    move=tuple(range(t-2,r-2,-1))
    trace=Counter()
    single=Counter()
    mixed=False
    for row in T:
        v=apply({row:1},move)
        w=apply(central(v),move[::-1])
        assert apply(v,move[::-1])=={row:1}
        cycle=apply(apply(v,range(r-1)),move[::-1])
        mixed|=any(g[-1]!=row[-1] for g in w)
        trace[row[-1]]+=w.get(row,0)
        single[row[-1]]+=cycle.get(row,0)
    # Every full cycle on this subset is conjugate under permutations
    # fixing point t. Compare the two projected traces independently.
    assert trace==single
    assert sum(trace.values())==chi(lam,(r,)+(1,)*(t-r))
    norm=sum(paths(lam,(r-j,)+(1,)*j) for j in range(r))
    assert sum(map(abs,trace.values()))<=norm
    tally["classes"]+=1
    tally["projected traces"]+=len(trace)
    tally["noncommuting"]+=int(mixed)
    tally["strict trace norm"]+=sum(map(abs,trace.values()))<norm


if __name__=="__main__":
    tally=Counter()
    for n in range(2,9):
        for lam in parts(n):
            for r in range(2,n+1):
                test(lam,r,tally)
    for key in sorted(tally):
        print(key,tally[key])
    assert min(tally.values())>0
