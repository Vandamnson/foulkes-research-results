"""A finite cutoff via the singleton levels of Tail-profile.md."""
from partition_shift import parts,series,add_at,den,scalar,geom,shifted
from full import ordinary
from cluster import G,wedge
from functools import cache


def energy(nu):
    # T >= sum_{L>=1} (N-W_L)_+
    cost=[0]
    for row,width in enumerate(nu):
        for j in range(width):
            cost.append(cost[-1]+row)
    return cost


def cutoff(a,b,nu,I):
    """Checked upper bound on B through which the I-square suffices."""
    assert a>=nu[0] and I>=1
    m=sum(nu)
    floor=(I+1)*(a+1)  # h>I in the allowed region
    for N,T in enumerate(energy(nu)):
        cap=(m+N)//2
        for l,c in [(a,b),(b,a)]:
            for h in range(I+1):
                j=min(cap,l-h)
                if j>=0:  # allowed, i>I
                    floor=min(floor,(I+1)*(l-j-h)+(I+1)*(I+2)//2+(c+1)*h+T)
                if cap+h>l:  # forbidden, i<=I
                    for i in range(I+1):
                        floor=min(floor,i*(l-cap-h)+i*(i+1)//2+(c+1)*h+T)
    return floor-m-1


def finite(l,c,height,limit):
    """Independent binary coefficients of the involuted product in two letters."""
    def mul(x,y):
        out=[0]*(limit+1)
        for j,b in enumerate(y[:limit+1]):
            if b:add_at(out,x,j,b)
        return out

    @cache
    def raw(u,v):
        # r symmetric xy factors, p exterior x, q exterior y, n scalar.
        out=[0]*(limit+1)
        for r in range(min(u,v)+1):
            p=u-r
            q=v-r
            n=l-r-p-q
            if n<0 or p>c or q>c:continue
            x=mul(G(n,c),G(r,c-2))
            y=mul(wedge(c-1,p),wedge(c-1,q))
            add_at(out,mul(x,y),p*(p-1)//2+q*(q-1)//2)
        return out

    # Replace each transverse variable by q times itself.
    # Divide out (1+x)(1+qx)(1+y)(1+qy) after the substitution.
    @cache
    def divided(u,v,stage):
        if not stage:return shifted(raw(u,v),u+v)
        out=divided(u,v,stage-1)[:]
        i,j=(u-1,v) if stage<=2 else (u,v-1)
        if min(i,j)>=0:add_at(out,divided(i,j,stage),(stage-1)%2,-1)
        return out

    def value(nu):
        u=len(nu)
        v=nu.count(2)
        assert nu[0]==2 and v>=1 and u<=height
        t=divided(u,v,4)[:]
        add_at(t,divided(u+1,v-1,4),0,-1)
        add_at(t,t[:],1,-1)
        return t
    return value


def check_placement():
    depth=140
    trans=[series(i,depth,True) for i in range(9)]
    normal=[series(i,depth) for i in range(9)]
    checks=0
    for n in range(2,8):
        for nu in parts(n):
            if nu[0]<2:continue
            v=trans[0](nu,1)
            s=trans[1](nu,0)
            add_at(s,v,n,-1)
            add_at(s,v,n+1)
            assert min(s)>=0
            for r in range(2,9):
                for i in range(r+1):
                    h=r-i
                    if h==i:continue
                    z=trans[i](nu,h)
                    assert z==normal[i](nu,h) and min(z)>=0
                    charge=(r-1)*(n+2*nu[0])
                    alpha=i*(i+1)//2-i*h+h
                    assert charge+(1-i)*n+alpha>=0
                    lhs=shifted(z,charge+(1-i)*n+alpha)
                    rhs=s
                    for j in range(h+3):rhs=geom(rhs,1)
                    assert all(x<=3*(h+1)*y for x,y in zip(lhs,rhs)),(nu,i,h)
                    checks+=1
    print('involution and charge (10) tests',checks,'normalized depth',depth)


def check_cutoff():
    max_m=36
    max_B=72
    Imax=7
    depth=max_B+(Imax+1)*max_m
    tables=[series(i,depth,True) for i in range(Imax+1)]

    @cache
    def term(i,h,nu):
        z=tables[i](nu,h)
        assert min(z)>=0
        return den(z,i)

    print('pair, tails, coefficients, m>a, m>a and positive source, nonzero correction, largest m, largest B')
    totals=[0]*5
    for a,b in [(6,7),(10,12),(12,13),(16,17),(18,23),(24,25),(30,32)]:
        source=finite(a,b,a,max_B+max_m)
        target=finite(b,a,a,max_B+max_m)
        counts=[0]*5
        high_m=high_B=0
        for m in range(a,min(max_m,2*a-4)+1):
            for ones in range(m%2,min(7,2*a-4-m)+1,2):
                nu=(2,)*((m-ones)//2)+(1,)*ones
                if nu[0]!=2:continue
                ranges=[min(max_B,(a*b-m)//2,cutoff(a,b,nu,I)) for I in range(1,Imax+1)]
                high=max(ranges)
                if high<2:continue
                I=1+ranges.index(high)
                top=target(nu)
                bot=source(nu)
                out=[0]*(m+high+1)
                first=[0]*len(out)
                for i in range(I+1):
                    for h in range(I+1):
                        if h==i:continue
                        alpha=i*(i+1)//2-i*h+h
                        for l,c,sign in [(b,a,1),(a,b,-1)]:
                            shift=i*l+h*c+alpha-i*m
                            if shift>=len(out):continue
                            assert len(out)-shift<=depth+1
                            z=term(i,h,nu)
                            assert not any(z[:max(0,-shift)])
                            add_at(out,z,shift,sign*(-1)**(i+h))
                            if i+h==1:add_at(first,z,shift,sign*(-1))
                out=scalar(out)
                first=scalar(first)
                counts[0]+=1
                high_m=max(high_m,m)
                high_B=max(high_B,high)
                for B in range(2,high+1):
                    j=m+B
                    assert top[j]>=bot[j]>=0
                    assert out[j]==top[j]-bot[j],(a,b,nu,B,I,out[j],top[j],bot[j])
                    if a<=10:
                        for l,c,v in [(a,b,bot[j]),(b,a,top[j])]:
                            x=ordinary(l,c,nu)
                            assert x[B]-x[B-1]==v
                    counts[1]+=1
                    counts[2]+=m>a
                    counts[3]+=m>a and bot[j]>0
                    counts[4]+=first[j]!=out[j]
        print((a,b),*counts,high_m,high_B,flush=True)
        totals=[v+w for v,w in zip(totals,counts)]
    print('totals',*totals)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    check_placement()
    check_cutoff()

