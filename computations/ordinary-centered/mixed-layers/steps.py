"""Direct mixed differences from eight ordinary multiplicities, with illegal labels zero."""
from front import data,lead,base
from itertools import product
import sys
sys.path.insert(0,str(base/"successive-orders"))
from increments import differences
sys.path.insert(0,str(base/"polarized-quotient"))
from mixed import mixed

assert __debug__

def arrays(a,b,tails):
    vals={}
    for x,y,sgn in ((a,b,1),(a-1,b,-1),(a,b-1,-1),(a-1,b-1,1)):
        if x==y:continue
        for nu,c in differences(x,y,tails):
            dest=vals.setdefault(nu,[0]*len(c))
            for B in range(nu[0],len(c)):dest[B]+=sgn*c[B]
    return vals

def verify(a,b,pmax,table):
    rows=pos=near=wide=early=edge=onsets=first=late=0
    exceptions=[]
    vals=arrays(a,b,[nu for nu in table if sum(nu)<=pmax])
    for nu,y in vals.items():
        p=sum(nu)
        terms=table[nu]
        threshold=2*a+b-1+min((i for i,h in terms),default=0)
        L=3*a+b-3*p
        for B in range(nu[0],len(y)):
            v=y[B]
            assert v>=0,(a,b,nu,B,v)
            rows+=1
            pos+=v>0
            near+=a*b-p-2*B<=a+b
            wide+=B-2*a-b+1>=a*a
            want=bool(terms) and B>=threshold and (p,b-a,B)!=(2,1,threshold+1)
            if (v>0)!=want:exceptions.append((nu,B,v))
            if 2*B+p<=(a-1)*(b-1) and B<=L:
                predicted=lead(a,b,B,terms)-int(B==L and len(nu)==1)
                assert predicted==v,(a,b,nu,B,v,L,predicted)
                early+=B<L
                edge+=B==L
            if B==threshold and terms:
                assert v==sum(u for (i,h),u in terms.items() if i+2*a+b-1==B)
                onsets+=1
            first+=a*b-p-2*B<a
            late+=v>0 and 2*B+p>(a-1)*(b-1)
    if exceptions:
        print("extra strictness exceptions",a,b,exceptions[:6],len(exceptions),flush=True)
        assert a<=11
    return [rows,pos,near,wide,early,edge,onsets,first,late]

def direct():
    count=edge=positive=0
    for a in range(3,9):
        for b,p in product(range(a+1,a+4),(a-1,a)):
            L=3*a+b-3*p
            for nu,terms in data(p).items():
                if len(nu)>4:continue
                for B in range(nu[0],min(L,((a-1)*(b-1)-p)//2)+1):
                    v=mixed(b,a,(B,)+nu)-mixed(a,b,(B,)+nu)
                    w=lead(a,b,B,terms)-int(B==L and len(nu)==1)
                    assert v==w and v>=0,(a,b,B,nu,v,w)
                    count+=1
                    edge+=B==L
                    positive+=v>0
    print("independent at p=a-1 or a",count,"positive",positive,"at correction",edge,flush=True)

if __name__=="__main__":
    table={nu:v for p in range(2,9) for nu,v in data(p).items()}
    sums=[0]*9
    print("(a,b,pmax) total positive near wide exact-before at-correction onsets first-legal positive-past-old-rectangle")
    for box in ((7,8,5),(8,9,6),(9,10,7),(10,11,7),(11,12,7),
                (12,13,8),(10,28,6),(15,22,7),(19,20,6),(22,26,6),
                (13,117,4),(16,160,4),(18,270,4),(28,67,4)):
        info=verify(*box,table)
        sums=[x+y for x,y in zip(sums,info)]
        print(box,*info,flush=True)
    print("totals",*sums,flush=True)
    direct()
