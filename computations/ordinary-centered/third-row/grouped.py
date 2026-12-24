"""Reproduce each grouped-step difference and the final outer multiplications."""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-sites"))
from fixed import coefficients,profile,reference
assert __debug__


def check(a,b,groups,B,gamma,data):
    def lam(n,d):
        A=n*d-B-sum(gamma)
        assert A>=B>=gamma[0]
        return (A,B)+gamma

    def value(n,d):
        return reference(lam(n,d),n,d)

    S=value(a,b)
    result=S
    d=b
    example=None
    for j in range(groups):
        n=a+j+1
        e=(b-a)//groups+int(j<(b-a)%groups)
        d-=e
        assert e>=1 and n-d<=groups
        T=value(n,d)
        G,signed=coefficients(lam(n,d),n,d,0,1,True)
        P=coefficients(lam(n-1,d),n-1,d,0,1,False)[0]
        source=coefficients(lam(n-1,d+e),n-1,d+e,0,1,False)[0]
        L=source-P
        assert P==value(n-1,d) and source==result==value(n-1,d+e)
        assert G==T-P>=0 and T-result==G-L
        if T<result and not example:
            example=(a,b,groups,lam(a,b),n,d,e,G,L,S,value(b,a))
        result+=G-L
        data["steps"]+=1
        data["decreases"]+=G<L
        data["cap drops above one"]+=e>1
        data["positive gain with negative term"]+=G>0 and min(signed)<0
    assert d==a
    for n in range(a+groups+1,b+1):
        nextval=value(n,a)
        assert nextval>=result
        result=nextval
        data["pure outer increases"]+=1
    assert result==value(b,a)>=S
    data["paths"]+=1
    data["strict endpoint"]+=result>S
    return example


if __name__=="__main__":
    data=Counter()
    record=None
    for a,b,groups in ((4,6,1),(5,7,1),(5,8,2),(6,9,1),(6,9,2)):
        for g in ((3,),(2,2),(4,2),(3,3),(3,2,1),(2,2,2),(3,3,1)):
            if len(g)+2>a:
                continue
            for B in range(g[0],(a*a-sum(g))//2+1):
                sample=check(a,b,groups,B,g,data)
                if sample and record is None:
                    record=sample
        profile.cache_clear()
    for key in sorted(data):
        print(key,data[key])
    print("decrease a b groups input n d drop G L full_source full_target",record)
    assert min(data.values())>0
