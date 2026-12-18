"""First all-gap example of Constant-tail Section 6, exact coefficient checks."""
from itertools import combinations,permutations,product,combinations_with_replacement
from collections import Counter
from math import factorial,prod
from line import rank


def sign(p):
    return (-1)**sum(x>y for j,x in enumerate(p) for y in p[j+1:])


# Old binary directions are e1 four times, e2 four times. Each block
# of transverse vectors is a basis followed by minus its sum.
T=[[0]*6 for _ in range(8)]
for label,row in [(0,0),(1,2),(2,3),(4,1),(5,4),(6,5)]:
    T[label][row]=1
    T[label//4*4+3][row]=-1


def residual_det(C,rows):
    # Det of the four points in the two binary and the selected transverse
    # coordinates, with separate scaling variables for the transverse columns.
    ans=Counter()
    for p in permutations(range(4)):
        i,j,s,t=[C[v] for v in p]
        if i<4 and j>=4:
            ans[tuple(sorted((s,t)))]+=sign(p)*T[s][rows[0]]*T[t][rows[1]]
    return {m:v for m,v in ans.items() if v}


def projected():
    # Here C has four sites, q=7, a=8, s=2, h=4, k=2. A(C) is a
    # four-site determinant. The R transverse vectors are e1,e2,e4,e6.
    # The determinant with R therefore uses e3,e5 on the old sites.
    terms=Counter()
    for C in combinations(range(8),4):
        for m,x in residual_det(C,(0,1)).items():
            for w,y in residual_det(C,(2,4)).items():
                terms[tuple(sorted(m+w))]+=x*y
    # Every nonzero term uses two old sites of each binary direction.
    # The matching permanent is therefore the same polynomial on R.
    assert any(terms.values())
    assert all(sum(i<4 for i in m)==2 for m,x in terms.items() if x)
    for e in [(1,2,4,5),(2,3,2,5),(1,3,3,5),(3,3,3,3)]:
        coeff=0
        for m,x in terms.items():
            beta=tuple(d-2+m.count(i) for i,d in enumerate(e+e))
            if min(beta)<0:
                continue
            assert sum(beta[:4])==sum(beta[4:])==6
            coeff+=x*(factorial(6)**2//prod(factorial(i) for i in beta))
        if coeff:
            print('z exponents',e+e,'coefficient up to common factors',coeff)
            return coeff
    raise AssertionError('chosen projection tests all zero')


def test():
    scale=projected()
    # R projections are (1,v) at distinct positive v, so Delta and the
    # permanent are nonzero. B ranges over Sym^4 U_2. Evaluate on all
    # four-element subsets of six values and test joint rank.
    exps=list(combinations_with_replacement(range(3),4))
    cols=[{} for _ in exps]
    for i,v in enumerate(combinations(range(1,7),4)):
        f=scale*prod(b-a for a,b in combinations(v,2))
        f*=4*sum((a*b)**2 for a,b in combinations(v,2))
        assert f
        for e,col in zip(exps,cols):
            col[i]=f*sum(prod(x**p for x,p in zip(v,pp)) for pp in set(permutations(e)))
    assert rank(cols)==len(cols)==15
    print('a=8 q=7 s=2 degree 12 reduced seed space rank',len(cols))


if __name__=='__main__':
    test()
