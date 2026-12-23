"""Test the slot, shuffle and incidence bounds including large second rows."""
from ordinary import base,sys,test
from collections import Counter
sys.path.insert(0,str(base/"common-roots"))
sys.path.insert(0,str(base/"binary-tableaux"))
from cluster import parts
from increments import degree
from equations import modules,geometric,assignments
assert __debug__


def check_shape(nu,a,C,full=False):
    L,q,p = len(nu)+2,nu[0],sum(nu)
    P = p+2*q
    E = sum(max(x-2,0) for x in (q,q)+nu)
    B = min((L-E)*(a-E)-P,(L*(2*a-L)-p)//2)
    if B<q:
        return
    assert test(a,nu,B) and not test(a,nu,B+1)
    C["finite upper endpoints"] += 1
    C["above height squared"] += int(B>L*L)
    V = sum(x>=3 for x in nu)
    assert q+V<=E+1<=L
    assert a*L-p-q>B
    assert (L-V-1)*L-P+2*V+2>=0
    for v in range(1,L-1):
        for h in range((nu+(0,))[v],nu[v-1]):
            rho = tuple(x for x in tuple(t-1 for t in nu[:v])+(h,)+nu[v:] if x)
            if v<=V:
                assert len(rho)==L-1
                C["internal offsets"] += 1
            else:
                assert sum(rho)<2*len(rho)
                C["excluded offsets"] += 1
                if full:
                    for m in range(3,L+4):
                        assert degree(m,rho)==0
                        C["centered multiplicities zero"] += 1
    for w in range(q-1):
        for order in range(4):
            top = E+order+1 if w==0 else (E+order)//w
            for y in range(top-order):
                assert w+y<=E
                i = L-w-y
                half = q+y*(y+1)//2+i*(a-w)-(P+order-(y+order+1))
                assert half>B
                C["positive-degree estimates"] += 1
    for v in range(1,V+1):
        for m in sorted({L+1,L+2,a-v,(a-v+L+1)//2}):
            s = m+v
            if s>a or m<=L:
                continue
            u = a-s
            K = q+min(m-L,V-v+1)
            for t in range(v+1):
                M,k,j = m+t,K+t,v-t
                w = q-1-v+t*(K-1)+t*(t+1)//2
                label = p+2*w
                assert m-K+2>=s-E and m>=s-E
                assert M*(k-1)>label and (M-j)*L>=label
                for y in range(k-1):
                    z = M-y
                    F = z*(2*u+z-2*k+3+2*y)
                    signed = 2*(1-v)+(s-y)**2+z+j*(2*k-1)+F
                    corrected = -2*(p+w)+(s-y)**2+z-j+2*(j+1)*y+2+F+2*M*(k-2)
                    assert signed>2*B and corrected>2*(s-E)*(a-E)-2*P>=2*B
                    C["boundary estimates"] += 1
                if full and m==L+1 and t in (0,v):
                    for i in sorted({M-k+2,s}):
                        args = M,j,label,k,u,u+s,i
                        ch,terms = geometric(*args)
                        assert ch==modules(*args)==assignments(*args)
                        C["full incidence characters"] += 1
                        for z,coh,w0 in terms:
                            if coh>0:
                                assert w0+(u+i)*(u+s-i)<a*(s+u+s)-p-2*B
                                C["positive resolution terms excluded"] += 1


def main():
    C = Counter()
    for L in range(4,15):
        for r in range(2,L-1):
            for t in range(1,r):
                for extra in parts(t):
                    if t+2*extra[0]>=L:
                        continue
                    tail = tuple(x+2 for x in extra)+(2,)*(r-len(extra))+(1,)*(L-2-r)
                    for a in {L,L+3,2*L,5*L}:
                        check_shape(tail,a,C)
    for nu,a in [((3,2,2,2),21),((3,2,2,2,2),15),((4,3)+(2,)*6,16),
                 ((4,3,2,2,2,2,2,1),22)]:
        check_shape(nu,a,C,True)
    for n in range(6,501):
        L,a,q = 2*n*n,2*n**3,2*n+2
        d,P,E = L-8*n,2*L+6*n,6*n
        B = q+a*d
        assert E<L and 2*n<L-2 and q+2*d<=a+1
        assert (L-E)*(a-E)-B-P==2*n*a-6*n*L+36*n*n-q-P>0
        assert L*(2*a-L)-2*B-(P-2*q)==16*n*a-L*L-P>0
        assert B>L**2
        C["positive family parameters"] += 1
    for key in sorted(C):
        print(key,C[key])
    assert C["full incidence characters"]>0 and C["positive resolution terms excluded"]>0


if __name__=="__main__":
    main()
