"""Exterior signs, the one-slot equations and the coordinate squares in Proof.md."""
from random import Random

assert __debug__
rng=Random(230591)
def sg(sequence):
    return (-1)**sum(x>y for i,x in enumerate(sequence) for y in sequence[i+1:])
def raw(q, I, omissions):
    # Product of barred factors times the centered exterior forms, before rescaling.
    n=len(omissions)
    omitted={i:j for j,letters in enumerate(omissions) for i in letters}
    assert len(omitted)+len(I)==q
    # On barred factors any one site gives the same normalized contribution.
    basis=[(0,i) for i in I]
    expo=0
    for i in range(q):
        j=omitted.get(i,0)
        expo+=j
        basis.extend((h,i) for h in range(n) if h!=j)
    assert len(set(basis))==len(basis)
    expo+=q*sum((n-1-j)*(q-len(W)) for j,W in enumerate(omissions))
    return sg(basis)*(-1)**expo

def test_signs():
    ratios={}
    count=0
    for q in range(4,11):
        for d in range(min(5,q-2)):
            for r in range(1,q-d-1):
                for _ in range(40):
                    indices=list(range(q))
                    rng.shuffle(indices)
                    I=sorted(indices[:d])
                    W=sorted(indices[d:d+r])
                    rest=indices[d+r:]
                    split=rng.randint(1,len(rest)-1)
                    S,T=sorted(rest[:split]),sorted(rest[split:])
                    V=sorted(set(range(q))-set(W))
                    # Split off W. Hodge signs and move the first active site to the right.
                    lhs=raw(q,I,[W,S,T])
                    rhs=raw(q,sorted(I+W),[S,T])*sg(W+V)*sg(I+W)*(-1)**(r*(q+d+r))
                    ratio=lhs*rhs
                    old=ratios.setdefault((q,d,r),ratio)
                    assert old==ratio,(q,d,r,I,W,S,T,lhs,rhs)
                    count+=1
    print('Labelled three-site/two-site sign comparisons',count,'profiles',len(ratios))

def check_equations():
    for B in range(1,161):
        rows=[]
        for G in (B,B+1):
            for i in range(1,G//2+1):
                row=[1]+[int(i==j)+int(G-i==j) for j in range(1,B)]
                rows.append(row)
        assert len(rows)==B
        mod=1009
        for i in range(B):
            j=next(j for j in range(i,B) if rows[j][i]%mod)
            rows[i],rows[j]=rows[j],rows[i]
            inv=pow(rows[i][i],-1,mod)
            for j in range(i+1,B):
                mul=rows[j][i]*inv%mod
                if mul:
                    rows[j]=[(x-mul*y)%mod for x,y in zip(rows[j],rows[i])]
    print('Full rank of one-marker equations over F_1009 for B=1,...,160')

def laplacian():
    mod=1009
    for j in range(5,70):
        # squares of the coordinate restrictions on the displayed dependence space
        n=j-2
        coords=[[int(i==k) for i in range(n)] for k in range(n)]
        coords.extend([[int(i<2) for i in range(n)], [int(i>=n-2) for i in range(n)]])
        matrix=[[u*u%mod for u in row]+[2*row[0]*row[1]%mod,2*row[-2]*row[-1]%mod]
               for row in coords]
        for i in range(j):
            inv=pow(matrix[i][i],-1,mod)
            for k in range(i+1,j):
                t=matrix[k][i]*inv%mod
                if t:
                    matrix[k]=[(x-t*y)%mod for x,y in zip(matrix[k],matrix[i])]
    print('Coordinate-square independence J=5,...,69')
if __name__=='__main__':
    test_signs()
    check_equations()
    laplacian()
