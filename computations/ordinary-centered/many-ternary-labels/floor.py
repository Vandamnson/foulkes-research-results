"""Fixed lower bound part of the selection. Enumerate relaxed changes of
receiver and marks in each row of the proof. A surviving noncenter hit is
required to meet the simultaneous coefficient conditions.
"""
from collections import Counter
from itertools import product

totals=Counter()

def choices(t,s,p):
    n=s-t
    if t>=-1:
        return 1,p+3,t+3,0,0
    if s>=-1:
        return 2,p+2,0,-t-2,0
    if p>=2:
        return 3,p+1,0,n,-s-1
    if s==-2:
        return 4,3,int(n==0),max(0,n-1),1
    return 5,3,0,n,-s-2

def correction(t,s):
    return min(0,t+2)+min(0,s+1)

def verify(B,t,s,p):
    row,h,r,j,z=choices(t,s,p)
    n=s-t-j
    assert min(r,j,z,n)>=0
    assert t-p-r+j+z==-h
    assert -1-s-z+n+r+p==h-1
    # Donors before the divergent centers.
    assert -1-s-z<=int(row==5)
    if n:
        assert -1-s-z+n<=1
    if r:
        assert -1-s-z+n+r<=2
    if row==5:
        assert z>=1 and -1-s-z==1
    # w=u is assigned d=h and eps=0 in the unified formula for m.
    for w in ('u','main','center','external','single','marked1','two','blank'):
        if ((w=='two' and r==0) or (w=='marked1' and j==0)
              or (w=='single' and n==0) or (w=='blank' and z==0)):
            continue
        ranges=(r+1-(w=='two'),n+1-(w=='single'),
                z+1-(w=='blank'),j+1-(w=='marked1'),
                p+1-(w=='center'),1+(w!='u'))
        for x,y,eta,gamma,pc,eps in product(*(range(i) for i in ranges)):
            tn=t+gamma-x+int(w not in ('u','main','center','two'))
            sn=s+eta-y+int(w in ('external','blank'))
            assert -B<=tn<=sn
            if w=='center':
                totals[row,'center floor']+=1
                continue
            adj=correction(tn,sn)-correction(t,s)
            ds=range(2,10) if w=='main' else (dict(u=h,external=0,single=1,
                                                 marked1=1,two=2,blank=0)[w],)
            for d in ds:
                m=x+y+pc-gamma-eta+d-h+eps
                if m<0:
                    continue
                gain=m+h-eps-max(2,d)+adj
                totals[row,'feasible']+=1
                assert gain>=0
                if gain>0:
                    continue
                if w in ('u','main'):
                    assert pc==0 and x+y<=1
                    if x or y:
                        assert row==4 or (row==2 and s==-1)
                    if w=='main':
                        assert m<d
                    # All missed twos raise H_o except for the possible
                    # lost receiver. Test both sides of the allowed limit.
                    for mtwo in range(min(m,3)+1):
                        rise=mtwo+(0 if w=='u' else (h-eps>=3)-(d>=3))
                        if rise>0:
                            continue
                        if w=='u':
                            assert mtwo==0
                        else:
                            assert mtwo<=eps and (mtwo==0 or d>=3)
                    totals[row,'internal tie']+=1
                else:
                    assert tn>=t
                    if tn==t:
                        assert row==4 and pc==0 and m==0 and eps==1
                        assert w=='two' and r==1 and eta==gamma==0
                        totals[row,'remaining auxiliary']+=1

for B in (4,5,8):
    for p in range(1,6):
        for t in range(-B,4):
            for s in range(t,6):
                verify(B,t,s,p)
for key,val in sorted(totals.items()):
    print('row',*key,val)
print('All surviving local changes meet the required conditions.')
