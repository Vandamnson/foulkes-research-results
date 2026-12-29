"""Exact checks for the binary forms in Section 5.1."""
from itertools import product


def discriminant(a,b,c,d):
    return b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d


def at(v,t):
    a,b,c,d=v
    return discriminant(t*a,t*b,1+t*c,t*d)


checks=0
for v in product(range(-4,5),repeat=4):
    f=[at(v,t) for t in range(-2,3)]
    linear=(f[0]-8*f[1]+8*f[3]-f[4])
    quadratic=(-f[0]+16*f[1]-30*f[2]+16*f[3]-f[4])
    a,b,c,d=v
    assert linear==-48*a
    if not a:
        assert quadratic==24*b*b
    checks+=1
print("discriminant line checks",checks)


def coefficient(edges,x_counts):
    total=0
    for chosen in product([0,1],repeat=len(edges)):
        powers=[0]*len(x_counts)
        for edge,index in zip(edges,chosen):
            powers[edge[index]]+=1
        if tuple(powers)==x_counts:
            total+=(-1)**sum(chosen)
    return total


first=[(0,1),(0,1),(0,2),(1,2)]
second=list(product(range(2),range(2,5)))
for edges,counts,wanted in [(first,(1,1,2),-2),(second,(0,0,2,2,2),1)]:
    c=coefficient(edges,counts)
    assert c==wanted
    assert len(edges)==len(counts)+1
    print("binary pairing coefficient",c,"order",len(edges))

# Derivative orders detecting at least two occurrences of x.
tested=0
for n in range(3,50):
    for a in range(2,n+1):
        b=n-a
        remaining=min(3,a)
        assert b>=3-remaining and remaining>=2
        removed=(a-remaining,b-(3-remaining))
        assert min(removed)>=0 and sum(removed)==n-3
        tested+=1
print("monomial contraction witnesses",tested)
