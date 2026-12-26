"""Enumerate marked sets up to row and label permutations and expand paired tests."""
from collections import deque,Counter
from functools import lru_cache
from math import factorial
from itertools import product


def profiles(n,m):
    if not n:
        yield ()
        return
    for a in range(1,min(n,m)+1):
        for tail in profiles(n-a,a):yield (a,)+tail


def force(d,t,z):
    # A marked column appears once in a prescribed minor, and once among
    # the new columns. Unmarked extra columns occur only as new columns.
    z=z+(0,)*(d-len(z))
    free=deque(range(t,d))
    allocated=0
    rows=[]
    for c in z:
        i=free.popleft()
        block=tuple(range(allocated,allocated+c))
        assert i not in block
        rows.append((i,)+block)
        free.extend(block)
        allocated+=c
    assert not free and allocated==t
    assert sorted(row[0] for row in rows)==list(range(d))
    # Count all choices with each extra column supplying A exactly once.
    @lru_cache(None)
    def match(a,mask):
        if a<0:return int(mask==0)
        return sum(match(a-1,mask^(1<<i)) for i in rows[a] if mask>>i&1)
    assert match(d-1,(1<<d)-1)==1
    counts=Counter(z)
    return (factorial(d)//prod(factorial(v) for v in counts.values()))*(
            factorial(t)//prod(factorial(v) for v in z))


def prod(values):
    out=1
    for v in values:out*=v
    return out


def tests():
    total=0
    for d in range(2,17,2):
        count=0
        for t in range(d):
            restored=0
            for z in profiles(t,t):
                restored+=force(d,t,z)
                count+=1
            assert restored==d**t
        total+=count
        print('extra columns',d,'occupancy lists',count)
    print('all lists',total)


def signed_pairs():
    # Place A in the first or second position of each bracket. Count
    # assignments with one A and one Y at every extra column.
    for d in range(2,17,2):
        coefficient=0
        for z in product((0,1),repeat=d):
            if all(z[i]+z[i+1]==1 for i in range(0,d,2)):
                coefficient+=(-1)**sum(z)
        assert coefficient==(-2)**(d//2)
        print('paired columns',d,'signed coefficient',coefficient)


if __name__=='__main__':
    tests()
    signed_pairs()
