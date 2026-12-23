"""Test general restrictions, forbidden transvectants and the snake calculation."""
from pathlib import Path
from itertools import product
from collections import Counter
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-triples"))
from maps import family, times_bracket, add
assert __debug__


def witness(c,D,K):
    # Divide by [X,Y]^K. The remaining bracket product is [X,Z]^K[Y,Z].
    terms = {(0,0,0):1}
    for i in [0]*K+[1]:
        terms = times_bracket(terms,i,2)
    coeff = Counter()
    for (x,y,z),n in terms.items():
        if x+y==1:
            coeff[z] += n*((D-K-x)*y-x*(c-K-y))
    assert coeff=={K:K*(c-K)-(D-K)}
    assert coeff[K]<0


def restrictions():
    n = m = 0
    for q in (4,5,6,7,9):
        for M,c in product((2*q+1,2*q+2,2*q+4),range(2*q+1,2*q+7)):
            for P in (M*q,M*q-4,2*M):
                for K in range(1,min(5,q-1)+1):
                    if K in (3,4):
                        witness(c,M*c-P,K)
                        m += 1
                    for j in range(c+2):
                        left = family(M,c,P,j,K)
                        right = family(M,c,P,j,K+1)
                        add(right,family(M+1,c,P+2*K,j-1,K+1),K)
                        assert left==right
                        n += 1
    print("character restrictions",n,"forbidden slices",m)


def test_snake():
    # The four active blocks left after the isomorphisms are removed.
    # Compare initial source minus target against final kernel minus cokernel.
    seen = 0
    for l in (2,3):
        K = l+1
        q = 2*l+1
        M,c = 2*q+1,2*q+4
        P = M*q-4
        for j in range(-1,c+2):
            def val(order,offset,shift):
                y = Counter()
                add(y,family(M+offset,c,P+2*shift,j-offset,order),shift)
                return y
            # Site origin here is m+l. Weights start at the terminal source.
            A,B = val(K,-1,-l),val(K,0,0)
            C,D = val(K,0,1),val(K,1,K)
            Ar,Br = val(K+1,-1,-l),val(K+1,0,0)
            Cr,Dr = val(K+1,1,K+1),val(K+1,2,2*K)
            Bs,Cs = val(K+2,0,0),val(K+2,2,2*K+2)
            for u,v,w,z in product(range(4),repeat=4):
                before = Counter()
                for num,f in ((u,A),(v,B),(-w,C),(-z,D)):
                    add(before,f,0,num)
                for i in range(min(u,w)+1):
                    for k in range(min(v,z)+1):
                        for h in range(min(i,k)+1):
                            after = Counter()
                            for num,f in ((u-i,A),(i,Ar),(v-k,B),(k-h,Br),(h,Bs),
                                          (i-w,C),(h-i,Cr),(-h,Cs),(k-z,D),(-k,Dr)):
                                add(after,f,0,num)
                            assert all(before[x]==after[x] for x in before.keys()|after.keys())
                            seen += 1
    print("signed character comparisons for all allowed small ranks",seen)


if __name__=="__main__":
    restrictions()
    test_snake()
