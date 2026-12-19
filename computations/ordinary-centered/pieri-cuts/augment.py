"""Find a maximum rank choice or certify the precise obstruction with a single subset."""
from collections import deque
from math import lcm
from example import spaces,rank,kernel,combine,apply,mul

def coords(basis,v):
    # Solve Bx=c*v for some nonzero integer c if v is in the span.
    n=len(basis)
    for h in kernel(basis+[v]):
        if n in h:
            c=-h.pop(n)
            assert combine([(x,basis[i]) for i,x in h.items()]+[(-c,v)])=={}
            return h,c
    return None

def dot(f,x):
    return sum(s*x.get(i,0) for i,s in f.items())

def path(F,edges):
    # Each edge is (block label, row functional, image vector).
    roots=list(kernel(F))
    prev={i:None for i,(_,f,_) in enumerate(edges) if any(dot(f,x) for x in roots)}
    q=deque(prev)
    while q:
        i=q.popleft()
        sol=coords(F,edges[i][2])
        if sol is None:
            p=[]
            while i is not None:
                p.append(i)
                i=prev[i]
            return p[::-1],None
        x,c=sol
        for j,(_,f,_) in enumerate(edges):
            if j not in prev and dot(f,x):
                prev[j]=i
                q.append(j)
    return None,{edges[i][0] for i in prev}

def update(F,edges,p,t):
    return [combine([(1,v)]+[(t*edges[i][1].get(j,0),edges[i][2]) for i in p])
            for j,v in enumerate(F)]

def check(F,edges,label):
    steps=[]
    while True:
        p,J=path(F,edges)
        r=rank(F)
        if p is None:
            # When a group has several rows and outputs, the edges list
            # includes their complete Cartesian product.
            mat=[{i:f[j] for i,(nu,f,u) in enumerate(edges) if nu not in J and j in f}
                 for j in range(len(F))]
            demand=len(F)-rank(mat)
            cap=rank([u for nu,f,u in edges if nu in J])
            assert demand-cap==len(F)-r
            print(label,'path-lengths',steps,'rank',r,'cut',sorted(J),'demand',demand,'supply',cap)
            return steps,r
        steps.append(len(p))
        for t in range(1,r+3):
            H=update(F,edges,p,t)
            if rank(H)>r:
                F=H
                break
        else:raise AssertionError('Expected an augmentation')

def pieri():
    images,groups,Z=spaces()
    total=[u for nu,g in groups for u in g]
    dual=[coords(total,x) for x in images]
    common=lcm(*(d for v,d in dual))
    edges=[]
    j=0
    for nu,g in groups:
        for h in g:
            row={i:v[j]*(common//d) for i,(v,d) in enumerate(dual) if j in v}
            for out in g:
                u,c=coords(Z,apply(mul,out))
                edges.append((nu,row,u))
            j+=1
    assert check([{} for _ in images],edges,'Pieri')[1]==3

if __name__=='__main__':
    e=[{i:1} for i in range(3)]
    A=[(i,e[i],e[i]) for i in (0,1)]+[(2+i,e[(i-1)%3],e[i]) for i in range(3)]
    assert check([e[0],e[1],{}],A,'three-step')==([3],3)
    B=[(i,e[x],e[y]) for i,(x,y) in enumerate(((0,0),(1,0),(2,1),(2,2)))]
    assert check([{}, {}, {}],B,'deficient')[1]==2
    pieri()
