"""Initial squarefree coefficients and a simultaneous pairing for two marks."""
from itertools import product, combinations, permutations
from functools import cache
from math import prod, factorial
from collections import Counter
from sympy import Matrix, eye


def permanent(C):
    # Multilinear part of a product of linear forms.
    states = {0: 1}
    for i in range(C.rows):
        out = Counter()
        for mask, coeff in states.items():
            for j in range(C.cols):
                if not (mask >> j) & 1 and C[i,j]:
                    out[mask | (1 << j)] += coeff * C[i,j]
        states = out
    return states[(1 << C.rows)-1]


def initial(d):
    m = d+d%2
    if m == d:
        A = Matrix([list(eye(m)[i,:] - eye(m)[i+1,:]) for i in range(m-1)])
    else:
        A = Matrix([list(eye(m)[i,:] - eye(m)[i+1,:]) for i in range(m-1)
                    if i+1 != m//2])
    rows = []
    for skip in range(m):
        I = [i for i in range(m) if i != skip or m == d]
        line = [0]*m
        for j, col in enumerate(I):
            sign = (-1)**(d-1+j+(skip if m>d else 0))
            line[col] = sign*A[:,I[:j]+I[j+1:]].det(method='domain-ge')
        rows.append(line)
    coef = permanent(Matrix(rows))
    assert abs(coef) == (factorial(m) if m == d else factorial(m//2)**2)
    print('d m coefficient:', d, m, coef)


def det(rows, sites):
    terms = []
    for seq in permutations(sites):
        inv = sum(x > y for i,x in enumerate(seq) for y in seq[i+1:])
        terms.append(((-1)**inv, tuple(3*x+y for x,y in zip(seq,rows))))
    return terms


def coeff(factors, mon):
    # All Laplace terms are included. Prune when some required
    # exponent is no longer available or when a term overshoots.
    def possibilities(F):
        return set(i for c, entries in F for i in entries)
    def eligible(F):
        return [(s, t) for s, t in F if all(mon[i] for i in t)]
    fs = sorted([eligible(F) for F in factors], key=len)
    if not fs[0]:
        return 0
    suffix = [Counter()]
    for F in reversed(fs):
        suffix.append(suffix[-1] + Counter(possibilities(F)))
    @cache
    def rec(j, need):
        if j == len(fs):
            return int(not any(need))
        cap = suffix[len(fs)-j]
        if any(k > cap[i] for i,k in enumerate(need) if k):
            return 0
        ans = 0
        for sign, t in fs[j]:
            if all(need[i] for i in t):
                rest = list(need)
                for i in t:
                    rest[i] -= 1
                ans += sign*rec(j+1,tuple(rest))
        return ans
    return rec(0,mon)


def simultaneous():
    # q=1, b=26, Y weight (25,1). Block 0 is {0,1}. Both marked
    # pairs are tested with each possible taller minor among them.
    b = 26
    targets, tests, marks = [], [], []
    for mark in (None, 2, 4):
        deg = [2,2,4,5,6,7]
        a = list(range(b))
        if mark is not None:
            deg[mark],deg[mark+1] = deg[mark+1],deg[mark]
            a[mark] = mark+1
        for l,r in combinations(range(2,6),2):
            marks.append(mark)
            minors = [(l,r)] + [(j,) for j,k in enumerate(deg)
                                 for _ in range(k-int(j in (l,r)))]
            base = [3*x for x in a] + [3*t[0]+1 for t in minors[1:]]
            target = {}
            for sign,t in det((1,2),(l,r)):
                count = Counter(base+list(t))
                target[tuple(count[i] for i in range(3*b))] = -2*sign
            targets.append(target)
            pool = a[2:]
            minors.remove((0,))
            minors.remove((1,))
            factors = [det((0,1),(0,1))]*2
            for J in sorted(minors,key=max,reverse=True):
                i = pool.pop()
                assert i//2 > max(J)//2
                factors.append(det(tuple(range(len(J)+1)),(i,)+J))
            factors += [det((0,),(i,)) for i in pool]
            tests.append(factors)
    mons = sorted(set().union(*targets))
    A = Matrix([[t.get(x,0) for x in mons] for t in targets])
    B = Matrix([[coeff(f,x) for x in mons] for f in tests])
    assert A == B
    G = A*Matrix.diag(*[prod(factorial(k) for k in v) for v in mons])*B.T
    assert all(G[i,j] == 0 for i,j in product(range(len(marks)),repeat=2)
               if marks[i] != marks[j])
    assert G.rank() == 9
    print('two marks, tall minor: tests', len(tests), 'monomials', len(mons),
          'rank', G.rank(), 'all cross blocks zero')


if __name__ == '__main__':
    for d in range(2, 15):
        initial(d)
    simultaneous()
