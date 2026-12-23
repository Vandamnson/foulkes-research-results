"""Evaluate the normal minors and test path weights and stabilizers."""
from itertools import permutations
from random import Random
from sympy import Matrix


def minor(j):
    rng = Random(21+j)
    n = 0
    for i,k in [(0,1),(2,0),(j-1,3)]:
        for l in [2,3,4]:
            def scalar(letters):
                return sum(letters)+sum(i*i for i in letters)+1
            rows = [(a,a) for a in range(j)]+[(i,k)]
            cols = [(a,)*(j-2) for a in range(j)]+[(i,)*(j-l-1)+(k,)*(l-1)]
            keys = [[tuple(sorted(x+y)) for y in cols] for x in rows]
            def at(g):
                def power(row,key):
                    val = 1
                    for t in key:
                        val *= row[t]
                    return val
                return Matrix([[sum(power(row,key) for row in g) for key in line]
                               for line in keys])
            M = at([[rng.randrange(-2,3) for t in range(j)] for y in range(j)])
            assert M.det() == 0
            F = at([[int(t==y) for t in range(j)] for y in range(j)])
            assert F == Matrix.diag(*([1]*j+[0]))
            change = Matrix([[scalar(key) for key in line] for line in keys])
            # Exact derivative by multilinearity in the columns.
            der = 0
            for t in range(j+1):
                X = F.copy()
                X[:,t] = change[:,t]
                der += X.det()
            assert der == scalar((i,)*(j-l)+(k,)*l)
            n += 1
    return n


def path(j,eta,m):
    v = eta[:]
    for i in range(j-1):
        # one step of size 2, followed by j-1 steps of size 3 or 4
        switches = (v[i] - m - 2 - 3*(j-1))%j
        shift = 2+3*(j-1)+switches
        v[i] += j*j - shift
        v[i+1] += shift
    assert all((x-m)%j==0 for x in v)
    assert sum(v) == sum(eta)+j*j*(j-1)


if __name__=="__main__":
    print("rank, vanishing determinants and normal derivatives")
    for j in [9,10,12,16]:
        print(j,minor(j))
    # The directed path has just the trivial symmetry.
    for j in range(2,10):
        count = sum(all(p[i]+1==p[i+1] for i in range(j-1))
                    for p in permutations(range(j)))
        assert count == 1
    print("path stabilizer checked through 9")
    rng = Random(1601)
    for j in [9,10,16,31,128,129,257,512]:
        for _ in range(200):
            eta = [rng.randrange(10**6) for k in range(j-1)]
            eta.append((-sum(eta))%j)
            path(j,eta,rng.randrange(10**8))
    print("1600 residue assignments through dimension 512")
