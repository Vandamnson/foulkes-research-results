"""Independent counts of C_e, L, sign copies and companion surpluses."""
from functools import cache
from itertools import combinations_with_replacement
from math import factorial, prod
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'last-power'))
sys.path.insert(0,str(base/'marked-restriction'))
from one import principal, partitions, truncated
from boundary import det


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
        if full and d<=3:
            total += degree
            continue
        if d>t:
            break
        assert d>=3 and 2*t-1<=len(contents)*(d-1)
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


def scalar(D):
    K = 90*D
    q = 2*D
    N,E = K+q-D,K-D
    counts = high = deficits = offsets = 0
    for c in range(D+1):
        for shape in partitions(c,c):
            tail = (N-c,)+shape
            src,s = principal(tail,K)
            nxt,n = principal((N+1-c,)+shape,K)
            L = ideal(src,s,K,2*K+2-D,False)
            assert not L or c<=D-1
            cost = ideal(nxt,n,K,K+E+1,True)
            assert src[K-1]-src[K-2] >= L+cost
            high += 1
            for e in sorted({max(c,1), max(c,1)+1, D+1}):
                ce = ideal(nxt,n,K,K+e+1,True)
                net = src[K-1]-ce-L
                counts += 1
                if net<0:
                    assert shape==(1,)*e and e*(e+1)<=4*D
                    deficits += 1
                    gap = 2*(-net)
                    for j in (e-1,e):
                        for kappa in partitions(j,j):
                            if kappa==shape:
                                continue
                            x,u = principal((N-j,)+kappa,K)
                            y,v = principal((N+1-j,)+kappa,K)
                            loss = ideal(x,u,K,2*K+2-D,False)
                            if kappa==(1,)*(e-1) or j==e:
                                assert x[K-1]-loss-ideal(y,v,K,K+e+1,True)>=gap
                                offsets += 1
    print("D K low high deficits companions", D,K,counts,high,deficits,offsets)

@cache
def char(cycles,shape):
    if len(shape)>sum(cycles):
        return 0
    length = len(shape)
    h = [1]+[0]*(shape[0]+length-1)
    for d in cycles:
        for i in range(d,len(h)):
            h[i] += h[i-d]
    return det([[h[t-i+j] if t-i+j>=0 else 0 for j in range(length)]
                for i,t in enumerate(shape)])


@cache
def exact(cycles,shape):
    # A permutation contributes trace only on weights constant on each
    # cycle, so inclusion-exclusion removes whole cycles.
    value = 0
    for removed in range(1<<len(cycles)):
        keep = tuple(d for j,d in enumerate(cycles) if not ((removed>>j)&1))
        value += (-1)**(len(cycles)-len(keep))*char(keep,shape)
    return value


def signs(e):
    n = nonzero = rectangles = 0
    for q in range(4,9):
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
    char.cache_clear()
    exact.cache_clear()


if __name__=='__main__':
    assert __debug__
    for i in range(1,7):
        signs(i)
    for D in range(2,6):
        scalar(D)
