"""Check the Cartan argument in Section 5 by direct matrix differentiation."""
from itertools import permutations, product
from math import comb, prod

def sign(p):
    return (-1)**sum(x > y for i,x in enumerate(p) for y in p[i+1:])

def plus(a,b):
    result = a.copy()
    for mask,z in b.items():
        result[mask] = result.get(mask,0) + z
    return {m:z for m,z in result.items() if z}

def times(a,b):
    # nilpotent commuting variables, one for each differentiation
    result = {}
    for i,x in a.items():
        for j,y in b.items():
            if i & j == 0:
                result[i|j] = result.get(i|j,0)+x*y
    return {m:z for m,z in result.items() if z}

def det(A):
    ans = {}
    for p in permutations(range(len(A))):
        item = {0:sign(p)}
        for i,j in enumerate(p):
            item = times(item,A[i][j])
        ans = plus(ans,item)
    return ans

def multiply(seq):
    out = {0:1}
    for x in seq:
        out = times(out,x)
    return out

def prefix_entries(matrix):
    # one satellite at index w+1, core 0,...,w
    w = len(matrix)
    M = [[{0:1}]*(w+2)] + matrix
    minors = [det([row[:-1] for row in M])]
    for c in range(w+1):
        choices = [j if j!=c else w+1 for j in range(w+1)]
        minors.append(det([[row[j] for j in choices] for row in M]))
    return minors

def prefix(F,degree,corr,extra):
    delta = F[0]
    w = len(F)-2
    v = {}
    for x in F[1:]:
        linear = plus(times(x,{0:w+1}),times(delta,{0:-1}))
        v = plus(v,times(linear,linear))
    return multiply([delta]*degree+F[1:]*corr+[v]*extra)

def test(w,n,z,N,corr,k):
    q = N+(w+1)*corr+2*k
    assert q >= n
    m = w+2
    base = [[-1]+[int(i==j) for j in range(w)]+[0] for i in range(w)]
    # all signed core cofactors equal 1, satellite zero
    x = [[val+(i+1)*(z if j==w+1 else 1) for j,val in enumerate(row)] for i,row in enumerate(base)]
    F = prefix_entries([[{0:a} for a in row] for row in x])
    # The decomposable line of covectors from Section 5.2.
    line = [plus(a,{1<<i:((w+1) if j==0 else 1) for i in range(n)}) for j,a in enumerate(F)]
    polar = prefix(line,N,corr,k).get((1<<n)-1,0)
    # Direct application of the determinant differential for chi, n times.
    answer = 0
    perms = list(permutations(range(w+1)))
    for cols in product(perms,repeat=n):
        matrix = [[{0:a} for a in row] for row in x]
        for h,p in enumerate(cols):
            for i in range(w):
                matrix[i][p[i+1]][1<<(w*h+i)] = 1
        val = prefix(prefix_entries(matrix),N,corr,k)
        answer += prod(sign(p) for p in cols)*val.get((1<<(n*w))-1,0)
    normal = prod((q-i+h) for i in range(n) for h in range(w))
    assert answer*prod(range(q-n+1,q+1)) == polar*normal,(w,n,z,N,corr,k,answer,polar,normal)
    return int(bool(polar))

def verify():
    cases=hit=0
    for w,n in [(1,1),(1,2),(1,3),(2,1),(2,2),(3,1),(3,2)]:
        for z,N,corr,k in product((-2,2), (2,3), (1,), (0,1)):
            if w==3 and n==2 and (N>2 or z<0):
                continue
            hit += test(w,n,z,N,corr,k)
            cases+=1
    print("Cartan contraction tests and nonzero evaluations",cases,hit)

if __name__=="__main__":
    verify()
