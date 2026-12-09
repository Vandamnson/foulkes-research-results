"""Check trace bounds, class characters, output counts, and low-rank plethysms."""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import comb, factorial, prod
from pathlib import Path
from sys import argv

from check_third_part_three import multiplicity, ternary_weights


def cycles(n, least=1):
    if n == 0:
        yield ()
    for i in range(least, n + 1):
        for tail in cycles(n - i, i):
            yield (i,) + tail


@cache
def class_data(n, degree):
    result = []
    for cycle in cycles(n):
        h = [1] + [0] * degree
        for c in cycle:
            for i in range(c, degree + 1):
                h[i] += h[i-c]
        h = [v - (h[i-1] if i else 0) for i, v in enumerate(h)]
        z = prod(c**k * factorial(k) for c, k in Counter(cycle).items())
        result.append((factorial(n)//z, h))
    return result


def determinant(a):
    # Fraction-free elimination over the integers with row pivoting.
    if not a:
        return 1
    sign = previous = 1
    for k in range(len(a)-1):
        pivot = next((i for i in range(k,len(a)) if a[i][k]), None)
        if pivot is None:
            return 0
        if k != pivot:
            a[k],a[pivot] = a[pivot],a[k]
            sign = -sign
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                a[i][j] = (a[i][j]*a[k][k] - a[i][k]*a[k][j])//previous
        previous = a[k][k]
    return sign*a[-1][-1]


@cache
def invariant(n, tail):
    if not tail:
        return 1
    total = 0
    for size,h in class_data(n,tail[0]+len(tail)-1):
        matrix = [[h[t-i+j] if t-i+j >= 0 else 0 for j in range(len(tail))]
                  for i,t in enumerate(tail)]
        total += size*determinant(matrix)
    q,r = divmod(total, factorial(n))
    assert r == 0 and q >= 0
    return q


def audit(path):
    lines = path.read_text().splitlines()
    summary = lines[-1].split()
    stats = dict(zip(summary[::2], map(int, summary[1::2])))
    m = stats["b"]
    k = m - 2
    assert stats["total"] == comb(m+k-1, k-1)
    assert stats["strict"]+stats["equal"] == stats["total"] and stats["violations"] == 0
    for n in range(2,m+1):
        d = n-1
        box = prod(Fraction(m+j-i,j-i) for i in range(d) for j in range(d,2*d))
        assert box.denominator == 1 and box*factorial(n)**2 < 2**256
    weights = [ternary_weights(a,b,m+1) for a,b in ((m-1,m),(m,m-1))]
    samples = direct = 0
    for line in lines[:-1]:
        label,mask,left,right = line.split()
        assert label == "sample"
        bits = [i for i in range(m+k) if int(mask) & (1<<i)]
        tail = tuple(t-j for j,t in reversed(list(enumerate(bits))) if t>j)
        s, t = invariant(m-1,tail), invariant(m,tail)
        for j, part in enumerate(tail,1):
            if part != m:
                break
            t += (-1)**j * invariant(m-j,tail[j:])
            if m%2 == 0:
                break
        assert (s,t) == (int(left),int(right))
        if len(tail) == 1 or (len(tail) == 2 and tail[1] <= 3):
            shape = (m*(m-1)-sum(tail), m, tail[1] if len(tail)==2 else 0)
            assert [multiplicity(w,shape) for w in weights] == [s,t]
            direct += 1
        samples += 1
    print(f"{path.name}: {stats['total']} shapes, {samples} exact character pairs,"
          f" {direct} independent ternary pairs; all bounds passed.")


if __name__ == "__main__":
    for name in argv[1:]:
        audit(Path(name))
