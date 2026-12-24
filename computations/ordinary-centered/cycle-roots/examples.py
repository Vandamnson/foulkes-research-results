"""Compressed integer diagrams. These check the parameters, not the multiplicities."""
from math import log,log1p,fsum,isqrt
from collections import Counter
assert __debug__


def seq(*pairs):
    out=[]
    for u,h in pairs:
        if not h or not u:
            continue
        assert min(u,h)>0
        if out and out[-1][0]==u:
            out[-1]=(u,h+out[-1][1])
        else:
            assert not out or out[-1][0]>u
            out.append((u,h))
    return out


def trans(p):
    out=[]
    t=0
    for i,(u,h) in enumerate(p):
        t+=h
        out.append((t,u-(p[i+1][0] if i+1<len(p) else 0)))
    return seq(*reversed(out))


def area(p):
    return sum(u*h for u,h in p)


def tail(p,k):
    out=[]
    for u,h in p:
        k-=h
        if k<0:
            out.append((u,min(-k,h)))
    return seq(*out)


def square(a):
    v=isqrt(a-1)+1
    return seq((v,a//v),(a%v,1))


def example(a,L,t):
    u=int(L*10**10)
    u=a*10**10//u
    m=int(L*L/4)
    D=int(L*10**10)*a//10**10
    p=seq((u,m),*square(D-(m+t)*u))
    if t:
        p=seq((u,1),*trans(p))
    assert area(p)==D
    return p


def correction(p,a,col):
    # d * x^2 remains bounded. Form d*x/a and x/a first to avoid large floats.
    result=[]
    for u,h in p:
        q=u/a
        if q==0:
            continue
        if q<.0001:
            lead=.5+q*((1 if col else -1)/3+q/4)
        else:
            lead=((-log1p(-q)-q) if col else (q-log1p(q)))/q**2
        result.append(((h*u)/a)*q*lead)
    return fsum(result)


def test():
    cnt=Counter()
    print("bits  square sum at rows, columns   correction     square sum at rows, columns   correction")
    for M in (128,512,2048,8192,32768):
        a=1<<M
        B=a*a*10**10//int(M*log(2)*10**10)
        L=log((a*a)/B)
        ans=[]
        for t in (0,1):
            p=example(a,L,t)
            z=trans(p)
            assert p==trans(z) and area(p)==area(z)
            # Stand-in for the increasing cutoff for these finite shape tests.
            k=int(L**2/4)+4
            assert max(tail(p,k-2)[0][0],tail(z,k)[0][0]+2)**4<=a**3
            rest=sum(max(0,u-k)*h for u,h in tail(p,k-2))
            assert .65<rest/area(p)<.91
            assert a*(a+1)-area(p)-B>=B>=p[0][0]
            assert z[0][0]+2<a//2
            v=[fsum((h*u/a)*(u/a) for u,h in x) for x in (p,z)]
            value=correction(z,a,True)-correction(p,a,False)
            assert (value>0)==bool(t)
            assert abs(value-(-1)**(1-t)/8)<.08
            cnt["two families"]+=1
            ans.extend(v+[value])
        print(f"{M:5d}",*(f"{x:13.8f}" for x in ans))
    for M in range(30,1501,7):
        a=1<<M
        s=isqrt(2*a-1)+1
        j=(6*M+99)//100
        v=[(a-2)>>r for r in range(j+1)]
        assert s>j+1 and min(v)>s
        top=seq(*[(u,1) for u in v],(s,s-len(v)))
        p=seq(*top,*tail(trans(top),s))
        assert p==trans(p)
        assert area(p)==s*s+2*sum(u-s for u in v)
        assert p[-1][0]==1 and p[0][0]==a-2
        assert all(x<=3*y for x,y in zip(v,v[1:]))
        assert v[-1]**20<=a**19
        assert s**4<a**3
        cnt["self-conjugate diagrams"]+=1
        cnt["adjacent lengths"]+=j
    # Unrounded corrections in the limit of large log R. The small square
    # and single added row are omitted here; only the long lists contribute.
    for i in range(4,23):
        L=2**i
        k=L*L//4
        x=1/L
        u,v=k*(x-log1p(x)),k*(-x-log1p(-x))
        assert max(abs(u-1/8),abs(v-1/8))<1/L
        cnt["unrounded pairs"]+=1
    print("unrounded last pair",f"{u:.7f}",f"{v:.7f}")
    for key,n in cnt.items():
        print(key,n)


if __name__=="__main__":
    test()
