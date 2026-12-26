"""Check all ordered weights for the exceptional list at K=14, N=5."""
from math import comb,lcm
from itertools import combinations


def projection(d,h):
    # Diagonal coefficient by divided powers in the sl2 projector,
    # multiplied by lcm(1,...,15).
    z=[1]
    for x,y in zip(d,h):
        row=[comb(y,j)*comb(x+j,j) for j in range(y+1)]
        r=[0]*(len(z)+y)
        for i,c in enumerate(z):
            for j,a in enumerate(row):r[i+j]+=c*a
        z=r
    w=lcm(*range(1,len(z)+1))
    return sum((-1)**j*c*(w//(j+1)) for j,c in enumerate(z))


def main():
    d=(2,2,3,3,4)
    positive=zero=0
    for bars in combinations(range(18),4):
        edges=(-1,)+bars+(18,)
        h=tuple(y-x-1 for x,y in zip(edges,edges[1:]))
        assert sum(h)==14
        v=projection(d,h)
        assert v>=0 and (v>0)==all(x+y<=14 for x,y in zip(d,h))
        positive+=v>0
        zero+=v==0
    assert positive+zero==comb(18,4)
    print('first exponents',d,'positive',positive,'zero by width',zero)
    count=0
    for i,x in enumerate(d):
        for j,y in enumerate(d):
            if i==j:continue
            assert x+2*y-1<14-x+1
            count+=1
    print('ordered pairs of distinct centers',count)


if __name__=='__main__':main()
