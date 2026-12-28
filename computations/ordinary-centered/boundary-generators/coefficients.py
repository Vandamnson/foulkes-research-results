"""Boundary residue, signed strings and the two highest free terms."""
from collections import Counter
from functools import cache
import sys
sys.path.insert(0,"../shared-row")
sys.path.insert(0,"../neighboring-tails")
from transfer import total,bracket,hw,G,mul,wedge,clean
from neighbors import site,times

@cache
def hook(v,rho):
    if not 1<=rho<=min(3,v-1):return ()
    # Jacobi-Trudi expansion along the first row of the hook
    return total((mul(G(3,v-rho+i),wedge(3,rho-i)),(-1)**i) for i in range(rho+1))

def last(v,f,rho):
    if rho>1:return mul(bracket(f+1),hook(v,rho))
    return total([(mul(mul(bracket(f-1),bracket(2)),G(3,v-1)),1),
                  (mul(bracket(v+1),bracket(max(0,f+1-2*v))),-1)])

def tail(v,f,rho,c):
    s=v+f+1+rho
    terms=[]
    for h in range(rho+1):
        p=h*(f+rho+1)-2*v-rho
        if h==rho and p<0:continue
        terms.append((mul(bracket(p),mul(wedge(v,h),G(s,c-s+h))),(-1)**(rho-h)))
    return total(terms)

def weights(a):return Counter({len(a)-1-2*i:x for i,x in enumerate(a) if x})
def residue(v,f,rho):
    m=v+f
    if rho>1:return (),last(v,f,rho)
    return G(2,v-2),total([(mul(bracket(f+1),hook(v,1)),1),
                            (mul(bracket(f+2),G(3,v-3)),-1)])

def test(v,f,rho):
    s=v+f+1+rho
    a,b=residue(v,f,rho)
    val=total([(b,1),(mul(a,bracket(s+1)),-1)])
    c=last(v,f,rho)
    if rho==1:
        p=mul(bracket(v+1),bracket(max(0,2*v-1-f)))
        assert total([(val,1),(p,-1)])==c
    else:assert val==c
    assert min(hw(c).values(),default=0)>=0
    assert min(hw(mul(c,(1,0,1))).values(),default=0)>=0
    if rho==3 and f>=5 and rho*(f+rho)-2*v<2:
        neg=mul(bracket(v+1),bracket(2*v-f-1))
        diff=total([(c,1),(neg,-1)])
        assert min(hw(diff).values(),default=0)>=0
        assert min(hw(mul(diff,(1,0,1))).values(),default=0)>=0
        return 1
    return 0

def identity():
    # Triples give the exponents of z, z^v and z^f, treated independently.
    def b(*indices):
        out=Counter({(0,0,0):1})
        for p in indices+(1,)*(5-len(indices)):
            if isinstance(p,int):p=(p,0,0)
            tmp=Counter()
            for a,w in out.items():
                for e in (-1,1):tmp[tuple(i+e*j for i,j in zip(a,p))]+=e*w
            out=tmp
        return out
    def v(j):return j,1,0
    def f(j):return j,0,1
    check=b(f(1),3,v(-1),v(1),v(2))
    check.subtract(b(f(2),v(-2),v(-1),v(0)))
    check.subtract(b((3,1,1),3,v(-1),v(0)))
    check.subtract(b(f(-1),2,v(0),v(1),v(2)))
    check.subtract(b(v(1),(-1,2,-1),2,3))
    assert not any(check.values())
    print("Laurent identity verified")

if __name__=="__main__":
    identity()
    count=cases=covered=0
    for v in range(2,8):
        for f in (1,2,3):
            for rho in range(1,2*v):
                mu=(v+f,v,v)
                a,b=residue(v,f,rho)
                assert weights(a)==site(0,mu,mu[0]+1+rho)
                assert weights(b)==site(1,mu,mu[0]+1+rho)
                count+=1
    print("direct pairs of residues",count)
    for v in range(2,40):
        for f in range(1,2*v+3):
            for rho in range(1,5):
                covered+=test(v,f,rho)
                cases+=1
    print("free terms",cases,"cubic comparisons",covered)
