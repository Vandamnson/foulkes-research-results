"""Evaluate the cleared reciprocal and the subset projectors over the integers."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial, prod

assert __debug__


def det(cols):
    n = len(cols)
    return sum((-1)**sum(x>y for i,x in enumerate(s) for y in s[i+1:])*
               prod(v[j] for v,j in zip(cols,s)) for s in permutations(range(n)))


def mul(f,g):
    # Only squarefree terms can contribute to the coefficient in (9).
    out = Counter()
    for i,x in f.items():
        for j,y in g.items():
            if not i&j:
                out[i|j] += x*y
    return out


def cleared(groups,points,h):
    s = len(groups)
    def linear(w):
        return {1<<i:det([w]+[points[j] for j in group])
                for i,group in enumerate(groups)}
    den = {0:1}
    for i,w in enumerate(points):
        # Scale each inverse separately by h(w)^(s+[i=0]).
        u = linear(w)
        power = {0:1}
        inv = Counter()
        for r in range(s+1):
            for mask,x in power.items():
                if not x:
                    continue
                exponent = s+int(i==0)-1-r
                assert exponent>=0
                inv[mask] += x*(-1)**r*h(w)**exponent
            power = mul(power,u)
        den = mul(den,inv)
    assert s==len(linear(points[0]))
    target = prod(linear(points[0]).values())*prod(h(w)**s for w in points[1:])
    for i in range(len(points)):
        series = den
        for j,w in enumerate(points):
            if i!=j:
                series = mul(series,{0:h(w),**linear(w)})
        assert series[(1<<s)-1]==(-1)**s*factorial(s)*(0 if i else target)
    return target


def project(a):
    # A Vandermonde matrix with det nonzero. Evaluate (15) by substitution
    # of each argument, without using the diagonal value of the operator.
    pts = [tuple((i+1)**j for j in range(a)) for i in range(a)]
    D = det(pts)
    assert D
    def Z(i,w):
        return det(pts[:i]+[w]+pts[i+1:])
    mat = [[Z(i,w) for w in pts] for i in range(a)]
    def H(J):
        return prod(sum(pts[j]) for j in J)
    def step(fun,i,omit):
        def out(J):
            s = sum(mat[i][j]*fun(J[:r]+(i,)+J[r+1:]) for r,j in enumerate(J)
                    if mat[i][j])
            return D*fun(J)-s if omit else s
        return out
    tests = 0
    for q in range(1,a+1):
        subsets = list(combinations(range(a),a-q))
        for S in subsets:
            omit = q<=a-q
            fun = H
            for i in range(a):
                if (i not in S)==omit:
                    fun = step(fun,i,omit)
            for J in subsets:
                assert fun(J)==(D**min(q,a-q)*H(J) if J==S else 0)
                tests += 1
    print("points",a,"subset pairs",tests)


if __name__=="__main__":
    for r in range(2,9):
        pts = [(1,i,i*i) for i in range(r+1)]
        G = [(1,2)]+[(j,) for j in range(3,r+1)]
        regular = cleared(G,pts,lambda w:w[0]+w[1])
        pole = cleared(G,pts,lambda w:w[1])
        zero = cleared(G,pts,lambda w:w[1]-w[0])
        assert regular and pole and zero==0
        print("other points",r,"groups",len(G),"regular and two pole tests passed")
    for a in range(2,8):
        project(a)

    cases = 0
    for a in range(3,18):
        c = [1]*(a-1)+[1-a]
        for l in range(2,a,2):
            e = sum(prod(x) for x in combinations(c,l))
            assert e==comb(a-1,l)-(a-1)*comb(a-1,l-1) and e!=0
            cases += 1
    print("nonzero cofactor tests",cases)
