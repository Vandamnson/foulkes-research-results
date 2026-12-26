"""Block order, assignments of minors, and a direct marked projection."""
from random import Random
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"repeated-parts"))
from blocks import det,coeff,initial,Matrix
assert __debug__


def check(deg,tall,m,marked):
    seen=Counter(i for t in tall for i in t)
    g=sum(len(t)-1 for t in tall)
    M=sum(deg)
    b=M-g
    b+=b%2
    assert b>=5*g+2*m and b>=4*m and len(deg)+2*m<=b
    minor=list(tall)
    for i,x in enumerate(deg):
        assert 0<=seen[i]<=x
        minor.extend([(i,)]*(x-seen[i]))
    assert len(minor)==M-g
    rich=[i for i,x in enumerate(deg) if x-seen[i]>=2 and i not in marked]
    assert len(rich)>=2*m
    poor=[i for i in range(len(deg)) if i not in rich and i not in marked]
    order=rich[:2*m]+list(marked)+rich[2*m:]+poor
    assert sorted(order)==list(range(len(deg)))
    place={v:i for i,v in enumerate(order)}
    for i in order[:m]: minor.remove((i,))
    pool=b
    for j in sorted(max(place[a] for a in t) for t in minor)[::-1]:
        pool-=1
        assert pool//m>j//m
    assert pool>=m
    return len(poor)


def orders():
    rng=Random(6874)
    counts=Counter()
    for m in range(2,22,2):
        for _ in range(300):
            # Mark a unique pair of degrees two and three. Other degrees
            # can repeat. Force both marked sites to be nonrich.
            n=4*m+30
            t=rng.randrange(1,2*m+2)
            tall=[(0,1),(0,1)]+[(n-i-1,n-i-2) for i in range(0,t,2)]
            deg=[2,3]+[rng.randrange(4,11) for _ in range(n-2)]
            for i in range(n-1,n-t-1,-1):
                tall.extend([(i,2),(i,3)])
                deg[i]=4
            deg[2]+=t
            deg[3]+=t
            if sum(deg)-sum(len(J)-1 for J in tall)<5*len(tall)+2*m: continue
            for marked in ([],[0,1]):
                for k in (0,1):
                    if k: deg[0],deg[1]=deg[1],deg[0]
                    poor=check(deg,tall,m,marked)
                    counts[bool(marked)]+=1
    print("assignments with and without marks",counts[True],counts[False])


def projection():
    # q=1, first two blocks rich, marked pair at positions 4,5.
    # It contributes all the columns of both taller minors.
    b=24
    deg=[4,4,4,4,2,3]
    assert sum(deg)==21
    tests=[]
    targets=[]
    for switched in (False,True):
        a=list(range(b))
        d=deg[:]
        if switched:
            a[4]=5
            d[4],d[5]=d[5],d[4]
        small=[(i,) for i,v in enumerate(d) for _ in range(v-2*(i>=4))]
        G=small+[(4,5),(4,5)]
        base=Counter([3*i for i in a]+[3*t[0]+1 for t in small])
        terms=Counter()
        for c,u in det((1,2),(4,5)):
            for h,v in det((1,2),(4,5)):
                z=base+Counter(u+v)
                terms[tuple(z[i] for i in range(3*b))]+=-2*c*h
        targets.append(terms)
        G.remove((0,))
        G.remove((1,))
        factors=[det((0,1),(0,1))]*2
        pool=a[2:]
        for J in sorted(G,key=max,reverse=True):
            i=pool.pop()
            assert i//2>max(J)//2
            # The imported routine uses increasing site order. Move the
            # later column back to the front in the stacked determinant.
            terms=det(tuple(range(1+len(J))),(i,)+J)
            factors.append([((-1)**len(J)*c,v) for c,v in terms])
        factors.extend(det((0,),(i,)) for i in pool)
        tests.append(factors)
    mons=sorted(set().union(*targets))
    A=Matrix([[g[x] for x in mons] for g in targets])
    B=Matrix([[coeff(f,x) for x in mons] for f in tests])
    assert A==B and B.rank()==2 and (A*B.T)[0,1]==0
    print("third block with both marked sites nonrich, two independent columns")


if __name__=='__main__':
    for r in range(2,10): initial(r)
    orders()
    projection()
