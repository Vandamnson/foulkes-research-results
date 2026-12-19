"""Check the row formula against the unreduced signed product."""
from pathlib import Path
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"binary-strings"))
from strings import top_strings, predicted
from correction import correction
from orbits import partitions
assert __debug__


def deletion(sigma, i):
    # i is zero based here. Appended zero parts still have to be tried.
    a = sigma+(0,)*max(0,i+1-len(sigma))
    return tuple(x+1 for x in a[:i])+a[i+1:]


def odd(t):
    return sum(x % 2 for x in t)


@cache
def term(tail,theta,L,e):
    return predicted(e,top_strings(tail,theta,L))


def expansion(sigma,theta,L,prune=False):
    e = 2+sum(sigma)-sum(theta)
    parts = []
    for i in range(L+1):
        beta = deletion(sigma,i)
        if sum(beta) > L:
            break
        assert sum(beta)+3*sum(theta)-L >= 2
        val = 0 if prune and sum(beta)+odd(beta) > L else term(beta,theta,L,e)
        if sum(beta)+odd(beta) > L:
            assert val == 0
        parts.append(val)
    while parts and not parts[-1]:
        parts.pop()
    return tuple(parts)


def compare():
    total = vanish = multi = wrong = extra = 0
    records = {}
    for L in (0,2,4,6):
        tests = 0
        for h in range(1,8):
            for e in (0,1,2):
                v = h+2-e
                w = h+v
                b = 2*w-1-L
                if b < max(3,w):
                    continue
                for sigma in partitions(h, 3):
                    for theta in partitions(v, 2):
                        if len(sigma)+len(theta) > b-2:
                            continue
                        parts = expansion(sigma,theta,L)
                        value = sum(parts[::2])-sum(parts[1::2])
                        expected = correction(sigma,theta,L)
                        assert expected == value,(L,sigma,theta,parts,expected)
                        assert (value == 0 or L >= 2*(len(sigma)-1))
                        second = sigma[1] if len(sigma)>1 else 0
                        assert h < L+second or len(parts)<=1
                        total += 1
                        tests += 1
                        vanish += L < 2*(len(sigma)-1)
                        multi += len(parts) > 1
                        wrong += bool(parts and value != parts[0])
                        extra += len(parts) > len(sigma)
                        if len(parts)>1 and (len(parts),value>0) not in records:
                            records[len(parts),value>0] = b,sigma,theta,parts,value
        print(f"L={L} exact comparisons={tests}")
    print("total",total,"height forces zero",vanish,"multiple terms",multi,
          "first term wrong",wrong,"padded rows needed",extra)
    assert wrong and extra
    for k in sorted(records):
        print("b, sigma, theta, terms, loss",records[k])


if __name__ == "__main__":
    compare()
    for j,m in ((5,2),(6,2),(5,3),(5,4),(5,5)):
        h = 2*j+2*m
        sigma = (2*j,)+(2,)*m
        theta = (h+2,)
        L = h-8
        assert sum(deletion(sigma,1)) > L
        loss = term((2,)*m,theta,L,0)
        assert loss >= j-3
        if m == 2:
            assert loss == correction(sigma,theta,L)
        print(f"family j={j} m={m} L={L} first={sigma[0]} loss={loss}")
