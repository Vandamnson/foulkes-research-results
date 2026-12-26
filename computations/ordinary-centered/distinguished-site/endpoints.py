"""Direct Schur recursion for the small consecutive endpoints."""
from pathlib import Path
from runpy import run_path
base=Path(__file__).resolve().parents[1]
pleth=run_path(str(base/'linear-output'/'characters.py'))['pleth']


def shapes(n,r,cap):
    if n==0: yield ()
    elif r:
        for i in range(min(n,cap),(n-1)//r,-1):
            for v in shapes(n-i,r-1,i): yield (i,)+v


def endpoint(a):
    cnt=positive=ties=strict=0
    for d in range(3):
        for alpha in shapes(2*a-d,a//2,2*a):
            lam=tuple(a+x for x in alpha)+(a,)*(a-1-len(alpha))+((d,) if d else ())
            assert sum(lam)==a*(a+1)
            s=pleth(a,a+1,lam,0)
            t=pleth(a+1,a,lam,0)
            assert t>=s,(a,d,alpha,s,t)
            cnt+=1
            positive+=s>0
            ties+=s==t
            if a%2==0 and a>=4 and alpha==(a,a):
                assert t>s
                strict+=1
    assert strict==int(a%2==0 and a>=4)
    print('a',a,'labels',cnt,'positive S',positive,'equal',ties)
    pleth.cache_clear()


if __name__=='__main__':
    for a in range(2,10):endpoint(a)
