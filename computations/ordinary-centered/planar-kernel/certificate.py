"""Finite certificate for the planar triangle argument.

Variables are divided-power u_mu divided by prod(1-mu_i), i.e. v_mu.
We insert only homogeneous necessary equations.  A rank of #mu - 2
over a prime field certifies at least the same rank over Q.  Every row
is checked against the known p_b column and the all-ones relation.
No external libraries or input files are used.  Run with python3.
"""
from math import comb,prod
from functools import lru_cache
P=1000003

def parts(n,lo=2):
    if n==0:yield ()
    for k in range(lo,n+1):
        for y in parts(n-k,k):yield (k,)+y

def add(v,w,a=1):
    for j,x in w.items():
        y=(v.get(j,0)+a*x)%P
        if y:v[j]=y
        else:v.pop(j,None)

class System:
    def __init__(self,b):
        self.b=b
        self.basis=sorted(parts(b),key=lambda x:(len(x),x))
        self.ind={m:i for i,m in enumerate(self.basis)}
        self.piv={}
        assert self.basis[0]==(b,)
    def reduce(self,r):
        # pivots descending
        while r:
            i=max(r)
            if i not in self.piv:return
            a=r.pop(i)
            add(r,self.piv[i],a)
    def insert(self,r):
        assert not r.get(0,0) and sum(r.values())%P==0
        self.reduce(r)
        if not r:return False
        i=max(r)
        a=-pow(r.pop(i),-1,P)
        self.piv[i]={j:v*a%P for j,v in r.items()}
        return True
    def differences(self):
        """All distinct disjoint split pairs with at least three other parts."""
        for m in self.basis:
            if len(m)<7:continue
            choices=set()
            for i in range(len(m)-3):
                if i and m[i]==m[i-1]:continue
                for j in range(i+1,len(m)-2):
                    if j>i+1 and m[j]==m[j-1]:continue
                    for k in range(j+1,len(m)-1):
                        if k>j+1 and m[k]==m[k-1]:continue
                        for l in range(k+1,len(m)):
                            if l>k+1 and m[l]==m[l-1]:continue
                            p,q,r,s=m[i],m[j],m[k],m[l]
                            rho=m[:i]+m[i+1:j]+m[j+1:k]+m[k+1:l]+m[l+1:]
                            for x,y,z,t in ((p,q,r,s),(p,r,q,s),(p,s,q,r)):
                                v,w=sorted(((x,y),(z,t)))
                                if (v,w) in choices:continue
                                choices.add((v,w))
                                row={self.ind[m]:1}
                                for u,c in (((x+y,z,t),-1),((x,y,z+t),-1),((x+y,z+t),1)):
                                    a=self.ind[tuple(sorted(u+rho))]
                                    row[a]=row.get(a,0)+c
                                self.insert(row)

def comp(d,n,lo=0):
    if n==0:
        if d==0:yield ()
        return
    if n==1:
        if d>=lo:yield (d,)
        return
    for v in range(lo,d-(n-1)*lo+1):
        for w in comp(d-v,n-1,lo):yield (v,)+w

def triangle_rows(sys,s,extra):
    # graphs with 4 repeated (0,1) and extra edges, origin a distinct label
    edges=((0,1),)*4+tuple(extra)
    assert len(edges)==s+1
    b=sys.b
    n=b-len(edges)
    def orient(edges):
        # Degree vector and ordinary coefficients of the product of differences.
        deg=[0]*s
        m={(0,)*s:1}
        for p,q in edges:
            deg[p]+=1;deg[q]+=1
            r={}
            for e,c in m.items():
                for i,z in [(p,1),(q,-1)]:
                    t=e[:i]+(e[i]+1,)+e[i+1:]
                    r[t]=r.get(t,0)+z*c
            m=r
        return tuple(deg), m
    def transformed(r):
        # r=-1 deletes the distinguished root.  The other possible deletions
        # exchange r with the root and expand the remaining triangles.
        m={():1}
        for p,q in edges:
            choices=[((p,q),1)] if r<0 else ([((p,q),-1)] if r in [p,q] else [((p,q),1),((p,r),-1),((r,q),-1)])
            m={g+(x,):w*c for g,w in m.items() for x,c in choices}
        rows={}
        for g,c in m.items():
            deg,poly=orient(g)
            if deg not in rows: rows[deg]={}
            add(rows[deg],poly,c)
        return rows
    phases=[transformed(r) for r in (-1,0,1)]
    @lru_cache(None)
    def coeff(r,e):
        # Divided coefficient of the graph differential operator at index e.
        row={}
        for deg,poly in phases[r+1].items():
            u=prod(a+t for a,t in zip(e,deg))
            if not u:continue
            for t,c in poly.items():
                h=tuple(a+d for a,d in zip(e,t))
                if 1 in h:continue
                m=tuple(sorted(x for x in h if x))
                i=sys.ind[m]
                w=c*u*prod(1-x for x in m)
                row[i]=(row.get(i,0)+w)%P
        return {i:w for i,w in row.items() if w}
    # Every vertex absent from original edges needs >=2 leaves
    deg=orient(edges)[0]
    active=[i for i in range(2,s) if deg[i]]
    assert active==list(range(2,2+len(active)))
    @lru_cache(None)
    def expand(tau):
        if not tau:return [((),1)]
        return [((j,)+h,z*comb(tau[0],j)) for h,z in expand(tau[1:]) for j in range(tau[0]+1)]
    @lru_cache(None)
    def part(r,tau,j):
        # Replace the argument r by minus the sum, expanding the tail indices.
        row={}
        for h,w in expand(tau):
            z=n-sum(h)-j
            if z<0:continue
            e=((z,j) if r==0 else (j,z))+h
            add(row,coeff(r,e),w*(-1)**z)
        return row
    numactive=len(active)
    for f in range(2*(s-numactive-2),n+1):
        for m in range(f+1):
            for h in comp(m,numactive):
                for t in parts(f-m):
                    if len(t)!=s-numactive-2:continue
                    tau=h+t
                    for i in range(n-f+1):
                        q=(i,n-f-i)+tau
                        row=coeff(-1,q).copy()
                        for r in (0,1):
                            for j in range(q[1-r]+1):
                                add(row,part(r,tau,j),comb(q[1-r],j))
                        yield q,row


def graph(sys,edges):
    # All b vertices, distinguished root 0, edges shifted labels 1,...,b-1
    b=sys.b
    row={}
    for r in range(b):
        terms={((0,)*b,(0,)*b):1}
        for x,y in edges:
            z={}
            for u,v in ((x,y),(y,0),(0,x)):
                if r in (u,v):continue
                for (m,d),w in terms.items():
                    h=tuple(t+(j in (u,v)) for j,t in enumerate(d))
                    for j,c in ((u,1),(v,-1)):
                        i=m[:j]+(m[j]+1,)+m[j+1:],h
                        z[i]=z.get(i,0)+w*c
            terms={i:w for i,w in z.items() if w}
        for (m,d),w in terms.items():
            if 1 in m:continue
            z=prod(d[:r]+d[r+1:])
            if not z:continue
            i=sys.ind[tuple(sorted(x for x in m if x))]
            row[i]=row.get(i,0)+z*w*prod(1-j for j in m)
    return {i:v%P for i,v in row.items() if v%P}


# Small graphs, encoded by the sorted endpoint labels of their edges.
SMALL={
    6: ('45 13 45 34 34 25','14 14 23 13 25 25'),
    8: ('27 27 15 36 14 16 27 12',
        '17 56 46 67 35 25 27 56',
        '16 25 57 14 13 17 15 12',
        '35 13 45 26 14 46 57 36',
        '34 67 23 56 14 16 36 15')
}

# Each pattern supplements four copies of the pair (0,1).
PATTERNS=[(), ((0,1),), ((0,2),),
          ((0,1),(0,1)), ((0,1),(0,2)),
          ((0,1),(0,1),(0,2)), ((0,2),(1,3)),
          ((2,3),(2,3)), ((2,3),(2,4),(3,4))]

def certify(b):
    system=System(b)
    target=len(system.basis)-2
    if b<=8:
        for code in SMALL.get(b,()):
            edges=[tuple(map(int,edge)) for edge in code.split()]
            assert len(edges)==b
            system.insert(graph(system,edges))
    else:
        system.differences()
        for extra in PATTERNS:
            for q,row in triangle_rows(system,3+len(extra),extra):
                system.insert(row)
                if len(system.piv)==target:break
            if len(system.piv)==target:break
    print('b =',b,'columns =',target+2,'rank =',len(system.piv),flush=True)
    assert len(system.piv)==target

if __name__=='__main__':
    assert all(P%d for d in range(2,1002))
    for b in range(4,30,2):certify(b)
