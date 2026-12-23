"""Leading maps at the exceptional sites and exact Casimir means on two sites."""
from collections import Counter
from itertools import combinations_with_replacement,product
from math import factorial,prod
from sympy import Matrix, SparseMatrix, Rational as Q, eye, zeros, kronecker_product


def words(j,p):
    return list(combinations_with_replacement(range(j),p))


def multiplicity(word):
    return prod(factorial(x) for x in Counter(word).values())


def evaluate(j,p,a,beta):
    # Coefficient of z^beta after multiplying by j+1. The term of
    # nonground count two in bidegree (1,1) is not included here.
    out = Counter()
    for i,k in product(range(j), repeat=2):
        if tuple(sorted((i,)*j+(k,)*j))==beta:
            out[a] += j+1
    if p==j:
        if len(set(a))==1:
            for g in words(j,j):
                for k in range(j):
                    if tuple(sorted(g+(k,)*j))==beta:
                        out[g] -= (j+1)*factorial(j)//multiplicity(g)
    else:
        for l,i in enumerate(a):
            if len(set(a[:l]+a[l+1:])) != 1:
                continue
            for g in words(j,j):
                for k in range(j):
                    if tuple(sorted(g+(k,)*j))==beta:
                        out[tuple(sorted(g+(i,)))] -= (j+1)*factorial(j)//multiplicity(g)
            for g in words(j,j+1):
                if tuple(sorted(g+(i,)*(j-1)))==beta:
                    out[g] += j*factorial(j+1)//multiplicity(g)
    return {g:v for g,v in out.items() if len(set(g))>1 and v}


def calculate(j,p):
    target = [g for g in words(j,p) if len(set(g))>1]
    D = len(target)
    base = list(product(words(j,p),words(j,2*j)))
    n = len(base)
    # Adjoint column for each mixed output, up to harmless nonzero
    # column factors. Polarization contributes beta!/(2j)!.
    A = SparseMatrix(n,D,{(i,target.index(g)):Q(c,multiplicity(a))
        for i,(a,b) in enumerate(base) for g,c in evaluate(j,p,a,b).items()})
    H = SparseMatrix(n,n,{(i,i):multiplicity(a)*multiplicity(b) for i,(a,b) in enumerate(base)})
    G = Matrix(A.T*H*A)
    assert G.rank()==D
    V = G.inv()
    actions = {}
    squares = zeros(D,D)
    for i,k in product(range(j),repeat=2):
        gen = Counter()
        for col,w in enumerate(base):
            if i==k:
                gen[col,col] -= Q(p+2*j,j)
            for l,u in enumerate(w):
                if k in u:
                    a = list(u)
                    a.remove(k)
                    t = w[:l]+(tuple(sorted(a+[i])),)+w[l+1:]
                    gen[base.index(t),col] += u.count(k)
        x = SparseMatrix(n,n,dict(gen))*A
        M = V*Matrix(A.T*H*x)
        assert M.trace()==0
        actions[i,k] = M
        squares += V*Matrix(x.T*H*x)
    mean = squares.trace()/D
    compressed = sum((M*actions[k,i]).trace() for (i,k),M in actions.items())/D
    assert 0<=compressed<=mean<=20*j*j
    two = kronecker_product(squares,eye(D))+kronecker_product(eye(D),squares)
    for (i,k),M in actions.items():
        two += 2*kronecker_product(M,actions[k,i])
    vals = []
    for eps in [1,-1]:
        v = [two[l*D+i,l*D+i]+eps*two[l*D+i,i*D+l]
             for l in range(D) for i in range(l+1,D)]
        if eps==1:
            v += [two[i*(D+1),i*(D+1)] for i in range(D)]
        if v:
            m2 = sum(v)/len(v)
            assert 0 <= m2 <= (6+Q(8,D))*mean
            assert m2 == 2*mean + 2*eps*compressed/(D+eps)
            vals.append(m2)
        else:
            vals.append("empty")
    print(j,p,n,D,mean,compressed,*vals)


if __name__=="__main__":
    print("j p input target mean compressed symmetric-square exterior-square")
    for j in [2,3]:
        for p in [j,j+1]:
            calculate(j,p)
