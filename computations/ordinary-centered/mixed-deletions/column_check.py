"""Column after a third row. Exact homogeneous characters and a numerical
comparison of the full count saddle with its pure-product approximation."""
from math import comb,exp,expm1,log,prod
from pathlib import Path
from itertools import product
import sys
base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base/'growing-height'),str(base/'binary-asymptotics')]
from choice import lin

def mult(n,f,m,k,p):
    # Homogeneous three-letter sites. Extract a column in all other letters.
    # Pack nonnegative U-polynomials. Bound digits by unrestricted total mass.
    rmax=k+p
    umax=m+p+1
    Nh=comb(f+2,2)
    Ne=comb(f+1,2)
    assert 2*p<=Ne and p<=n
    bits=(comb(Nh+n-1,n)*comb(Ne,p)).bit_length()+1
    digit=(1<<bits)-1
    mask=(1<<(bits*(umax+1)))-1

    def dp(d,c,elementary):
        mat=[[0]*(rmax+1) for _ in range(c+1)]
        mat[0][0]=1
        steps=range(c,0,-1) if elementary else range(1,c+1)
        for r in range(min(d,rmax)+1):
            for u in range(d-r+1):
                for s in steps:
                    old,new=mat[s-1],mat[s]
                    for i in range(r,rmax+1):
                        if old[i-r]:
                            new[i]=(new[i]+(old[i-r]<<(bits*u)))&mask
        return mat

    H=dp(f,n,False)
    E=dp(f-1,p,True)
    val=0
    for j in range(p+1):
        h=p-j
        weights=[sum(E[j][t]*H[n-j][r-t] for t in range(r+1))
                 for r in range(k+h+1)]
        for i in range(h+1):
            for l in range(h-i+1):
                for d,e,g in product((0,1),repeat=3):
                    a=m+i-d+g
                    b=k+l-e-g
                    if min(a,b)>=0:
                        val+=(-1)**(h+d+e+g)*((weights[b]>>(a*bits))&digit)
    return val

def moments(a,p,theta):
    # First and second derivatives of the log in log variables, excluding Z^p.
    t,b,c=theta
    G=A=B=V=I=J=D=E=F=0.
    pol=[[0.]*6 for j in range(p+1)]
    pol[0][0]=1.
    for j in range(a+1):
        for i in range(a-j+1):
            w=1./expm1(t+b*i+c*j)
            var=w*(1+w)
            G+=w
            A+=i*w
            B+=j*w
            V+=var
            I+=i*var
            J+=j*var
            D+=i*i*var
            E+=i*j*var
            F+=j*j*var
            if i+j==a:continue
            u=exp(-b*i-c*j)
            for l in range(p,0,-1):
                r,x,y,xx,xy,yy=pol[l-1]
                q=pol[l]
                q[0]+=u*r
                q[1]+=u*(x+i*r)
                q[2]+=u*(y+j*r)
                q[3]+=u*(xx+2*i*x+i*i*r)
                q[4]+=u*(xy+i*y+j*x+i*j*r)
                q[5]+=u*(yy+2*j*y+j*j*r)
    r,x,y,xx,xy,yy=pol[p]
    x/=r
    y/=r
    return (G+p,A+x,B+y),[[V,I,J],[I,D+xx/r-x*x,E+xy/r-x*y],[J,E+xy/r-x*y,F+yy/r-y*y]]

def fit(a,m,k,p,include):
    end=(a+(3-(0 if include else p))/a,m+1,k)
    theta=(1/a,1.4/m**.5,log(1+m**.5/(1.35*k)))
    for _ in range(70):
        act,h= moments(a,p if include else 0,theta)
        err=[u-v for u,v in zip(act,end)]
        if max(abs(x/y) for x,y in zip(err,end))<2.e-11:return theta
        dt=lin(h,err)
        scale=min([1.]+[-.55*x/y for x,y in zip(theta,dt) if y<0])
        theta=tuple(x+scale*y for x,y in zip(theta,dt))
    raise AssertionError((a,m,k,p,err))

def check():
    from coefficients import weyl_table
    t=0
    for n,f in [(7,8),(8,7),(10,10)]:
        for k,p in [(2,1),(2,3),(3,2)]:
            shape=(k,)+(1,)*p
            (_,table),=weyl_table(n,f,[shape])
            for m in (k,n+1,(n*f-k-p)//2):
                i=m+k+p
                assert mult(n,f,m,k,p)==table[i]-table[i-1]
                t+=1
    print(t,'independent binary weight checks')

if __name__=='__main__':
    check()
    print('a m k p base site degree pure_count_error full_count_error old_z full_z')
    for a,m,k,p in [(12,25,4,2),(16,42,5,4),(24,60,7,5),(32,86,8,6)]:
        b=mult(a,a,m,k,p)
        x=mult(a+1,a,m,k,p)-b
        y=mult(a,a+1,m,k,p)-b
        assert x>=y>=0 and b>0
        raw=fit(a,m,k,p,False)
        full=fit(a,m,k,p,True)
        goal=a+3/a
        r=moments(a,p,raw)[0][0]-goal
        s=moments(a,p,full)[0][0]-goal
        assert abs(r-p*(1-1/a))<1.e-8 and abs(s)<1.e-8
        print(a,m,k,p,b,x,y,'%.6f %.6f %.6f %.6f'%
              (r,abs(s),exp(-raw[0]),exp(-full[0])),flush=True)

