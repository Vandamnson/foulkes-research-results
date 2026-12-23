"""A homogeneous matrix frame on a quintic form, computed modulo 1009."""
from itertools import combinations, permutations
import numpy as np
from sympy import Matrix

p = 1009
d = 5
r = 8
point = np.array([[45,934,638,594,577],
                  [842,100,24,30,274],
                  [962,207,417,232,306],
                  [690,683,890,956,945],
                  [317,390,974,63,320],
                  [300,983,546,722,847],
                  [127,960,944,387,110],
                  [825,92,752,606,379]],dtype=np.int64)
e8 = [[6,4,3,2,0],[2,3,4,5,7],[0,1,3,4,5],[2,4,5,6,7],[0,1,2,4,6],[0,1,2,3,7],[0,1,5,6,7],[1,3,5,6,7]]
e10 = [[0,1,2,8,7],[0,2,3,4,9],[0,1,3,5,9],[1,3,4,5,6],[5,6,7,8,9],[0,3,5,6,9],[0,1,2,4,8],[4,5,7,8,9],[2,3,6,7,8],[1,2,4,6,7]]


def tables(forms):
    # Cofactors give a column v with L.v=det([L,M]) when M has four rows.
    cof = np.zeros((r,)*4+(d,),dtype=np.int64)
    for c in combinations(range(r),4):
        M = Matrix(forms[list(c)])
        v = np.array([(-1)**j*int(M[:,[i for i in range(d) if i!=j]].det())
                      for j in range(d)])%p
        for k in permutations(range(4)):
            I = tuple(c[j] for j in k)
            cof[I] = v*(-1)**sum(i>j for l,i in enumerate(k) for j in k[l+1:])%p
    det = np.einsum('ai,bcdei->abcde',forms,cof)%p
    assert np.count_nonzero(det)==len(list(permutations(range(r),d)))


    return cof,det


def matrix(edges,forms,cof,det):
    # All vertices have degree five. The first four legs of the marked
    # edge go to the cofactor. The last leg becomes the output covector.
    sites = sorted(set(sum(edges,[])))
    assert sites==list(range(len(edges))) and all(sum(edges,[]).count(i)==5 for i in sites)
    assert all(len(e)==len(set(e))==d for e in edges)
    forb = [set() for _ in sites]
    for e in [edges[0][:4]]+edges[1:]:
        for x,y in permutations(e,2):
            forb[x].add(y)
    # Compress assignments by their equality patterns.
    patterns = []
    def grow(u,k):
        if len(u)==len(sites):
            patterns.append((u,k))
            return
        banned = {u[i] for i in forb[len(u)] if i<len(u)}
        for j in range(min(k+1,r)):
            if j not in banned:
                grow(u+[j],max(k,j+1))
    grow([],0)
    result = np.zeros((d,d),dtype=np.int64)
    for u,k in patterns:
        colors = np.array(list(permutations(range(r),k)),dtype=np.int64).T
        def values(e):
            return tuple(colors[u[j]] for j in e)
        coeff = np.ones(colors.shape[1],dtype=np.int64)
        for e in edges[1:]:
            coeff = coeff * det[values(e)]%p
        col = cof[values(edges[0][:4])]
        row = forms[values(edges[0][4:])]
        result = (result + (col.T*coeff)@row)%p
    return result


def rank(a):
    a = a.copy()
    k = 0
    for j in range(a.shape[1]):
        pivot = next((l for l in range(k,len(a)) if a[l,j]),-1)
        if pivot==-1:
            continue
        a[[k,pivot]] = a[[pivot,k]]
        a[k] = a[k]*pow(int(a[k,j]),-1,p)%p
        a[k+1:] = (a[k+1:]-a[k+1:,j:j+1]*a[k])%p
        k+=1
    return k



def generate(forms,verbose):
    cof,det = tables(forms)
    A = matrix(e8,forms,cof,det)
    B = matrix(e10,forms,cof,det)
    I = np.eye(d,dtype=np.int64)
    # Matrices, their products, and scalar matrices from traces are covariants.
    generators = [(8,A),(10,B),(8,I*(A.trace()%p)),
                  (18,I*((A@B).trace()%p)),(20,I*((B@B).trace()%p))]
    terms = {0:[I]}
    for n in range(2,45,2):
        terms[n] = [x@y%p for j,y in generators for x in terms.get(n-j,())]
        if verbose and terms[n]:
            dim = rank(np.asarray(terms[n]).reshape((-1,d*d)))
            assert dim==25 if n==44 else dim<25
            print('degree, products in this construction, rank:',n,len(terms[n]),dim)
    return np.asarray(terms[44])


if __name__=='__main__':
    frame = generate(point,True)
    select = []
    for i in range(len(frame)):
        mat = frame[select+[i]].reshape(-1,d*d)
        if rank(mat)>len(select):
            select.append(i)
        if len(select)==25:
            break
    assert len(select)==25
    S = frame[select]
    first = int(Matrix(S.reshape(-1,25)).det())%p
    assert first!=0
    pair = np.einsum('aij,bji->ab',S,S)%p
    second = int(Matrix(pair).det())%p
    assert second==first*first%p and second!=0
    print('selected independent products, zero-based:', select)
    print('frame and trace-pairing determinants modulo 1009:',first,second)
    for g in (np.array([[int(i==j)+int(i+1==j) for j in range(d)] for i in range(d)]),
              np.diag([2,3,1,1,1]), np.eye(d,dtype=np.int64)[[2,1,0,3,4]]):
        detg = int(Matrix(g).det())%p
        new = generate(point@g%p,False)
        assert np.array_equal((g@new)%p,((frame@g)%p)*pow(detg,44,p)%p)
        print('covariance verified at determinant:',detg)
