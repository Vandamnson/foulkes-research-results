"""Certificates for j fixed in the difference of adjacent exterior powers."""
import sys
sys.path.insert(0,"../hook-coefficients")
from narrow import Counter,comb,roots,addpoly,value

def groups(j):
    # h=L+j, multiply (1-q^L)(1+q^(L+j)) by product of j-1 other factors.
    A=[Counter({0:1})]+[Counter() for _ in range(2*j)]
    for k,r,e in [(1,0,-1),(1,j,1)]+[(2,2*j-a,-1) for a in range(1,j)]:
        for i in range(2*j,k-1,-1):
            A[i].update({s+r:e*v for s,v in A[i-k].items()})
    return A

def cert(j,H):
    L=H-j
    p,e,q=roots(list(range(1,j+1)))
    d=j-2
    A=groups(j)
    bmax=max(max(row) for row in A)
    upper=[0]*(bmax+1)
    for i in range(1,bmax+1):upper[i]=max(upper[i-1],abs(value(p,-i)))
    a=[1]+[0]*bmax
    for t in range(2,j+1):
        for i in range(t,len(a)):a[i]+=a[i-t]
    for i in range(1,len(a)):a[i]=max(a[i],a[i-1])
    coeffs=[]
    for row in A:
        moment=[sum(v*(-s)**k for s,v in row.items()) for k in range(d+1)]
        coeffs.append([sum(moment[l-k]*comb(l,k)*p[l] for l in range(k,d+1))
                   for k in range(d+1)])
    def edge(k):
        return (k*L+(k*(j-1)//2 if k>=2 else 0),k)
    for k in range(1,j):
        u=edge(k)
        v=edge(k+1)
        out=[[0]*(d+1) for _ in range(d+1)]
        error=0
        for i,row in enumerate(A):
            low=u[0]-i*L
            high=v[0]-i*L
            if i>k:
                for s,w in row.items():
                    if s<=high and w<0:error+=q*(-w)*a[high-s]
                continue
            addpoly(out,coeffs[i],(2*low,2*(k-i)),(2*high,2*(k+1-i)))
            for s,w in row.items():
                if s>low:error+=abs(w)*upper[s-low]
            end=(2*max(0,high-min(row)),2*(k+1-i))
            addpoly(out,[-sum(map(abs,row.values()))*t for t in e],end,end)
        addpoly(out,[-error],(0,0),(0,0))
        if min(map(min,out))<0:
            return False,k,[(u,v)for u,row in enumerate(out) for v,t in enumerate(row) if t<0][:5]
    return True

if __name__=="__main__":
    for j in range(5,29):
        assert cert(j,201) is True, j
    print('exterior indices 5 to 28, strips',sum(j-1 for j in range(5,29)))
