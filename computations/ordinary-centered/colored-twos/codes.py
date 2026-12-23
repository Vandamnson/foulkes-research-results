"""Walsh labels, row-sum estimates, and a small orbit decoding test."""
from itertools import combinations, permutations
from random import Random
from fractions import Fraction as Q


def walsh(h,i):
    v = 0
    for j in range(h):
        v |= ((i&j).bit_count()&1)<<j
    return v


def word(h,index):
    i, j, k = index//(h*h), index//h%h, index%h
    assert i<h
    return sum(walsh(h,t)<<(u*h) for u,t in enumerate((i,j,k,i^j^k)))


def check(q):
    m = (q//2+1)*2
    s = q//2
    h = 1<<((s//4).bit_length()-1)
    assert h**3 >= 1100*m and 2*h*10 >= q and 2*h<=s//2
    rng = Random(q)
    sample = [0,1,2,h,h+1,h*h-1,h*h,h*h+1,1100*m-1]
    sample.extend(rng.sample(range(2*h*h,1100*m-1),128))
    values = [word(h,i) for i in sample]
    values.extend([x^((1<<s)-1) for x in values])
    assert len(set(values))==len(values)
    distance = min((x^y).bit_count() for x,y in combinations(values,2))
    assert 2*distance*10 >= q
    assert Q(5,3)*(1+2200*m*Q(2,5)**(q//10)) < 3
    print('q h pair_count sample_signed min_half_L1:',q,h,1100*m,len(values),min(2*distance,s))


def small_orbits():
    # Use two different complementary pairs in four core letters.
    # The two have the same shape under permutations of core letters.
    a,b = (2,2,0,0),(2,0,2,0)
    mon = lambda x: tuple(2-i for i in x)
    pats = [a,mon(a),b,mon(b),(1,1,1,1)]
    def enc(u,v):
        counts = [u,u,v,v,1]
        return [tuple((c,tuple(x[i] for i in p)) for c,x in zip(counts,pats))
                for p in permutations(range(4))]
    def lost(u,v):
        seen = {}
        for items in enc(u,v):
            key = tuple(sorted(items))
            group = frozenset(x for c,x in items[:2])
            if key in seen and seen[key]!=group:
                return True
            seen[key] = group
        return False
    assert lost(1,1) and not lost(1,2)
    print('equal frequencies can exchange two groups, distinct frequencies separate them')


if __name__=='__main__':
    for q in (10000,10001,16383,16384,20000):
        check(q)
    small_orbits()
