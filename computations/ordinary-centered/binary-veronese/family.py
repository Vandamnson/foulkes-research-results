"""Exact size tests and evaluation of the new highest polynomial by two formulas."""
from itertools import combinations
from math import prod,comb
from random import Random
assert __debug__


def sizes(N):
    a = 1<<N
    b = a+1
    d,r = a//N,a//(10*N)
    for repeat in [True,False]:
        if repeat:
            L,q = a//3,2*N*N
            z,f = L-2,0
            p = z*q
            B = q+a*d
            degree = q+2*d
        else:
            L,f = 3*a//5,5*r
            assert L>=f+4 and f>=2
            z,q = 1,2+4*r
            p = q+2+2*r+2*(L-f-4)+f
            assert p==2*(L-2)+r>a
            B = q+comb(f,2)+2*f+a*d
            degree = 2*f+4*r+2*d
        m = b-L
        assert 100*q<a and 100*max(p,B)<a*a
        assert a*b-p-B>=B>=q>=2 and degree<=b
        assert 2*B<=L*(L-2*q)
        assert (2*B<=z*(z+1))==repeat
        assert (p+q-1-z<2*(L-1)+f)!=repeat
        assert not (2*(B+p)+(q+m)**2<=(L-3)**2 and (z>=m or B>q+a*m))


def det(M):
    # Fraction-free elimination.
    A = [list(row) for row in M]
    sign = prev = 1
    for i in range(len(A)-1):
        j = next((j for j in range(i,len(A)) if A[j][i]),None)
        if j is None:
            return 0
        if j!=i:
            A[j],A[i] = A[i],A[j]
            sign *= -1
        d = A[i][i]
        for l in range(i+1,len(A)):
            for r in range(i+1,len(A)):
                z,rem = divmod(d*A[l][r]-A[l][i]*A[i][r],prev)
                assert rem==0
                A[l][r] = z
        prev = d
    return sign*A[-1][-1]


def leading(X,I):
    return det([[row[i] for i in I] for row in X[:len(I)]])


def value(X,t,chart=False):
    L,n = len(X),len(X[0])
    x,y = X[:2]
    def bracket(i,j):
        return x[i]*y[j]-y[i]*x[j]
    ans = 0
    for I in combinations(range(n),L):
        first = leading(X,I)
        for l in range(n):
            if l in I:
                continue
            if chart:
                assert x==[1]*n
                M = [[row[i] for i in I] for row in X[:L-t]]
                M += [[(y[i]-y[l])**h for i in I] for h in range(2,t+2)]
                ans += first*det(M)
                continue
            pad = prod(x[i]**(2*t) for i in range(n) if i!=l and i not in I)
            for T in combinations(I,t):
                J = tuple(i for i in I if i not in T)
                sign = (-1)**sum(j>i for j in J for i in T)
                ans += (sign*first*leading(X,J)*pad*
                        prod(bracket(l,i)**2*x[i]**(t-2) for i in T)*
                        prod(bracket(i,j) for i,j in combinations(T,2))*
                        prod(x[j]**(2*t-2) for j in J))
    return ans


def checks(n,L,t):
    y = list(range(1,n+1))
    exps = [0,1]+list(range(t+2,L))+list(range(2,t+2))
    X = [[u**d for u in y] for d in exps]
    w = value(X,t)
    assert w==value(X,t,True)>0
    assert w==(n-L)*sum(leading(X,I)**2 for I in combinations(range(n),L))
    rng = Random(n*100+L*10+t)
    Y = [[rng.randint(-4,4) for i in range(n)] for row in X]
    Y[0] = [v or -1 for v in Y[0]]
    y0 = value(Y,t)
    assert y0
    for index in range(L-1):
        Z = [row.copy() for row in Y]
        Z[index+1] = [a-2*b for a,b in zip(Z[index+1],Z[index])]
        assert value(Z,t)==y0
    assert value([row[::-1] for row in Y],t)==y0
    perm = list(range(n))
    rng.shuffle(perm)
    assert value([[row[i] for i in perm] for row in Y],t)==y0
    for i in range(n):
        Z = [row.copy() for row in Y]
        for row in Z:
            row[i] *= 2
        assert value(Z,t)==y0*2**(2*t)
    B = 2+comb(t,2)+2*t
    tail = [2]*(L-t-2)+[1]*t
    weights = [2*t*n-B-sum(tail),B]+tail
    for i,c in enumerate(weights):
        Z = [row.copy() for row in Y]
        Z[i] = [-2*u for u in Z[i]]
        assert value(Z,t)==y0*(-2)**c
    print("sites",n,"rows",L,"ones",t,"weights",weights,"sum of squares",w)


if __name__=="__main__":
    for N in range(128,1025):
        sizes(N)
    print("two families at 128 through 1024 checked")
    for args in [(6,5,2),(7,6,3),(8,7,3),(9,7,4)]:
        checks(*args)
