"""Infinite ranges for the residual at the first two sites."""
import sys
sys.path.insert(0,'../three-rectangle')
from endpoints import check,prefix

def profiles():
    for m in range(4,53):
        for i in range(m-2):
            z=m-3-i
            if z>=3:
                yield m,i,z,False
            if z>i and (z-i)%2==1 and m>4:
                yield m,i,z,True

def lists(m,i,z,large_n,V):
    n,j=(V,z) if large_n else (z,V)
    N=n+i+j+3
    assert N==V+m and i<j
    I=list(range(V+1,N+1))+[N+2,j-i]
    J=list(prefix(i)+prefix(z))+[n+i+3,n+j+3,i+2,j+2]
    for value in J.copy():
        if value in I:
            I.remove(value);J.remove(value)
    F=1
    for value in I.copy():
        if value<V-100:
            assert value==j-i and large_n and 1 in J
            J.remove(1)
            F=value
            I.remove(value)
    assert len(I)==len(J)+1
    return tuple(sorted(v-V for v in I)),(1,)+tuple(sorted(J)),(1,)*F

def trial(m,i,z,b):
    I,J,F=lists(m,i,z,b,1000)
    assert (I,J,F)==lists(m,i,z,b,1001)
    n=len(I)
    alpha=sum(I)-sum(J)+len(F)-1
    L=701-m
    assert 12*(n*L+alpha)<=16*n*(L+min(I))
    assert n>=3
    return check(n,alpha,[(1,0,0,I,J,F)],L)
if __name__=='__main__':
    total=fail=0
    for m,i,z,b in profiles():
        ans=trial(m,i,z,b)
        total+=1
        if ans!=True:
            print("failed",m,i,z,b,ans,flush=True)
            fail+=1
        if b==False and z==3:
            print("m",m,"through growing j",total,"failures",fail,flush=True)
    print("total",total,"failures",fail)
    assert not fail
