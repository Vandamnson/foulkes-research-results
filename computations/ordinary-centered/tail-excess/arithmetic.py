"""Check near-boundary arithmetic and the explicit size reduction."""
from itertools import combinations_with_replacement

assert __debug__


def reductions():
    tot = first = boundary = empty = 0
    for a in range(3, 9):
        for s in range(2, a):
            q = a+s
            for tail in combinations_with_replacement(range(1, q+1), a-2):
                P = s+sum(max(0, x-a) for x in tail)
                if P > a-1:
                    continue
                S = s-1+sum(max(0, x-a-1) for x in tail)
                T = sum(x < a+1 for x in tail)
                assert T >= S and P == a-1-T+S
                U = max(0, P+s-a)
                total = sum(max(0, a-x) for x in tail)
                for g in range(1,s+2):
                    e = a*(a+g)-2*q-sum(tail)
                    if e < 0:
                        continue
                    low = max(0, s-g)
                    assert total == P+s+e-a*g
                    assert s*a+e-a*g == sum(q-x for x in tail)
                    tot += 1
                    boundary += int(S == T)
                    if e >= a*g+U:
                        first += 1
                        empty += int(not low)
                    elif U:
                        assert tail[0]+(tail[1] if a>3 else q) > a-2*U
    print("shapes, P=a-1, first-row condition, with threshold zero",
          tot,boundary,first,empty)


def thresholds():
    for g in range(1,1001):
        for odd in [True,False]:
            b = {1:22 if odd else 17,2:218}.get(g,50*(g+1))
            d = {1:2,2:6,3:8}.get(g,13*g)
            c = {1:22 if odd else 17,2:222,3:206}.get(g,63*g+48)
            assert b+d-2 == c
    print("size constants verified through gap 1000 for both parities")


if __name__ == "__main__":
    reductions()
    thresholds()
