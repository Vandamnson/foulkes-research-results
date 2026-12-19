"""Checks of ordinary coefficients and disjoint root products."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'dual-count'))
from small import ordinary, partitions, centered
from rectangle import coeff, table


def ordinary_grid():
    print('a b deficits (one excess row) | S T')
    count = positive = 0
    for b in (8,9,10,11,12,13,14):
        a = b-2
        for c in range(2,11):
            for rho in partitions(c,min(a-1,5),b-6):
                tail = (b,)*(a-1-len(rho)) + tuple(b-u for u in rho[::-1])
                assert b+c+sum(tail)==a*b and min(tail)>=6
                S,T = ordinary(a,b,tail),ordinary(b,a,tail)
                assert 0<=S<=T
                if b%2==0 and c==6 and rho in ((2,2,2),(3,2,1)):
                    print(a,b,rho,'|',S,T)
                if b%2 or len(rho)>2:
                    count += 1
                    positive += S>0
        centered.cache_clear()
    print('gap two theorem 1 checks, positive sources',count,positive)
    assert positive>0
    # Scalar source by the centered partition formula, target by a weight grid.
    for b in (30,32):
        a = b-3
        for c in (2,3,4):
            assert b-c>=25 and a>=24
            S = sum(min(x)>=2 for x in partitions(c,c,a))
            T = coeff(3,32,4,b,c)
            print(a,b,(c,),'|',S,T)
            assert T>=2*S
    table.cache_clear()


# On the scalar mixed model the torus-invariant subspace is generated
# by z_i=x_i*y_i, modulo sum(z_i). A disjoint product acts by
# prod x_i*y_j times prod (d/dz_j - d/dz_i). These directions preserve
# sum(z_i)=0. Evaluate on the power-sum basis, using square-zero
# variables for simultaneous directional derivatives.
def eval_directions(z,k,c,p):
    size = 1<<k
    sums = []
    for d in range(c+1):
        h = [0]*size
        if d>0:
            h[0] = sum(pow(x,d,p) for x in z)%p
            for j in range(k):
                h[1<<j] = d*(pow(z[2*j+1],d-1,p)-pow(z[2*j],d-1,p))%p
        sums.append([(i,x) for i,x in enumerate(h) if x])
    for parts in partitions(c,c,c):
        if min(parts)<2:
            continue
        v = [1]+[0]*(size-1)
        for d in parts:
            nxt = [0]*size
            for i,x in enumerate(v):
                for j,y in sums[d]:
                    if i&j==0:
                        nxt[i|j] = (nxt[i|j]+x*y)%p
            v = nxt
        yield parts,v[-1]


def matching_rank():
    import random
    rng = random.Random(357)
    a=16
    p=1000003
    print('c k | scalar dimension, killed by factor count, rank mod',p)
    for c in (8,10,12,14):
        for k in (2,3,4):
            pivots={}
            for _ in range(95):
                z = [rng.randrange(p) for i in range(a-1)]
                z.append(-sum(z)%p)
                parts,v = zip(*eval_directions(z,k,c,p))
                killed = sum(len(u)<k for u in parts)
                assert all(len(u)>=k or x==0 for u,x in zip(parts,v))
                for i in range(len(v)):
                    if v[i]==0:continue
                    if i in pivots:
                        v = [(x-v[i]*y)%p for x,y in zip(v,pivots[i])]
                    else:
                        inv = pow(v[i],-1,p)
                        pivots[i]=[(x*inv)%p for x in v]
                        break
            print(c,k,'|',len(parts),killed,len(pivots))
            assert len(parts)-killed == len(pivots)


if __name__=='__main__':
    assert __debug__
    matching_rank()
    ordinary_grid()


