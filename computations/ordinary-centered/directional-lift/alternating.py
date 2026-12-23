"""Alternation with a shared set of ground brackets. Exact integer tests."""
from collections import Counter
from functools import cache
from itertools import permutations, product

# 0, 1 are core letters, 2 and 3 are Z letters and 4 is an X letter.
x, y, z, w, X = range(5)


def add(*terms):
    out = Counter()
    for scalar, a in terms:
        for key, c in a.items():
            out[key] += scalar*c
    return {k:v for k,v in out.items() if v}


def mul(*args):
    out = {():1}
    for a in args:
        r = Counter()
        for i, left in out.items():
            for j, right in a.items():
                r[tuple(sorted(i+j))] += left*right
        out = {k:v for k,v in r.items() if v}
    return out


def bracket(*args):
    # An integer is a letter, a tuple gives coefficients of a core direction.
    options = [[(a,1)] if isinstance(a,int) else list(enumerate(a)) for a in args]
    out = Counter()
    for s in product(*options):
        c = 1
        for _, coeff in s:
            c *= coeff
        out[(tuple(sorted(i for i,_ in s)),)] += c
    return dict(out)


def derivative(a, j, i=None):
    # If i is specified apply x_i d/dZ_j. Otherwise contract j against X.
    out = Counter()
    for key, c in a.items():
        for k, slot in enumerate(key):
            count = slot.count(j)
            if i is None:
                count *= slot.count(X)
            if not count:
                continue
            new = list(slot)
            new.remove(j)
            if i is None:
                new.remove(X)
            else:
                new.append(i)
            rem = key[:k]+key[k+1:]+(tuple(sorted(new)),)
            out[tuple(sorted(rem))] += count*c
    return {k:v for k,v in out.items() if v}


def restrict(a, extended=True):
    def keep(slot):
        s = slot.count(z)+slot.count(w)
        t = slot.count(X)
        return (s,t) not in {(1,0),(0,1),(1,1)} and not (extended and s and not t)
    return {k:v for k,v in a.items() if all(keep(slot) for slot in k)}


def at_ground(a):
    out = Counter()
    for key, c in a.items():
        free = tuple(b for b in key if max(b) > y)
        if all(b == (x,y) for b in key if max(b) <= y):
            out[free] += c
    return {k:v for k,v in out.items() if v}


u, v1, v2 = (1,1), (1,2), (1,3)


@cache
def active(a,b):
    # Cleared (2,1) matching, including a scalar factor 3.
    R = lambda v: bracket(v,v)
    def E(v,j):
        return add((3,mul(R(v),bracket(v,v,j,X))),
                   (-2,mul(bracket(v,j),bracket(v,v,v,X))))
    return add((3,mul(R(u), R(v1), R(v1), R(v2), R(v2), bracket(u,a,b,X))),
               (-1,mul(bracket(u,u,u,X), R(v1), R(v1), R(v2), R(v2), bracket(a,b))),
               (-1,mul(E(v1,a), R(u), R(v2), R(v2), bracket(u,b))),
               (-1,mul(E(v2,b), R(u), R(v1), R(v1), bracket(u,a))))


def sign(p):
    return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])


def couple(A, B, fn):
    # Both alternators send one leg to each of the two added brackets.
    terms = []
    for l in permutations((x,y,A)):
        for r in permutations((x,y,B)):
            poly = mul(bracket(l[0],r[0]), bracket(l[1],r[1]), fn(l[2],r[2]))
            terms.append((sign(l)*sign(r),poly))
    return add(*terms)


J = add((2,mul(bracket(x,x),bracket(y,y))), (-2,mul(bracket(x,y),bracket(x,y))))
assert at_ground(J)=={():-2}


def test(A, B):
    result = couple(A,B,active)
    assert result
    for i in range(4):
        assert not derivative(result,i)
    for i in (x,y):
        for j in (z,w):
            assert not derivative(result,j,i)
    assert restrict(result)==mul(J,restrict(active(A,B)))
    recovery = at_ground(restrict(result))
    assert recovery==add((-2, at_ground(restrict(active(A,B))))) and recovery
    # Isolate the shear step on an arbitrary multilinear active slot.
    test_fn = lambda a,b:bracket(u,u,a,b,X,X)
    extra = couple(A,B,test_fn)
    assert restrict(extra)==mul(J,test_fn(A,B))
    assert restrict(extra,False)!=mul(J,test_fn(A,B))
    print('binary letters, full terms, restricted terms, recovered terms,',
          'extra terms on narrower zero set:', A,B,len(result),len(restrict(result)),
          len(recovery),len(add((1,restrict(extra,False)),(-1,restrict(extra)))))


def ternary():
    # Six copies of the alternating volume in dimension three.
    # Evaluate the resulting six-bracket polynomial at the xyz functional.
    perms = list(permutations(range(3)))
    def count(targets):
        @cache
        def visit(l, masks):
            if l == len(targets):
                assert all(m==7 for m in masks)
                return (1,1)
            total = signed = 0
            for p in perms:
                nxt = list(masks)
                for k, j in enumerate(targets[l]):
                    bit = 1 << p[k]
                    if nxt[j] & bit:
                        break
                    nxt[j] |= bit
                else:
                    n, s = visit(l+1,tuple(nxt))
                    total += n
                    signed += sign(p)*s
            return total,signed
        return visit(0,(0,)*len(targets))
    values = []
    for shifts in [(0,1,2),(0,1,3),(0,2,4)]:
        assignment = [tuple((i+z)%6 for z in shifts) for i in range(6)]
        values.append(count(assignment))
    assert any(s for n,s in values) and any(n and not s for n,s in values)
    print('ternary counts of contributing terms and signed values:', values)


if __name__ == '__main__':
    test(z,z)
    test(z,w)
    ternary()
