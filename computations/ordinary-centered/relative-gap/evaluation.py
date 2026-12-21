"""Ranks of all substitutions up to symmetry in Section 9."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"capped-growth"))
from cohomology import rank
assert __debug__


def matrix(h,groups,d,t):
    # Each group specifies its degree and count. Use the monomial symmetric
    # basis for each symmetric power and the exterior basis on d arguments.
    spaces=[tuple(combinations_with_replacement(
        tuple(combinations_with_replacement(range(h),k)),m)) for k,m in groups]
    patterns=[p for p in product(*(range(m+1) for k,m in groups)) if sum(p)==t]
    assert patterns
    for row in product(*spaces):
        expansion=tuple(product(*(sorted(set(permutations(v))) for v in row)))
        for wedge in combinations(range(h),d):
            out=Counter()
            for chosen in permutations(wedge,t):
                rest=tuple(x for x in wedge if x not in chosen)
                order=chosen+rest
                sign=(-1)**sum(x>y for i,x in enumerate(order) for y in order[i+1:])
                for pattern in patterns:
                    for term in expansion:
                        offset=0
                        key=[]
                        for z,c in zip(term,pattern):
                            # Evaluate on the first c sites in this group.
                            # Leave every site ordered in the codomain.
                            for i,a in enumerate(z):
                                if i<c:
                                    a=tuple(sorted(a+(chosen[offset],)))
                                    offset+=1
                                key.append(a)
                        out[pattern,tuple(key),rest]+=sign
            yield out


def check():
    n=num=lost=control=0
    for h in (2,3,4):
        for groups in (((1,1),),((1,2),),((2,2),),((1,1),(2,1)),
                       ((0,1),(1,2)),((1,3),),((1,2),(2,1))):
            slots=sum(m for k,m in groups)
            for d in range(1,min(h,3)+1):
                for t in range(1,min(d,slots)+1):
                    cols=list(matrix(h,groups,d,t))
                    r=rank(cols)
                    if h<=slots+d-t:
                        assert len(cols)==r,(h,groups,d,t,len(cols),r)
                        n+=1
                        num+=r
                    else:
                        control+=1
                        lost+=r<len(cols)
    assert lost>0
    print("Jointly injective families checked",n,"columns",num)
    print("Families beyond the dimension condition",control,"rank losses",lost)


if __name__=="__main__":
    check()
