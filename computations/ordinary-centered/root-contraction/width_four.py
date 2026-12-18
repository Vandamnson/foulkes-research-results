"""Width four. Branch the possible exterior obstruction by two horizontal strips."""
from pathlib import Path
from itertools import product
import sys
sys.path.insert(1,str(Path(__file__).resolve().parent.parent/'common-roots'))
from cluster import add,mul,hw,G,parts
from full import includes
from weights import K,weight


def obstruction(a,beta):
    size=2*a-sum(beta)
    if size<0:return ()
    out=[0]*(1+size)
    for j in range((a-1)//2+1):
        # strict arms a-j,j dropping zero
        i=a-j
        rho=(i+1,j+2)+(2,)*(j-1)+(1,)*(i-j-1) if j else (a+1,)+(1,)*(a-1)
        assert sum(rho)==2*a
        if not len(beta)<=len(rho)<=len(beta)+2:continue
        b=beta+(0,)*len(rho)
        ranges=[range(max(x,b[k]),min(rho[k],b[k-1] if k else rho[k])+1)
                for k,x in enumerate(rho[1:]+(0,))]
        for gamma in product(*ranges):
            out[sum(gamma)-sum(beta)]+=1
    assert out==out[::-1] and min(hw(out).values(),default=0)>=0
    return tuple(out) if any(out) else ()


def main():
    covered=vanish=total=checked=nonzero=0
    for a in range(5,21):
        for r in range(a-2):
            for t in range(a-2-r):
                for s in range(a-2-r-t):
                    p=a-2-r-t-s
                    beta=(3,)*r+(2,)*t+(1,)*s
                    good=r>=3 or not -3<=p-t-r<=1
                    obs=obstruction(a,beta)
                    assert not good or not obs
                    covered+=good
                    vanish+=int(not obs)
                    total+=1
                    if a<=10 and obs:
                        x=K(a,a,4,beta)
                        y=K(a+1,a,4,(4,)+beta)
                        assert includes(y,add(mul(x,G(a,1)),obs)),(a,p,s,t,r)
                        checked+=1
                        nonzero+=sum(hw(obs).values())
                        weight.cache_clear()
    print("width four profiles a=5..20",total)
    print("vanishing by count test",covered,"by exterior branching",vanish)
    print("nonzero bounds paid by projected characters a=5..10",checked)
    print("binary constituents with multiplicities in these bounds",nonzero)


if __name__=='__main__':
    main()
