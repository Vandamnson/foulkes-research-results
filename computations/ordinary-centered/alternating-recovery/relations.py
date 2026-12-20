"""Compare all minor relations with the alternating gradient at several receivers."""
from collections import Counter
from itertools import permutations, combinations, combinations_with_replacement
from math import factorial,prod
from operators import powers,weight,parity,sub,add,clean,rank
assert __debug__


def matrix(U,M):
    a=len(M)
    alphabet=powers(a,1)
    lift=Counter()
    # Coefficients at sorted monomials on all a+g columns. Interlace
    # U with each ordered word after multiplying out the determinant.
    for w in permutations(M):
        for z in permutations(alphabet):
            low=tuple(map(add,w,z))
            if low==tuple(sorted(low)):
                word=tuple(sorted(U+low))
                # Choices at equal values when merging two sorted lists.
                times=prod(factorial(j) for j in Counter(word).values())
                den=prod(factorial(j) for L in [U,low] for j in Counter(L).values())
                assert times%den==0
                lift[word]+=parity(w)*parity(z)*(times//den)
    grad=Counter()
    # Choose the one receiver newly entering the wedge. For fixed spectators
    # a repeated receiver value gives only one ordered coefficient.
    for u in sorted(set(U)):
        i=U.index(u)
        remain=U[:i]+U[i+1:]
        for e in alphabet:
            v=sub(u,e)
            if min(v)>=0 and v not in M:
                W=(v,)+M
                grad[e,remain,tuple(sorted(W))]+=parity(W)*u[e.index(1)]
    return clean(lift),clean(grad)


def check(a,g,wt):
    assert sum(wt)==a*(a+g-1)
    groups={}
    for U in combinations_with_replacement(powers(a,a),g):
        groups.setdefault(weight(U),[]).append(U)
    L=[]; A=[]; Z=[]
    # Use rational row spaces and the inverse squared norms of basis vectors.
    from fractions import Fraction
    for M in combinations(powers(a,a-1),a):
        for U in groups.get(sub(wt,weight(M)),[]):
            l,r=matrix(U,M)
            L.append(l)
            A.append(r)
            Z.append({**{(0,k):x for k,x in l.items()},**{(1,k):x for k,x in r.items()}})
    gram=Counter()
    col=0
    for M in combinations(powers(a,a-1),a):
        for U in groups.get(sub(wt,weight(M)),[]):
            # Norm up to the common a!g! from the ordered slot orbits.
            f=Fraction(prod(factorial(k) for k in Counter(U).values()),
                       prod(factorial(k) for u in U+M for k in u))
            for x,s in L[col].items():
                for y,t in A[col].items():
                    gram[x,y]+=s*t*f
            col+=1
    assert not clean(gram)
    r=rank(L); t=rank(A)
    assert r+t==len(Z)==rank(Z) and min(r,t)>0
    print("a g",a,g,"weight",wt,"dimension",len(Z),"lift",r,"gradient",t,"cross product zero",flush=True)


if __name__=="__main__":
    check(3,2,(4,4,4))
    check(3,3,(6,5,4))
    check(4,2,(12,5,3,0))
