"""Both ordinary multiplicities against the even-reference mixed character."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'paired-sites'))
from ordinary import mixed,symmetric,ordinary,reductions
from family import source


def check(a,lam,v=0):
    b=a+1
    assert a%2==0 and sum(lam)==a*b and tuple(sorted(lam,reverse=True))==lam
    out=[]
    for n,m in ((a,b),(b,a)):
        val=ordinary(n,m,lam)
        p=a
        plus=tuple(x-p for x in lam if x>p)
        minus=(p,)*(n-len(lam))+tuple(p-x for x in reversed(lam) if x<p)
        assert len(plus)+len(minus)<=n
        assert val==mixed(n,plus,minus,m-p)==mixed(n,minus,plus,p-m)
        out.append(val)
        symmetric.cache_clear()
        reductions.cache_clear()
    if v:
        assert out[0]==source(a,v)
    assert 0<=out[0]<=out[1]
    print("a b",a,b,"lambda",lam,"S T",*out)


if __name__=="__main__":
    for a in (2,4,6):
        for v in range(1,a//2+1):
            check(a,(a+4,)*v+(a+2,)*(a-2*v)+(a,)*(v-1),v)
    for lam in [(10,6,4),(9,6,4,1),(9,5,4,2),(10,7,3),(8,8,3,1),(9,6,5)]:
        check(4,lam)
    for lam in [(14,12,10,6),(16,12,8,6),(13,12,11,6)]:
        check(6,lam)
