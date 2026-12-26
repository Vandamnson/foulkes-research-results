"""Bounds for consecutive powers in both parities and at equality."""
from math import comb as C


def dim(f,q):
    return C(f+q-1,q) if q>=0 else 0


def delta(f,q):
    return dim(f,q)-dim(f-1,q-1)


def interior(f,k,d,q):
    h = d+q
    assert q in (2,3) and (q==2 or f>=5)
    assert 2<=h<=k-2
    assert C(k,h)*delta(f,q-1)>=f
    assert delta(f,q+1)>=f and delta(f,q)>=1
    assert C(k,h+1)*dim(f,q+1)>k*f
    sizes = range(h-2,k+1,2)
    gain = sum(C(k,i)*delta(f,i-d) for i in sizes)-f*f-k*k-len(sizes)
    assert gain>0
    if (f,k)!=(3,4):
        assert C(k,2)*(f*f-f+2)>2*(f*f+k*k+k)
    for i in sizes:
        assert delta(f,i-d)>[0,3,3][i-d] if i-d<3 else delta(f,i-d)>4
    return gain


def endpoint(f,k,h):
    assert f>=5 and h in (k-1,k)
    assert h<k or k%2==0
    assert C(k,h-1)*delta(f,1)>=k
    assert C(k,h-1)*delta(f,3)>=k
    assert min(delta(f,2),delta(f,4))>=f
    if h==3:
        assert k==4 and 4*(C(f-1,2)+f)>f*f-f+12
        assert dim(f,3)>12
    else:
        assert f*C(k,h-2)>2*k*(k-1)
    gain = C(k,h-2)*delta(f,1)+C(k,h)*delta(f,3)-f*f-k*k-2
    assert gain>0
    return gain


def tight(f,q):
    assert (q%2==0 and f>=3) or f>=5
    jmin = q+1
    jmax = dim(f-1,q-1)
    if jmin>jmax:
        return []
    G,P,A,Q = [delta(f,i) for i in range(q-1,q+3)]
    wmax = dim(f-1,q+1)
    assert P>=jmax and Q>=2*wmax
    if q>=3:
        assert G>=f+1 and dim(f,q)>f*f+2
    else:
        assert f>=4 and Q-1>f*f+2
    gains = []
    for j in {jmin,jmax}:
        assert j*G>=f and j*A>=f and j*P>=1
        for w in {int(q==2),wmax}:
            if q==2:
                assert j*w*A>=f*(j+w)+1 and C(j,2)*P>=j+1
            else:
                assert C(j,2)*G>=j*f+1 and C(j,2)*P>=j
            gain = j*(P-j)+w*(Q-w)-f*f-2
            assert gain>0
            gains.append(gain)
    return gains


if __name__ == "__main__":
    for q in (2,3):
        vals = [interior(f,k,d,q) for f in range(2*q-1,21)
                for k in range(4,22) for d in range(k-q-1)]
        print("intermediate q",q,"tests",len(vals),"minimum gain",min(vals))
    vals = [endpoint(f,k,h) for f in range(5,65) for k in range(4,80)
            for h in (k-1,k) if h<k or not k%2]
    print("upper endpoints",len(vals),"minimum gain",min(vals))
    vals = [a for f in range(3,65) for q in range(2,48) if f>=5 or q%2==0
            for a in tight(f,q)]
    print("tight endpoint tests",len(vals),"minimum gain",min(vals))
