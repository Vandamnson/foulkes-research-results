"""Exact packet and sampling checks. Scores are scaled by 100.
The examples model tensor positions after splitting and identification.
"""
from itertools import product,combinations_with_replacement
from collections import Counter
from random import Random

def score(k,N,R,H):
    s=N-k
    t=R-k
    return H*100-56*max(s,0)+110*min(s,0)-40*max(t,0)+110*min(t,0)

for s,t,b in product(range(-40,41),range(-40,41),range(1,21)):
    assert score(0,s+b,t+b,b)-score(0,s,t,0)>=4*b
print('High-label gains tested',81*81*20)

# Assigned types of small packets: degree-1, degree-2, designated cubic,
# additional cubic positions. The last type contributes only to k.
types=[]
for a,b,c,e in product(range(10),range(5),range(4),range(4)):
    n=a+2*b+3*(c+e)
    if n%3==0 and 0<n<=9:
        types.append((n//3,a+b+c,b+c,c,e))

def add(pieces):
    return tuple(map(sum,zip(*pieces))) if pieces else (0,0,0,0,0)

def cone(s,t,v):
    k,N,R,_,_=v
    return s*(N-k)>=0 and t*(R-k)>=0

def minimal_partition(s,t,items):
    # Partition into inclusion-minimal groups on this finite instance.
    if not items:
        return []
    allids=range(1<<len(items))
    for bits in allids:
        if bits in (0,(1<<len(items))-1):
            continue
        a,b=[],[]
        for j,item in enumerate(items):
            (a if bits>>j&1 else b).append(item)
        if cone(s,t,add(a)) and cone(s,t,add(b)):
            return minimal_partition(s,t,a)+minimal_partition(s,t,b)
    return [items]

total=Counter()
for items in combinations_with_replacement(types,3):
    k,N,R,H,e=add(items)
    s,t=(1 if N>=k else -1),(1 if R>=k else -1)
    groups=minimal_partition(s,t,items)
    assert score(k,N,R,H)==sum(score(*add(g)[:4]) for g in groups)
    total[len(groups)]+=1
print('Small packet partitions by group count',sorted(total.items()))

rng=Random(301)
runs=0
events=0
# Select equally likely subsets of actual groups, not fractions of each.
for s,t in ((1,1),(1,-1),(-1,-1)):
    available=[v for v in types if cone(s,t,v)]
    for _ in range(400):
        gs=[rng.choice(available) for _ in range(rng.randint(2,7))]
        k,N,R,H,e=add(gs)
        if H==0 or e==0:
            continue
        designated=[j for j,v in enumerate(gs) for _ in range(v[3])]
        more=[set() for _ in designated]
        for i,v in enumerate(gs):
            for _ in range(v[4]):
                more[rng.randrange(H)].add(i)
        eligible=sum(bool(extra-{j}) for j,extra in zip(designated,more))
        den=1<<len(gs)
        expected=earned=0
        for bits in range(den):
            chosen={j for j in range(len(gs)) if bits>>j&1}
            ka,na,ra,ha,_=add([gs[j] for j in chosen])
            gain=sum(j not in chosen and bool(extra&chosen)
                     for j,extra in zip(designated,more))
            earned+=gain
            assigned=score(ka,na,ra,ha)
            actual=score(ka,na+gain,ra+gain,ha+gain)
            assert actual>=assigned+4*gain
            expected+=actual
            events+=1
        assert 4*earned>=eligible*den
        assert 2*expected>=(score(k,N,R,H)+2*eligible)*den
        runs+=1
print('Individually checked samples',events,'in',runs,'identified examples')
