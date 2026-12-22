"""Direct multilinear differentiation of the frame product in (7).
The initial determinant is differentiated in the last coordinate at one
fixed column, and the shifted minors are handled by column replacement.
"""
from math import prod
assert __debug__

def falling(n,j):
    return prod(n-i for i in range(j))

def formula(a,d):
    t=a//2
    q=a-t
    return (-1)**q*falling(t*d,q-1)*falling(q*d,t-1)*(t-q)*(a*d+1)

def determinant(columns):
    # Integer elimination by minors on the original columns.
    x=[list(c) for c in columns]
    sign=1
    last=1
    for i in range(len(x)-1):
        if not x[i][i]:
            j=next((j for j in range(i+1,len(x)) if x[j][i]),None)
            if j is None:return 0
            x[i],x[j]=x[j],x[i]
            sign=-sign
        for j in range(i+1,len(x)):
            for k in range(i+1,len(x)):
                v=x[j][k]*x[i][i]-x[i][k]*x[j][i]
                assert not v%last
                x[j][k]=v//last
        last=x[i][i]
    return sign*x[-1][-1]

def direct(a,d):
    t=a//2
    # A frame with first coordinate sum zero in each group.
    first=[1]*a
    first[t-1]=1-t
    first[-1]=1-(a-t)
    columns=[(first[i],)+tuple(int(i==j)-int(i==a-1) for j in range(1,a-1)) for i in range(a)]
    u=tuple(map(sum,zip(*columns[:t])))
    assert not u[0] and all(first)
    def minor(i,Y):
        return (-1)**i*determinant(Y[:i]+Y[i+1:])
    # Compute only coefficients of square-free products. Replacements in
    # two distinct columns of one minor have zero determinant.
    W={0:1}
    for i in range(a):
        assert minor(i,columns)==1
        z=[minor(i,columns[:j]+[u]+columns[j+1:]) if j!=i else 0 for j in range(a)]
        for _ in range(d):
            U=W.copy()
            for bit,c in W.items():
                for j,m in enumerate(z):
                    if m and not ((bit>>j)&1):
                        r=bit+(1<<j)
                        U[r]=U.get(r,0)+m*c
            W=U
    return sum(minor(i,columns)*W.get((1<<a)-1-(1<<i),0) for i in range(a))

if __name__=='__main__':
    for a in range(5,12,2):
        for d in [1,3,5]:
            r=direct(a,d)
            print('a',a,'d',d,'direct',r,'formula',formula(a,d))
            assert r==formula(a,d)!=0
    weak=[]
    strict=[]
    for a in range(3,301):
        for b in range(max(a,2*a-5),2*a+1):
            r=2*(b-a)+4
            if r-1<=(a-2)*(b-r):weak.append((a,b))
            if r-1<(a-2)*(b-r):strict.append((a,b))
    assert weak==[(5,5)] and not strict
    print('candidates on linear range, weak bound',weak,'strict',strict)
