"""Exact centered increments for two equal large rows followed by a square."""
from collections import Counter
from math import factorial, isqrt, log, prod, sqrt
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import partitions, determinant, interlace, centered


def evaluate(a,m,k,n):
    # Lower shape (m,m,k^k), sampled on the standard representation
    # of S_n. Z uses n=a. Only the second and final rows can lose boxes.
    mu=(m,m)+(k,)*k
    r=len(mu)
    top=m+r-1
    base=cost=0
    for pi in partitions(n,n):
        h=[1]+[0]*top
        for length in pi:
            for j in range(length,top+1):
                h[j]+=h[j-length]
        # h_j of the standard representation is the first difference.
        def entry(t):
            return h[t]-(h[t-1] if t else 0) if t>=0 else 0
        mat=[[entry(v-i+j) for j in range(r)] for i,v in enumerate(mu)]
        mult=factorial(n)//prod(w**f*factorial(f) for w,f in Counter(pi).items())
        base+=mult*determinant(mat)
        if n!=a:
            continue
        def prefix(t):
            return h[t] if t>=0 else 0
        for last in range(k+1):
            # Last remaining length last, with k-last removed from that row.
            # The remaining second part runs from k to m-(a+1)+(k-last).
            hi=m-(a+1)+k-last
            if hi<k:
                continue
            # Multilinearity sums all these determinants at once.
            mat[-1]=[entry(last-r+1+j) for j in range(r)]
            mat[1]=[prefix(hi-1+j)-prefix(k-2+j) for j in range(r)]
            cost+=mult*determinant(mat)
    fac=factorial(n)
    assert base%fac==cost%fac==0
    return base//fac,cost//fac


def run():
    print("a    m   k   log(D/Z)/sqrt(a)   decimal digits in D")
    for a in (12,14,16,20,25,30,36):
        m=isqrt(a**3)
        k=isqrt(a)
        mu=(m,m)+(k,)*k
        assert sum(mu)+m<=a*a
        old,z=evaluate(a,m,k,a)
        new,_=evaluate(a,m,k,a+1)
        inc=new-old
        if a in (12,14):
            assert old==centered(a,mu) and new==centered(a+1,mu)
            assert z==sum(centered(a,chi) for chi in interlace(mu)
                          if sum(mu)-sum(chi)>a)
        assert inc>0 and z>0
        print(a,m,k,"%.8f"%((log(inc)-log(z))/sqrt(a)),len(str(inc)))
        if a in (16,25,36) or inc<=z:
            print(" D",inc)
            print(" Z",z)
            print(" D-Z",inc-z)


if __name__=="__main__":
    run()
