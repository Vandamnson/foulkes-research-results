"""Sign count for skew forms and their complements, including equality walls."""
from itertools import combinations,combinations_with_replacement,product


def test(n):
    total=0
    margin=10**5
    for s in combinations_with_replacement(range(5),n):
        a=s+tuple(-x for x in s)
        p=sum(x>0 for x in s)
        mid=[x+y for x,y in combinations(a,2)]
        d=sum(x<0 for x in mid)
        z=mid.count(0)
        roots=sum(x+y<0 for x,y in combinations_with_replacement(a,2))
        assert roots==d+p and d>=p*(p-1)//2+2*p*(n-p)
        four=[sum(x) for x in combinations(a,4)]
        for u in range(5):
            extra=sum(w+j*u<0 for w in mid for j in (-2,2))-(u>0)
            if u:
                assert extra>=d+z-1 and extra>roots
            elif p and extra==roots:
                assert n==p==3 and min(s)==max(s)
            # Symmetry gives the same sign totals on complementary subsets.
            for m,isdual in product(range(-2,3),range(2)):
                if not (u or m or p):
                    continue
                # Use only j=0 in the two neighboring sectors.
                other=((2*m<0)+sum(x<2*m for x in four) if isdual else
                       (-2*m<0)+sum(x<-2*m for x in four))
                assert extra+other>roots
                margin=min(margin,extra+other-roots)
                total+=1
    return total,margin


if __name__=="__main__":
    for n in range(3,8):
        print("k",2*n,"directions and minimum margin",*test(n))
