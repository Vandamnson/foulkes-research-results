"""Leading multiplicities by two determinant shifts and the tableau bound."""
from functools import cache
from itertools import permutations,product
from math import factorial
from repair import by_tableaux
from increments import changes
from endpoints import repunit
assert __debug__


def interval(n,c,L,q,z,width,hi):
    # Adapt the transposed extraction to two reference widths. Sort the
    # identical letters within each block for the cycle-index recursion.
    pos = q-width
    assert pos in (0,1)
    target = ((z,) if pos else (n-2-z,))+(n-L,)*(q-1)
    bits = (2*factorial(q)*(2**q*(c+1))**n*(sum(target)+q+2)**(2*q)*2**q).bit_length()+3
    base = 1<<bits

    def sort(w):
        return w[:pos]+tuple(sorted(w[pos:],reverse=True))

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
        # Solve the triangular division jointly by symmetric recursion.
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
        if not pos:
            return inverse(sort(w))
        ans = 0
        for E in product(*(range(1+int(x>0)) for x in w[1:])):
            m = sum(E)
            if m<=w[0]:
                u = (w[0]-m,)+tuple(x-e for x,e in zip(w[1:],E))
                ans += (-1)**m*(inverse(sort(u))<<(m*bits))
        return ans

    total = 0
    for tail in permutations(range(pos,q)):
        perm = tuple(range(pos))+tail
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


def main():
    count = pos = multi = 0
    print("a b L q z B_max S T tableau_bound increments")
    for L,q,z,gap in [(10,4,1,2),(11,4,2,2),(12,5,1,2),(12,5,1,3),
                      (12,5,1,4),(13,5,1,3),(13,5,2,4)]:
        a,b = L,L+gap
        hi = L*(L-2*q)//2
        both = []
        for n,c in [(a,b),(b,a)]:
            x = interval(n,c,L,q,z,q-1,hi)
            assert x==interval(n,c,L,q,z,q,hi)
            both.append(x)
        S,T = both
        inc = changes((q-1,)*(L-1),b)
        for B,s,t in zip(range(q,hi+1),S,T):
            rows = [v*by_tableaux(a,b,m,z,q-1-z,B) for m,v in inc]
            lower = sum(rows)
            assert t-s>=lower>=0
            count += 1
            pos += lower>0
            multi += sum(i>0 for i in rows)>1
        print(a,b,L,q,z,hi,s,t,lower,inc,flush=True)
    print("comparisons",count,"positive lower bounds",pos,"several contributing increments",multi)


if __name__=="__main__":
    main()
