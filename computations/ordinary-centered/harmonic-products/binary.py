"""Check the binary profile estimates and odd cases with exact characters."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import mixed,mixed_weight
from functools import cache
assert __debug__


@cache
def gaussian(n,d):
    # Multiply (1-q^(d+i))/(1-q^i) through degree n*d.
    weights=[1]+[0]*(n*d)
    for i in range(1,n+1):
        for k in range(n*d,d+i-1,-1):
            weights[k]-=weights[k-d-i]
        for k in range(i,n*d+1):
            weights[k]+=weights[k-i]
    return weights


def partition(n,d,k):
    return gaussian(n,d)[k] if 0<=k<=n*d else 0


def ground(n,d,z):
    assert (n*d-z)%2==0
    k=(n*d-z)//2
    return partition(n,d,k)-partition(n,d,k-1)


def binary():
    tests=0
    for q in (1,2,3):
        for a in range(4,10):
            for z in range(q*a,-1,-2):
                area=a*(a+q-1)
                x=((area+z)//2,(area-z)//2)
                S=mixed(a,a+q-1,-1,x,())
                T=mixed(a+q,a-1,-1,x,(1,)*q)
                assert S==T==ground(a,q,z)
                tests+=1
    print('Equality for c=1 including binary Gaussian polynomial:',tests)
    mixed_weight.cache_clear()
    print('Odd base c=3. The range 0 to Ha uses the compatible parity.')
    for q,A in [(2,(6,8,10,12)),(3,(6,7,8))]:
        for a in A:
            c=3
            H=q-c+1
            area=a*(a+q-c)
            vals=[]
            for z in range(H*a,-1,-2):
                x=((area+z)//2,(area-z)//2)
                S=mixed(a,a+q-c,-1,x,())
                T=mixed(a+q,a-c,-1,x,(c,)*q)
                assert S==ground(a,H,z) and 0<=S<=T
                vals.append((S,T))
            print('q',q,'a',a,'types',len(vals),'max S',max(s for s,t in vals),'min T',min(t for s,t in vals))
        mixed_weight.cache_clear()


def ratios():
    print('Even base c=2, q=1. Tensor to ground ratio divided by the dimension of U_y.')
    count=0
    for a in [12,24,48,96]:
        c=2
        d=a-c
        ratios=[]
        for Z in (0,2,2*(a//3),a*(a-1)//3//2*2):
            s=ground(a,d+1,Z)
            assert s>0
            for y in range(0,2*(d+1)+1,2):
                t=sum(ground(a-1,d,w) for w in range(abs(Z-y),Z+y+1,2))
                assert t>0
                count+=1
                ratios.append(t/(s*(y+1)))
        print('a %2d  min %.5f  max %.5f'%(a,min(ratios),max(ratios)))
        gaussian.cache_clear()
    print('Binary tensor comparisons:',count)


if __name__=='__main__':
    binary()
    ratios()

