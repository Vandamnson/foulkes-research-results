"""One mixed width for the three interacting pairs. Compare against direct extraction."""
from functools import cache
from itertools import permutations,product
from math import factorial
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-tableaux"))
from repair import ordinary
from endpoints import repunit
assert __debug__


def interval(n,c,L,q,z,width,hi):
    # Specialize the mixed extraction at reference width two. Sort the
    # identical letters within each block for the cycle-index recursion.
    pos = q-width
    assert pos==3 and q==5 and width==2 and z==1
    target = (z,)*pos+(n-L,)*width
    bits = (2*factorial(q)*(2**q*(c+1))**n*(sum(target)+q+2)**(2*q)*2**(pos*width)).bit_length()+3
    base = 1<<bits

    def sort(w):
        return tuple(sorted(w[:pos],reverse=True))+tuple(sorted(w[pos:],reverse=True))

    @cache
    def sites(n,w):
        if not n:
            return int(not any(w))
        if any(x>n for x in w):
            return 0
        out = 0
        for j in range(1,n+1):
            for E in product(*(range(1+int(x>=j)) for x in w)):
                left = sort(tuple(x-j*r for x,r in zip(w,E)))
                child = sites(n-j,left)
                if child:
                    k = sum(E[:pos])
                    length = c-width+1+sum(E)-2*k
                    out += (-1)**((j-1)*(width+sum(E)))*(repunit(child,j*bits,length)<<(k*j*bits))
        result,r = divmod(out,n)
        assert not r and result>=0
        return result

    @cache
    def inverse(w):
        # Reciprocal of (1+t)(1+x*t) for each letter. Powers in a
        # positive letter have already been shifted by its binary degree.
        # Work in one block at a time, with separate letter counts.
        return divide(w,0)

    @cache
    def divide(w,i):
        if i==q:
            return sites(n,sort(w))
        out = 0
        for t in range(w[i]+1):
            u = w[:i]+(w[i]-t,)+w[i+1:]
            if i>=pos:
                u = u[:pos]+tuple(sorted(u[pos:i+1],reverse=True))+u[i+1:]
            out += (-1)**t*repunit(divide(u,i+1),bits,t+1)
        return out

    def mixed(w):
        # Product over every mixed pair.
        # Keep both alphabets unsorted while applying individual factors.
        lookup = {w:1}
        for i in range(pos):
            for j in range(pos,q):
                new = dict(lookup)
                for x,val in lookup.items():
                    if x[i] and x[j]:
                        y = list(x)
                        y[i] -= 1
                        y[j] -= 1
                        y = tuple(y)
                        new[y] = new.get(y,0)-base*val
                lookup = new
        return sum(val*inverse(sort(x)) for x,val in lookup.items())

    total = 0
    for head,tail in product(permutations(range(pos)),permutations(range(pos,q))):
        perm = head+tail
        w = tuple(t+h-i for i,(t,h) in enumerate(zip(target,perm)))
        if min(w)>=0:
            total += (-1)**sum(i>j for k,i in enumerate(perm) for j in perm[k+1:])*mixed(w)
    total *= 1-base
    ans = []
    for B in range(q,hi+1):
        exponent = B-width+z*pos
        top = total if not exponent else ((total>>(bits*exponent-1))+1)//2
        val = (top+base//2)%base-base//2
        assert val>=0
        ans.append(val)
    inverse.cache_clear()
    divide.cache_clear()
    sites.cache_clear()
    return ans

if __name__=="__main__":
    L = 12
    nu = (5,)+(2,)*(L-3)
    print("a b B S T T-S")
    for a,b in [(15,16),(16,17)]:
        values = []
        for n,c in [(a,b),(b,a)]:
            direct = ordinary(n,c,nu)
            mixed = interval(n,c,L,5,1,2,12)
            assert mixed==[direct[B] for B in range(5,13)]
            values.append(mixed)
        for B,(s,t) in enumerate(zip(*values),5):
            print(a,b,B,s,t,t-s,flush=True)
        assert [(values[0][i],values[1][i]) for i in (0,1)]=={
            15:[(8,9),(48,56)],16:[(9,9),(56,58)]}[a]
