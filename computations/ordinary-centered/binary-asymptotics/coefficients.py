"""Exact binary coefficient arrays from monomial counts, without a marked-set expansion."""
from functools import cache
from itertools import product,permutations
from math import comb,factorial as fac
from operators import strips,parts,full_weyl,evaluate,Q,chi


def gaussian_table(n,c,m,byte_width):
    # Multiply successively by (1-q^(i+c))/(1-q^i), ascending in i.
    # Quotient through index i*c before subtracting the shifted copy.
    vals=[1]+[0]*(n*c)
    table={}
    for i in range(1,n+1):
        for j in range(i,i*c+1):
            vals[j]+=vals[j-i]
        for j in range(i*c,i+c-1,-1):
            vals[j]-=vals[j-i-c]
        if i>=n-m:
            assert sum(vals)==comb(i+c,i)
            table[i]=int.from_bytes(b''.join(x.to_bytes(byte_width,'little') for x in vals[:i*c+1]),'little')
    return table


def geometric(n,shift):
    # Return binary integer with n consecutive unit digits at spacing shift.
    if n==1:return 1
    x=geometric(n//2,shift)
    x+=x<<((n//2)*shift)
    if n%2:x+=(1<<((n-1)*shift))
    return x


def weyl_table(n,c,tails):
    m=max(map(sum,tails))
    assert m<min(n,c)
    # A bound on the sum of absolute coefficients. See Checks.md.
    bound=(1<<(n+c))*((m+1)*(c+1))**m*fac(m)*4**m
    width=(bound.bit_length()+9)//8
    bits=8*width
    table=gaussian_table(n,c,m,width)

    @cache
    def monomial(l,mu):
        if not mu:return table[l]
        part=sum(mu)
        value=0
        for k in range(1,min(mu[0],l)+1):
            for gamma in product(*(range(v//k+1) for v in mu)):
                j=sum(gamma)
                if j==0:continue
                rest=tuple(sorted((v-k*h for v,h in zip(mu,gamma) if v>k*h),reverse=True))
                value+=j*geometric(c-j+1,bits*k)*monomial(l-k,rest)
        q,rem=divmod(value,part)
        assert not rem
        return q

    @cache
    def schur(nu):
        out=0
        for perm in permutations(range(len(nu))):
            alpha=[v+j-i for i,(v,j) in enumerate(zip(nu,perm))]
            if min(alpha,default=0)<0:continue
            inv=sum(i>j for h,i in enumerate(perm) for j in perm[h+1:])
            out+=(-1)**inv*monomial(n,tuple(sorted(filter(None,alpha),reverse=True)))
        assert out>=0
        return out

    for nu in tails:
        pol=0
        for v,i in strips(nu):
            for u,j in strips(v):
                pol+=(-1)**(i+j)*(schur(u)<<(bits*(m-j)))
        # digit at index m+B equals the coefficient at q^B
        length=n*c-sum(nu)+1+2*m
        mid=1<<(bits-1)
        raw=(pol+int.from_bytes((mid.to_bytes(width,'little'))*length,'little')).to_bytes(length*width,'little')
        vals=[int.from_bytes(raw[h:h+width],'little')-mid for h in range(0,len(raw),width)]
        assert vals==vals[::-1] and max(map(abs,vals))<=bound
        yield nu,vals
    monomial.cache_clear()
    schur.cache_clear()


def comparison(a,b,nu_list,check=False):
    m=max(map(sum,nu_list))
    shapes=corners=interior=0
    for (nu,x),(nu2,y) in zip(weyl_table(b,a,nu_list),weyl_table(a,b,nu_list)):
        assert nu==nu2
        diff=[s-t for s,t in zip(x,y)]
        if check:
            q=Q(2,3)
            assert evaluate(x,q)*q**(-m)==full_weyl(b,a,nu,q)
            assert evaluate(y,q)*q**(-m)==full_weyl(a,b,nu,q)
        if nu[0]==1:assert not any(diff)
        for B in range(nu[0],(a*b-sum(nu))//2+1):
            coef=diff[m+B]-diff[m+B-1]
            assert coef>=0,(a,b,nu,B,coef)
            shapes+=1
            if a*3<2*B and nu[0]>=2:
                interior+=1
                if not coef:corners+=1
        yield nu,diff,shapes,corners,interior


def sample():
    count=shapes=zero=deep=0
    for a,b,m in [(6,7,5),(7,10,5),(8,9,6),(9,13,6),(12,14,6),(15,21,6)]:
        for nu,vals,sh,z,d in comparison(a,b,[t for j in range(1,m+1) for t in parts(j)],a<=8):
            count+=1
        shapes+=sh
        zero+=z
        deep+=d
    print("tail comparisons",count,"individual dominant shapes",shapes)
    print("noncolumn differences at B>3a/2",deep,"zeros",zero)


def center():
    # Ratio to the Gaussian shape prediction using the exact mass and leading variance.
    # Report (ratio squared)/(2*pi), as a rational truncated at 6 decimal places.
    print("a b tail center_gap center_positive scaled_squared_ratio")
    for a in (12,24,48,80):
        for b in (a+1,3*a//2):
            tails=[(2,),(3,2),(2,2,1,1),(4,1,1),(3,2,1),(5,1)]
            for nu,diff,*_ in comparison(a,b,tails):
                h=(len(diff)-1)//2
                k=diff[h]-diff[h-1]
                gap=(len(diff)-1)%2
                variance=Q(a*b*(a+b+1),12)
                ratio=Q(4*k*k,((gap+1)*sum(diff))**2)*variance**3
                z=int(10**6*ratio)
                print(a,b,''.join(map(str,nu)),gap,k>0,'%d.%06d'%divmod(z,10**6),flush=True)


if __name__=='__main__':
    if not __debug__:raise RuntimeError("enable assertions")
    sample()
    center()

