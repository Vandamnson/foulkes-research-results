"""Audit the shifted list bounds and compare the two degree criteria exactly."""
from math import comb
from fractions import Fraction as Q
from family import family
assert __debug__


def lists(L,g,m,p):
    C=L*(L+1)
    B=2*L*C
    a=max(208*L,(L-1)*g+B+L*L,B+2*C)
    s=(m-p)*(g+2*C)
    beta=(2*(m-p)+1)*C
    def allowance(r,q):
        return p*(p+1)-r*(r+1)+q
    n=earlier=0
    for r in range(p+1):
        for q in range(r*r+1):
            D=allowance(r,q)
            cap=a-s-D
            assert cap>=0 and q<=a-s and beta+D<=a-2*C
            for j in range(min(g,p-r)+1):
                ell=r+j
                for u in range(j*ell+1):
                    for v in range(min(q+u,(p-ell)*(g-j))+1):
                        for w in range(min(q+u-v,(a-p)*(g-j))+1):
                            low=q+u-v-w
                            assert 0<=low<=ell*ell
                            # Each non-pure receiver can spend one entire ordinary product.
                            loss=min(g,j+w)
                            used=beta+D-loss
                            # This is the largest possible increase at any outside mark.
                            high=cap+j+v
                            D2=allowance(ell,low)
                            if j+v+w:
                                assert ell>r or low<q
                                earlier+=1
                            else:
                                assert u==loss==0 and (r,q)==(ell,low)
                            assert D-D2>=j+v+w
                            assert used>=beta+D2 and high<=a-s-D2
                            n+=1
    assert beta+allowance(0,0)<=beta+C<=B
    assert s+g+allowance(0,0)<=s+g+2*C<=a-L*L
    return n,earlier


def earlier_only(N):
    a=240*N
    g=24*N
    b=a+g
    A=a-2*g-24
    k=A//6
    S=2304*N*N
    t=g+12
    J=6*N
    c=192*N-2
    assert 2*g<=a and k==32*N-4 and k<=a-2 and A==6*k
    assert min(t-9,g*t-(g+2)**2)>0
    assert k*(A+1)-6*comb(k+1,2)==k*(3*k-2)>S
    assert 2*J*c+4*J==S and 4*J<=a-2 and t+c+4*J<=b
    assert t%2==c%2==b%2==0 and a*(b-t)>2*S
    # Uniform over all cuts, all h and all L' at least two.
    assert 48*(S+t-a)>(b+1)**2
    best=max(h*(b+1)-24*comb(h+1,2) for h in range(1,b//24+1))
    assert 48*best<=(b+1)**2
    return a,b,S,k*(3*k-2),best,J+1


def constants():
    n=0
    for L in range(2,51):
        for i in range(1,100):
            alpha=Q(i,100*L)
            old=(1-L*alpha)**2/(2*L*(L+1))
            new=min((1-alpha)**2/2,Q(1,4*L*L*(L+1)))
            assert (old>new)==(2*L*(1-L*alpha)**2>1)
            assert (old==new)==(2*L*(1-L*alpha)**2==1)
            n+=1
    return n


if __name__=="__main__":
    for args in [(2,388,2,2),(3,700,3,2),(4,6,4,3),(6,11,6,4),
                 (7,3,7,6),(8,500,8,5),(9,222,8,7),(9,4,9,8)]:
        print("L g m p",*args,"list tuples and earlier terms",*lists(*args),flush=True)
    print("area comparisons",constants())
    n=0
    for L in range(2,21):
        for N in range(3,31):
            a,b,H,*_=family(L,N)
            assert H==a-L
            for L0 in range(1,L):
                assert L0+1<=a-H
            assert L*(b-a)>a
            n+=1
    print("new criterion only",n)
    for N in range(2,201):
        val=earlier_only(N)
        if N in {2,5,50,200}:
            print("a b area old threshold relaxed new threshold copies",*val)
    print("earlier criterion only",199)
