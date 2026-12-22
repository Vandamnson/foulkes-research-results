"""Check position accounting and both skew fillings in Proposition 3."""
from collections import Counter
assert __debug__

def parts(n,k):
    if n==0:
        yield ()
    for i in range(min(k,n),1,-1):
        for rem in parts(n-i,i):yield (i,)+rem

def tableau(upper,lower,out,inn,ones,twos):
    assert len(upper)==out[0]-inn[0] and len(lower)==out[1]-inn[1]
    assert all(row==sorted(row) for row in (upper,lower))
    for i in range(max(inn),min(out)):
        assert upper[i-inn[0]]<lower[i-inn[1]]
    n=m=0
    for v in upper[::-1]+lower[::-1]:
        n+=v==1
        m+=v==2
        assert n>=m
    assert n==ones and m==twos

def check(p,b):
    c=sum(p)
    assert b%2==0 and b>=c+8 and 7+2*len(p)<=b
    m=Counter(p)
    blanks=b-len(p)
    groups=[]
    for h in sorted(m):
        if h<3:continue
        while m[h]>=2:
            m[h]-=2
            blanks-=2*h-2
            groups.append((2*h,)*4)
    while m[2]>=4:
        m[2]-=4
        blanks-=4
        groups.append((8,)*4)
    if m[2]>=2:
        m[2]-=2
        blanks-=4
        groups.append((6,6,6,4))
    h=list(m.elements())
    u=len(h)
    C=sum(h)
    B=blanks+u
    assert len(set(h))==u and B%2==0 and B-C>=6 and blanks>=0
    R=B-3*u-u%2
    assert R>=4 and R%2==0
    six=int(R%4==2)
    four=(R-6*six)//4
    assert four>=0 and 4*four+6*six+4*(u//2)+3*(u%2)==blanks
    if u:
        v=max(0,C+3*u-B)
        tableau([1]*(3*u),[1]*(C-v)+[2]*v,(B,C),(B-3*u,0),C+3*u-v,v)
        assert max(h)+3<=C+3*u-v
    groups.append((B,B,B,C))
    assert tuple(map(sum,zip(*groups)))==(b,b,b,c)

if __name__=='__main__':
    tableau([1]*2,[1]*4+[2]*2,(6,6),(4,0),6,2)
    # The last row of (6,6,6,4)/(6,4) adds four more twos below the first four ones.
    total=0
    for c in range(2,43):
        for p in parts(c,c):
            for extra in (0,2,10):
                check(p,c+8+c%2+extra)
            total+=1
        if c in (10,20,30,40,42):
            print('through',c,'partitions without ones',total,'position counts',3*total)
