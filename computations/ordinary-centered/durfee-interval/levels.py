"""Direct exterior weights for three choices and the first symmetric correction."""
from itertools import combinations
from math import comb
assert __debug__


def verify(m):
    H=comb(m+1,2)+3
    F=comb(m+1,3)
    assert sum(j*(j+1)//2 for j in range(m))==F
    A=F+2*m
    B=F+m+2
    assert H**2>=2*A+B+H-3
    # Expand the exterior alphabet. At fixed total degree the second
    # exponent determines the first. Iterate in descending exterior degree.
    table=[[0]*(3*m+1) for i in range(4)]
    table[0][0]=1
    for j in range(m+1):
        for size in (3,2,1):
            for x in range(2*m+1):
                table[size][x+j]+=table[size-1][x]
    w=table[3]
    assert sum(w)==comb(m+1,3)
    if m<=30:
        counts=[0]*(3*m+1)
        for C in combinations(range(m+1),3):
            counts[sum(C)]+=1
        assert counts==w
    value=w[m+1]-w[m]
    assert value==sum((m-2-3*j)%2==0 for j in range((m-2)//3+1))
    for r in (1,2,m//2,m-2,m+5):
        a=H+r-1
        assert a*(a+1)>=2*(A+r)+B+H-3
        gain=sum(w[m+1-i] for i in range(min(m+1,r)+1))
        gain-=sum(w[m-i] for i in range(min(m,r)+1))
        assert gain==sum(min(r,m-2-3*j)//2+1-
                         ((min(r,m-2-3*j)%2==0) and ((m-2-3*j)%2==1))
                         for j in range((m-2)//3+1))
        if r==m-2:
            full=gain
            assert gain==sum((m-2-3*j)//2+1 for j in range((m-2)//3+1))
    if m in (8,12,24,50,100,160):
        print("m H rows2,3 common gap_at_r=m-2",m,H,(A,B),value,full)


if __name__=="__main__":
    for m in range(8,161):
        verify(m)
    print("checked m=8..160 inclusive, five gap evaluations per m")
