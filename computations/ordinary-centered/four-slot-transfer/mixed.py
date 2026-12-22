"""Exact expansion of (14), with two independently differentiated determinants."""
from collections import Counter
from functools import cache
from itertools import permutations
from math import prod
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'plane-transfer'))
from ranks import multisets,transferred,powers
from average import parity,delta,square,combine
assert __debug__

@cache
def second(u,Y):
    # Y has normalized alternation on entry and normalized symmetry on exit.
    # The normalized alternating sum gives the symmetric mean of the
    # derivative of one word, since the determinant changes by the sign.
    M=(u,)+Y
    out=Counter()
    for order in permutations(range(len(M))):
        c=prod(m[i] for m,i in zip(M,order))
        if c:
            N=tuple(tuple(v-(i==j) for i,v in enumerate(m))
                    for m,j in zip(M,order))
            out[N[0],tuple(sorted(N[1:]))]+=parity(order)*c
    return {k:v for k,v in out.items() if v}

def left(M):
    # Sum over a+1 cosets, then apply Delta_x and Delta_u. Both sides
    # are multiplied by a to avoid division when separating out x.
    first=Counter()
    for (v,N),c in transferred(M).items():
        U=(v,)+N
        for i,u in enumerate(U):
            others=tuple(sorted(U[:i]+U[i+1:]))
            for W,k in delta(others,False).items():
                first[u,W]+=c*k
    out=Counter()
    for (u,W),k in first.items():
        if not k:
            continue
        for j,x in enumerate(W):
            for (v,Y),b in second(u,W[:j]+W[j+1:]).items():
                out[v,x,Y]+=(-1)**j*k*b
    return {t:c for t,c in out.items() if c}

@cache
def receive(Y):
    if not Y:
        raise AssertionError('test starts with d=2')
    return transferred(Y)

def right(M):
    pos=Counter()
    inv=Counter()
    for W,c in square(M).items():
        for j,x in enumerate(W):
            Y=W[:j]+W[j+1:]
            for (u,V),k in receive(Y).items():
                pos[u,x,V]+=c*k
                pos[x,u,V]+=c*k
            # Evaluate the sum of inverse terms by omitting a derivative,
            # then interchanging the distinguished slot and receiver.
            for i,u in enumerate(Y):
                for (z,Z),b in receive(Y[:i]+Y[i+1:]).items():
                    inv[u,x,tuple(sorted((z,)+Z))]+=c*b
    return pos,inv

def check(a):
    X=list(multisets(a,a,a+1,(a+1,)*a))
    rng=Random(339+a)
    if a==4:
        X=rng.sample(X,90)
    X.extend(tuple(sorted(rng.choices(powers(a,a+1),k=a))) for i in range(12))
    passed=nonzero=both=0
    for M in X:
        z=left(M)
        f,g=right(M)
        both+=bool(any(f.values()) and any(g.values()))
        combine(f,g,-1)
        assert z=={k:c for k,c in f.items() if c}
        passed+=1
        nonzero+=bool(z)
    assert both>0 and nonzero>0
    print('a',a,'orbit tests',passed,'nonzero',nonzero,'both terms active',both,flush=True)

if __name__=='__main__':
    check(3)
    check(4)
