"""Binary weight checks independent of the proof."""
from functools import lru_cache
from collections import Counter
from short_offsets import gaussian

assert __debug__

def mul(a,b):
    if not a or not b:
        return ()
    c0=min(a)>=0 and min(b)>=0
    assert c0
    k=(sum(a)*max(b)).bit_length()//8+1
    pa=int.from_bytes(b''.join(i.to_bytes(k,'little') for i in a),'little')
    pb=int.from_bytes(b''.join(i.to_bytes(k,'little') for i in b),'little')
    v=(pa*pb).to_bytes((len(a)+len(b)-1)*k,'little')
    return tuple(int.from_bytes(v[i:i+k],'little') for i in range(0,len(v),k))

def diff(a,b):
    assert len(a)>=len(b)
    if not b:
        return a
    c=list(a)
    j=(len(a)-len(b))//2
    assert 2*j==len(a)-len(b)
    for i,w in enumerate(b):
        c[j+i]-=w
    return tuple(c)

def check(f):
    assert f==f[::-1] and f[0]>=0
    assert all(f[i]>=f[i-1] for i in range(1,(len(f)+1)//2))

def gamma(t,a,b):
    if b is None:
        return gaussian(2,t+a-1)
    return mul((1,)*(t+a),(1,)*(t+b))

def compare(s,x,y,h,a,b):
    def factor(x,y):
        return mul(mul(gaussian(s+x,y),gaussian(s-2,x+h)),gamma(x,a,b))
    ans=diff(factor(x,y),factor(y,x))
    check(ans)
    coeff=[0]*len(ans)
    D=x+y
    counts=Counter()

    for i in range(min(h-2,y)+1):
        F=gaussian(s-2-i,D+h)
        def side(x,y):
            return mul(mul(F,gaussian(x+2+i,y-i)),gamma(x,a,b))
        f=diff(side(x,y),side(y,x))
        check(f)
        part=mul(gaussian(i,h-2-i),f)
        off=(len(ans)-len(part))//2
        assert off>=0 and off*2==len(ans)-len(part)
        for j,w in enumerate(part):
            coeff[off+j]+=w
        if i>x:
            branch="no subtraction"
        elif i<=(b if b is not None else a)-2:
            branch="reflection"
        elif y>x+1:
            branch="gap"
        elif b is None and (x+a+1)%2 and (i-a+1)%2:
            branch="odd division"
        else:
            branch="adjacent"
        counts[branch]+=1
    assert tuple(coeff)==ans
    gaussian.cache_clear()
    return counts

if __name__=='__main__':
    checks=Counter()
    n=0
    for s,h,x,y in ((50,11,1,2),(50,11,8,9),(50,11,8,13),
                    (50,41,18,19),(54,21,12,25),(50,9,9,10)):
        for a,b in ((5,7),(5,6),(5,None),(6,None),(h-1,None)):
            checks.update(compare(s,x,y,h,a,b))
            n+=1
    for a,b in ((5,6), (6,None), (42,43), (44,None)):
        checks.update(compare(50,43,44,45,a,b))
        n+=1
    print("full comparisons",n)
    print("indices",sorted(checks.items()))
