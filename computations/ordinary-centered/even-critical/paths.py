"""Supplementary tests for the changes of order and the strip projection."""
from math import factorial, isqrt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "critical-factor"))
import chains as gt

assert __debug__
p = gt.P
assert all(p % j for j in range(2,isqrt(p)+1))


def step(i,j,n,v):
    for _ in range(n):
        v = gt.root(i,j,v)
    return v


def swap_at(pattern,k):
    """Use the simple generators before each divided power is normalized."""
    a,b = (sum(pattern[i])-sum(pattern[i-1]) for i in (k-1,k))
    x,y = (k,k+1) if a>=b else (k+1,k)
    r = abs(a-b)
    v = {pattern:1}
    result = {}
    j = 0
    while v:
        factor = (-1)**((min(a,b)+j)%2) * pow(factorial(j)*factorial(j+r), -1, p)
        gt.add(result, step(y,x,r+j,v), factor)
        v = gt.root(x,y,v)
        j += 1
    return result


def change(m,P,i):
    gamma = (P+m-1-i,P,-P-1+i,-P-1,-m-1)
    old = ((-1,), (P-1,-P-1), (P,-P-1,-P-1), (P,P,-P-1,-P-1), gamma)
    inter = old[:3]+((P,-1,-P-1,-P-2),gamma)
    final = old[:2]+((P-1,-1,-P-2),)+inter[3:]
    assert swap_at(old,4).get(inter,0)
    assert swap_at(inter,3).get(final,0)


def recouple(m,P,r,s):
    b,c = m+1+P,m-P
    beta = (b,b,c,c)+(0,)*(m-3)
    gamma = (b+m-1,) + beta[1:] + (0,)
    tau = (b,b-r,c,c-s)+(0,)*(m-5)+(r+s-m,)
    assert len(tau)==m and sum(beta)-sum(tau)==m
    # Twist in the letter dimension before padding the two longer rows.
    def twist(row):
        return tuple(x+m for x in row[:m]) + row[m:]
    tau,beta,gamma = map(twist, (tau,beta,gamma))
    for a,b in [(gamma,beta),(beta,tau)]:
        assert all(x>=z>=y for x,z,y in zip(a,b,a[1:]))
    # The first m-1 rows never change.
    fixed = tuple(tau[:j] for j in range(1,m+1))
    pattern = fixed+(beta,gamma)
    v = {pattern:1}
    proj = {}
    k = m+1
    j = 0
    while v:
        factor = (-1)**j * pow(factorial(j)*factorial(j+2)//2, -1, p)
        gt.add(proj, step(k+1,k,j,v), factor)
        v = gt.root(k,k+1,v)
        j += 1
    assert proj and not gt.root(k,k+1,proj)
    assert any(q[-2][0] == gamma[0] for q in proj)


if __name__ == "__main__":
    counts = [0,0,0]
    for m in range(5,14,2):
        N = m*(m-1)//2
        for P in range(3,m-1,2):
            b,c = m+1+P,m-P
            for i in range(P+1):
                change(m,P,i)
                counts[0] += 1
            for h in range(b-c+1):
                for r in range(c+1):
                    a = N-h-r
                    if a < 0:
                        continue
                    i = max(0,m-1-a)
                    assert 0 <= i <= min(h,P)
                    counts[1] += 1
            if m <= 9:
                for r in range(min(m,b-c)+1):
                    for s in range(min(c,m-r)+1):
                        recouple(m,P,r,s)
                        counts[2] += 1
    print("prime", p)
    print(counts[0], "pairs of swaps")
    print(counts[1], "binary strip containments")
    print(counts[2], "nonzero minimal projections")
