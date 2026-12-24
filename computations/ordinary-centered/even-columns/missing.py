"""Ranks after selecting every small generator missing all distinguished columns."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations_with_replacement,product
from sectors import (character,chi,joined,multidegree,multiply,parts,product_schur,
                     raising,rank,signed,words)
assert __debug__


@cache
def estimate(nu,beta,groups,profile):
    chosen=Counter(profile)
    counts=Counter(pos for g,prefix in profile for pos in prefix)
    rest=[(n,1) for n in counts.values()]
    private=[]
    for g,(i,n) in enumerate(groups):
        m=n-sum(t for (h,p),t in chosen.items() if g==h)
        if m:
            rest.append((i,m))
    for (g,prefix),m in chosen.items():
        e=groups[g][0]-len(prefix)
        if e:
            private.append((e,m))
    rest=tuple(sorted(rest))
    weights=character(tuple(sorted(private)))
    raw=kept=0
    for theta in parts(sum(i*m for i,m in private)):
        u=sum(chi(theta,p)*c for p,c in weights.items())
        if not u:
            continue
        term=u*multiply(theta,rest,nu)
        assert term>=0 and int(term)==term
        raw+=int(term)
        if len(theta)<=len(beta) and all(x<=y for x,y in zip(theta,beta)):
            kept+=int(term)
    return raw,kept


def test(d,r,groups,tally):
    byweight=defaultdict(list)
    known=product_schur(d,groups)
    for term in product(*(combinations_with_replacement(words(d,i),n) for i,n in groups)):
        nu=multidegree(d,sum((sum(g,()) for g in term),()))
        if not known[nu] or (sum(nu)>7 and r==0 and max(nu)>6):
            continue
        tau=tuple(x for x in nu[r:] if x)
        byweight[nu].append((raising(term),signed(term,r,tau)))
    for weight,cols in byweight.items():
        nu=tuple(x for x in weight if x)
        base=rank(a for a,b in cols)
        assert base+known[weight]==len(cols)==joined(cols,lambda k:True)
        tally["full rank checks"]+=1
        for s in range(min(4,weight[r])+1):
            beta=tuple(x-s for x in nu[r:] if x>s)
            for I in sorted({i for i,n in groups}):
                @cache
                def select(image):
                    return tuple(key for key,col in image if groups[key[0]][0]<=I and all(x>=s for x in col))
                profiles={select(k) for a,b in cols for k in b}
                total=0
                for prof in profiles:
                    actual=joined(cols,lambda k:select(k)==prof)-base
                    raw,bound=estimate(nu,beta,groups,prof)
                    assert 0<=actual<=bound<=raw,(weight,r,s,groups,I,prof,actual,bound,raw)
                    total+=actual
                    tally["rank bounds"]+=1
                    tally["positive ranks"]+=actual>0
                    tally["deletion reduced bound"]+=raw>bound
                    tally["deletion reduced bound at positive rank"]+=raw>bound and actual>0
                    tally["deleted all types"]+=raw>bound==0
                    if actual and s and beta:
                        parity=Counter((g,p) for g,p in prof if (groups[g][0]-len(p))%2)
                        tally["positive ranks with odd degree"]+=bool(parity)
                        tally["repeated odd degree"]+=any(m>1 for m in parity.values())
                assert total>=known[weight]
                select.cache_clear()


if __name__=="__main__":
    tally=Counter()
    for d in (3,4):
        for r in range(d-1):
            for groups in (((2,2),),((2,3),),((2,1),(2,2)),((3,2),),
                           ((3,1),(2,2)),((2,1),(4,1)),((3,1),(3,1)),((2,2),(2,2)),
                           ((3,2),(2,1)),((4,2),),((2,3),(2,1)),((2,1),(2,1),(3,1))):
                test(d,r,groups,tally)
    for k,v in sorted(tally.items()):
        print(k,v)
    assert tally["repeated odd degree"] and tally["deletion reduced bound at positive rank"]
