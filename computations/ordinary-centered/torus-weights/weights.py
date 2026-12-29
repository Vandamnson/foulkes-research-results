"""Checks on the two rotation tests and an obstruction with a large degree."""
from itertools import product,combinations,permutations
from functools import lru_cache


def add(seq):
    return tuple(sum(v[i] for v in seq) for i in range(3))


def heavy(v,threshold):
    return sum(v)+3>threshold


def good(seq,m):
    return min(add(seq))>=0 and any(heavy(v,m) for v in seq)


def two(seq,m):
    return good(seq,m) and sum(a>0 for a in add(seq))>=2


def packing(seq,m):
    masks=[]
    for k in range(1,len(seq)+1):
        for subset in combinations(range(len(seq)),k):
            mask=sum(1<<i for i in subset)
            if any(b&mask==b for b in masks):
                continue
            if good([seq[i] for i in subset],m):
                masks.append(mask)
    @lru_cache(None)
    def disjoint(active):
        return max([0]+[1+disjoint(active^b) for b in masks if b&active==b])
    return disjoint((1<<len(seq))-1)


# Six disjoint good pairs, with one heavy per pair.
for d in range(4,8):
    seq=[(d-2,-1,0),(-1,1,0)]*6
    assert packing(seq,d-1)==6
    assert packing(seq,d)==0
    if d>3:
        assert all(two([seq[0],seq[1],(0,1,-1),(0,0,1)],m)
                   for m in range(3,d))
print("six disjoint pairs and threshold checks passed")

# Planar oriented-heavy pairing and a two-coordinate helper construction.
pairs=triples=0
for m in range(3,9):
    for u in range(m-1,12):
        a=(u,-1,0)
        assert heavy(a,m)
        for x,y in product(range(-1,10),range(1,10)):
            assert good([a,(x,y,0)],m)
            pairs+=1
        for y,z in product(range(3,12),repeat=2):
            assert two([a,(-1,y,-1),(-1,-1,z)],m)
            triples+=1
print("planar pairs",pairs,"two-coordinate witnesses",triples)

# At s=1 many heavy labels can lack even a single good subset.
# Work with multiplicities rather than individual labels.
for n in (4,5,8,12,24,48,96):
    a,b,c=(2,-1,0),(-1,0,0),(-1,n-1,-1)
    seq=[a]*n+[b]*(2*n)+[c]
    assert add(seq)==(-1,-1,-1)
    assert sum(heavy(v,3) for v in seq)==n+1
    assert max(sum(v)+3 for v in seq)==n
    for i,j,k in product(range(n+1),range(2*n+1),range(2)):
        if i+k:
            assert min(2*i-j-k,-i+(n-1)*k,-k)<0
    print("obstruction: H",n+1,"D",n,"good subsets 0")

# The three nonzero cubic normal weights together preserve the total.
for v in permutations((2,-1,-1)):
    assert not heavy(v,3)
assert add(set(permutations((2,-1,-1))))==(0,0,0)
print("normal cubic weights verified")
