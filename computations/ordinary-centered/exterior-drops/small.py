"""Quasipolynomial and elementary edge checks for exterior differences."""
from strips import groups, comb
assert __debug__


def positive(f,degree):
    for i in range(degree+1):
        for j in range(degree-i+1):
            v=sum((-1)**(i+j-a-b)*comb(i,a)*comb(j,b)*f(a,b)
                  for a in range(i+1) for b in range(j+1))
            assert v>=0,(i,j,v,[f(k,0) for k in range(3)])


def small(j):
    terms=[(i,s,v) for i,row in enumerate(groups(j)) for s,v in row.items()]
    assert max(s for _,s,_ in terms)<40
    assert max(s for i,s,_ in terms if i<j)<20
    # Largest L and largest requested index in a difference at the origin.
    H=[1]+[0]*1200
    for i in range(2,j+1):
        for k in range(i,len(H)):H[k]+=H[k-i]
    def coeff(L,t):
        return sum(v*H[t-i*L-s] for i,s,v in terms if t>=i*L+s)
    C=j*(j-1)//2
    count=0
    for k in range(1,j):
        for r in range(12):
            for u in range(12):
                def interior(a,b):
                    x=20+r+12*a
                    y=20+u+12*b
                    L=x+y
                    return coeff(L,k*L+x)
                positive(interior,j-2)
                count+=1
    for k in range(1,j+1):
        for r in range(12):
            for u in range(0 if k==1 else -19,C+1 if k==j else 20):
                def edge(a,b):
                    L=60+r+12*a
                    return coeff(L,k*L+u)
                bad=k==j and u==C-1 and r%2==1
                # j=3 at h even, j=4 at h odd, so L=h-j odd.
                if k==j and u==C-1:
                    assert all(edge(a,0)==-int(bad) for a in range(j-1))
                if bad:
                    assert all(edge(a,0)==-1 for a in range(j-1))
                else:
                    extra=int(k==j and u in (C-2,C) and r%2==1)
                    if k==j-1 and u in (C-1,C,C+1) and r%2==1:extra=1
                    positive(lambda a,b:edge(a,b)-extra,j-2)
                count+=1
    print("exterior index",j,"residue tests",count)


def initial():
    # Period 420. Check k<=420 and k=421+r+420b through degree 5.
    H=[1]+[0]*3200
    for i in range(2,8):
        for k in range(i,len(H)):H[k]+=H[k-i]
    def f(k):return H[k]-H[k-1] if k else 1
    print("initial values",*(f(k)for k in range(1,25)))
    assert all(f(k)>=int(k>=30) for k in range(2,421))
    for r in range(420):
        positive(lambda a,b:f(421+r+420*a)-1,5)
    for j in range(8,30):
        for k in range(j,len(H)):H[k]+=H[k-j]
        assert all(f(k)>=0 for k in range(2,j+2))
    print("single-prefix initial check passed")


if __name__=="__main__":
    for j in (3,4):small(j)
    initial()
