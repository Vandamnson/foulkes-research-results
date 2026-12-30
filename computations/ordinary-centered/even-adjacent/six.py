"""Exact interpolation certificate for the second b=6 kernel.

Columns of the input matrix are listed first. For each receiver u,
bit j in 0,...,5 stands for the square-zero transfer variable at old
slot j. For the extra exchange bits 6,7 stand for r,s with operators
exp(r E_uj) exp(s E_ju), applied before summing. No normalization.
"""
from itertools import combinations
from itertools import product
from functools import lru_cache

def det(A):
    return (sum((-1)**i * x * det([row[:i]+row[i+1:] for row in A[1:]]) for i,x in enumerate(A[0])) if A else 1)
def mul(A,B):
    C={}
    for i,a in A.items():
        for j,b in B.items():
            if not i&j: C[i|j]=C.get(i|j,0)+a*b
    return C
def test(X,receivers=range(6)):
    out=[]
    @lru_cache(None)
    def minor(T):
        return det([[X[i][k] for k in range(len(T))] for i in T])
    for u in receivers:
        old=[i for i in range(6) if i!=u]
        def D(S):
            def at(j):
                return minor(tuple(u if i==j else i for i in S))
            return {0:at(None)}|{1<<j:at(j) for j in S}
        terms=[]
        for T in combinations(old,3):
            v=D(T)
            for i in T:
                v=mul(v,D([j for j in old if j!=i]))
            terms.append(mul(v,v).get(63^(1<<u),0))
        out.append(sum(terms))
    return out

def testN(X):
    out=[]
    for u in range(6):
        old=[i for i in range(6) if i!=u]
        terms=[]
        for j in old:
            def D(S):
                raw={}
                def at(S):
                    return det([[X[i][k] for k in range(len(S))] for i in S])
                def emit(m,L):
                    d=at(L)
                    raw[m]=d
                    if j in L and u not in L:
                        raw[m+64]=at([u if i==j else i for i in L])
                    if u in L and j not in L:
                        raw[m+128]=at([j if i==u else i for i in L])
                        raw[m+192]=d
                emit(0,S)
                for z in S:
                    emit(1<<z,[u if i==z else i for i in S])
                return raw
            for T in combinations(old,3):
                v=D(T)
                for i in T:
                    v=mul(v,D([j for j in old if j!=i]))
                terms.append(mul(v,v).get(255^(1<<u),0))
        out.append(sum(terms))
    return out

if __name__=="__main__":
    G=[(p,q,1) for p in range(4) for q in range(4-p)]
    I=[(1,0,0,0),(0,1,0,0),(0,0,1,0)]
    count=0
    for Y in product(G, repeat=3):
        X=I+[v+(1,) for v in zip(*Y)]
        assert sum(test(X))==0
        count+=1
    print("M interpolation zeros:",count)
    X=I+[(-1,0,-1,1),(-1,1,-2,1),(2,1,-1,1)]
    A,B=test(X),testN(X)
    print("M:",A,"sum",sum(A))
    print("N:",B,"sum",sum(B))
    assert sum(A)==0 and sum(B)==139968
    # Independent double exchange extraction by ordinary interpolation.
    # First s then r. Degree at most five in s and at most six in r after
    # extracting s. The six-point centered derivative rule is exact here.
    weights={-3:-1,-2:9,-1:-45,1:45,2:-9,3:1}
    C=[0]*6
    for u in range(6):
        for j in range(6):
            if u==j: continue
            for r,wr in weights.items():
                for s,ws in weights.items():
                    Y=X[:]
                    Y[j]=[a+r*b for a,b in zip(X[j],X[u])]
                    Y[u]=[a+s*b for a,b in zip(X[u],Y[j])]
                    C[u]+=wr*ws*test(Y,[u])[0]
    assert C==[v*3600 for v in B]
    print("N interpolation agrees for all six receiver sums.")
