"""Integer tests of the two cases of the shear estimate and its applications."""
from collections import Counter
from decimal import Decimal,localcontext,ROUND_CEILING
from math import factorial
from fractions import Fraction

def height(a,m):
    with localcontext() as c:
        c.prec=72
        x=80*Decimal(m).sqrt()*Decimal(a).ln()
        h=int(x.to_integral_value(rounding=ROUND_CEILING))
        assert Decimal('1e-20')<h-x<1-Decimal('1e-20')
        return h

def borders(n,marks):
    return sorted({k for i in marks for k in (i-1,i,i+1) if 0<=k<=n})

def check(a,m,w,H,st):
    N=a-1
    J=m-a-1
    M=N-w
    k=a+1-w-H
    L=M
    dc=30*H
    assert m>a and H>=10 and w>=2 and M>=64*H
    assert H*(H-1)//2>m and J+4*H<=m and m<=a*a and H*L>=2*m
    assert 2*m+a*w<a*a and N-2-dc>=H and k>=dc+2
    def target(d):
        e=N-d
        f=min(w,max(0,e-H))
        g=w-f
        B=2*H+4+g+g%2
        if e>=H:
            assert e-f>=H and d-g==min(d,M-H)
        else:assert f==0 and d-w>M-H
        return m-e-B
    for d in borders(N,[0,dc,9*H,M-H,N-H,N]):
        if N-d<H:
            assert J+4*H<=target(d)-H
            st['few pure sites']+=1
            continue
        for l in borders(d,[0,d,9*H,d-21*H]):
            c=d-l
            z=l+int(c>0)
            assert J-5*H+H<=target(z)-H
            st['low grade records']+=1
            if d<dc:continue
            if l>=9*H:
                assert J+4*H+H<=target(z)-H
                st['direct placements']+=1
            else:
                assert c>21*H
                z=l+c//2
                assert J+4*H+l<=target(z)-H and N-z>=H
                st['grouped placements']+=1
    for r in range(3):
        for d in borders(N-r,[0,dc-r,k-r,N-r]):
            v=J+2-max(0,k-r-d)+2*H
            assert v<=J-5*H or (v<=J+4*H and d+r>=dc)
            assert J+2-(L+1)+3*H<=J-5*H
            st['restriction and cap indices']+=1
    assert 4*(a+1)*(H+1)<=a**10
    assert (2*a*a+1)*(a+1)*(a*a+1)**2*(a+1)**2*3<=a**12
    assert 2*a**12<=a**28
    assert 2*(J+1)*((a*a+1)*(J+1)+(J+1)**2)<=a**8
    assert 2*(m+2)<=a**10 and 2*a*(1+a**8)<=a**30
    st['parameter triples']+=1

def main():
    st=Counter()
    # exp(33)>10^14 by partial sums and rational arithmetic.
    assert sum(Fraction(33**i,factorial(i)) for i in range(53))>10**14
    assert 5120*3*33*10**7+132<6*10**12
    for i in range(11,20):
        for scale in (1,2,5,8):
            a=scale*10**i
            for m in (a+1,a+2,2*a,5*a,a*i,a*a//(25000*(i+1))**2):
                if m<=a:continue
                H=height(a,m)
                z=a-1-64*H
                for w in sorted({2,3,a//3,a//2,3*a//4,z-1,z}):
                    if 2<=w<=z:check(a,m,w,H,st)
            if a>=10**14:
                H=height(a,2*a)
                w=2*((a-1-64*H)//2)
                assert w+64*H+1<=a and 100*w>97*a
                for s in (1,2,a//2,a-6):
                    assert s+6<=a and not (w%2 or a%2 or (a-w)%2)
                    assert w+a+a-w==2*a and a*(a+1)-2*a-s*w>=2*a
                    st['strict family cases']+=1
    for k,v in sorted(st.items()):print(k,v)
    a=10**14
    H=height(a,2*a)
    print('First family value a, H, w',a,H,2*((a-1-64*H)//2))
if __name__=='__main__':main()

