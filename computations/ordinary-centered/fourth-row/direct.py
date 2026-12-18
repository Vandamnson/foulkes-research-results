"""Ordinary four-letter weight counts and alternating sums, using exact integers."""
from examples import centered
from coefficients import atoms,steps
from math import comb

def compute(n,c,b,vlist):
    # Remove the initial coordinate by homogenization. Pack all site
    # counts through n into binary fields exceeding every weight count.
    limits=(b+2,b+1,max(vlist))
    dx,dy,dz=(x+1 for x in limits)
    a=[0]*(dx*dy*dz)
    width=comb(comb(c+3,3)+n-1,n).bit_length()
    mask=(1<<((n+1)*width))-1
    a[0]=mask//((1<<width)-1)
    for x,y,z in atoms(limits,c):
        delta=(x*dy+y)*dz+z
        if delta==0:continue
        for i in range(x,dx):
            for j in range(y,dy):
                h=(i*dy+j)*dz
                for r in range(h+z,h+dz):
                    a[r]+=(a[r-delta]<<width)&mask
    vals=[]
    for v in vlist:
        ans=0
        for d,sign in steps(4):
            i,j,k=b+d[1],b+d[2],v+d[3]
            assert 0<=i<dx and 0<=j<dy and 0<=k<dz
            ans+=sign*(a[(i*dy+j)*dz+k]>>(n*width))
        vals.append(ans)
    return vals,width

if __name__=='__main__':
    print('a b lambda S T T-S D-Z field widths')
    for a,values in [(21,(10,14,16,18,20)),(25,(12,14,16))]:
        b=a+1
        source,h=compute(a,b,b,values)
        target,g=compute(b,a,b,values)
        for v,S,T in zip(values,source,target):
            mu=(b,b,v)
            assert S==centered(a,mu)>0
            bound=centered(b,mu)-S-centered(a,(b,v))
            assert T-S>=bound
            print(a,b,(a*b-sum(mu),)+mu,S,T,T-S,bound,h,g,flush=True)
