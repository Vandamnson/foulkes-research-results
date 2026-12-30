"""Signs in the complement rule and isolation by cofactor substitution."""
from itertools import combinations, permutations
from random import Random


def sign(word):
    return (-1)**sum(x > y for i, x in enumerate(word) for y in word[i+1:])


def check_sign(a, g):
    labels = list(range(a + g))
    R = rng.sample(labels, g)
    L = [j for j in labels if j not in R]
    old = {j:i for i,j in enumerate(L)}
    receiver_sign = sign(R + L)
    count = 0
    for row in combinations(labels, g + 2):
        O = list(row)
        rng.shuffle(O)
        J = [j for j in labels if j not in O]
        initial = sign(O + J)
        diff = [r for r in R if r in J]
        pos = {j:i for i,j in enumerate(O)}
        for choices in permutations([i for i in O if i in L], len(diff)):
            f = dict(zip(diff, choices))
            actual = [f.get(j, j) for j in J]
            lhs = initial * sign(actual)
            colors = [f.get(j, j) for j in R]
            rest = [i for i in O if i not in colors]
            if rng.randrange(2):
                rest.reverse()
            expansion = sign([pos[i] for i in colors + rest])
            rhs = receiver_sign*(-1)**len(diff) * expansion
            rhs *= sign([old[j] for j in rest + sorted(actual)])
            assert lhs == rhs
            count += 1
    return count


rng = Random(32303)
print('complement signs', sum(check_sign(a,g) for a in range(3,9) for g in range(3,7)))


def det(A):
    if not A:
        return 1
    if len(A) == 1:
        return A[0][0]
    return sum((-1)**i * t * det([r[:i] + r[i+1:] for r in A[1:]])
               for i,t in enumerate(A[0]) if t)


def cofactor_check():
    for n in range(1, 7):
        dims = n+2
        cols = [[pow(i+1,j) for j in range(n)] for i in range(dims)]
        for x, y in combinations(range(dims), 2):
            comp = [i for i in range(dims) if i not in (x,y)]
            eps = (-1)**(x+y-1)
            a = eps * det([cols[i] for i in comp])
            assert a
            for j in comp:
                C = []
                for k in range(n):
                    e = [int(k == m) for m in range(n)]
                    C.append(eps * det([e if i == j else cols[i] for i in comp]))
                for t in comp:
                    s = sum(u*v for u,v in zip(C,cols[t]))
                    assert s == a * (j == t)
                    yield 1


print('signed cofactor selections', sum(cofactor_check()))
