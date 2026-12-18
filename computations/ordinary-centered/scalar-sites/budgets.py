"""Integer budgets and explicit sufficient parameter examples in Sections 4–8."""
from decimal import Decimal,localcontext,ROUND_CEILING
from collections import Counter

def height(a,m):
    with localcontext() as ctx:
        ctx.prec=75
        z=60*Decimal(m).sqrt()*Decimal(a).ln()
        assert z-int(z)>Decimal('1e-20') and int(z)+1-z>Decimal('1e-20')
        return int(z.to_integral_value(rounding=ROUND_CEILING))

def check(a,m,w,H):
    assert 2*w+10*H+20<=a and m>a and H==height(a,m)
    N=a-1
    J=m-a-1
    L=a-w-1
    k=a+1-w-H
    B=2*H+w+4+w%2
    dc=w+5*H+10
    assert 2*(m+a*w)<a*a and 2*m<=H*L and (H-1)*H>2*m
    assert k-2>0 and k<=N and N-2-dc>=H and k>=B+3*H and L+1>=B+4*H
    assert (2*a*a+1)*(a+1)*(a*a+1)*(a+1)**2*(a*a+1)*3<=a**12
    assert 8*a**12*a**40<=a**58
    assert 2*(J+1)*((a*a+1)*(J+1)+(J+1)**2)<=a**8
    assert 2*(m+2)*a**30<=a**40 and (J+3)*a**30<=a**40
    assert 2*a*(1+a**8)<a**30
    for r in range(3):
        for d in sorted({0,1,dc,k-r,N-r}):
            v=J+2+d+r-B
            assert J+2-(k-r-d)+2*H<=v-H
            assert J+2-(L+1)+3*H<=v-H
            if d>=dc:assert J+H<=v-H
            assert v<=m
    return 15

def main():
    st=Counter()
    for e in range(10,18):
        for factor in (1,2,4,7):
            a=factor*10**e
            for m in (a+1,a+2,2*a,4*a,a*(e+1),a*a//(2000*(3*e))**2):
                if m<=a:continue
                H=height(a,m)
                z=(a-10*H-20)//2
                if z<2:continue
                for w in sorted({2,3,z-1,z,2*a//5}):
                    if 2<=w<=z:
                        st['boundary indices']+=check(a,m,w,H)
                        st['parameter triples']+=1
            if a>=10**11:
                w=2*a//5
                assert 2*w+10*height(a,2*a)+20<=a and w>a//3
                for s in (1,2,a//2,a-6):
                    assert w+a+3*a//5==2*a and w%2==a%2==(3*a//5)%2==0
                    assert s+6<=a and a*(a+1)-2*a-s*w>=2*a
                    st['strict family degree budgets']+=1
    a=10**11
    print('First family value a, m, w, H, spare sites',a,2*a,2*a//5,height(a,2*a),a-4*a//5-10*height(a,2*a)-20)
    for key,value in sorted(st.items()):print(key,value)
if __name__=='__main__':main()

