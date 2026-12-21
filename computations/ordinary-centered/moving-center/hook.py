"""Binary coefficients for a transposed positive row and a deficit hook."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb, log
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"column-profile"))
from transposed import series, read


def hook(n, f, c, p, d, k, rows):
    # Positive row (p). Deficit hook (d,1^k). In the latter alphabet
    # p_l = V^l + (-1)^(l-1) W^l. Extract by the factor V/(V+W).
    assert 1 <= c <= f and d > 0
    cap = d+k
    count = 4*(k+1)*(f+k+2)
    bound = (comb(count+n,n)*16*(k+1)**2*comb(p+2,2)*comb(cap+2,2))
    bits = bound.bit_length()+1
    x = 1 << bits

    @cache
    def gaussian(i,j):
        if min(i,j) < 0:
            return 0
        if not i*j:
            return 1
        return gaussian(i-1,j)+(gaussian(i,j-1) << (i*bits))

    @cache
    def site(i,j,h,r):
        m = f-c-i+j+h
        if (c+i+j)%2:
            return gaussian(m+1-r,r) << (bits*comb(r,2))
        return gaussian(m,r)

    state = {(0,0,0,0):1}
    for h,i,j in product(range(k,-1,-1),range(2),range(2)):
        if h+i+j == 0:
            continue
        result = Counter(state)
        for (used,u,v,w),val in state.items():
            rmax = min(n-used,p-u if i else n,cap-v if j else n,(k-w)//h if h else n)
            for r in range(1,rmax+1):
                if term := site(i,j,h,r):
                    result[used+r,u+i*r,v+j*r,w+h*r] += val*term
        state = result
    data = Counter()
    for (used,u,v,w),val in state.items():
        data[u,v,w] += val*site(0,0,0,n-used)

    def multiply(terms):
        temp = Counter()
        for (i,j,h),v in data.items():
            for a,b,e,value in terms:
                if i+a <= p and j+b <= cap and h+e <= k:
                    temp[i+a,j+b,h+e] += v*value
        return temp

    # Shift all weights up by p to clear the first inverse power of x.
    data = multiply([(i,0,0,(-1)**i << ((p-i)*bits)) for i in range(p+1)])
    data = multiply([(i,0,0,(-1)**i) for i in range(p+1)])
    data = multiply([(0,i,0,(-1)**i << (i*bits)) for i in range(cap+1)])
    data = multiply([(0,i,0,(-1)**i) for i in range(cap+1)])
    data = multiply([(0,0,0,1),(0,0,1,-1-x),(0,0,2,x)])
    data = multiply([(0,0,0,1),(1,1,0,-1)])
    data = multiply([(i,0,i,(-1)**i) for i in range(k+1)])
    raw = (1-x)*sum((-1)**i*data[p,d+i,k-i] for i in range(k+1))

    def unpack(B):
        shift = (B-c+p)*bits
        ans = (raw+(1 << (shift-1) if shift else 0)) >> shift
        ans %= x
        assert ans <= bound
        return ans

    return [unpack(B) for B in rows]


def overlap():
    count = positive = 0
    for n, f, c in ((5,4,2),(6,4,2),(5,5,3),(6,5,3)):
        tab = series(n,f,c,1,(n-2,)+tuple(n-2+c-i-1 for i in range(c)))
        for p in range(1,n-2):
            for d in range(1,n-1-p):
                for k in range(c):
                    label = (d,)+(1,)*k+(0,)*(c-k-1)
                    area = (n-2)*c+p-d-k
                    rows = range(c+1,(n*f-area)//2+1)
                    want = [read(tab,B-c,(p,),label) for B in rows]
                    assert want == hook(n,f,c,p,d,k,rows)
                    positive += sum(x>0 for x in want)
                    count += len(want)
    assert positive
    print("full deficit alphabet comparisons, positive",count,positive,flush=True)


if __name__ == "__main__":
    overlap()
    print("a c B S T log(T/S)",flush=True)
    for a,c in ((8,2),(9,3),(12,3),(16,4),(20,4),(24,4),(25,5)):
        r = a//4
        b = a+1
        rows = [a*a//4, (a*b-(a-2)*c)//2]
        S = hook(a,b,c,r,r,0,rows)
        T = hook(b,a,c,r,r+1,c-1,rows)
        for B,s,t in zip(rows,S,T):
            assert t >= s >= 0
            print(a,c,B,s,t,"%.8f"%log(t/s) if s else "undefined",flush=True)
