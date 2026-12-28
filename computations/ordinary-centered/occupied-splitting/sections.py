"""Dimension tests of the small-twist Kunneth terms by Weyl extraction."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import comb

@cache
def exponents(mu):
    # Input counts by descending column height, already transposed.
    out=Counter()
    for seq in permutations(range(len(mu))):
        alpha=tuple(t-i+j for i,(t,j) in enumerate(zip(mu,seq)))
        if min(alpha)<0:continue
        sign=(-1)**sum(i>j for i,j in combinations(seq,2))
        out[tuple(sorted(alpha,reverse=True))]+=sign
    return {a:b for a,b in out.items() if b}

def site_types(q,c):
    # Degree r on a site. Parity r after omega plus the cohomology parity.
    return [(r,abs(c-r+1),(r+int(c-r<=-2))%2)
             for r in range(1,q+1) if c-r!=-1]

def extract(mu,c,max_s):
    # Symmetric coefficients on the original transverse letters become
    # square-free coefficients on q letters after omega.
    q=len(mu)
    zero=(0,)*q
    exps=exponents(mu)
    bounds=tuple(map(max,zip(*exps)))
    layer=Counter({(0,zero):1})
    for r,dim,wedge in site_types(q,c):
        for I in combinations(range(q),r):
            nxt=layer.copy()
            for (s,alpha),v in layer.items():
                end=min(max_s-s,min(bounds[i]-alpha[i] for i in I))
                if wedge:end=min(end,dim)
                for k in range(1,end+1):
                    beta=tuple(a+(k if i in I else 0) for i,a in enumerate(alpha))
                    nxt[s+k,beta]+=v*(comb(dim,k) if wedge else comb(dim+k-1,k))
            layer=nxt
    if c==1:
        # Sum all shear degrees. The duals contribute two copies of E
        # in a symmetric algebra after omega, with no change in site count.
        for i in range(q):
            nxt=layer.copy()
            for (s,alpha),v in layer.items():
                for k in range(1,bounds[i]-alpha[i]+1):
                    beta=alpha[:i]+(alpha[i]+k,)+alpha[i+1:]
                    nxt[s,beta]+=v*(k+1)
            layer=nxt
    out=Counter()
    for (s,alpha),v in layer.items():
        if alpha in exps:out[s]+=v*exps[alpha]
    assert min(out.values(),default=0)>=0
    return out

def check(v,z,w,f):
    q=4 if z else 3
    m=v+w+f
    mu=(m,v+w,v)+((z,) if z else ())
    p=sum(mu)
    for c in (0,1):
        dim=extract(mu,c,p)
        assert not any(n>=m+2 and h for n,h in dim.items()),(mu,c,dim)
    return 2

if __name__=="__main__":
    count=0
    for v in range(1,6):
        for w,f in ((1,1),(2,1),(1,3)):
            count+=check(v,0,w,f)
    for v,z in ((2,1),(3,1),(3,2),(4,3),(5,2),(5,4)):
        count+=check(v,z,z//2+1,(v+1)//2+1)
    print("small twists checked, including all cochain degrees at twist one",count)
