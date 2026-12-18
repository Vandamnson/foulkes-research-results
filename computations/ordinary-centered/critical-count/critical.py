"""Exact finite mixed critical ratios by packed cycle recursion on the slice."""
from math import comb,pi
from fractions import Fraction
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'free-deficits'))
from slice import shifts,coefficient
from mixed import mixed
assert __debug__


def rows(n,f,m,deficit):
    # Two positive coordinates after setting the first to one. The second
    # transverse coordinate is packed into fields of size F.
    w=m+1
    modes=sum(comb(f+j+2,2) for j in range(deficit+1))
    F=(n*comb(n+modes-1,n)).bit_length()+2
    field=(1<<F)-1
    mask=(1<<((w+1)*F))-1
    table=[[[0]*(w+1) for _ in range(deficit+1)]]
    table[0][0][0]=1
    for k in range(1,n+1):
        cur=[[0]*(w+1) for _ in range(deficit+1)]
        for h in range(1,k+1):
            for j in range(deficit//h+1):
                # Multiply by the width f+j triangle with step h.
                for e in range(deficit-h*j+1):
                    src=table[k-h][e]
                    dst=cur[e+h*j]
                    power=[0]*(w+1)
                    for i in range(min(f+j,w//h),-1,-1):
                        # As i decreases, the allowed second exponent grows.
                        if i==min(f+j,w//h):
                            for t in range(min(w//h,f+j-i)+1):
                                for x,v in enumerate(src):
                                    power[x]+=v<<(h*t*F)&mask
                        elif f+j-i<=w//h:
                            shift=h*(f+j-i)*F
                            for x,v in enumerate(src):
                                power[x]+=v<<shift&mask
                        for x in range(w+1-h*i):
                            dst[x+h*i]+=power[x]
        for v in cur:
            for x,z in enumerate(v):
                v[x],rem=divmod(z,k)
                assert rem==0 and v[x]<=mask
        table.append(cur)
    out=[]
    for part in range(m+1):
        value=0
        for t,c in shifts(2,int(deficit>0),True):
            i,j=part+t[0],part+t[1]
            e=deficit+t[2] if deficit else 0
            if min(i,j,e)>=0:
                value+=c*(table[n][e][i]>>(F*j)&field)
        out.append(value)
    return out


def main():
    independent=other=0
    for n,d in ((4,2),(5,2),(6,3),(6,4)):
        for e in (0,2):
            limit=min(7,(n*d+e)//3)
            g=rows(n,d,limit,e)
            for j,z in enumerate(g):
                y=(e,) if e else ()
                assert z==coefficient((j,j),y,d,n)
                independent+=1
                if n*d+e<=20:
                    assert z==mixed(n,d,1,(n*d+e-2*j,j,j),y)
                    other+=1
    print('Independent Euler checks',independent,'mixed recursion checks',other)
    print('a  m   digits S  digits T   T/S     2*zeta(2)^2*T/(a^2*S)')
    zeta2=pi**2/6
    zeta3=1.202056903159594
    for a in (6,8,10,12,16,20,24,30):
        center=round(zeta3*(a/zeta2)**1.5)
        s=rows(a,a-1,center,0)
        t=rows(a+1,a-2,center,2)
        assert all(0<=v<=z for v,z in zip(s,t))
        assert s[center]>0
        q=float(Fraction(t[center],s[center]))
        print('%2d %3d   %5d     %5d   %9.4f        %.7f'%(
              a,center,len(str(s[center])),len(str(t[center])),q,2*zeta2**2*q/a**2),flush=True)


if __name__=='__main__':
    main()

