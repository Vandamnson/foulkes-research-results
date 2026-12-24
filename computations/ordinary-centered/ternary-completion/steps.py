"""Unequal changes of inner and outer degree on finite examples."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-exterior"))
from check import mixed, reference, distinct, raw
from exact import shifted
assert __debug__


@cache
def value(n,c,r,tail):
    lam = (n*c-sum(tail),)+tail
    assert lam[0] >= lam[1] and len(lam) <= n
    ans = reference(lam,n,c)
    method = mixed if r%2 else shifted
    assert method(lam,n,c,r) == ans
    return ans


def ceilratio(a,b):
    return (a+b-1)//b


def small():
    totals = Counter()
    bad = None
    for a,b,r in [(4,7,2), (5,7,2), (6,9,2), (4,7,3), (5,8,3), (6,8,3)]:
        g = b-a
        J = ceilratio(g,r)
        step = [g//J+int(i<g%J) for i in range(J)]
        for up, down in [(0,0), (1,0), (0,1), (1,1), (0,2)]:
            if int(up>0)+int(down>0) > a-3:
                continue
            rows = [r]*(a-3)
            rows[0] += up
            rows[-1] -= down
            while rows and not rows[-1]:
                rows.pop()
            for Q in range(1,4):
                if r+Q+sum(rows) > 14:
                    continue
                for B in range(r+Q,min((a*a-r-Q-sum(rows))//2,12)+1):
                    tail = (B,r+Q)+tuple(rows)
                    n, c = a, b
                    start = cur = value(n,c,r,tail)
                    for e in step:
                        prev = cur
                        n, c = n+1, c-e
                        cur = value(n,c,r,tail)
                        totals["steps"] += 1
                        totals["odd steps" if r%2 else "even steps"] += 1
                        totals["cap drop above one"] += e > 1
                        totals["positive at both endpoints"] += min(prev,cur)>0
                        totals["finite step decreases"] += cur < prev
                        if cur < prev and bad is None:
                            bad = (n-1,c+e,n,c,r,tail,prev,cur)
                        d = sum(abs(t-r) for t in rows)+r*(n-3-len(rows))
                        assert d == up+down+(n-a)*r
                    assert c == a
                    final = value(b,a,r,tail)
                    assert final >= cur and final >= start
                    totals["paths"] += 1
                    totals["strict final comparisons"] += final > start
        distinct.cache_clear()
        raw.cache_clear()
    for key, val in sorted(totals.items()):
        print(key,val)
    print("first finite decrease",bad)
    assert totals["odd steps"] and totals["even steps"] and totals["cap drop above one"]


def three_letters(n, c):
    # Direct symmetric product. Extract the tail (5,4) by the GL3 alternant.
    f = Counter({(0,0,0):1})
    for v in range(c+1):
        for i in range(c-v+1):
            for j in range(1,n+1):
                for x in range(v,7):
                    for y in range(i,5):
                        f[j,x,y] += f[j-1,x-v,y-i]
    return f[n,5,4]-f[n,4,4]-f[n,6,3]+f[n,4,3]+f[n,6,2]-f[n,5,2]


def decrease():
    path = [(4,7), (5,5), (6,4), (7,4)]
    vals = [three_letters(n,c) for n,c in path]
    assert vals == [value(n,c,2,(5,4)) for n,c in path] == [1,3,2,3]
    print("direct three-letter calculation for tail (5,4)", vals)


def growth():
    print("log2(a), parity, d_r/a, D_r/a, added labels/a, max drop/r")
    # Rounded family in Section 7 with the log replaced by floor(log a).
    from math import log
    for j in (24,48,96,192,384,768):
        a, g = 2**j, 2**(3*j//4)
        l = int(j*log(2))
        h = a//l
        for r in (2**(j//3), 2**(j//3)+1):
            M, Q = a*a//l, a*l
            A = a*(a+g)-M-Q-2*r-(a-3)*r-h
            assert A >= M+r >= Q+r >= r+1
            assert 2*(a-3-h) > a+g-3
            J = ceilratio(g,r)
            assert J*r <= g+r and ceilratio(g,J) <= r
            print(j,r%2,*(f"{v:.7g}" for v in
                         (h/a,(h+g*r)/a,J*r/a,ceilratio(g,J)/r)))


if __name__ == "__main__":
    small()
    decrease()
    growth()
