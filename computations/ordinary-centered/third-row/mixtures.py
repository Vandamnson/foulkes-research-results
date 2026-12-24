"""Binary mixtures at a fixed number of cycles, including a vanishing first sum."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product
from math import prod
from hooks import parts,chi
from full import classes
assert __debug__


def test(l,x,data):
    limit=7
    for j in range(l+1):
        for t in range(j+1):
            a=Q(j-t,l)
            b=Q(t,l)
            tau=a+b*x
            var=1-a-b+a*b*(1-x)**2
            assert tau**2<=1+max(0,x*x-1)-var
            # First-sum restoration and the centered higher-cycle coefficients.
            for k in range(2,limit+1):
                assert abs(a+b*x**k-tau**k)<=6**k*var
                data["moment bounds"]+=1
            h=[1]+[0]*limit
            for v in [1]*(j-t)+[x]*t:
                for k in range(1,limit+1):
                    h[k]+=v*h[k-1]
            for n in range(1,limit+1):
                p=[0]+[j-t+t*x**k for k in range(1,n+1)]
                # Test all shapes with one or two rows by Jacobi-Trudi.
                for g in parts(n):
                    if len(g)>2:
                        continue
                    s=h[n] if len(g)==1 else h[g[0]]*h[g[1]]-h[g[0]+1]*h[g[1]-1]
                    scale=l*tau if abs(tau)>=Q(1,2) else Q(l,2)
                    q=[0,1]+[p[k]/scale**k for k in range(2,n+1)]
                    ratio=Q(l,1)*tau/scale
                    w=sum(Q(chi(g,r),z)*prod(q[k] for k in r)*ratio**r.count(1)
                          for r,z in classes(n))*scale**n
                    assert w==s
                    data["Schur evaluations"]+=1
                    data["first sum vanishes with nonzero result"]+=int(not tau and s!=0)
                    data["small first sum"]+=int(abs(tau)<Q(1,2))
    for n in range(1,limit+1):
        for g in parts(n):
            f=Q(chi(g,(1,)*n),prod(range(1,n+1)))
            hook=f*prod(l+j-i for i,r in enumerate(g) for j in range(r))
            assert hook==sum(Q(chi(g,p),z)*l**len(p) for p,z in classes(n))
            data["free dimensions"]+=1


if __name__=="__main__":
    data=Counter()
    for l,x in product((4,6,9),(Q(-1),Q(-5,4),Q(11,10))):
        test(l,x,data)
    for t in range(2,9):
        for i in range(1,14):
            U=16
            theta=Q(1,20)
            y=(2*theta)**t
            # Compare coefficients of the derivative in equation (11).
            first=sum(Q(i*t,U*z)*U**len(r)*theta**(i*t-len(r))*2**(i*t)
                      for r,z in classes(i))
            second=t/theta*y**i*prod((1+U/theta+j)/(1+j) for j in range(i-1))
            assert first==second
            data["array derivative coefficients"]+=1
    for key in sorted(data):
        print(key,data[key])
    assert min(data.values())>0
