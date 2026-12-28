"""Test the polarized coefficients for the degree-s copy of U_(s-1)."""
from itertools import combinations
from math import prod

PRIME = 1000003


def rows(s):
    labels = tuple(range(s+1))
    t = [1+i*(i+1) for i in labels]
    w = [pow(prod(t[i]-t[j] for j in labels if i != j), -1, PRIME)
         for i in labels]

    def circuit(i, j, k):
        a = {i: t[j]-t[k], j: t[k]-t[i], k: t[i]-t[j]}
        assert sum(a.values()) == sum(t[r]*u for r, u in a.items()) == 0
        return a

    def pair(i, B, C):
        return sum(w[j]*w[k]*(t[j]-t[i])*(t[k]-t[i])*pow(t[k]-t[j], s-1, PRIME)
                   *B[j]*C[k] for j in B for k in C) % PRIME

    for I in combinations(labels, 3):
        A = circuit(*I)
        T = [i for i in labels if i not in A]
        for j in T[2:]:
            B = circuit(T[0], T[1], j)
            for k in T[2:]:
                C = circuit(T[0], T[1], k)
                # Half the coefficient of r at z=A+rB, u=C.
                v = [0]*(s+1)
                for i in I:
                    v[i] = w[i]*A[i]**2*pair(i, B, C)
                if s % 2:
                    for i in B.keys() & C.keys():
                        v[i] = -w[i]*B[i]*C[i]*pair(i, A, A)
                yield (I, j, k), [sum(v[i]*pow(t[i], l, PRIME) for i in labels)
                                  % PRIME for l in range(s)]


def test(s):
    pivots = {}
    indices = []
    det = 1
    for no, (key, v) in enumerate(rows(s), 1):
        for i, w in pivots.items():
            v = [(a-v[i]*b) % PRIME for a, b in zip(v, w)]
        if not any(v):
            continue
        i = next(j for j, a in enumerate(v) if a)
        det = det*v[i]*(-1)**sum(j > i for j in pivots) % PRIME
        pivots[i] = [a*pow(v[i], -1, PRIME) % PRIME for a in v]
        indices.append(no)
        if len(pivots) == s:
            break
    assert len(pivots) == s and det
    return indices, det


if __name__ == "__main__":
    print("modulus", PRIME)
    print("s | row numbers starting at 1 | determinant")
    for s in range(5, 15):
        print(s, *test(s))
