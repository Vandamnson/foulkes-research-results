"""Stress the reserved lower block across sizes and divisibility positions."""
from random import Random
from math import isqrt
assert __debug__


def allocate(a,b,top,tail,K):
    r=len(top)
    v=tail[0] if tail else 0
    E=sum(tail)+r*v
    g=[x-y for x,y in zip(top,top[1:]+[v])]
    j=max(range(3,r+1),key=lambda t:g[t-1])
    u=j*((K*a+j-1)//j)
    k=b//u
    ns=[u]*(k-1)+[b-(k-1)*u]
    assert sum(ns)==b and min(ns)>=K*a and max(ns)<=(2*K+1)*a
    left=g.copy()
    total=[0]*r
    for i,n in enumerate(ns):
        last=i==k-1
        h=left.copy() if last else [j*((n*t)//(b*j)) for t in g]
        h[j-1]=0
        target=n*a-sum(l*t for l,t in enumerate(h,1))-int(last)*E
        assert target%j==0
        h[j-1]=target//j
        err=j*(b*h[j-1]-n*g[j-1])-(n-int(last)*b)*E
        assert abs(err)<=r*r*j*k*b
        assert min(h)>=0 and 2*r*h[j-1]*b>=top[2]*n
        rows=[sum(h[t:])+v*int(last) for t in range(r)]
        label=rows+(tail if last else [])
        assert label==sorted(label,reverse=True)
        assert sum(label)==a*n and 2*r*rows[2]*b>=top[2]*n
        total=[x+y for x,y in zip(total,rows)]
        left=[x-y for x,y in zip(left,h)]
    assert total==top and not any(left)
    return k,j


def run():
    gen=Random(74812)
    cases=pieces=tied=full=dense=reserved=0
    positions=set()
    for r in range(3,11):
        for a in (550,1350,2590,5190):
            for t in range(26):
                K=72+4*r
                b=gen.randrange(2*K*a+1,a*a)
                c=a//3
                tail=[c]*(a-r)
                if t%5==0: tail=[]
                if t%5==1: tail=[isqrt(a**3)]+tail[1:]
                if t%5==2: tail=sorted([gen.randrange(1,2*c+1) for _ in tail],reverse=True)
                if t%5==3: tail=[gen.randrange(c,2*c+1)]*gen.randrange(1,a-r)
                v=tail[0] if tail else 0
                A=a*b-sum(tail)
                j=gen.randint(3,r)
                small=[v]* (r-j)
                if t%2 and small:
                    small=sorted([gen.randint(v,isqrt(a**3)) for _ in small],reverse=True)
                H=A-sum(small)
                top=[H//j+int(i<H%j) for i in range(j)]+small
                assert min(top)>=v and top==sorted(top,reverse=True)
                assert sum(top+tail)==a*b
                k,jj=allocate(a,b,top,tail,K)
                pieces+=k
                cases+=1
                positions.add(jj)
                tied+=int(bool(tail) and v==top[-1])
                full+=int(len(tail)==a-r)
                dense+=int(sum(tail)>=a*a//4)
                reserved+=int(bool(tail) and jj<r)
    print('Reserved allocations:',cases,'pieces:',pieces,'positions:',sorted(positions))
    print('Full height:',full,'large tail area:',dense,'ties at cut:',tied)
    print('Nonempty lower block and divisibility before final row:',reserved)


if __name__=='__main__':
    run()

