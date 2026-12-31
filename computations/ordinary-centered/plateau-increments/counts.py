"""Integer and rational checks for Gap.md and Plateau.md.

The scaled placements check degrees and reversal, not cohomology.  The
large thresholds are kept exactly where used in the inequality tests.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt


def thresholds():
    # log 2 < 7/10, by the first four terms of the exponential series.
    t = F(7, 10)
    assert 1+t+t*t/2+t**3/6>2
    a = 2**40
    assert F(640,2**36)+F(1,a) <= F(1,2**26)
    assert a//2 >= 96*41*t
    assert F(7*33,65536) <= F(1,200)
    assert F(1,512)-F(1,1000) > 2*F(33,32)/isqrt(a)+F(2,a)
    assert 1000**4<=a and F(3,2**10)/(1-F(1,a))<F(1,2)
    ratio = F(105,1000)/((1-F(10,249))*(F(3,8)-F(51,1000)))
    assert ratio < F(1,2)
    a = 2**54
    assert a//2**35 <= isqrt(a)//256 and a//2**27 <= isqrt(a)
    assert 8000*55*t < isqrt(a)//256 and 2048000*55*t < isqrt(a)
    print("Gap endpoint bounds and threshold count ratio", ratio)
    a = 2**160
    assert 2**11*161*t <= a//2**38
    assert 2**11 <= 2**45*isqrt(a)
    assert 2**90 == 8192*2**(14+14+49)
    assert F(1,16)-F(1,8192)>=F(1,17)
    assert F(1,8)-F(3,8192)>=F(1,9)
    assert F(1,16)+F(1,8192)<=F(1,15)
    assert F(3,8)+F(2,8192) < F(38,100)
    assert F(1,4)-F(2,8192) > F(1,16)
    ratio = F(17*9*2*3,15*8192)
    assert ratio <= F(1,128)
    print("Plateau endpoint bounds and count ratio",ratio)


def place(a, n, total, old):
    # Choose the leftmost admissible integer, including both exclusions
    # at the final free step.  Integer offsets alternate to test both ends.
    xs = []
    pre = 0
    forbidden = set(old)
    for k in range(1,n):
        lo = -((a*n-1024*k*total)//(1024*n))-pre
        hi = (a*n+1024*k*total)//(1024*n)-pre
        assert hi-lo+1-2*len(forbidden)-1>=F(a,1000)
        x,step = (lo,1) if k%2 else (hi,-1)
        while True:
            assert lo<=x<=hi
            last=total-pre-x
            if x not in forbidden and (k<n-1 or (last!=x and last not in forbidden)):
                break
            x+=step
        xs.append(x)
        forbidden.add(x)
        pre+=x
        assert 1024*abs(n*pre-k*total)<=a*n
    xs.append(total-pre)
    assert sum(xs)==total and len(set(xs))==n and set(xs).isdisjoint(old)
    assert 512*min(xs)>=a and 4*max(xs)<=a
    return xs


def gap():
    tests=Counter()
    for a in (2**44+31,2**52,2**64+15,2**172+7):
        L=a//32
        for g in (7*isqrt(a)//256+8,a//2**26):
            assert 7*isqrt(a)<256*g and g<=a//2**26
            i=a+g
            for case,m,offset,edge,deep in product("ABC",(1,2,3,8,23,64),(0,1),(0,1),(0,1)):
                if case=="C" and m==1:
                    continue
                if case=="A":
                    ell=L if not edge else a
                    j=ell if not deep else a
                elif case=="B":
                    ell=m if not edge else L-1
                    j=4*L if not deep else a
                else:
                    ell=m if not edge else L-1
                    j=ell if not deep else 4*L-1
                old=[a+1 if offset else i]*(m-1)
                delta=[a,a//16,a//8,a//8][:ell-m]
                alpha=sorted(old+delta)
                q=j-1-len(alpha)
                k=j-ell
                assert 0<=k<=q and i-j>=7*m
                p=0 if case=="A" else L
                kp=k-2*p if case=="B" else k
                vs=old[:]
                if case=="C": vs[0]-=2*p
                if case=="B": assert kp>q-k and k>3*L
                if case=="C": assert vs[0]>q-k
                n=8*m
                r=ell+p+7*m
                t=i-r
                R=i+kp-t
                assert k>=kp>=0 and kp<=t<=i and R>=kp
                assert L<r<=i and i-len(delta)-n-t==q-k+p
                assert R==j+7*m+(L if case=="C" else -p)
                y=[R]+vs
                total=sum(y)
                assert 256*total>=a*n and 8*total<=i*n
                xs=place(a,n,total,delta)
                sy=sx=0
                for u,v in zip(sorted(y,reverse=True)+[0]*(n-m),sorted(xs,reverse=True)):
                    sy+=u
                    sx+=v
                    assert sy>=sx
                beta=sorted(delta+xs)
                # Inverse using beta,t,case,m, ordered new degrees, old degrees and j.
                for x in xs: beta.remove(x)
                alpha1=sorted(beta+old)
                q1=j-1-len(alpha1)
                ell1=i-t-p-7*m
                assert (alpha1,q1,ell1,j-ell1)==(alpha,q,ell,k)
                tests[case]+=1
    print('Large gap degree and inverse checks',dict(sorted(tests.items())))


def plateau():
    tests=Counter()
    for exponent in (160,188,256,512):
        a=2**exponent
        A=exponent+1  # upper bound for log(2a), all controls use the larger value
        for g,defect,tall,edge,offset,repeat in product((1,7,67),(1,2,33),(0,1,2),(0,1),(0,1),(0,1,2)):
            i=a+g
            j=a-defect
            w=(a//2**34,a//2,a-2**49*isqrt(a)*A**2)[tall]
            D=a-w
            assert w>0 and D>0
            c=w+2**14*A
            alpha=[i,i,a-2*g,a-D//9,w+D//3][:5 if repeat else 3]
            if repeat==2: alpha=[w+D//3,w+D//4]
            q=j-1-len(alpha)
            # An actual profile with q equal low sites and largest part i.
            d=i+sum(alpha)+q*w
            assert d>=a*a//2**36
            N=a*i-d-i
            assert N>0 and N*N>=2**94*a**3*A**3
            J=2**49*A
            P=F(2**14*a*A,D)
            assert D>=8192*P*J*(2**14*A)
            assert d+i<=a*c and q>=a//2 and min(alpha)>c
            p=w
            u=a-D//16 if not edge else a
            while any(u<z<=u+g for z in alpha): u-=1
            assert 16*(a-u)<=D
            shifted=[z-g*(z>u) for z in alpha]
            delta=sum(alpha)-sum(shifted)
            assert all(z<=a for z in shifted)
            v=w+3*D//8 if offset else w+(D+3)//4
            while v in shifted or j+p-v+delta in shifted:
                v+=(-1 if offset else 1)
            x=j+p-v
            X=x+delta
            assert c<v<x<=X<u and j>=v and v>=p
            beta=sorted(shifted+[X,v])
            assert q-1+i-j==i-len(beta)
            # Inverse using u, X, j, p and beta.
            delta1=g*sum(z>u for z in beta)
            v1=j+p-X+delta1
            beta.remove(X)
            beta.remove(v1)
            restored=sorted(z+g*(z>u) for z in beta)
            assert restored==sorted(alpha) and v1==v and j-1-len(restored)==q
            tests["tests"]+=1
            tests["with shift"]+=delta>0
    print("Plateau degree and inverse checks",dict(sorted(tests.items())))


if __name__=="__main__":
    thresholds()
    gap()
    plateau()
