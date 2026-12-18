"""Check the exceptional first later step by a split alphabet and by ordinary Schur products."""
from steps import partitions,skew,strips,cache
from increments import sites
from direct import shifts

@cache
def tensor(alpha,tau):
    # Select the two highest spaces independently. No permutations mixing the alphabets.
    d=sum(alpha)+sum(tau)
    def positive(v):
        return tuple(sorted((x for x in v if x),reverse=True))
    total=0
    for u,a in shifts(len(alpha)):
        first=tuple(x+t for x,t in zip(alpha,u))
        if min(first,default=0)<0:continue
        for w,b in shifts(len(tau)):
            second=tuple(x+t for x,t in zip(tau,w))
            if min(second,default=0)<0:continue
            total+=a*b*sum(sites(positive(first+second),l,2,d) for l in range(d//2+1))
    assert total>=0
    return total

def check(e):
    p=e+7
    shapes=splits=ties=squares=shifted=standard=0
    for x in range(1,e+1):
        for y in range(min(e-x,x)+1):
            for tail in partitions(e-x-y,e,e):
                if len(tail)>e//2:continue
                need=tensor((x,y),tail)
                mu=(p+x,p+y)+tail
                if e<=7 and len(tail)<=2:
                    assert need==skew(mu,(p,p))
                    have=sum(skew(nu,(p-1,2)) for nu in strips(mu,p-1))
                    assert have>=need
                    shapes+=1
                if not need:continue
                if x!=y:
                    # A single horizontal strip of length two realizes the requested summand.
                    assert tuple(filter(None,(x,y))) in set(strips((x+1,y+1),2))
                    splits+=1
                    continue
                more=sum(tensor((x+i,x-i),tail) for i in range(1,x+1))
                other=sum(tensor((x+1,x),nu) for nu in strips(tail,1))
                assert need<=more+other,(x,y,tail,need,more,other)
                ties+=1
                squares+=need
                shifted+=more
                standard+=other
    print(e,shapes,splits,ties,squares,shifted,standard,flush=True)
    sites.cache_clear()

if __name__=='__main__':
    print('e whole-products unequal equal demand two-row three-row')
    for e in range(2,13):check(e)
