"""Check the scalar determinant, the path extension and the Koszul weights."""
from itertools import combinations,combinations_with_replacement,permutations
from math import prod

assert __debug__

def vector(r,edges,scale):
    f={(0,)*r:1}
    for i,j in edges:
        g={}
        for p,v in f.items():
            for k,e in [(i,v),(j,-v)]:
                q=p[:k]+(p[k]+1,)+p[k+1:]
                g[q]=g.get(q,0)+e
        f={p:v for p,v in g.items() if v}
    assert all(max(p[1:])<=3 and p[0]<=4 and sum(p)==r+2 for p in f)
    y={}
    for p,v in f.items():
        if not all(p):continue
        q=tuple(j-1 for j in p)
        z=prod(p)*v
        assert z%(scale*2)==0
        y[q]=z//(scale*2)
    deriv={}
    for p,v in y.items():
        for i,j in enumerate(p):
            if not j:continue
            q=p[:i]+(j-1,)+p[i+1:]
            deriv[q]=deriv.get(q,0)+v*j
    assert not any(deriv.values())
    assert all(v%2==0 for k,v in y.items() if max(k)==1)
    return tuple(y.get(tuple(int(k in pair) for k in range(r)),0)//2 for pair in combinations(range(r),2))

def quadratics():
    first=((0,1),)*3+((0,2),(2,3),(2,3))
    second=((0,1),(0,1),(0,2),(0,3),(1,2),(2,3))
    v=vector(4,first,3)
    w=vector(4,second,1)
    assert v==(-2,-2,1,2,-1,0) and w==(1,1,1,-2,1,-2)
    pairs=tuple(combinations(range(4),2))
    rows=[]
    for perm in permutations(range(1,4)):
        p=(0,)+perm
        rows.append([v[pairs.index(tuple(sorted((p[i],p[j]))))] for i,j in pairs])
    rows[-1]=list(w)
    det=sum((-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])*prod(rows[i][p[i]] for i in range(6)) for p in permutations(range(6)))
    assert det==54
    print('first vector',v,'second vector',w,'determinant',det)
    for r in range(5,10):
        path=tuple((i,i+1) for i in range(3,r-1))
        for f,c,output in [(first,3,v),(second,1,w)]:
            expected={e:b*(-1)**(r-4) for e,b in zip(pairs,output)}
            assert vector(r,f+path,c)==tuple(expected.get(e,0) for e in combinations(range(r),2))
    print('path extension checked through 9 sites')

def dot_action():
    shapes=weights=0
    for M in range(2,9):
        D=M+1
        for N in range(1,M+1):
            for h in range(1,N+1):
                for inc in combinations_with_replacement(range(1,M+1),h):
                    d=inc[::-1]
                    if any(x+j>N for j,x in enumerate(d,1)):continue
                    mu=tuple(sum(M-x>i for x in d) for i in range(D))
                    assert mu[0]==h
                    shapes+=1
                    for r in range(1,M+1):
                        for t in range(max(r-(M-N),0),min(r,N)+1):
                            wt=(h-r-t,)+mu[1:]
                            shifted=tuple(z+D-1-i for i,z in enumerate(wt))
                            length=sum(a<b for i,a in enumerate(shifted) for b in shifted[i+1:])
                            assert shifted[0]<=shifted[r]
                            assert len(set(shifted))<D or length!=r-1
                            weights+=1
    print('shapes',shapes,'Koszul summand weights',weights)

if __name__=='__main__':
    quadratics()
    dot_action()
