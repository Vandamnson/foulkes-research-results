"""Test independent row normalizations for the even interior over the rationals."""
from fractions import Fraction as Q
from random import Random

rng = Random(981003)


def solve(a,b):
    rows = [[Q(x) for x in r]+[Q(y)] for r,y in zip(a,b)]
    k = len(rows)
    for j in range(k):
        i = next(i for i in range(j,k) if rows[i][j])
        rows[j],rows[i] = rows[i],rows[j]
        rows[j] = [x/rows[j][j] for x in rows[j]]
        for i in range(k):
            if i!=j:
                rows[i] = [x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
    return [r[-1] for r in rows]


def check(k,diag):
    # Matrix in column i pairs a row with the next initial index.
    a = []
    b = []
    for i in range(k):
        alt = [[0]*(k+1) for _ in range(k+1)]
        r = (i+1)%k
        for j in range(k+1):
            for l in range(j):
                alt[j][l] = rng.randint(-10,10) if not diag else 0
                alt[l][j] = -alt[j][l]
        alt[i][r] = 100*k if not diag else 1
        alt[r][i] = -alt[i][r]
        a.append([row[r] for row in alt[:k]])
        b.append(alt[k][r])
    x = solve(a,b)
    if diag:
        assert x==[0]*k and a==[[int(i==j) for i in range(k)] for j in range(k)]
    # Act on the later row, then change the scale of every column separately.
    shift = [rng.randint(-9,9) for _ in range(k)]
    y = [u+sum(c*w for c,w in zip(shift,row)) for row,u in zip(a,b)]
    scales = [rng.randint(1,9) for _ in a]
    assert solve([[x*d for x in row] for row,d in zip(a,scales)],
                 [x*d for x,d in zip(y,scales)])==[v+c for v,c in zip(x,shift)]


if __name__ == "__main__":
    for k in range(3,15):
        check(k,True)
        for _ in range(12):
            check(k,False)
    print("156 even charts, dimensions 3 to 14")
    print("diagonal pivot tests, later row additions and separate column scalings checked")
