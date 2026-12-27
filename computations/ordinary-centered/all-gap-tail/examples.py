"""Strict family and compressed integer tests, without expanding huge lists."""
from math import isqrt
from random import Random
from bounds import check

assert __debug__
rng=Random(228887)


def strict(n):
    a=2**37*n
    b,v=2*a,2*n
    m=v+v*(b-v)
    d=m+(a-2)*v
    P=(m-v)//(a//4+1-v)
    assert d==v*(3*a-1-v) and 2**32*d<=a*a
    assert a*b-d>=m>b and 2**30*P<=a
    assert v%2==(b-v)%2==0 and 2*v<a and 2*64<=isqrt(a)
    print('n',n,'a',a,'gap',b-a,'prefix count',P,'attained sites',v)


def labels(a,target,n):
    # This test uses no old degrees below the high threshold.
    used=set()
    out=[]
    total=0
    for t in range(1,n):
        u=t*target-total*n
        lo=-((a*n-32*u)//(32*n))
        hi=(a*n+32*u)//(32*n)
        for trial in range(100):
            v=rng.randint(lo,hi)
            if v in used:
                continue
            if t==n-1 and (target-total-v in used or target-total-v==v):
                continue
            out.append(v)
            used.add(v)
            total+=v
            break
        else:
            raise AssertionError('list construction')
    out.append(target-total)
    assert len(set(out))==n and 4*min(out)>a and 10*max(out)<=7*a
    return out


def sample(dense):
    a=2**62
    H=2
    # A single large equal group, and a consecutive set of low empties.
    g,F=(4*10**6,40*10**6) if dense else (2*10**11,10**8)
    assert (F>=8*max(g,H))==dense and 2**30*(F+1)<=a
    if dense:
        moved=g
    else:
        moved=((g+2**24-1)//2**24)*2**24
    assert 10*(a+g-moved)>9*a
    delta=moved*F
    check(a,H,g,delta)
    l=1+(5*delta+a)//(2*a)
    S=min(g,isqrt(a+delta),(a+delta)//(32*H))//256
    s=[S//l+(t<S%l) for t in range(l)]
    e=g-l-2*S
    # Each stage chooses just one repeated odd level in the first band.
    N=(a-32*max(s))//(320*max(s))
    peaks=[2*rng.randint(1,N)+1 for _ in s]
    costs=[(v+1)*m for v,m in zip(peaks,s)]
    low=sum(costs)-2*S
    x=labels(a,a+l-low+delta,l+1)
    loads=[x[t]+costs[t] for t in range(l)]+[x[-1]]
    R=a+g-e-loads[0]
    assert R+delta==sum(loads[1:]) and R>0
    assert 4*max(loads)<=3*a and e>=0
    # Pack all R single letters and the same-size blocks arithmetically.
    cap=4*a//5
    filled=[cap]*(R//cap)
    if R%cap:
        filled.append(R%cap)
    left=moved
    while left:
        if not filled or filled[-1]+F>cap:
            filled.append(0)
        take=min(left,(cap-filled[-1])//F)
        left-=take
        filled[-1]+=take*F
    assert len(filled)<=l and all(4*v>=3*a for v in filled[:-1])
    assert sum(filled)==sum(loads[1:])
    recovered=a+l-sum((v-1)*m for v,m in zip(peaks,s))+delta-sum(x[:-1])
    assert recovered==x[-1]
    print('rule',('many' if dense else 'few'),'gap',g,'moved powers',delta,
          'inserting donors',l,'total pairs',S,'extra linear',e)


if __name__=='__main__':
    for n in [1,23,2**14,10**22]:
        strict(n)
    sample(True)
    sample(False)
