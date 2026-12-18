"""Test the one-site derivative directly on products of initial minors."""
from characters import partitions,strips,free,centered,cache
from direct import det
from quotient import Eliminate,P
from itertools import product
from math import prod, isqrt
from random import Random

@cache
def tableaux(lam,content):
    if len(lam)>len(content):return ()
    if len(content)==1:return (((0,),)*lam[0],) if len(lam)==1 else ()
    out=[]
    for prev in strips(lam,content[-1]):
        if not prev:continue
        for u in tableaux(prev,content[:-1]):
            slots=list(u)+[()]*(lam[0]-prev[0])
            for i,z in enumerate(lam):
                v=prev[i] if i<len(prev) else 0
                for j in range(v,z):slots[j]+=(len(content)-1,)
            out.append(tuple(slots))
    return tuple(out)

def columns(n,mu):
    d=sum(mu)-n
    for b in partitions(d,d,d//2):
        if b[-1]==1:continue
        for tab in tableaux(mu,(n,)+b):
            assert sum(c[0]==0 for c in tab)==n
            yield b,tab

def evaluate(n,mu,cols,rng):
    while True:
        z=[tuple(rng.randrange(1,P) for _ in mu) for _ in range(n-2)]
        z.append(tuple(-sum(row)%P for row in zip(*z)))
        if z[-1][0]:break
    # Last donor direction is free. Only the first n-1 sites carry power sums.
    z.append(tuple(rng.randrange(1,P) for _ in mu))
    inv=[pow(v[0],-1,P) for v in z]
    @cache
    def minor(rows):
        if len(set(rows))!=len(rows):return 0
        k=len(rows)
        return det([z[i][:k] for i in rows])%P
    @cache
    def polar(tails):
        if not tails:return 1
        # Assign the nontrivial donor columns to distinct sites. Pure
        # first-letter columns fill the rest. A common product of all first
        # coordinates is omitted. The omitted factorial is a column scalar.
        ways=[1]+[0]*((1<<len(tails))-1)
        for i in range(n):
            v=[minor((i,)+w)*inv[i]%P for w in tails]
            for mask in reversed(range(1,len(ways))):
                ways[mask]=(ways[mask]+sum(x*ways[mask^(1<<j)] for j,x in enumerate(v)
                                           if mask>>j&1))%P
        return ways[-1]
    row={}
    for index,(profile,tab) in enumerate(cols):
        order=[w[1:] for w in tab if w[0]==0 and len(w)>1]
        alone=[w for w in tab if w[0]!=0]
        value=0
        for assignment in product(range(n-1),repeat=len(profile)):
            # Repeated sites in a column kill the determinant.
            h=(-1,)+assignment
            if len(set(h[i] for i in tab[0]))<len(tab[0]):continue
            data=tuple(sorted(tuple(h[j] for j in w) for w in order))
            term=prod(minor(tuple(h[j] for j in w)) for w in alone)
            if term:value+=term*polar(data)
        row[index]=value%P
    return row

def check(n,mu):
    expected=sum(centered(n-1,v) for v in strips(mu,n))
    assert expected==sum(free(v) for v in strips(mu,n))
    if expected==0:return
    cols=list(columns(n,mu))
    rng=Random(3571*n+sum((j+1)*v for j,v in enumerate(mu)))
    E=Eliminate()
    for _ in range(expected+5):
        E.add(evaluate(n,mu,cols,rng))
        if len(E.rows)==expected:break
    print(n,mu,len(cols),expected,len(E.rows),flush=True)
    assert len(E.rows)==expected

if __name__=='__main__':
    assert all(P%i for i in range(2,isqrt(P)+1))
    print('prime',P)
    print('n tail columns character rank')
    n=7
    for m in range(n,3*n-4):
        for tail in partitions(3*n-5-m,m,n-3):
            if len(tail[1:])>2 or sum(tail[1:])>4:check(n,(m,)+tail)
    for mu in ((8,3,2,2,2,2),(9,2,2,2,2,2),(8,4,4,3)):
        check(8,mu)
