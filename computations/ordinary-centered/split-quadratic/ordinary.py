"""Ordinary and complementary character calculations at the stated row labels."""
from pathlib import Path
from runpy import run_path
base=Path(__file__).resolve().parents[1]
ch=run_path(str(base/'linear-output'/'characters.py'))
mixed=run_path(str(base/'cubic-projection'/'counts.py'))['multiplicity']


def compare(a,alpha,delta,use_mixed=False):
    r=len(alpha)
    lam=tuple(a+x for x in alpha)+(a,)*(a-1-r)+((delta,) if delta else ())
    assert sum(lam)==a*(a+1) and a%2==1 and a-r>=a/2
    out=[]
    for n,d in ((a,a+1),(a+1,a)):
        x=ch['pleth'](n,d,lam,0)
        assert x==ch['comp'](n,d,lam)
        if use_mixed:
            shape=(a-delta,) if n==a else (a,a-delta)
            assert x==mixed(n,alpha,shape,d-a)
        out.append(x)
    print('a',a,'alpha',alpha,'delta',delta,'S T',*out,'mixed',use_mixed)
    assert out[0]<=out[1]
    return out


if __name__=='__main__':
    for a in (5,7):
        for d in range(3):
            compare(a,(a,a-d),d,True)
    for d in range(3):
        s,t=compare(11,(6,6,5,3,2-d) if d<2 else (6,6,5,3),d)
        assert 0<s<=t
