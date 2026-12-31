"""Mixed minor heights in the separating graph at generic finite matrices.

All permutations are evaluated directly at actual matrix minors, without
specializing columns to a single moment curve.
"""
from itertools import combinations, permutations
from math import factorial, prod
from random import Random

P=1000003


def determinant(a):
    a=[list(row) for row in a]
    n=len(a)
    assert all(len(row)==n for row in a)
    det=1
    for j in range(n):
        pos=next((i for i in range(j,n) if a[i][j]%P),None)
        if pos is None:
            return 0
        if pos!=j:
            a[j],a[pos]=a[pos],a[j]
            det=-det
        pivot=a[j][j]
        det=det*pivot%P
        inv=pow(pivot,-1,P)
        tail=a[j][j+1:]
        for i in range(j+1,n):
            x=a[i][j]*inv%P
            if x:
                a[i][j+1:]=[(y-x*z)%P for y,z in zip(a[i][j+1:],tail)]
    return det%P


def rank_check(heights):
    n=len(heights)+3
    q=31*(n-1)-36
    rng=Random(979+n)
    base=[[rng.randrange(P) for j in range(n)] for i in range(n)]
    reps=[v for v in permutations(range(n)) if
          v[0]<v[1] and v[-2]<v[-1] and v[0]<v[-2]]
    assert len(reps)*8==factorial(n)
    # Randomize the auxiliary sets in each minor, then hold them fixed.
    aux=[]
    gamma=[0]*n
    kappa=[0]*n
    for i,h in enumerate(heights,3):
        assert 2<=h<=n-2
        T=rng.sample([j for j in range(3,n) if j!=i],h-2)
        aux.append(T)
        for t in T+T+[0,1,2,i]:
            gamma[t]+=q
        for t in range(h):
            kappa[t]+=2*q
    assert max(gamma)<=2*q*(n-3)
    assert sum(gamma)==sum(kappa)==2*q*sum(heights)
    rows=[]
    for perm in permutations(range(n)):
        def minor(T,i,j):
            cols=T+[i,j]
            A=[[row[perm[c]] for c in cols] for row in base[:len(cols)]]
            return determinant(A)
        points=[(1,1),(0,1),(1,0)]
        for i,T in enumerate(aux,3):
            points.append((minor(T,0,2)*minor(T,1,i)%P,
                           minor(T,0,1)*minor(T,2,i)%P))
        def bracket(A,B):
            return (A[0]*B[1]-A[1]*B[0])%P
        d=[[bracket(A,B) for B in points] for A in points]
        B=pow(prod(d[i][j] for i,j in combinations(range(n),2)),31,P)
        assert B
        def ratio(i,j,k,l):
            return d[i][j]*d[k][l]*pow(d[i][k]*d[j][l],-1,P)%P
        def end(i,j,k):
            return pow(d[i][j],3,P)*d[i][k]*d[j][k]%P
        row=[]
        for v in reps:
            M=end(*v[:3])*end(*v[-3:][::-1])
            for i in range(2,n-3):
                M*=d[v[i]][v[i+1]]**2
            f=B*pow(M,-9,P)%P
            x=ratio(*v[:4])
            y=ratio(*v[-4:][::-1])
            for _ in range(4):
                row.extend((f,f*y%P))
                f=f*x%P
        rows.append(row)
    det=determinant(rows)
    assert det
    print('heights',heights,'rank',len(rows),'determinant',det,'mod',P)


if __name__=='__main__':
    rank_check((3,2))
    rank_check((2,3))
    rank_check((4,2,4))
