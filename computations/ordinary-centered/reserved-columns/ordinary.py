"""Cross-check actual ordinary coefficients for imbalanced first columns."""
from collections import Counter
from functools import cache
from itertools import product
from attach import transpose
from full import ordinary
from comparison import weyl
assert __debug__


@cache
def weight(n,d,target):
    if n==0:
        return int(not target)
    if sum(target)>n*d:
        return 0
    ans=0
    for j in range(1,n+1):
        for v in product(*(range(min(x//j,d)+1) for x in target)):
            if sum(v)>d:
                continue
            rest=tuple(sorted((x-j*y for x,y in zip(target,v) if x>j*y),reverse=True))
            ans+=weight(n-j,d,rest)
    assert ans%n==0
    return ans//n


def direct(n,d,lam):
    return sum(sign*weight(n,d,tuple(sorted(filter(None,w[1:]),reverse=True))) for w,sign in weyl(lam))


def main():
    seen=Counter()
    best=None
    for a,b in ((5,6),(5,7),(6,7),(6,8)):
        tails=[(w,j)+(1,)*(H-2)
               for H in range(3,a-1) for w in range(4,min(a+3,8)) for j in (1,2,3,4)]
        for nu in tails:
            p=sum(nu)
            h,k=transpose(nu)[:2]
            assert h>k
            for B in sorted({nu[0],(a*b-p)//2}):
                lam=(a*b-p-B,B)+nu
                if lam[0]<B or B<nu[0]:
                    continue
                S,T=[direct(n,d,lam) for n,d in ((a,b),(b,a))]
                for n,d,x in ((a,b,S),(b,a,T)):
                    v=ordinary(n,d,nu)
                    assert v[B]-v[B-1]==x
                assert T>=S>=0
                seen["diagrams"]+=1
                seen["independent coefficients"]+=2
                seen["strict"]+=T>S
                seen["positive source"]+=S>0
                seen["area at least twice a"]+=p>=2*a
                if p>=2*a and S>0 and T>S:
                    case=(T-S,a,b,lam,S,T)
                    best=max(best,case) if best else case
        weight.cache_clear()
    for label,count in sorted(seen.items()):
        print(label,count)
    print("largest strict difference with p >= 2a and S positive, a, b, diagram, S, T",best)
    assert best


if __name__=="__main__":
    main()
