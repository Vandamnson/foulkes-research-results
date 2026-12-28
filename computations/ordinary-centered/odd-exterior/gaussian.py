"""Independent coefficient checks using ordinary Gaussian products."""
from math import comb
from functools import cache

@cache
def G(n,m):
    if min(n,m)<0:return ()
    a=[1]+[0]*(n*m)
    for i in range(1,min(n,m)+1):
        # Reverse numerator first, then series division.
        for j in range(n*m,max(n,m)+i-1,-1):a[j]-=a[j-max(n,m)-i]
        for j in range(i,n*m+1):a[j]+=a[j-i]
    assert sum(a)==comb(n+m,n) and a==a[::-1]
    return tuple(a)

def mul(A,B):
    if not A or not B:return ()
    size=(sum(A)*max(B)).bit_length()//8+1
    def pack(f):
        return int.from_bytes(b''.join(i.to_bytes(size,'little') for i in f),'little')
    v=(pack(A)*pack(B)).to_bytes((len(A)+len(B)-1)*size,'little')
    return tuple(int.from_bytes(v[i:i+size],'little') for i in range(0,len(v),size))

def diff(A,B):
    assert len(A)>=len(B)
    if not B:return A
    r=(len(A)-len(B))//2
    assert 2*r==len(A)-len(B)
    C=list(A)
    for i,w in enumerate(B):C[i+r]-=w
    return C

def test(f):
    assert f==f[::-1] and f[0]>=0
    assert all(f[i]>=f[i-1] for i in range(1,(len(f)+1)//2))

def weights(L):
    count=0
    for j in sorted({8,9,15,31,(L-1)//2,(L-3)//2}):
        Z=diff(G(j,L-j),G(j-1,L-j+1))
        assert min(Z)>=0
        for n in (2,3,4):
            for p in (L+1,L+2,31*(L+1)//20-n):
                test(mul(Z,G(n,p)))
                count+=1
    G.cache_clear()
    return count

def twists(L):
    count=0
    for x in (2,4,6,9,13):
        y=L-x
        if y-x<3:continue
        for t in (2,3,4):
            s=t+2
            test(diff(mul(G(s+x,y),G(s,x+t)),mul(G(s+y,x),G(s,y+t))))
            count+=1
    G.cache_clear()
    return count

if __name__=='__main__':
    print("small-index products",sum(map(weights,(259,261,289))))
    print("positive twists",sum(map(twists,(13,15,37,259,265))))
