"""Construct triple witnesses over Q. Check the supports and the actual coefficients."""
from itertools import combinations
from math import comb
import sympy as sp

assert __debug__
x, y = sp.symbols('x y')
X, Y, Z = 2*x-y, 2*y-x, -x-y
e2, e3 = X*Y+X*Z+Y*Z, X*Y*Z


def witness(a):
    # Compute coefficients using p(1,y), without any assumed symmetry.
    t2, t3 = sp.Poly(e2.subs(x, 1), y), sp.Poly(e3.subs(x, 1), y)
    basis = [t2**(3*j)*t3**(a-2*j) for j in range(a//2+1)]
    matrix = sp.Matrix([[f.nth(i) for f in basis] for i in range(3*a+1)])
    ker = matrix[a+1:2*a, :].nullspace()
    assert len(ker) == 1
    c = matrix*ker[0]
    c = [sp.cancel(w/c[a]) for w in c]
    assert c == c[::-1] and c[a] == 1
    # Substitute (x-z,y-z) and accumulate in all three variables.
    q = {}
    for j, w in enumerate(c):
        if not w:
            continue
        for i in range(3*a-j+1):
            for k in range(j+1):
                e = (i,k,3*a-i-k)
                q[e] = q.get(e, 0) + (-1)**e[-1]*w*comb(3*a-j,i)*comb(j,k)
    q = {e:w for e,w in q.items() if w}
    assert q[a,a,a] == 2*(-1)**a*comb(2*a,a)
    assert all(q.get((k,i,j)) == q.get((j,i,k)) == v for (i,j,k),v in q.items())
    deriv = {}
    for e, w in q.items():
        assert sorted(e)[1] <= a
        for i in range(3):
            if e[i]:
                t = list(e)
                t[i] -= 1
                deriv[tuple(t)] = deriv.get(tuple(t),0)+e[i]*w
    assert not any(deriv.values())
    return q


def cost(alpha, S, b):
    return sum(t if j in S else max(t-b,0) for j,t in enumerate(alpha))


for a in range(2, 17):
    q = witness(a)
    worst = min(cost(e, S, a+k)-s*(a-k) for k in range(1,a)
                for e in q for s in range(1,4) for S in combinations(range(3),s))
    assert worst >= 0
    print('a', a, 'triple support', len(q), 'balanced coefficient', q[a,a,a],
          'minimum surplus', worst)


# Grouping estimate (8), by a direct minimization independent of the chord proof.
def group_cost(a,b,q):
    groups = [q] * (b//q)
    groups[-1] += b % q
    prices = {0:0}
    for g in groups:
        after = {}
        for count, price in prices.items():
            for n in range(g+1):
                key = count+n
                cost = price+abs(b*n-a*g)
                after[key] = min(cost, after.get(key, cost))
        prices = after
    assert prices[a] % 2 == 0
    return prices[a]//2


count = 0
for b in range(3, 65):
    for a in range(2, b):
        r = max(1, group_cost(a,b,2), group_cost(a,b,3))
        assert 10*r >= a*(b-a)
        # 2 - sqrt(3) < 268/1000. The rational check is slightly stronger here.
        assert 1000*b*r >= 268*(b-5)*a*(b-a)
        count += 1
print('group bounds verified on', count, 'pairs through b = 64')
