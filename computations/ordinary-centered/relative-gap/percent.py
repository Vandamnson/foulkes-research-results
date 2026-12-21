"""One percent gap. Pair cycle numerators before expanding the denominators."""
from collections import Counter
from math import factorial
from mixed_check import cycles, extract, coefficients
assert __debug__


def diff(a,b,h,tau,end):
    e=sum(tau)
    H=h+2
    Y=b-a
    L=a-H
    assert Y>=e and H>=e
    ans=[0]*(end+1)
    seen=kept=0
    for r in range(e+1):
        for terms,den in cycles(e-r):
            j=sum(l for k,l,t in terms if t)
            v=sum(l for k,l,t in terms if not t)
            d=j+v
            for i in range(r+1):
                for y in range(r-i+1):
                    s=r-i-y
                    kind=tuple((k,l) for k,l,t in terms)+((s,1),)
                    m=extract(tau,i,y,kind)*(-1)**r*(factorial(e)//den)
                    if not m:
                        continue
                    for l0 in range(L+j-s+1):
                        g=H+s+l0-j
                        D=L-s-l0-v
                        top=g*(a-g)+a*(b-d-g)+l0+i-y+sum(l*(a-k-t) for k,l,t in terms)
                        start=(a*b-h-e-top)//2
                        assert 2*start==a*b-h-e-top and start>=0
                        if start>end:
                            break
                        seen+=1
                        cut=end-start
                        # Common denominator Q_g Q_(a-g) and the occupied cycle
                        # denominators. The first difference cancels the one
                        # denominator in U_l0. All remaining numerators here
                        # are long enough that pair products can be omitted.
                        assert D>=0
                        lower=min([D+1,Y+D+1]+[l*(a-k-t+1) for k,l,t in terms])
                        assert 2*lower>cut
                        factors=Counter()
                        for z in range(D+1,min(D+d,cut)+1):
                            factors[z]+=1
                        for z in range(Y+D+1,min(Y+D+d,cut)+1):
                            factors[z]-=1
                        for k,l,t in terms:
                            factors[l*(a-k-t+1)]-=1
                            factors[l*(b-k-t+1)]+=1
                        factors={i0:c for i0,c in factors.items() if c and i0<=cut}
                        if not factors:
                            continue
                        kept+=1
                        shift=min(factors)
                        p=[0]*(cut-shift+1)
                        for deg,c in factors.items():
                            p[deg-shift]+=c
                        for deg in range(len(p)-1,l0,-1):
                            p[deg]-=p[deg-l0-1]
                        inv=list(range(1,min(g,len(p)-1)+1))
                        inv+=list(range(1,min(a-g,len(p)-1)+1))
                        inv+=[l for k,l,t in terms]
                        for length in inv:
                            for deg in range(length,len(p)):
                                p[deg]+=p[deg-length]
                        for z,val in enumerate(p):
                            ans[start+shift+z]+=val*m*(-1)**l0
    assert all(c%factorial(e)==0 for c in ans)
    return [c//factorial(e) for c in ans],seen,kept


if __name__=="__main__":
    for a,b,h,end in [(1800,2160,360,65836),(36000,36360,360,100036)]:
        tau=(2,1)
        delta,seen,kept=diff(a,b,h,tau,end)
        if a==1800:
            s,t=[coefficients(n,f,h,tau,end) for n,f in [(a,b),(b,a)]]
            assert delta[3:]==[y-x for x,y in zip(s[3:],t[3:])]
        m=next(i for i in range(3,end+1) if delta[i])
        assert delta[m]==1 and all(c>0 for c in delta[m:])
        assert m==64263+a-h-1
        print("a b h tau",a,b,h,tau,"paired terms",seen,"active terms",kept)
        print("equal through",m-1,"difference one at",m,"last m",end,"last gap",delta[-1])
        print("first strict partition",a*b-m-h-sum(tau),m,"3 2 and 358 ones")
