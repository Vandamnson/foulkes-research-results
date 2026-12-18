"""Exact traces in Young weight stabilizers from torus cycles and Jacobi-Trudi."""
from math import comb,factorial,prod
from itertools import permutations,product
from functools import cache
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'linear-tails'))
from moments import contents,part
assert __debug__


@cache
def integer_weight_trace(beta,cycles):
    # In each (length l, content k) the eigenvalue alphabet is the l-th
    # roots of z. Extract z^k in the Jacobi-Trudi determinant.
    if sum(beta)!=sum(l*k for l,k in cycles): return 0
    data=Counter({(0,)*len(beta):1})
    from cycle import alpha
    for l,k in cycles:
        if not k: continue
        nxt=Counter()
        for z,count in data.items():
            for step in alpha(k,len(beta)):
                y=tuple(i+l*j for i,j in zip(z,step))
                if all(t<=beta[p]+len(beta)-1-p for p,t in enumerate(y)):
                    nxt[y]+=count
        data=nxt
    value=0
    for perm in permutations(range(len(beta))):
        sign=(-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        value+=sign*data[tuple(t-i+perm[i] for i,t in enumerate(beta))]
    return value


@cache
def decompositions(x):
    # trace of powers of the sum of same-content transpositions
    pairs=[(i,j) for i,t in enumerate(x) for j in range(i) if t==x[j]]
    atoms=Counter({tuple(range(len(x))):1})
    rows=[]
    for degree in range(5):
        freq=Counter()
        for p,k in atoms.items():
            seen=set()
            cycles=[]
            for i,t in enumerate(x):
                if i in seen: continue
                j=i; size=0
                while j not in seen:
                    seen.add(j)
                    j=p[j]; size+=1
                if t: cycles.append((size,t))
            freq[tuple(sorted(cycles))]+=k
        rows.append(freq)
        nxt=Counter()
        for p,k in atoms.items():
            for i,j in pairs:
                z=list(p)
                z[i],z[j]=z[j],z[i]
                nxt[tuple(z)]+=k
        atoms=nxt
    return rows


def powers(beta,x):
    return [sum(c*integer_weight_trace(beta,y) for y,c in row.items())
            for row in decompositions(x)]


def run():
    comparisons=shift=neg=zero=0
    for N in range(2,6):
        for m in range(1,8):
            for beta in part(m,m):
                if len(beta)>N: continue
                w=contents(beta,N)
                for x in part(m,m):
                    if len(x)>N: continue
                    a=x+(0,)*(N-len(x))
                    y=powers(beta,a)
                    z=powers(beta,a+(0,))
                    assert y[0]==w.get(a,0)
                    r=a.count(0)
                    for j in range(5):
                        assert z[j]==sum(comb(j,l)*r**(j-l)*y[l] for l in range(j+1))
                        comparisons+=1
                    shift+=int(bool(r*y[0]))
                    neg+=int(y[1]<0)
                    zero+=int(y[0]==0)
    print('Weight-space moment identities through power four:',comparisons)
    print('Nontrivial scalar shifts:',shift,'negative first traces:',neg,'absent weights:',zero)


if __name__=='__main__':
    run()

