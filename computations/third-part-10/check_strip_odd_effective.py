"""Ordinary odd bracket multipliers on a linear interval. See strip-odd-effective.txt."""
from collections import defaultdict
from math import comb
from operator import add
from fractions import Fraction as F
from functools import cache
from check_small_odd_transfer import partial, shifted_check

@cache
def sub(h):
    A = [{0: 1}] + [defaultdict(int) for _ in range(h)]
    for j in range(h):
        for s in reversed(range(j + 1)):
            for v, c in A[s].items():
                A[s + 1][v + j] += c
    return A

@cache
def data(h, s):
    W = partial(h)
    L = W[0][0]
    B = defaultdict(F)
    A = sub(h)[s]
    assert sum(A.values()) == comb(h, s)
    c0 = -h * (h - 1) // 2 - s
    mom = [sum((c * (c0 + j) ** t for j, c in A.items())) for t in range(len(L))]
    for t in range(len(L)):
        B[t] = (-1) ** s * sum((L[u] * comb(u, t) * mom[u - t] for u in range(t, len(L))))
    return B

@cache
def cost(h):
    W = partial(h)
    E = defaultdict(F)
    for d in range(2, h + 1):
        B = W[d - 1]
        for t in range(len(B[0])):
            U = max(abs(b[t]) for b in B)
            E[t] += U * h ** t * 2 ** (h - 1)
    return E

def poly(r, c):
    Z = defaultdict(F)
    for h, sign in [(r, 1), (r - 1, -1)]:
        for s in range((h - c + 1) // 2):
            b = h - 2 * s - c
            a = b - 1
            for t, d in data(h, s).items():
                for j in range(t + 1):
                    u = sign * d * comb(t, j) * b ** (t - j)
                    for v in range(j + 1):
                        Z[v, j - v] += u * comb(j, v) * a ** v * b ** (j - v)
        for t, d in cost(h).items():
            for j in range(t + 1):
                for v in range(j + 1):
                    Z[v, j - v] -= d * comb(t, j) * comb(j, v)
    return Z



def finite():
    rows=[[1]]
    labels=pairs=0
    for M in range(1,350):
        if M<=174:
            rows.append([1])
        for r in range(min(174,M-1),0,-1):
            a,b=rows[r],rows[r-1]
            k=M-r
            rows[r]=a[:k]+list(map(add,a[k:],b))+b[len(a)-k:]
        if M<19 or M%2==0:
            continue
        p=M//2
        N=(p+1)|1
        for r in range(3,p+1):
            a,b=rows[r],rows[r-1]
            D=r*(M-r)//2
            assert len(a)==2*D+1 and sum(a)==comb(M,r)
            for H in range(N-2,2*M-2,2):
                i=D-(H-1)//2
                j=i-(p+1-r)
                x=(a[i] if i>=0 else 0)-(a[i-1] if i>0 else 0)
                y=(b[j] if j>=0 else 0)-(b[j-1] if j>0 else 0)
                assert x>=y,(M,r,H,x,y)
                labels+=1
            pairs+=1
    print('Direct comparison for 19<=M<=349:',pairs,'pairs and',labels,'odd lengths')

def run():
    finite()
    n=0
    for r in range(3,32):
        for c in range(2):
            Z=poly(r,c)
            for swap in ([False,True] if c else [False]):
                shifted_check(Z,85,swap)
                n+=1
    print('For M>=351, shifted polynomial bounds at r=3 through 31:',n)
if __name__=="__main__":
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()
