"""Sanity checks for adjacent-cone.txt, whose interval proof is uniform."""
from collections import Counter
from check_height_two import G, b, mul, plus, neg


def paths(t,k):
    N = t+(t%2==0)
    h = t-k
    a0 = list(range(2*N+3,4*t-6,4))
    assert a0[-1]==4*t-7
    loads = Counter()
    intervals = []
    def use(a,steps,positions):
        assert a in a0 and sum(steps)==a
        assert all(u>=0 and (u%2==0 or u>=N) for u in steps)
        loads[a]+=1
        for z in positions:
            assert steps[z]==t
            d=-a+2*sum(steps[:z])+t
            intervals.append((d-h,d+h))
    if h>=8:
        for i,a in enumerate(a0):
            if i==1:
                use(a,[a-t,t],[1])
            else:
                use(a,[a-2*t-1,t,t+1],[1])
        centers=[3 if t%2==0 else 1]
    else:
        c=2*k-3
        centers=[c,-c]
        A=next(a for a in a0 if a>=3*t+1)
        for a in a0:
            if a>=A:
                use(a,[t,a-2*t,t],[0,2])
        for d in range(t-(19 if t%2==0 else 17),A-t,4):
            a=d+t+40
            aa=(a,a) if a<A else (2*a-A,2*a-A+4)
            for sign,ap in zip([1,-1],aa):
                p,rem=divmod(ap-t-d,4)
                assert rem==0 and p>=10
                use(ap,[ap-t-2*p,t,2*p][::sign],[1])
    assert max(loads.values())<=len(centers)
    counts=Counter()
    for lo,hi in intervals:
        counts.update(range(lo,hi+1,2))
    for c in centers:
        assert c%2 and abs(c)<=2*k-1
        counts.subtract(range(c-(t+h),c+(t+h)+1,2))
    assert min(counts.values())>=0,(t,k)


def H(n,k):
    return plus(G(n,k+1),neg(G(n,k)))


def mu(p,j):
    return p.get(j-1,0)-p.get(j+1,0)


def run():
    checked=0
    for t in [*range(87,106),124,125,250,251]:
        for k in range(4,t-1):
            paths(t,k)
            checked+=1
    print('path assignments',checked)
    checked=0
    for t in range(4,14):
        n=2*t-1
        for m in [2*t-2,2*t]:
            for k in range(1,(m+n-1)//2):
                orig=H(m+n,k)
                assert all(z%2==0 for z in orig)
                paired=plus(*(mul(plus(G(m,k-r),neg(G(m,k-2*t+2+r))),H(n,r))
                              for r in range(-1,t-1)))
                assert paired=={z//2:a for z,a in orig.items()}
                checked+=1
    print('regraded convolution identities',checked)
    checked=0
    for t in range(7,17):
        for k in range(4,t-1):
            z=G(2*t,k-1)
            assert mul(b(t),H(2*t-1,k-2))==mul(b(t-k+1),z)
            marker=mul(b(2*t-k+1),z)
            g=G(2*t-1,k)
            for j in range(4*t-7,max(g)+2,2):
                for c in range(1-2*k,2*k,2):
                    assert mu(marker,j+c)>=mu(g,j)
                    checked+=1
    print('shifted Pascal bounds',checked)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    run()
