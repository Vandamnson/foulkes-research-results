"""Formula (21) with tau a row, including the entire binary character.

All convolutions are integer recurrences for Gaussian polynomials. Entries
past the dominant range of the requested highest weight are not used.
"""
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"mixed-center"))
from mixed import direct
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import partitions


def times_gaussian(p,u,v):
    """Multiply coefficients in steps of two by G(u,v) in the same convention."""
    assert u>=0 and v>=0
    u,v = max(u,v),min(u,v)
    for j in range(1,v+1):
        # (1-q^(u+j)) times the previous polynomial, divided by (1-q^j).
        q = p+[0]*u
        for i in range(j,len(q)):
            q[i] += q[i-j]-(p[i-u-j] if i>=u+j else 0)
        p = q
    return p


def centered_add(terms,key,p,sign):
    # Pad symmetrically to align two Laurent polynomials of the same parity.
    if key not in terms:
        terms[key] = [sign*x for x in p]
        return
    z = terms[key]
    assert (len(z)-len(p))%2==0
    s = (len(p)-len(z))//2
    if s>0:
        z = terms[key] = [0]*s+z+[0]*s
    j = max(0,-s)
    for i,v in enumerate(p):
        z[i+j] += sign*v


@cache
def occupied(size,f,exterior):
    out = {}
    if size==0:
        return {0:[1]}
    for parts in partitions(size,size):
        v = [1]
        for k in set(parts):
            l = parts.count(k)
            u = f-k-l if exterior else f-k
            if u<0:
                break
            v = times_gaussian(v,u,l)
        else:
            centered_add(out,len(parts),v,1)
    return out


def convolve_small(p,q):
    # One point evaluation with carry-free nonnegative coefficients.
    width = (sum(p)*sum(q)).bit_length()//8+1
    def encoded(v):
        return int.from_bytes(b"".join(k.to_bytes(width,"little") for k in v),"little")
    z = (encoded(p)*encoded(q)).to_bytes(width*(len(p)+len(q)-1),"little")
    return [int.from_bytes(z[i:i+width],"little") for i in range(0,len(z),width)]


def binary(n,f,h,e):
    D = n-h-2
    assert D>=0 and e>0 and h>0
    out = {}
    for neg in range(3):
        for both in range(e-neg+1):
            for x in range(e-neg-both+1):
                y = e-neg-both-x
                for j,left in occupied(x,f,True).items():
                    for v,right in occupied(y,f,False).items():
                        # l is the y-degree of the inverse binary factor,
                        # both accounts for the inverse P-y crossing.
                        imax = min(D-v,f-h-2+j)-both
                        if imax<0:
                            continue
                        base = convolve_small(left,right)
                        if neg==1:
                            base = times_gaussian(base,1,1)
                        for l in range(imax+1):
                            alpha = h+2+both+l-j
                            beta = D-both-l-v
                            if alpha<0:
                                continue
                            p = times_gaussian(base,l,1)
                            centered_add(out,(alpha,beta),p,(-1)**(neg+both+l))
    acc = {}
    for (alpha,beta),v in out.items():
        left = (alpha,f-alpha)
        right = (f,beta)
        small,big = sorted((left,right),key=lambda t:t[0]*t[1])
        u = times_gaussian(v,*small)
        centered_add(acc,big,u,1)
    total = {}
    for pair,v in acc.items():
        centered_add(total,0,times_gaussian(v,*pair),1)
    row = total.get(0,[])
    if row:
        assert row==row[::-1]
        assert (len(row)-1-n*f+h+e)%2==0
    def at(w):
        i = (len(row)-1-w)//2
        return row[i] if i>=0 else 0
    M = n*f-h-e
    result = {m:at(M-2*m)-at(M-2*m+2) for m in range(e+1,M//2+1)}
    assert all(v>=0 for v in result.values())
    return result


def check():
    checks = 0
    for a,b,h,e in [(3,5,1,1),(3,6,1,2),(4,5,2,1),(4,6,2,3),
                    (4,8,2,3),(5,6,2,3),(5,7,3,2),(5,7,3,4)]:
        for n,f in [(a,b),(b,a)]:
            for m,v in binary(n,f,h,e).items():
                lam = (a*b-h-e-m,m,e+1)+(1,)*(h-1)
                assert v==direct(n,f,lam),(n,f,lam,v,direct(n,f,lam))
                checks += 1
    print("Weyl checks of the two orientations",checks)


def example(a,e,detail=False):
    h = a-2
    b = 2*a
    src = binary(a,b,h,e)
    dst = binary(b,a,h,e)
    assert src.keys()==dst.keys()
    assert all(src[m]<=dst[m] for m in src)
    positive = [m for m,v in src.items() if v]
    strict = [m for m in src if dst[m]>src[m]]
    print("a b tail height excess",a,b,h,e,"legal",len(src),
          "positive sources",len(positive),"strict",len(strict))
    if detail:
        last = max(src)
        assert (a,b,h,e,last)==(100,200,98,6,9948)
        assert list(src)==list(range(7,9949))
        assert positive==list(range(4387,9949))
        assert strict==list(range(4388,9949))
        assert dst[last]>26_000_000*src[last]>0
        print("At equal top rows",last,"source",src[last],"target",dst[last])
        print("First positive source and first strict comparison",min(positive),min(strict))
        assert 2*last==a*b-h-e and 0<src[last]<dst[last]
        print("Difference",dst[last]-src[last])


if __name__=="__main__":
    check()
    for a in (6,8,10,20,50,100):
        example(a,6,a==100)
