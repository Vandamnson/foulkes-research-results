"""Uniform multiplicity inequalities with two bounded hook parameters."""
import sys
sys.path.insert(0,"../hook-coefficients")
from narrow import roots, addpoly, value, subset_counts
from math import comb,lcm
from functools import lru_cache

@lru_cache(None)
def prepare(I,b):
    p,e,q=roots(b)
    return p,e,q,subset_counts(I)

def lists(mode,u,b,side):
    S=u+b
    if mode==0:
        I=[i for i in range(side,S+1) if i!=b+side]
        J=list(range(1,b+1))+list(range(1,u+1-side))
    else:
        I=[i for i in range(1,S+1) if i!=b+side]
        J=list(range(1,b+side))+list(range(1,u+1-side))
    return I,J

def ray(mode,u,b,L0):
    # mode 0 has v=L and r=b. Mode 1 has r=L and v=b.
    S=u+b
    n=S-mode
    degree=n-2
    alpha=b*(u-1) if mode==0 else u*b
    rows=[]
    for side in range(2):
        I,J=lists(mode,u,b,side)
        cnt1=len(I)
        assert cnt1==len(J)
        shift=alpha-sum(I)+sum(J)
        assert n-cnt1==side*(1-mode)
        assert shift==side*(1-u+mode*b)
        p,e,q,counts=prepare(tuple(I),tuple(J))
        m=len(p)-1
        for i,row in enumerate(counts):
            slope=2*i+n-cnt1
            start=shift+2*min(row)
            if slope>n:
                assert slope*L0+start>n*L0+alpha
                continue
            end=alpha if slope==n else 0
            cap=(end-shift)//2-min(row)
            if cap<0:gap=0
            else:
                # Upper bound the coefficients on the short section before a strip.
                vals=[1]+[0]*cap
                for a in J:
                    for j in range(a,len(vals)):vals[j]+=vals[j-a]
                gap=sum(c*vals[(end-shift)//2-s] for s,c in row.items()
                          if s<=(end-shift)//2)
            if slope==n:
                rows.append((slope,0,0,None,None,1,0,gap,0))
                continue
            moments=[sum(c*(-s)**j for s,c in row.items()) for j in range(m+1)]
            shifted=[sum(moments[h-j]*comb(h,j)*p[h]
                     for h in range(j,m+1))*(-1)**(i+side) for j in range(m+1)]
            shifted.extend([0]*(degree-m))
            epart=[-v*comb(cnt1,i) for v in e]+[0]*(degree-m)
            penalty=[0]
            for h in range(1,1+max(0,shift//2+max(row))):
                penalty.append(max(penalty[-1],abs(value(p,-h))))
            bonus=sum(c*penalty[max(0,shift//2+s)] for s,c in row.items())
            rows.append((slope,shift,start,shifted,epart,q,bonus,gap,shift+2*max(row)))
    common=lcm(*(r[5] for r in rows))
    step=1+mode
    for j in range(2,n,step):
        lo=(j*L0,j)
        hi=((j+step)*L0+(alpha if j+step==n else 0),j+step)
        out=[[0]*(degree+1) for _ in range(degree+1)]
        cost=0
        for slope,shift,start,p,e,q,bonus,gap,cut in rows:
            if slope>j:
                assert hi[0]<=slope*L0+(alpha if slope==n else 0)
                if hi[0]>=slope*L0+start:cost+=common*gap
                continue
            left=(lo[0]-slope*L0-shift,lo[1]-slope)
            right=(hi[0]-slope*L0-shift,hi[1]-slope)
            upper=(hi[0]-slope*L0-start,hi[1]-slope)
            assert upper[0]>=0
            factor=common//q
            addpoly(out,[v*factor for v in p],left,right)
            addpoly(out,[v*factor for v in e],upper,upper)
            if (j-slope)*L0<cut:cost+=bonus*factor
        addpoly(out,[-cost]+[0]*degree,(0,0),(0,0))
        bad=[(a,b1) for a,row in enumerate(out) for b1,val in enumerate(row) if val<0]
        if bad:return j,bad[:4]
    return True

if __name__=="__main__":
 for S in range(4,31):
    c=0
    for mode in (0,1):
        for u in range(1,S-1):
            b=S-u
            if mode and (S%2==0 or b-u<3):continue
            if (mode,u,b) in ((0,2,2),(1,1,4)):continue
            r=ray(mode,u,b,501-S)
            assert r==True,(mode,u,b,r)
            c+=1
    print("S",S,c)
