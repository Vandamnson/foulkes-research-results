"""Finite hook products with the scalar-linear shift and a quadratic first grade."""
from collections import Counter
from math import comb, isqrt
from pathlib import Path
from runpy import run_path

source = run_path(str(Path(__file__).resolve().parents[1]/"scalar-windows"/"caps.py"))
factors = source["factors"]
multiply = source["multiply"]


def calculate(first,second,l,b,cut):
    beta = sum(first)+sum(i*x for shape in (first,second) for i,x in enumerate(shape))
    h1,n1 = factors([first],b-1)
    h2,n2 = factors([second,(l,)],b)
    nums = n1+n2
    stable = multiply([1]+[0]*cut,h1+h2,True)
    return beta,stable,multiply(stable,nums,False),nums


def checks():
    count = Counter()
    for a in (144,192,288):
        for l in (0,a//8):
            for first,second in [((1,)*(a//2),(1,)*(a//2-l)),
                                 ((2,)*(a//4),(a//2-l,)),
                                 ((1,)*(a//3),(2,)*(a//3-l//2))]:
                assert sum(first)+sum(second)+l==a
                cut = 3*a
                u = isqrt(cut)+1
                b = 2*a
                beta,_,f,_ = calculate(first,second,l,b,cut)
                assert a*a//30<beta<a*a//3
                assert all(2*f[i-16*u]<=f[i] for i in range(16*u,cut+1))
                count["doubling comparisons"] += cut+1-16*u
                n = a//10
                _,_,final,_ = calculate(first,second,l+n,b,cut)
                for k in (1,2):
                    for s in range(k*(l+n),cut+1):
                        lower = comb(n,k)*f[s-k*(l+n)]
                        assert 2**k*final[s]>=lower
                        count["pure step comparisons"] += 1
                D = a-a//20
                _,initial,short,nums = calculate(first,second,l,D,cut)
                for i in range(n):
                    old = multiply(short,nums[i::n],True)
                    j = l+i+1
                    short = multiply(multiply(short,[j],True),[D+j],False)
                    assert all(x<=y for x,y in zip(old,short))
                    count["batch inversions"] += 1
                assert short==calculate(first,second,l+n,D,cut)[2]
                assert all(x<=y for x,y in zip(initial,short))
                count["endpoints"] += 1
                count["nontrivial cap losses"] += initial!=f
    for key in sorted(count):
        print(key,count[key])
    assert min(count.values())>0


if __name__=="__main__":
    checks()
