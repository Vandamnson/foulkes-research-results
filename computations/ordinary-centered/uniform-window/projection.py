"""Exact normalized errors, column balancing and trace bounds for shifted powers."""
from collections import Counter
from fractions import Fraction as Q
from math import comb


def error(s,b,e,L):
    # One diagonal and two other entries, with degree s or s+2.
    seq = [s]*b+[s+2]*e
    m = sum(seq)+(s-1)*L
    poly = Counter({(0,0):1})
    for p in seq:
        nxt = poly.copy()
        for (i,j),n in poly.items():
            nxt[i+p,j] += n
            nxt[i,j+p] += n
        poly = nxt
    return sum(Q(n*n,comb(m,i)*comb(m-i,j))
               for (i,j),n in poly.items() if i+j)


def check(f,k,s,M,H):
    assert M>=H
    b = [2*((M+f-i-1)//f) for i in range(f)]
    lists = f//k
    e = [(H+lists-i//k-1)//lists if i<k*lists else 0 for i in range(f)]
    assert sum(b)==2*M and sum(e)==k*H
    a = [s*x+(s+2)*y for x,y in zip(b,e)]
    A = 8*(s+2)*(1+max(x+y for x,y in zip(b,e)))
    L = [(A-t+s-2)//(s-1) for t in a]
    m = [t+(s-1)*v for t,v in zip(a,L)]
    assert A<=min(m)<=max(m)<A+s
    assert sum(L)<=100*(k+2)*(M+f)
    assert sum(m)+sum(L)==s*sum(L)+sum(a)
    # Exact expectation, splitting each label class into ten blocks.
    expectation = Q(0)
    for i in range(k):
        for j in range(10):
            group = m[i+j*k::10*k]
            n = len(group)
            if n:
                expectation += sum(x*x for x in group)-Q(sum(group)**2,n)
                expectation += (n-1)*sum(group)
    assert 0<=expectation<=f*s*s+f*sum(m)
    assert 8*expectation<=(100*(k+3)*(M+f**3))**2


if __name__ == "__main__":
    trials = 0
    for f in (24,37,81,164,309):
        for s in (f-6,f-2,f,f+3,f+8):
            for k in (3,4,5,7,12):
                for M in (0,1,345,10**6,10**60):
                    check(f,k,s,M,2*M//3)
                    trials += 1
    print("balanced interior column lists and Casimir expectations",trials)
    for f in (24,37,64):
        for s in (f-6,f-2,f,f+3):
            b,e = 3,4
            L = (8*(s+2)*(1+b+e)-s*b-(s+2)*e+s-2)//(s-1)
            before,after = error(s,b,e,0),error(s,b,e,L)
            assert before>1 and 0<after<Q(1,f**8)
    print("12 exact two-degree column expansions, squared errors below f^-8")
