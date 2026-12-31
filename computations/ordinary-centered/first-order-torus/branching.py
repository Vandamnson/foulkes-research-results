"""Exact small-rank checks of the branch identity and insertion count in Proof.md."""
from collections import Counter
from math import comb

def compositions(n,d):
    if d==1:
        yield (n,)
    else:
        for i in range(n+1):
            for c in compositions(n-i,d-1):
                yield (i,)+c

def partitions(n,d,lim=None):
    if d==0:
        if n==0: yield ()
    else:
        for i in range(min(n,lim if lim is not None else n),-1,-1):
            if n-i>i*(d-1): break
            for c in partitions(n-i,d-1,i):
                yield (i,)+c

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def mul(x,y):
    z=Counter()
    for i,a in x.items():
        for j,b in y.items():
            z[add(i,j)]+=a*b
    return z

def power(chars,exterior,p):
    n=len(chars[0])
    terms=[Counter() for i in range(p+1)]
    terms[0][(0,)*n]=1
    for c in chars:
        for i in (range(p,0,-1) if exterior else range(1,p+1)):
            for nu,x in terms[i-1].items():
                terms[i][add(nu,c)]+=x
    return terms

def factor(n,edges):
    z=Counter({(0,)*n:1})
    for i,j in edges:
        m=tuple((k==j)-(k==i) for k in range(n))
        z=mul(z,{(0,)*n:1,m:-1})
    return z

def exact(s,z,b,exterior):
    n=s+z
    allm=list(compositions(s,n))
    head=[u for u in allm if sum(u[s:])==0]
    mixed=[u for u in allm if sum(u[s:])>0]
    edges=[(i,j) for i in range(n) for j in range(i+1,n)]
    cross=[(i,j) for i,j in edges if i<s<=j]
    diag=[e for e in edges if e not in cross]
    tail=[e for e in edges if e[0]>=s]
    # Full Weyl extraction on all s+z variables.
    left=mul(power(allm,exterior,b)[b],factor(n,edges))
    main=power(head,exterior,b)
    side=power(mixed,exterior,b)
    # Exterior powers for the cross terms in the Weyl denominator.
    shear=power([tuple((l==j)-(l==i) for l in range(n)) for i,j in cross],True,len(cross))
    expected=Counter()
    d=Counter()
    for k,char in enumerate(shear):
        for p,aux in enumerate(side):
            auxshear=mul(char,aux)
            for wt,count in mul(auxshear,factor(n,tail)).items():
                beta=wt[s:]
                d[p,k,beta]+=count
            for wt,count in mul(mul(main[b-p],auxshear),factor(n,diag)).items():
                if count and all(i>=j for i,j in zip(wt,wt[1:])) and wt[-1]>=0:
                    assert count>0
                    expected[wt]+=(-1)**k*count
    tests=checks=0
    m1=comb(2*s-2,s-1)
    for wt in partitions(s*b,n):
        assert expected[wt]==left[wt],(wt,expected[wt],left[wt])
        tests+=1
    for (p,k,beta),count in d.items():
        B=sum(beta)
        if k and beta[-1]>=0 and list(beta)==sorted(beta,reverse=True) and p+k<=b and B<m1 and count:
            assert count>0
            assert count*(m1-B)**k<= (s*B)**k*d[p+k,0,beta]
            checks+=1
    return tests,checks


def plethysm(n, inner, exterior):
    """Schur coefficients for n slots, computed in n letters."""
    weights = list(compositions(inner, n))
    edges = [(i, j) for i in range(n) for j in range(i+1, n)]
    return mul(power(weights, exterior, n)[n], factor(n, edges))


def complements():
    """Check (3) directly before and after the determinant twist."""
    counts = Counter()
    positive = Counter()
    for a, b in ((2, 3), (2, 4), (3, 4)):
        source = plethysm(a, b, False)
        target = plethysm(b, a, False)
        for q in range(b+2, min(a*b, a+5)+1):
            exterior = q % 2 == 1
            left = plethysm(a, q-b, exterior)
            right = plethysm(b, q-a, exterior)
            for rest in partitions(a*b-q, a-1, q):
                shape = (q,) + rest
                sigma = tuple(q-z for z in shape[::-1])
                theta = (q,)*(b-a) + sigma
                assert source[shape] == left[sigma] >= 0
                assert target[shape+(0,)*(b-a)] == right[theta] >= 0
                counts[exterior] += 1
                positive[exterior] += int(source[shape]>0)
    for ext in (False, True):
        assert positive[ext] > 0
        print("Exterior", ext, "complement pairs", counts[ext],
              "positive sources", positive[ext])


if __name__ == "__main__":
    complements()
    totals = [0, 0]
    for s, z, b in [(2, 2, 4), (3, 1, 4), (3, 2, 3)]:
        for ext in (True, False):
            vals = exact(s, z, b, ext)
            print("s z b exterior", s, z, b, ext, vals)
            totals = [x+y for x, y in zip(totals, vals)]
    assert totals == [144, 92]
    print("Total branching and insertion comparisons", totals)
