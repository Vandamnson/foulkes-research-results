"""Check the missing-row term by full ordered characters in both resolutions."""
from collections import Counter
from ordinary import test,parameters,sys,base
sys.path.insert(0,str(base/"binary-diagonal"))
from diagonal import by_divisor, line, product, wedge, roots, add, clean
assert __debug__


def check(nu,gamma,i,u,k,counts):
    s,L = len(gamma),len(nu)+2
    q,p = nu[0],sum(nu)
    r = sum(gamma)-p-2*q
    assert min(gamma)>=0 and max(gamma)<=q and r>=0
    a = s+u
    _,_,P,values = parameters(a,nu)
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
            y = h+l-i if h else 0
            w = d+x
            assert 0<=w<=q-2
            assert v>=y+r+1 and (y+1)*(w+2)<=P
            assert direct==loss==2*q+y*(y+1)+2*i*(a-w)-2*excess
            assert loss>=2*values[w]
            counts["below the branch estimate after dropping 2iu"] += int(loss-2*i*u<2*values[w])
            counts["positive h" if h else "order zero"] += 1
            counts["positive degree with r > 0"] += int(r>0)
    assert by_divisor(s,i,u,k,gamma)==clean(result)
    counts["full character comparisons"] += 1


def main():
    counts = Counter()
    for L,q,a,B in [(12,10,18,20),(13,11,19,24),(14,12,20,25)]:
        nu = (q,4,3)+(2,)*(L-5)
        assert test(a,nu,B) and 2*B>(L-q)**2
        for extra in (0,2):
            for r in range(3):
                eta = (q,4+r)+nu[2:]
                initial = (q,q)+eta+(0,)*extra
                moved = (q-1,)+initial[1:-1]+(initial[-1]+1,)
                for gamma in (initial,moved):
                    s = len(gamma)
                    u = a-s
                    k = u+3
                    for i in range(1,min(s,k)+1):
                        check(nu,gamma,i,u,k,counts)
    assert min(counts[key] for key in ["positive h","order zero","positive degree with r > 0"])>0
    for k in sorted(counts):
        print(k,counts[k])


if __name__=="__main__":
    main()
