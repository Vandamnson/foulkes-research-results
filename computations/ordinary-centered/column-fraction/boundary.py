"""The full-height exception and finite checks including b>2a."""
from math import comb
from rows import coefficients
from one import shape
assert __debug__


def exceptional(a):
    b=a+1
    h=a-2
    vals=shape(a,b,h)
    d={i:0 for i in range((a-1)%2,3*a-4,2)}
    for r in range(2*a-4,0,-4):
        for i in range(abs(r-a+1),r+a,2):
            d[i]+=1
    d[a-3]-=1
    if a%2==1:
        d[a-1]-=1
    assert min(d.values())>=0 and d[3*a-5]==1
    assert [i for i in d if not d[i]]==([0] if a%4==1 else [])
    for m,y in vals.items():
        w=a*b-h-1-2*m
        assert y==d.get(w,0)
    if a<=40:
        s,t=(coefficients(n,f,h,(1,)) for n,f in [(a,b),(b,a)])
        assert all(t[m]-s[m]==y for m,y in vals.items())
    return len(vals)


def interval(a,b,h,tau,extra):
    assert b>a and h>=80 and a-h>=20 and 1<=sum(tau)<=3
    assert extra==19 or (extra==26 and tau==(2,1))
    m0=comb(h+2-sum(tau),2)+sum(comb(r,2) for r in tau)+a-h
    end=m0+h+extra
    assert end<=(a*b-h-sum(tau))//2
    s,t=(coefficients(n,f,h,tau,end) for n,f in [(a,b),(b,a)])
    assert s[tau[0]+1:m0]==t[tau[0]+1:m0] and t[m0]-s[m0]==1
    assert all(t[m]>s[m] for m in range(m0,end+1))
    print("a b h tau",a,b,h,tau,"first",m0,"through",end,
          "last S T gap",s[end],t[end],t[end]-s[end])


if __name__=="__main__":
    small=0
    for a in range(3,10):
        h=a-2
        s,t=(coefficients(n,f,h,(1,)) for n,f in [(a,a+1),(a+1,a)])
        for m,x in shape(a,a+1,h).items():
            assert t[m]-s[m]==x>=0
            if a>=6:
                center=(a%4==1 and 2*m==a*(a+1)-h-1)
                assert (x>0)==(m>=2+comb(a-1,2) and not center)
            small+=1
    print("Initial one-box comparisons through a=9",small)
    total=sum(exceptional(a) for a in range(10,161))
    print("Formula (12) matched to the one-box product at",total,
          "second rows for 10<=a<=160, also to mixed cycles through a=40")
    for b in (101,103,159,213,1000):
        interval(100,b,80,(2,1),26)
    interval(115,116,95,(1,1,1),19)
    interval(128,279,108,(3,),19)
    interval(101,102,81,(2,),19)
    interval(102,110,80,(1,),19)
