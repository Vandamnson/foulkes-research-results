"""Independent integer checks of the characters and the application."""
from collections import Counter
from math import comb
import sys


def binomial(D, j):
    # Product, indexed by defect in steps of two from the top.
    g = [1] + [0]*(j*(D-j))
    for i in range(1,j+1):
        for v in range(i,len(g)):
            g[v] += g[v-i]
        k = D-j+i
        for v in range(len(g)-1,k-1,-1):
            g[v] -= g[v-k]
    assert sum(g) == comb(D,j) and g == g[::-1]
    return g


def occurrences(n,p):
    g = binomial(n+p,n)
    return {n*p-2*i for i in range(len(g)//2+len(g)%2)
            if g[i]>(g[i-1] if i else 0)}


def multiply(g,w):
    # Kronecker substitution with enough bytes to preclude carries.
    assert min(w) >= 0 and min(g) >= 0
    size = (sum(g)*max(w)).bit_length()//8+1
    def pack(f):
        return int.from_bytes(b''.join(i.to_bytes(size,'little') for i in f),'little')
    v = (pack(g)*pack(w)).to_bytes((len(g)+len(w)-1)*size,'little')
    return [int.from_bytes(v[i:i+size],'little') for i in range(0,len(v),size)]


def character_checks(L):
    h = (L+1)//2
    g = [1]
    products = long = central = 0
    for j in range(1,h):
        prev = g
        g = prev+[0]*(L-2*j+1)
        for i in range(len(g)-1,L-j,-1):
            g[i] -= g[i-(L-j+1)]
        for i in range(j,len(g)):
            g[i] += g[i-j]
        assert sum(g) == comb(L,j) and g == g[::-1]
        w = g.copy()
        for i,v in enumerate(prev):
            w[h-j+i] -= v
        assert w == w[::-1] and min(w) >= 0
        center = len(w)//2
        q = w[center:]+[0]*(L+4)
        # All long lengths simultaneously by a suffix maximum.
        largest = 0
        for i in range(center,-1,-1):
            largest = max(largest,q[i+h])
            assert q[i] >= largest
            long += 1
        if j>=8:
            for i in range(L+1):
                assert q[i] >= q[i+1]
                central += 1
        if j in {1,2,3,4,7,8,11,h//2,h-2,h-1}:
            assert multiply(w,[1]*h) == multiply(binomial(L+1,j),[1]*(h-j))
            for n in (5,6,9):
                f = binomial(L+1+n,n)
                z = multiply(f,w)
                assert z == z[::-1] and sum(z) == sum(f)*sum(w)
                assert all(z[i]<=z[i+1] for i in range(len(z)//2)), (L,j,n)
                products += 1
    print(f"L={L} long endpoints {long}, central steps {central}, full products {products}")


def application():
    sys.path.insert(0, "../two-column-splitting")
    from splitting import character, direct, clean, hw, add
    counts = Counter()
    for a in range(4,11):
        for gap in (1,2,3,5):
            b = a+gap
            for m in range(2,min(a-2,6)+1):
                for l in range(2,m+1):
                    if l+m<a-2:
                        continue
                    nu = (2,)*l+(1,)*(m-l)
                    target = character(b,a,m,l)
                    source = character(a,b,m,l)
                    if a<=8 and m<=5:
                        assert target == clean(direct(b,a,nu))
                        assert source == clean(direct(a,b,nu))
                        counts["both characters by transverse extraction"] += 1
                    assert min(hw(clean(add(target,source,-1))).values(),default=0) >= 0
                    counts["ordinary comparisons by splitting"] += 1
    for k,v in sorted(counts.items()):
        print(k,v)


if __name__ == "__main__":
    for n,p,required in ((4,3,{0,4,6}),(4,2,{0,4}),(3,4,{0}),(3,6,{2,8})):
        got = occurrences(n,p)
        assert required <= got
        print("highest weights",n,p,sorted(got))
    for L in (259,261,319):
        character_checks(L)
    application()
