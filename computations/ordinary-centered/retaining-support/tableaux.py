"""Independent counts of C_e, L, sign copies and companion surpluses."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'last-power'))
sys.path.insert(0,str(base/'growing-row-sum'))
from one import principal, partitions, truncated
from scalar import exact
from itertools import combinations_with_replacement
from math import factorial,prod


def ideal(series, contents, K, shift, full):
    # Evaluate hook-content using coefficient packing. For a finite alphabet
    # the resulting coefficients are nonnegative and at most the unrestricted
    # ones. Keeping the low digits exactly allows arbitrary signed
    # intermediates. Center only after extracting the two coefficients.
    bits = max(series).bit_length()+1
    mask = (1<<bits)-1
    x = sum(a<<(bits*i) for i,a in enumerate(series))
    total = 0
    for t in range(K,-1,-1):
        d = shift-t
        degree = series[t]-(series[t-1] if t else 0)
        if full and d<=4:
            total += degree
            continue
        if d>t:
            break
        assert d>=4 and 2*t-1<=len(contents)*(d-1)
        y = x
        stop = (1<<(bits*(t+1)))-1
        for c in contents:
            if d+c>t:
                break
            if d+c<=0:
                y = 0
                break
            y = (y-(y<<(bits*(d+c)))) & stop
        cap = ((y>>(bits*t))&mask)-((y>>(bits*(t-1)))&mask)
        assert 0<=cap<=degree
        if t==K:
            assert cap==truncated(series,contents,t,d)
        total += degree-cap
    return total


def signs(e):
    n = nonzero = rectangles = 0
    for q in range(2,7):
        for seq in combinations_with_replacement(range(q+1),e-1):
            shape = (q,)+tuple(x for x in reversed(seq) if x)
            dim = exact((1,)*e,shape)
            sign = 0
            for seq2 in partitions(e,e):
                z = prod(seq2)*prod(factorial(seq2.count(i)) for i in set(seq2))
                sign += (factorial(e)//z)*(-1)**(e-len(seq2))*exact(seq2,shape)
            assert sign%factorial(e)==0
            sign //= factorial(e)
            assert 0<=sign<=dim
            if shape==(q,)*e:
                rectangles += 1
                assert sign==int(q%2 or e==1) and dim==1
            else:
                assert sign<=2*(dim-sign)
            nonzero += sign>0
            n += 1
    print("e types with-sign rectangles",e,n,nonzero,rectangles)
    exact.cache_clear()


def compare(K,D,q):
    N = K+q-D
    counts = bad = companions = 0
    for e in range(1,min(9,K//4)+1):
        pool = {}
        for c in range(e+1):
            for shape in partitions(c,c):
                src,s = principal((N-c,)+shape,K)
                nxt,n = principal((N+1-c,)+shape,K)
                if src is None:
                    assert nxt is None
                    pool[shape] = 0
                    continue
                loss = ideal(src,s,K,2*K+2-D,False)
                assert not loss or c<=D-1
                cost = ideal(nxt,n,K,K+e+1,True)
                pool[shape] = src[K-1]-loss-cost
                counts += 1
        for shape,value in pool.items():
            if value>=0:
                continue
            assert shape==(1,)*e and e*(e+1)//2<=D+2*e, (K,D,q,e,shape,value)
            bad += 1
            for other,margin in pool.items():
                if other!=shape and (sum(other)==e or other==(1,)*(e-1)):
                    assert margin>=-2*value, (K,D,q,e,shape,value,other,margin)
                    companions += 1
    return counts,bad,companions


if __name__=='__main__':
    assert __debug__
    for e in range(1,6):
        signs(e)
    for D in range(2,11):
        K = 10*D
        rows = [compare(K,D,q) for q in sorted({2,D,2*D})]
        print("D K comparisons deficits companions",D,K,*map(sum,zip(*rows)))
