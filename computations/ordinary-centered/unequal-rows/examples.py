"""Ordinary comparison checks including negative shifts and the full rectangle."""
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(base/'mixed-center'),str(base/'deficit-comparison')]
from mixed import mixed,mixed_weight,direct
from cluster import parts
assert __debug__


def pair(a,b,c,x,y):
    eps=(-1)**c
    def count(n,f):
        z=(c,)*(n-a)+y
        if f>=c: return mixed(n,f-c,eps,x,z)
        return mixed(n,c-f,eps,z,x)
    S=count(a,b)
    T=count(b,a)
    assert 0<=S<=T,(a,b,c,x,y,S,T)
    if a<=4:
        lam=tuple(c+v for v in x)+(c,)*(a-len(x)-len(y))+tuple(c-v for v in y[::-1])
        assert sum(lam)==a*b and len(lam)==a
        assert direct(a,b,lam)==S and direct(b,a,lam)==T
    return S,T


def ordinary():
    tests=positive=strict=directs=0
    for a in [3,4,5,6,7]:
        for q in [1,2]:
            if q==2 and a>5: continue
            b=a+q
            for c in range(max(1,a-3),b+1):
                for r in [2,3]:
                    if r>a: continue
                    for y in ([(),(1,),(2,)] if a>=r+1 and c>=2 else [()]):
                        if q==2 and y and r==3: continue
                        t=a*(b-c)+sum(y)
                        for tail in [0,1,2,3]:
                            x=(t-tail*(r-1),)+(tail,)*(r-1)
                            if x[0]<tail: continue
                            s,z=pair(a,b,c,x,y)
                            tests+=1
                            positive+=s>0
                            strict+=s<z
                            directs+=2*(a<=4)
            mixed_weight.cache_clear()
    print('Upper rows with small differences:',tests,'positive sources:',positive,'strict:',strict)
    print('Unshifted multiplicity checks:',directs)


def reversed_base():
    tests=positive=both=full=0
    for a in [3,4,5]:
        for q in [1,2,3]:
            if q==3 and a>4: continue
            b=a+q
            c=b+1
            for y in [(a,),(a+1,),(a+2,)]:
                if max(y)>c: continue
                s,t=pair(a,b,c,(sum(y)-a,),y)
                tests+=1
                positive+=s>0
                both+=int(s>0 and t>0)
                full+=2*(a<=4)
        mixed_weight.cache_clear()
    print('Both degrees reversed:',tests,'positive sources:',positive,'both positive:',both)
    print('Unshifted multiplicity checks:',full)


def rectangle():
    tests=positive=multi=0
    for b,q,M in [(6,1,2),(10,1,3),(12,1,4),(14,1,4),(12,2,2)]:
        a=b-q
        for x in parts(M):
            if len(x)>2: continue
            for y in parts(M):
                if len(y)>2 or q==2 and len(y)>1: continue
                s,t=pair(a,b,b,x,y)
                assert b>=3*M*(1 if q==1 else 2)
                if len(x)==len(y)==1:
                    print('q',q,'b',b,'M',M,'one row each. Source',s,'target',t,flush=True)
                tests+=1
                positive+=s>0
                multi+=s>1
        mixed_weight.cache_clear()
    print('Injection range:',tests,'positive sources:',positive,'sources above one:',multi)
    for h,m in [(2,8),(3,8),(4,10)]:
        k=(m+2*h)//2
        t=mixed(m,1,1,(k,k),(2,)*h)
        assert t>0 and 2*h<m
        print('Degree-one rectangle at heights 2,',h,'sites',m,'multiplicity',t)


if __name__=='__main__':
    rectangle()
    ordinary()
    reversed_base()

