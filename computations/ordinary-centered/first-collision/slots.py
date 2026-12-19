"""Check the symmetric tensor cancellation by direct polarization in two transverse letters."""
from itertools import combinations,combinations_with_replacement
from math import prod
from random import Random
from functools import cache

def test(p,k,rng):
    r=k+1
    n=p+k
    z=[(rng.randrange(1,10),rng.randrange(-4,5),rng.randrange(-4,5)) for _ in range(p-1)]
    z.append(tuple(-sum(row) for row in zip(*z)))
    # A form on two letters given by its values on basis arguments.
    f=[rng.randrange(-6,7) for i in range(r+1)]
    free=[(1,rng.randrange(-4,5),rng.randrange(-4,5)) for _ in range(k)]
    sites=z+free
    u=prod(t[0] for t in z)
    @cache
    def eval_top(indices):
        assert len(indices)==r
        vals=[1]
        for i in indices:
            _,x,y=sites[i]
            vals=[x*v+y*w for v,w in zip(vals+[0],[0]+vals)]
        return sum(v*w for v,w in zip(f,vals))
    total=0
    for j in range(r+1):
        # Formula (3) gives each coefficient. Use every subset of the n
        # positions once when evaluating the final multilinear polarization.
        for chosen in combinations(range(n),j):
            c=0
            for more in combinations_with_replacement(range(p),r-j):
                den=prod(sites[i][0] for i in more)
                assert u**r%den==0
                c+=(u**r//den)*eval_top(tuple(sorted(chosen+more)))
            total+=(-1)**(r-j)*c*prod(v[0] for i,v in enumerate(sites) if i not in chosen)
    assert total==0

def multiplicities(p):
    # Compare the elementary generator count with scalar orbit counts
    # before and after removing a single mean coordinate.
    d=16
    coeff=[1]+[0]*d
    for j in range(2,p+1):
        for i in range(j,d+1):coeff[i]+=coeff[i-j]
    def partitions(val,parts,top):
        if not val:return 1
        if not parts:return 0
        return sum(partitions(val-i,parts-1,i) for i in range(1,min(val,top)+1))
    raw=[partitions(i,p,i) for i in range(d+1)]
    assert coeff==[x-y for x,y in zip(raw,[0]+raw)]
    return coeff

if __name__=='__main__':
    rng=Random(791)
    print('p polarizations coefficients-in-extra-degrees-0-to-16')
    for p in range(3,9):
        for k in range(4):
            for _ in range(2):test(p,k,rng)
        print(p,8,*multiplicities(p))
