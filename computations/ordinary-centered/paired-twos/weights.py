"""Check the multiplicity and string arguments independently of plethysm."""
from collections import Counter
from functools import cache
import sys
sys.path.insert(0, "../hook-recurrence")
from neighbor import G, U, times, genuine, plus


@cache
def mult(n, p, j):
    if j > n*p or j < 0 or (j-n*p) % 2:
        return 0
    v = G(n, p)
    i = (n*p-j)//2
    return v[i]-(v[i-1] if i else 0)


def check_string(R, S, j):
    v = times(U(R), U(S), U(j+1))
    out = [0]
    for i in v:
        out.append(i-out[-1])
    assert out[-1] == 0 and genuine(out[1:-1]), (R, S, j)


def band(X, m, d, counts):
    Y, p = X+d, X+d+m-2
    for j in range(0, d-X-1, 2):
        low, high, images = 0, 0, set()
        for t in range(0, j+1, 2):
            u, r = j-t, Y-t-1
            i = 3
            while i*X < r:
                i += 2
            assert 3 <= i <= d-X+1
            assert p-t > (i-1)*(X+1) and u < m-1
            h, rem = divmod(i*X-r, 2)
            assert rem == 0 and h <= ((X-1)//2 if i == 3 else X-1)
            assert mult(X, i, i*X-4*h)
            v, w = t+2*r, u+2*Y
            assert w-v == j+2 and (v, w) not in images
            images.add((v, w))
            left, right = mult(X, p, t), mult(Y, m-1, u)
            assert mult(X, p-i, t+i*X) >= left
            assert mult(X, p, v) >= left and mult(Y, m-1, w) >= right
            low += left*right
            high += mult(X, p, v)*mult(Y, m-1, w)
            counts["low pairs"] += 1
            counts["largest derivative order"] = max(counts["largest derivative order"], i)
        assert high >= low
        counts["monotonicity steps"] += 1


def main():
    counts = Counter()
    for R in range(2, 34, 2):
        for S in range(1, 32, 2):
            for j in range(max(0, R-S-1), 40, 2):
                check_string(R, S, j)
                counts["string checks"] += 1
    for n in range(2, 32):
        for p in range(1, 23):
            assert mult(n, p, 4) >= mult(n, p, 0)
            if n % 2:
                assert mult(n, p, 6) >= mult(n, p, 0)
            counts["invariant checks"] += 1
            for j in range(p):
                assert mult(n, p-1, j+n) >= mult(n, p, j)
                counts["first derivative checks"] += 1
    for X in range(3, 16, 2):
        for d in range(X+2, 34, 2):
            for m in range(d+1, d+8, 2):
                band(X, m, d, counts)
                counts["derivative triples"] += 1
    for k, v in sorted(counts.items()):
        print(k, v)


if __name__ == "__main__":
    main()
