"""Extract ordinary multiplicities and recover the occupied Euler numerator."""
from signs import *
import involution

def same(a,b,*tag):
    assert not any(add(a,b,-1)),(tag,hw(add(a,b,-1)))

def hook(j):
    return {1:add(B(5),B(1)),0:add(add(B(7),B(5)),B(3)),-1:B(3)}.get(j,())

def test(w,stop):
    L=w+3
    M=L+1
    p=2*w+4
    nu=(4,)+(2,)*w
    involution.BITS=comb(comb(stop+6+len(nu),stop+5)+stop+4,stop+5).bit_length()+8
    involution.B=1<<involution.BITS

    @cache
    def K(n,c):
        if n<L or n*c<p+8:return ()
        return involution.direct(n,c,nu)
    def full(n,c):
        if n<M:return K(n,c)
        pos=G(2,n-M+1) if c==2 else B(n*c-2*M+3)
        return add(K(n,c),pos,-1)
    @cache
    def occupied(s,c):
        return combine((prod(E(c+1,i),full(s-i,c)),(-1)**i)
                       for i in range(min(c+1,s-L)+1))
    def numerator(s,g):
        return combine((prod(E(s+1,i),occupied(s,g-i)),(-1)**i)
                       for i in range(min(s+1,g-2)+1))

    for n in range(L,stop+3):
        same(K(n,2),G(2,n-M-2),w,n,2)
    for c in range(3,stop+3):
        same(K(L,c),prod(E(L-1,2),G(L,c-4)),w,c)
    same(K(M,3),B(w+1),w,M,3)
    rank=0
    for s in range(M,stop+1):
        for g in range(2,s+3):
            F=numerator(s,g)
            if g==2:
                same(F,B(-3 if s==M else 3 if s==M+1 else 0),s,g)
            else:
                check(F)
                rank+=sum(F)
            if s==M and g==3:same(F,prod(B(3),B(M-1)),s,g)
            if g==s-1:same(F,hook(2*w+2-s),s,g)
            if g>s or s>p:assert not any(F),(s,g)
    count=gain=0
    for a in range(L,stop+1):
        for b in range(a+1,a+5):
            v=add(K(b,a),K(a,b),-1)
            check(v)
            count+=1
            gain+=sum(v)
    print("twos",w,"sites through",stop,"positive numerator rank",rank,
          "ordinary comparisons",count,"gain",gain)
    involution.coeff.cache_clear()
    involution.partial.cache_clear()

if __name__=="__main__":
    for w in range(1,7):test(w,min(2*w+5,12))
    for s in (5,7,9):
        check(mul(D(s,2,3,1),hook(1)))
    for w in range(2,16):
        s=2*w+1
        loss=mul(D(s,1,2,1),hook(1))
        assert {j:v for j,v in hw(loss).items() if v<0}=={0:-1}
        check(add(loss,mul(D(s+1,0,1,1),hook(0))))
    print("twist one, offsets one and two")
