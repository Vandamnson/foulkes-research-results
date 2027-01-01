"""Compare both support formulas with the original pattern generators."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "critical-factor"))
import chains as gt


def reflect(k,l,m,chain):
    # On equal or unequal weights, use the full divided-power sum.
    i,j=(k,k+1) if l>=m else (k+1,k)
    v={chain:1}
    out={}
    c=(-1)**(min(l,m)%2)
    g=abs(l-m)
    for t in range(1,g+1):
        c=c*pow(t,-1,gt.P)%gt.P
    n=0
    while v:
        w=v
        for _ in range(n+g):
            w=gt.root(j,i,w)
        gt.add(out,w,c)
        n+=1
        c=-c*pow(n*(g+n),-1,gt.P)%gt.P
        v=gt.root(i,j,v)
    return out


def first_check():
    cases=terms=0
    for P in range(2,11,2):
        bot=((-1,),(0,-2),(0,0,-P-2))
        for p in range(P,13):
            for q in range(P+1):
                for h in range(P+3):
                    s=p+q+4-h
                    if s<P+2: continue
                    top=(p,q,0,-h,-s)
                    ch=bot+((P,0,0,-P-2),top)
                    v=reflect(4,P,-2,ch)
                    want=set()
                    for a in range(q,p+1):
                        for b in range(h+1):
                            c=P+4+a-b
                            if P+2<=c<=s:
                                want.add(bot+((a,0,-b,-c),top))
                    assert set(v)==want,(P,p,q,h)
                    cases+=1
                    terms+=len(v)
    print("first exchange",cases,"inputs",terms,"nonzero coefficients",flush=True)


def second_check():
    cases=terms=zeros=0
    for P in range(2,17,2):
        bot=((-1,),(0,-2))
        for a in range(16):
            for b in range(1,min(P+2,a+2)+1):
                c=P+a+4-b
                top=(a,0,-b,-c)
                ch=bot+((0,0,-P-2),top)
                v=reflect(3,-P,-2,ch)
                cases+=1
                for d in range(max(0,b-3),min(a,c-3)+1):
                    z=(P+1)*(d+2)*(d+3)==(a+3)*(b-1)*c
                    assert (bot+((d,-1,-d-3),top) not in v)==z,(P,a,b,c,d)
                    zeros+=z
                    terms+=1
    print("second exchange",cases,"inputs",terms,"tested coefficients",zeros,"zeros")


if __name__=="__main__":
    first_check()
    second_check()
