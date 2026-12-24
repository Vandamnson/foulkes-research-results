"""Compressed lower lists, ordinary padded variation and the simultaneous cut."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
assert __debug__


def check(r,d,style,k,t,step,stats):
    a=2**80
    U=2**56
    g=2**20
    n=a+step
    change=2**32
    extra=2**37
    # Build columns below k. Add a large excess and one missing row.
    levels=[]
    for j in range(d):
        x=U*(j+2)//(d+1)
        if style==0:
            levels.append(a//2)
        elif style==1:
            levels.append((a-k-x,x,a//2)[j%3])
        elif style==2:
            levels.append(U+x)
        else:
            levels.append((a-k-3*U//4,3*U//4,a//3,a//3)[j%4])
    levels=[a-k]+sorted(levels,reverse=True)+[0]
    suf=Counter({r+i:levels[i]-levels[i+1] for i in range(d+1)})
    suf[r+d]-=1
    suf[r+d+change]+=1
    suf[r]-=1
    suf[0]+=1
    assert min(suf.values())>=0
    old=Counter(suf)
    padded=Counter(suf)
    padded[0]+=g
    linear=sum((x-y)*a1*a2 for x,a1 in padded.items()
               for y,a2 in padded.items() if x>y)
    assert linear>=g*sum(x*freq for x,freq in old.items())>=g*((a-k)*r-r-change)
    suf[0]+=step
    suf[extra]+=k-t
    assert sum(suf.values())==n-t
    heights=[sum(freq for v,freq in suf.items() if v>=r+j)
             for j in range(1,d+1)]
    events=[min(h,n-h) for h in heights]
    # Use the midpoint of a largest gap of the events inside [U,2U].
    endpoints=sorted([U,2*U]+[v for v in events if U<v<2*U])
    gap,cut=max((y-x,Q(x+y,2)) for x,y in zip(endpoints,endpoints[1:]))
    assert all(abs(v-cut)>=Q(U,4*(d+1)) for v in events)
    tau=Q(1,20*(d+1))
    c=r+sum(n-h<cut for h in heights)
    retained=[h for h in heights if min(h,n-h)>=cut]
    m=len(retained)
    assert all(min(h,n-h)>=(1+tau)*cut for h in retained)
    gamma={v-c-m:f for v,f in suf.items() if v>c+m and f}
    xi={c-v:f for v,f in suf.items() if v<c and f}
    D=sum(i*f for shape in (gamma,xi) for i,f in shape.items())
    assert D<=2*d*U+step*r+change+r+(k-t)*extra
    assert all(sum(shape.values())<=(1-tau)*cut and max(shape,default=0)<=extra
               for shape in (gamma,xi))
    assert D-c==sum((max(0,v-c-m)+max(0,c-v))*(f-int(v==0)) for v,f in suf.items())
    for j in sorted({0,m//2,m}):
        v=c+j
        price=n-sum(abs(y-v)*f for y,f in suf.items())
        assert price==a-sum(abs(y-v)*f for y,f in old.items())-(k-t)*abs(extra-v)-(v-1)*step
        opposite=j*n-sum(retained[:j])+sum(retained[j:])
        assert n-opposite==price+D-t*j
        stats["distance checks"]+=1
    stats["lists"]+=1
    stats["D above cut"]+=D>cut
    stats["both excess and deficit, D above cut, retained columns"]+=bool(gamma and xi and D>cut and m)
    stats["absorbed"]+=c>r
    stats["discarded"]+=c+m<r+d
    stats["most retained"]=max(m,stats["most retained"])


if __name__=="__main__":
    stats=Counter()
    for r,d,style,(k,t),step in product((0,1,2**20),(0,1,3,9,36,128,512),
                                         range(4),((3,3),(7,4),(9,9)),(1,2**13)):
        check(r,d,style,k,t,step,stats)
    for k,v in sorted(stats.items()):
        print(k,v)
    assert min(stats.values())>0
