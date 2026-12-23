"""Exact linearization of the Hessian minors, and split-form vanishing."""
from itertools import permutations
from collections import Counter
from random import Random
from sympy import Matrix, symbols, hessian, prod, expand


def comps(n, d):
    if d==1:
        yield (n,)
    else:
        for i in range(n+1):
            for z in comps(n-i,d-1):
                yield (i,)+z


def sign(p):
    return (-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:])


def variation(alpha):
    # Direct determinant expansion with exactly one varied entry.
    d = len(alpha)
    out = Counter()
    for p in permutations(range(d)):
        for l in range(d):
            if any(i==p[i] for i in range(d) if i!=l):
                continue
            j = p[l]
            c = alpha[l]*(alpha[j]-(l==j))
            if c:
                # Each row and column takes one derivative of the product.
                deg = tuple(a+d-3 for a in alpha)
                out[deg] += sign(p)*c
    return {k:v for k,v in out.items() if v}


def linear(d):
    const = (-1)**(d-1)*(d-1)
    count = rank = 0
    for alpha in comps(d,d):
        count += 1
        if alpha==(1,)*d:
            continue
        coeff = variation(alpha)
        mu = tuple(a+d-3 for a in alpha)
        assert set(coeff).issubset({mu})
        delta = coeff.get(mu,0) - const*(d-2)
        assert delta == const*(2-sum(a*(a-1) for a in alpha))
        assert bool(delta)==(sum(a==0 for a in alpha)>=2)
        rank += bool(delta)
    assert rank==count-1-d*(d-1)
    print('dimension, monomials, transverse rank:', d,count,rank)


def direct(d):
    z = symbols('z:'+str(d))
    A = Matrix(d,d,lambda i,j: 1+(i==j))
    L = A*Matrix(z)
    P = prod(L)
    const = (-1)**(d-1)*(d-1)
    assert expand(hessian(P,z).det(method='berkowitz') -
                  const*A.det()**2*P**(d-2))==0
    print('split Hessian identity, dimension and determinant:', d,A.det())


def dense(d):
    rng = Random(102+d)
    z = symbols('z:'+str(d))
    A = Matrix(d,d,lambda i,j: rng.randint(-3,3))
    while not A.det():
        A = Matrix(d,d,lambda i,j: rng.randint(-3,3))
    P = prod(A*Matrix(z))
    mat = hessian(P,z)
    for i in range(6):
        point = {v:rng.randint(1,5) for v in z}
        assert mat.subs(point).det()==((-1)**(d-1)*(d-1)*A.det()**2*
                                      P.subs(point)**(d-2))
    print('dense evaluations, dimension and determinant:',d,A.det())


if __name__=='__main__':
    for d in range(3,7):
        linear(d)
    for d in (3,4):
        direct(d)
    for d in (3,4,5):
        dense(d)
