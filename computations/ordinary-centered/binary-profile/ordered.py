"""Ordered roots in the range q >= L/2, including positive diagonal terms."""
from collections import Counter
from ordinary import scores,sys,base
sys.path.insert(0,str(base/"binary-diagonal"))
from diagonal import by_divisor, line, product, wedge, roots, add, clean
assert __debug__


def check(nu,gamma,i,u,k,counts):
    s,L = len(gamma),len(nu)+2
    q,p = nu[0],sum(nu)
    r = sum(gamma)-p-2*q
    assert min(gamma)>=0 and max(gamma)<=q and r>=0
    phi = min(scores(nu))
    assert phi>=2*q and L<=2*q
    for d in range(q+1):
        assert sum(max(0,x-d) for x in gamma)<=sum(max(0,x-d) for x in (q,q)+nu)+r
    ab = (s+u)*(s+k)
    T = (u+i)*(k-i)
    result = ()
    for h in range(s+1):
        X = product(line(s-i,u+k+i-h),line(i,-h))
        if not X:
            continue
        for l in range(s-h+1 if h else 1):
            d = s-h-l if h else s-i
            x = h-i-1 if h else 0
            assert x>=0
            term = product(X,wedge(s,d) if h else (1,),roots(gamma,d+x))
            if not term:
                continue
            result = add(result,term,(-1)**(h+l))
            v = sum(t>=d+x+2 for t in gamma)
            counts["nonzero resolution terms"] += 1
            if v+(i if h else 0)<=h+l+r:
                continue
            assert 0<=d<=q-2
            excess = sum(max(0,t-d-x-1) for t in gamma)
            # Include the entire possible weight r of the coefficient factor.
            loss = ab-p-(len(term)-1+r)-T
            if h:
                z = h+l
                direct = 2*q+z*(z+1)-2*excess-i*(1-2*u-i+2*x)
                assert v>=x+r+2
            else:
                direct = 2*q+2*i*(u+i)-2*excess
            assert direct==loss and loss>=(L-d)**2-2*sum(max(0,t-d) for t in (q,q)+nu)+1
            assert loss>phi
            counts["positive h" if h else "order zero"] += 1
            counts["positive degree with r > 0"] += int(r>0)
    assert by_divisor(s,i,u,k,gamma)==clean(result)
    counts["full character comparisons"] += 1


def main():
    counts = Counter()
    for L,q in [(9,5),(10,6),(11,6),(12,7),(13,8),(14,9)]:
        for z in [1,2]:
            nu = (q,)*z+(2,)*(L-2-z)
            if min(scores(nu))<2*q:
                continue
            for extra in [0,2]:
                for r in [0,1,2]:
                    eta = (q,)*z+(2+r,)+(2,)*(L-3-z)
                    initial = (q,q)+eta+(0,)*extra
                    moved = (q-1,)+initial[1:-1]+(initial[-1]+1,)
                    for gamma in [initial,moved]:
                        s = len(gamma)
                        for i in sorted({1,s-q+2,s-3,s-1,s}):
                            check(nu,gamma,i,i%2,s,counts)
    assert min(counts[key] for key in ["positive h","order zero","positive degree with r > 0"])>0
    for k in sorted(counts):
        print(k,counts[k])


if __name__=="__main__":
    main()
