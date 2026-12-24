"""Check the exterior residual decomposition at rank four by GL(2) branching."""
from collections import Counter
from functools import cache
from itertools import permutations, product
from leading import reference
assert __debug__


def add(p,q):
    return tuple(x+y for x,y in zip(p,q))


def multiply(a,b):
    answer=Counter()
    for v,c in a.items():
        for w,d in b.items():
            answer[add(v,w)]+=c*d
    return answer


@cache
def power(F,l,wedge=False,unit=True):
    # Weight polynomial for a power of the capped four-letter alphabet.
    alphabet=[v for v in product(range(F+1),repeat=3)
              if sum(v)<=F and (sum(v)>0 or unit)]
    row=[Counter({(0,0,0):1})]+[Counter() for i in range(l)]
    for v in alphabet:
        for i in (range(l,0,-1) if wedge else range(1,l+1)):
            for w,c in row[i-1].items():
                row[i][add(w,v)]+=c
    return row[l]


@cache
def exterior(n,F,P):
    # Include all leading roots, even for a nondominant residual tuple.
    total=0
    for p in permutations(range(4)):
        sign=(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        target=tuple(v+p[i]-i for i,v in enumerate(P,1))
        total+=sign*power(F,n,True)[target]
    return total


@cache
def outside(F,h,k,gain):
    # Take both deviation columns by the exterior specialization. In addition
    # to the two multiset products a distinct type uses both letters.
    ans=[]
    for mutual in range(min(h,k,1)+1):
        for a in range(h-mutual+1):
            for b in range(k-mutual+1):
                signs=(-1)**(mutual+a+b)
                roots=multiply({tuple(-i for i in w):c for w,c in power(1,a).items()},power(1,b))
                H=h-mutual-a
                K=k-mutual-b
                for paired in range(min(H,K)+1):
                    choices=multiply(power(F-1,H-paired),power(F+1,K-paired,False,not gain))
                    poly=multiply(multiply(roots,choices),power(F,paired,True))
                    # GL(2) Weyl expansion on the last two coordinates.
                    types=[]
                    for (v,i,j),c in poly.items():
                        if i>=j:
                            mult=c-poly[v,i+1,j-1]
                            assert mult>=0
                            if mult:
                                types.append((v,i,j,mult))
                    assert sum(c*(i-j+1) for v,i,j,c in types)==sum(poly.values())
                    ans.append((signs,H+K-paired,types))
    return ans


def evaluate(n,F,M,h,k,gain,stats):
    B,q,r=M
    total=0
    for sign,removed,types in outside(F,h,k,gain):
        for v,i,j,c in types:
            # Reciprocate (i,j) as (-j,-i) and use Clebsch-Gordan.
            for w in range(min(q-r,i-j)+1):
                target=(B-v,q-j-w,r-i+w)
                coeff=exterior(n-removed,F,target)
                stats["nonzero residual"]+=coeff!=0
                dominant=(n-removed)*F-sum(target)>=target[0]>=target[1]>=target[2]>=0
                assert not dominant or coeff>=0
                stats["nonzero ordered residual"]+=dominant and coeff!=0
                stats["negative residual"]+=coeff<0
                stats["nonzero away from first summand"]+=w>0 and coeff!=0
                total+=sign*c*coeff
    return total


def main():
    count=Counter()
    for n,f,j in ((5,4,1),(5,5,1),(6,4,1),(5,5,3),(6,5,3)):
        prior=count["values"]
        for h in (0,1):
            for k in range(n-4-h+1):
                rows=(j+1,)*h+(j,)*(n-4-h-k)+(j-1,)*k
                rows=tuple(t for t in rows if t)
                for u,v in ((0,0),(1,0),(1,1),(2,1),(2,2),(3,1)):
                    q,r=j+u,j+v
                    if (rows and rows[0]>r) or sum(rows)+q+r>13:
                        continue
                    for B in range(q,q+4):
                        tail=(B,q,r)+rows
                        A=n*f-sum(tail)
                        if A<B:
                            continue
                        value=reference((A,)+tail,n,f)
                        for gain in range(1+int(j==1 and k>0 and A-f>=B)):
                            want=value
                            if gain:
                                want-=reference((A-f,)+tail,n-1,f)
                            got=evaluate(n,f-j,(B-j,u,v),h,k,gain,count)
                            assert got==want,(n,f,j,h,k,tail,gain,got,want)
                            count["values"]+=1
                            count["unit removed"]+=gain
                            count["two colors"]+=h*k>0
                            count["equal last two leading rows"]+=u==v
        print("outer inner base",n,f,j,"matches",count["values"]-prior)
        outside.cache_clear()
    for k,v in sorted(count.items()):
        print(k,v)
    assert min(count.values())>0


if __name__=="__main__":
    main()
