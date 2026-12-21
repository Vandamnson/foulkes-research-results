"""Binary evaluation ranks by transvectants and integer reduction.

A full minor modulo a prime certifies a nonzero integer minor. Smaller
ranks are reported only as diagnostic information for this specialization.
"""
from collections import defaultdict
from functools import cache
from math import comb, factorial
from random import Random

prime = 1000003


@cache
def falling(n,k):
    return factorial(n)//factorial(n-k) if n>=k else 0


def transvection(a,F,i,l):
    # F times x^(i-j) y^j, taking the l-th transvectant.
    out = []
    for j in range(i+1):
        row = []
        for k,x in enumerate(F):
            s = j+k-l
            if not 0<=s<=i+a-2*l:
                continue
            coeff = sum((-1)**r*comb(l,r)*falling(i-j,l-r)*falling(j,r)*
                        falling(a-k,r)*falling(k,l-r) for r in range(l+1))
            if coeff%prime and x:
                row.append((s,coeff*x%prime))
        out.append(row)
    return out


def insert(basis,v):
    for j in sorted(basis):
        k = v[j]%prime
        if k:
            v = [(x-k*y)%prime for x,y in zip(v,basis[j])]
    for j,k in enumerate(v):
        if k%prime:
            q = pow(k,-1,prime)
            basis[j] = tuple(y*q%prime for y in v)
            return


def grid(a,bound):
    rnd = Random(8800+a)
    F = [rnd.randrange(1,prime) for _ in range(a+1)]
    states = {0:{0:(1,)}}
    hits = {}
    maps = {}
    for n in range(1,bound+1):
        nxt = defaultdict(dict)
        for i,base in states.items():
            for l in range(min(i,a)+1):
                w = i+a-2*l
                if w>min(3*a,(bound-n+2)*a) or len(nxt[w])==w+1:
                    continue
                if (i,l) not in maps:
                    maps[i,l] = transvection(a,F,i,l)
                for p in base.values():
                    v = [0]*(w+1)
                    for z,col in zip(p,maps[i,l]):
                        if z:
                            for s,c in col:
                                v[s] += z*c
                    insert(nxt[w],v)
                    if len(nxt[w])==w+1:
                        break
        states = nxt
        targets = range((a*n)%2,2*a+1,2)
        hits[n] = (sum(len(states[j])==j+1 for j in targets),len(targets))
    return hits


if __name__=="__main__":
    assert all(prime%k for k in range(2,1001))
    successes = total = 0
    for a in (8,9,10,11,12,13,14,15):
        hits = grid(a,10)
        assert hits[1][0]==0
        print("Degree",a,"full target ranks at site counts 5 through 10",
              " ".join(f"{x}/{y}" for n,(x,y) in hits.items() if n>=5))
        for n,(x,y) in hits.items():
            if n>=5:
                successes += x
                total += y
    print("Certified ranks",successes,"of",total,"requested")
