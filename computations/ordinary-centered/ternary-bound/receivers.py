"""Enumerate receiver types, including the cases beyond the plateaus.
All scores are multiplied by 100. We allow patterns even if the required
unchanged part cannot come from a global nonzero monomial.
"""
from itertools import product
from collections import Counter

def score(s,t):
    return (-56*max(0,s+1)+110*min(0,s+3)
            -40*max(0,t+2)+110*min(0,t+4))

def marks(s,t,p):
    n=s-t
    if p==0:
        assert s>1
        q=max(1,t+3) if t>=-3 else 0
        return 'no centers',3,0,q-t-3,q
    if s>=0 and t>=-2:
        return 'A',p+3,0,0,t+3
    if s>=0 and t==-3:
        return 'B',p+3,0,1,1
    if s>=1 and t<=-4:
        return 'C',p+3,0,-t-3,0
    if s==0:
        return 'D',p+2,0,-t-2,0
    if s>=-2:
        return 'E',p+2,-s-1,max(n-1,0),int(n==0)
    return 'F',p+2,-s-2,n,0

out=Counter()
stats=Counter()
def audit(s,t,p):
    row,h,z,j,q=marks(s,t,p)
    r=s-t-j
    assert min(r,z,j,q)>=0
    assert z+j+t-p-q==-h
    cases=[('u',0),('out',0),('blank',0),('j',1),('r',1),('q',2)]
    cases.extend(('main',d) for d in range(2,10))
    cases.append(('center',17))
    for w,d in cases:
        other=w not in ('u','center','main')
        e=int(w=='q')
        delta=int(w in ('out','blank'))
        ranges=[1+(w!='u'),j+1-(w=='j'),z+1-(w=='blank'),
                q+1-e,r+1-(w=='r'),p+1-(w=='center')]
        for eps,gam,eta,x,y,c in product(*(range(n) for n in ranges)):
            m=x+y+c-gam-eta+(0 if w=='u' else d-h+eps)
            if m<0:
                continue
            sn=s+eta-y+delta
            tn=t+gam-x+int(other)-e
            high=(w!='u' and h-eps>=3)-int(d>=3)
            change=score(sn,tn)-score(s,t)
            if not other:
                assert change>=0
            else:
                assert change>=-96
            for m2 in range(m+1):
                gain=100*(high+m2)+change
                out[row,'enumerated']+=1
                if gain>0:
                    continue
                if w=='center':
                    assert gain==0 or (p==1 and h==3 and sn<=0)
                    out[row,'center eliminated']+=1
                    continue
                if c and gain==0:
                    out[row,'square sum']+=1
                    continue
                data=(row,s,t,p,w,d,eps,gam,eta,x,y,c,m,m2,gain)
                if t<=-5:
                    assert not gam and not (other and j>0),data
                if s<=-4:
                    assert not eta,data
                if not p and other:
                    assert gain>=100*m2+140*(1-eps)+40*m+16*(y-delta),data
                    assert m==0 and eps==1 and y<=delta and x+e>=1
                    assert y+int(w=='r')<=1 and x+y+2*e+int(w=='r')<=2
                if p and other:
                    assert row in 'DEF' and h==3 and eps==1 and not m2,data
                # For q unbounded we test the split-list option at q>=5.
                # For a fixed q all two donors may be detached.
                ordinary=c+((y+int(w=='r')) if row not in ('D','E') else 0)
                if q>=5:
                    ordinary+=x+2*e
                if w=='u':
                    assert not m2 and not ordinary and not c,data
                    if not (gam or eta or x or y or m):
                        out[row,'target']+=1
                    else:
                        out[row,'wrong target']+=1
                    continue
                if eps==1 and m2==0:
                    assert ordinary<=1 or (not p and q>=5 and ordinary<=2),data
                    assert m<=d+1 or other,data
                    out[row,'mixed']+=1
                    if w=='main':
                        stats['max m minus d']=max(stats['max m minus d'],m-d)
                        stats['cases at m>=d']+=m>=d
                    continue
                assert w=='main' and not ordinary and m<d,data
                assert not m2 or (m2==1 and eps==1 and d>=3),data
                out[row,'short']+=1

for p in range(5):
    for s in (range(3,11) if not p else range(-10,10)):
        for t in range(-11,s+1):
            audit(s,t,p)
for row in ['no centers']+list('ABCDEF'):
    print(row,sorted((b,n) for (a,b),n in out.items() if row==a))
print('Local patterns',sum(v for (a,b),v in out.items() if b=='enumerated'))
print('Main mixed derivatives',sorted(stats.items()))
