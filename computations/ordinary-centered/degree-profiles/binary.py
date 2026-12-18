"""Exact two-letter centered characters using Newton identities and packed rows."""
from profile import partitions


def centered(limit):
    assert limit<=168
    bits=256
    rowbits=(limit+1)*bits
    mask=(1<<rowbits)-1
    digit=(1<<bits)-1
    one=[1]+[0]*limit
    H=[one]
    out={}
    for j in range(1,limit+1):
        # j h_j[A] = sum_{i=1}^j p_i[A] h_{j-i}[A] for A = 1/(1-x)/(1-y)
        F=[0]*(limit+1)
        for i in range(1,j+1):
            P=H[j-i]
            Z=[0]*(limit+1)
            for x in range(limit+1):
                v=P[x]
                if x>=i:
                    v+=Z[x-i]
                Z[x]=v
                shift=i*bits
                while shift<rowbits:
                    v+=v<<shift
                    v &=mask
                    shift*=2
                F[x]+=v
        for x in range(limit+1):
            F[x],r=divmod(F[x],j)
            assert r==0
        H.append(F)
        def at(x,y):
            return 0 if min(x,y)<0 else (F[x]>>(y*bits))&digit
        def mean(x,y):
            return at(x,y)-at(x-1,y)-at(x,y-1)+at(x-1,y-1)
        for x in range(max(1,j-1),min(limit-1,j+3)+1):
            for y in (x-1,x):
                out[j,x,y]=mean(x,y)-mean(x+1,y-1)
                assert out[j,x,y]>=0
    return out

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    p=partitions(168)
    I=centered(168)
    for e in (0,1):
        print('epsilon',e)
        failed=[]
        for n in range(4,166-e):
            x,y=n+1,n+e
            D=I[n,x,y]-I[n-1,x,y]
            if D<p[y]:
                failed.append(n)
            if n<12 or n==165-e:
                print(n,D,p[y])
        assert failed==([4,5,6] if not e else [4,5,6,7,8])
        print('below the sufficient bound',failed)

