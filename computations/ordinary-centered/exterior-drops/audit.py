"""Independent checks on the weight quotients, residue boundaries and product test."""
from finite import data
from strips import groups
from layers import diff,hw,G
from cluster import mul
assert __debug__


def closed(h,j):
    # Formula (2), directly through the middle.
    L=h-j
    m=(2*h-1-j)*j//2
    a=[1]+[0]*m
    for v in range(2,j+1):
        for i in range(v,m+1):a[i]+=a[i-v]
    for v in [L]+list(range(2*h-j+1,2*h)):
        for i in range(m,v-1,-1):a[i]-=a[i-v]
    for i in range(m,h-1,-1):a[i]+=a[i-h]
    return a


def quotient():
    tests=terms=0
    for h in (4,6,7,10,22,23,24,37,62,97,134):
        for j,loss,c,f in data(2*h):
            a=closed(h,j)
            assert a==[f[0]]+[f[k]-f[k-1] for k in range(1,c)]
            tests+=1
            terms+=c
    print("quotient versus two Gaussians",tests,terms)
    extra=0
    for h in (201,202,209,220,251,271):
        for j in (2,3,4,5,6,7,12,18,25,27,28,29,30,31,40,70,h-2,h-1):
            a=closed(h,j)
            losses=[(i,t)for i,t in enumerate(a) if t<0]
            if j==2 and h%2:
                expected=[(h-2,-1)]
            elif j in (3,4) and (h-j)%2:
                expected=[(len(a)-2,-1)]
            elif j==h-1:
                expected=[(1,-1)]
            else:
                expected=[]
            assert losses==expected,(h,j,losses,expected)
            extra+=len(a)
    print("extra coefficients at h above 200",extra)


def products():
    count=0
    for h in range(3,18):
        for u in range(2,h):
            for i in range(1,u):
                f=diff(u,2*h-1-u,i)
                t=len(f)-1
                for k in {0,1,2,u,t//2,t-1,t,t+1}:
                    want={t+k-2*j:w for j in range((t+k)//2+1) if
                        (w:=(f[j] if 0<=j<=t else 0)-
                        (f[j-k-1] if 0<=j-k-1<=t else 0))}
                    assert want==hw(mul(f,G(k,1)))
                    count+=1
    print("string tests versus direct tensor products",count)


def signed():
    count=0
    for j in range(3,29):
        L=201-j
        b=[0]*(2*j*j+2*j*L+1)
        b[0]=1
        for v in [L]+list(range(402-j+1,402)):
            for k in range(len(b)-1,v-1,-1):b[k]-=b[k-v]
        for k in range(len(b)-1,200,-1):b[k]+=b[k-201]
        c=[0]*len(b)
        for i,row in enumerate(groups(j)):
            for v,w in row.items():c[i*L+v]+=w
        assert b==c
        count+=1
    print("signed numerator groups",count)


if __name__=="__main__":
    signed()
    products()
    quotient()
