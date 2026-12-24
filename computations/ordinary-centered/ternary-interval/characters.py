"""Check the ordered exterior highest weight, sorted remainder and Cauchy sum."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import prod
assert __debug__


def partitions(size,n,cap=None):
    if n==0:
        if not size:
            yield ()
    else:
        for x in range(min(size,size if cap is None else cap),-1,-1):
            yield from ((x,)+v for v in partitions(size-x,n-1,x))


@cache
def weights(lam):
    # GL branching by interlacing, including determinant twists.
    if not lam:
        return {():1}
    out=Counter()
    for v in product(*(range(b,a+1) for a,b in zip(lam,lam[1:]))):
        for mu,count in weights(v).items():
            out[mu+(sum(lam)-sum(v),)]+=count
    return out


def evaluate(lam,alphabet):
    return sum(c*prod(x**i for x,i in zip(alphabet,v)) for v,c in weights(lam).items())


def multiply(a,b):
    out=Counter()
    for i,c in a.items():
        for j,d in b.items():
            out[tuple(u+v for u,v in zip(i,j))]+=c*d
    return out


def coefficient(poly,lam):
    ans=0
    for p in permutations(range(len(lam))):
        sign=(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        target=tuple(v+p[i]-i for i,v in enumerate(lam))
        ans+=sign*poly.get(target,0)
    return ans


def restrict(lam,ordered,m):
    out=Counter()
    for mu,c in weights(lam).items():
        v=tuple(sum(t for t,I in zip(mu,ordered) if j in I) for j in range(m))
        out[v]+=c
    return out


def complete(alphabet,limit):
    row=[1]+[0]*limit
    for y in alphabet:
        for i in range(1,limit+1):
            row[i]+=y*row[i-1]
    return row


def main():
    count=Counter()
    for m in range(1,5):
        for slopes in sorted({(0,)*m,tuple(range(m,0,-1)),tuple(2**i for i in range(m,0,-1))}):
            for parity in (0,1):
                poly={(0,)*m:1}
                sigma=(0,)*m
                for j in range(parity,m+1,2):
                    order=sorted(combinations(range(m),j),key=lambda I:(-sum(slopes[t] for t in I),I))
                    k=len(order)
                    if slopes==(0,)*m:
                        A=tuple(2**t for t in range(4))
                        Y=tuple(prod((2,3,5,7)[i] for i in I) for I in order)
                        want=complete([x*y for x in A for y in Y],6)
                        for b in range(7):
                            got=0
                            for pi in partitions(b,k):
                                if any(pi[4:]):
                                    continue
                                padded=pi[:4]+(0,)*max(0,4-k)
                                got+=evaluate(padded,A)*evaluate(pi,Y)
                            assert got==want[b]
                            count["Cauchy identities"]+=1
                    pi=tuple((3*k-3*i)//k for i in range(k))
                    def highest(p):
                        return tuple(sum(w for w,I in zip(p,order) if i in I) for i in range(m))
                    for b in range(1,6):
                        for part in partitions(b,k):
                            top=highest(part)
                            assert top==tuple(sorted(top,reverse=True))
                            assert coefficient(restrict(part,order,m),top)>0
                            count["restricted highest weights"]+=1
                    poly=multiply(poly,restrict(pi,order,m))
                    sigma=tuple(x+y for x,y in zip(sigma,highest(pi)))
                assert coefficient(poly,sigma)>0
                count["products"]+=1
                # Choose remainders before sorting, including negative parts.
                for v in product(range(-1,3),repeat=m):
                    h=tuple(x+y for x,y in zip(sigma,v))
                    if min(h)<0 or tuple(sorted(h,reverse=True))!=h:
                        continue
                    kappa=tuple(sorted(v,reverse=True))
                    # Extract the coefficient of h directly in s_sigma*s_kappa.
                    shift=tuple(m-1-i for i in range(m))
                    multiplicity=0
                    for perm in permutations(range(m)):
                        sign=(-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
                        need=tuple(h[i]+shift[i]-sigma[a]-shift[a] for i,a in enumerate(perm))
                        multiplicity+=sign*weights(kappa).get(need,0)
                    assert multiplicity>0 and tuple(x-y for x,y in zip(h,kappa)) in weights(sigma)
                    count["tensor products"]+=1
                    count["reordered remainders"]+=v!=kappa
                    count["negative parts"]+=min(v)<0
                    count["tied target"]+=len(set(h))<m
    assert min(count.values())>0
    for k,v in sorted(count.items()):
        print(k,v)


if __name__=="__main__":
    main()
