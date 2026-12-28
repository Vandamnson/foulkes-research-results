"""Verify the remaining scalar expression and both expansions in a small box."""
from gaussian import G, mul, diff, test

def U(k):
    return (1,)*k

def C(a,b,p):
    x,y=a-p,b-p
    return trim(diff(mul(G(b,x),G(p,y-1)),mul(G(a,y),G(p,x-1))))

def add(A,B):
    if not B:return A
    if len(B)>len(A):return add(B,A)
    return diff(A,[-x for x in B])

def trim(g):
    i=next((i for i,u in enumerate(g) if u),len(g))
    return tuple(g[i:len(g)-i])

def check(x,d,p):
    y=x+d
    a,b=x+p,y+p
    L=x+y
    N=L+p
    S=diff(G(x+1,y-1),G(y+1,x-1))
    assert min(S)>=0
    R=add(C(a,b,p),mul(U(p-2),mul(G(p-1,L+2),S)))
    g=diff(mul(U(N),mul(G(p-2,L+2),S)),C(a,b,p-1))
    assert trim(R)==trim(g)
    test(g)
    H=G(p-2,L+2)
    # Clear [a][b] from the bracket expression in (4).
    assert trim(mul(mul(U(a),U(b)),C(a,b,p-1)))==trim(mul(mul(U(N+1),U(L+2)),mul(H,S)))

if __name__=='__main__':
    count=0
    for p in range(6,18):
        for l in range(3,p//2+1):
            m=p-l
            assert trim(mul(U(m),U(l-1)))==trim(add(U(p-2),mul(U(m-1),U(l-2))))
        for x in range(3,16):
            for d in range(3,18,2):
                check(x,d,p)
                count+=1
        G.cache_clear()
    print("two expansions and nonnegative signs",count)
