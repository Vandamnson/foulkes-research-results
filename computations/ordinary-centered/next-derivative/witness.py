"""Evaluate the missing highest vector over the integers and test each binary transfer."""
from math import prod

def bracket(a,b):
    return a[0]*b[1]-a[1]*b[0]

def pieces(z):
    return [sum(u[0]*prod(bracket(w,v) for j,w in enumerate(z) if j not in (i,k))
                for k,u in enumerate(z) if k!=i and u[0]!=0)
            for i,v in enumerate(z)]

def transfer(r,j):
    # y exponent j shared between two positions. Transfer one donor letter.
    cols=[u for u in range(r+1) if 0<=j-u<r]
    rows=[u for u in range(r) if 0<=j-u<=r]
    assert len(cols)==len(rows)
    # In these orders the transfer is triangular (upper or lower).
    assert rows==cols or rows==[u-1 for u in cols]
    return prod(r-u if u==v else u for u,v in zip(cols,rows))

if __name__=='__main__':
    print('p r value number-of-transfer-weights')
    for p in range(6,41):
        r=p-2
        z=[(1,0)]+[(0,1)]*(r-1)+[(1,1),(-2,-r)]
        assert all(sum(row)==0 for row in zip(*z))
        parts=pieces(z)
        assert parts==[(-1)**(r-1)*(r+2)]+[0]*(r-1)+[(-1)**(r-1)*(r-4),2**(r-1)*(2-2*r)]
        assert sum(parts)==2*(r-1)*((-1)**(r-1)-2**(r-1))!=0
        assert all(transfer(r,j)>0 for j in range(2*r))
        print(p,r,sum(parts),2*r)
