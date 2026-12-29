"""A finite excess test keeping one extra marked position. Python 3.10+."""
from collections import deque
from functools import lru_cache
from itertools import product

@lru_cache(None)
def select(r,s,pool):
    """Pool counts indexed by degree minus one. Regular degree r is free."""
    count = list(pool)
    donors = []
    for j in range(r+1+s):
        minimum = max(1, j-s)
        d = next((i for i in range(minimum,r) if count[i-1]),r)
        if d < r:
            count[d-1] -= 1
        donors.append(d)
    assert all(x<=y for x,y in zip(donors,donors[1:]))
    spare = next((i for i in range(1,r) if count[i-1]),0)
    return s,tuple(donors.count(i) for i in range(1,r+1)),spare

def transitions(r,s,donors,spare):
    h=r+1
    for hits in product(*(range(n+1) for n in donors)):
        m=sum(hits)
        t=s-hits[0]
        if t < -1:
            continue
        pool=tuple(donors[i]-hits[i]+hits[i+1] for i in range(r-1))

        def after(n,used,limit):
            if n<0 or limit<0:
                return
            stock=list(pool)
            if 0<used<r:
                stock[used-1]-=1
            if not spare or used==-1:
                yield select(r,n,tuple(stock))
            else:
                for d in range(spare,spare+1+min(limit,1)):
                    yield select(r,n,tuple(v+int(i==d) for i,v in enumerate(stock,1)))

        yield from after(t+1,0,m-h)             # external
        yield from after(t,0,1)                 # internal outside donors and spare
        if spare:
            yield from after(t,-1,m+spare-h)   # receiver at spare
        for d in range(1,r+1):                  # receiver at donor
            if donors[d-1] > hits[d-1]:
                yield from after(t,d,m+d-h)

def check(r,bound):
    initial=select(r,0,(0,)*(r-1))
    known={initial}
    queue=deque([initial])
    while queue:
        for nxt in transitions(r,*queue.popleft()):
            assert 0<=nxt[0]<=bound,nxt
            if nxt not in known:
                known.add(nxt)
                queue.append(nxt)
    assert all(sum(d) == r + 1 + s for s,d,z in known)
    assert all(sum(d[:k]) <= s+k+1 for s,d,z in known for k in range(1,r))
    if r == 3:
        assert min(d[0] for s,d,z in known if s == 2) == 3
    return known

if __name__=='__main__':
    for r,b in enumerate((1,2,4,7),2):
        states=check(r,b)
        assert len(states) == (6,33,205,1380)[r-2]
        assert max(x[0] for x in states) == b
        print(f"rank {r}: {len(states)} states, maximum excess {b}")
        if r==3:
            print("rank 3 states at excess 2 (donor counts, spare degree or 0):")
            for s,d,z in sorted(states):
                if s == 2:
                    print(d, z)
