"""Window at the two-row cutoff, by alternating site extraction on three columns."""
import sys
sys.path.insert(0,"../occupied-threes")
from cutoff import packed,schur,series,bits,base,strips,cache,mul,add,hw,wedge,G

@cache
def plain(n,c,shape):
    if n>c-2+sum(shape):return 0
    return sum((-1)**(l+k)*(schur(n,c,b)<<(bits*k))
               for a,l in strips(shape) for b,k in strips(a))

@cache
def K(n,c,j):
    if c<3 or j<0 or n>c-1+3*j:return ()
    d=c-3
    nu=(3,)*j
    degree=n*d+3*j-1
    if degree<0:return ()
    result=-series(plain(n,c,nu),1,2)
    for h in range(4 if j else 1):
        tau=nu if not h else nu[:-1]+((3-h,) if h<3 else ())
        result+=series(plain(n-1,c,tau),1,d+h)<<bits
        if h==1:result-=plain(n,c,tau)<<bits
    assert result>=0 and result%base==0
    assert 4*(8*(c+1))**n*2**(2*j) < base
    val=result>>bits
    out=[]
    for i in range(degree+1):
        val,x=divmod(val,base)
        out.append(x)
    assert not val and out==out[::-1] and min(hw(out).values(),default=0)>=0,(n,c,j)
    return tuple(out)

def generators(r,J,g):
    n=r+2+J
    F=()
    for i in range(g-2):
        c=g-i
        if n>c-1+3*J:continue
        P=()
        for j in range(J+1):
            P=add(P,mul(wedge(c,j),K(n-j,c,J-j)),(-1)**j)
        F=add(F,mul(wedge(n,i),P),(-1)**i)
    return F

if __name__=="__main__":
    for J in range(3,8):
        for a in range(1,J+5,2):
            r=(J*(J+1)-1-a)//2
            if r<J:continue
            got=generators(r,J,r+1)
            need=mul((1,)*a,G(J+1,r+1-J))
            diff=hw(add(got,need,-1))
            loss=[(j,c) for j,c in diff.items() if c<0]
            print("J",J,"r",r,"bracket",a,"dimension",sum(got),"required",sum(need),"loss",loss,flush=True)
            assert not loss
            packed.cache_clear()
            schur.cache_clear()
            plain.cache_clear()
            K.cache_clear()
