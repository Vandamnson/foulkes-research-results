"""Compare the Wronskian bundle formula with direct plethysm characters."""
from collections import Counter
from functools import cache
from math import comb
from pathlib import Path
import sys

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root/"averaged-pairs"))
from flags import coeff

assert __debug__


@cache
def chars(j,k,exterior=False):
    # SL2 exponents in Sym^k or wedge^k of binary forms of degree j.
    if k < 0:
        return {}
    dp = [Counter() for _ in range(k+1)]
    dp[0][0] = 1
    for w in range(-j,j+1,2):
        for i in (range(k,0,-1) if exterior else range(1,k+1)):
            for u,c in dp[i-1].items():
                dp[i][u+w] += c
    return dict(dp[k])


def mul(*vectors):
    out = {0:1}
    for v in vectors:
        z = Counter()
        for i,c in out.items():
            for j,d in v.items():
                z[i+j] += c*d
        out = dict(z)
    return out


def combine(*pairs):
    out = Counter()
    for n,v in pairs:
        for w,c in v.items():
            out[w] += n*c
    return {k:c for k,c in out.items() if c}


def bundle(a,d):
    out = {}
    for i in range(a-1):
        fac = chars(2*a-2,a-2-i,True)
        p = mul(fac,chars(a,i),chars(a,d-1-i))
        q = mul(fac,chars(a,i-1),chars(a,d-2-i))
        out = combine((1,out),((-1)**i,p),((-1)**(i+1),q))
    return out


def weight_two(n,b,skew=False):
    # Binary character in transverse weight two. Use the two possible
    # allocations 2 and 1+1, keeping the specified transverse symmetry.
    pair = mul(chars(b,n-2), chars(b-1,2,skew))
    single = {} if skew else mul(chars(b,n-1), chars(b-2,1))
    return combine((1,pair),(1,single))


def check(a,d):
    b = a+d
    f = bundle(a,d)
    assert f == combine((1,weight_two(b,a)), (-1,weight_two(a,b)))
    assert weight_two(b,a,True)==weight_two(a,b,True)
    assert all(f.get(i,0)>=f.get(i+2,0) for i in range(a*b))
    # Centered SL2 version of the compact Gaussian product.
    assert mul(f,chars(a-1,1),chars(b-1,1)) == mul(
        chars(b-1,a-1),chars(d-1,1),chars(a-2,1),chars(b-2,1))
    if d==1:
        assert f==chars(a+1,a-2)
        assert sum(f.values())==comb(2*a-1,a-2)
    return f


def schur(n,m,lam):
    # Independent alternating sum of weight multiplicities in Sym^n(Sym^m).
    return coeff(n,m,lam)


if __name__=="__main__":
    pairs = direct = 0
    for a in range(2,17):
        for d in range(1,11):
            b = a+d
            result = check(a,d)
            pairs += 1
            if a<=6 and d<=3:
                for tail in ((2,),(1,1)):
                    for r in range(tail[0],(a*b-2)//2+1):
                        lam = (a*b-2-r,r)+tail
                        value = schur(b,a,lam)-schur(a,b,lam)
                        j = lam[0]-r
                        expected = result.get(j,0)-result.get(j+2,0) if tail==(2,) else 0
                        assert value==expected, (a,b,lam,value,expected)
                        direct += 1
            if d==1 and a<=9:
                diff = [result.get(a*b-2-2*r,0)-result.get(a*b-2*r,0)
                        for r in range(a,(a*b-2)//2+1)]
                print("adjacent",a,b,"dimension",sum(result.values()),
                      "multiplicities starting at second part",a,diff)
    print("full binary characters compared for both transverse types",pairs,"pairs")
    print("direct Schur differences checked",direct)
