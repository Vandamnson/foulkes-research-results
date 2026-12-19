"""Independent finite checks of the binary sums and the actual increments."""
from collections import Counter
from itertools import combinations_with_replacement,permutations


def multisets(cap,lo,sites,total,weight):
    # Multiplication by the geometric series of every positive atom.
    by=[{} for _ in range(sites+1)]
    by[0][0,0]=1
    for v in range(lo,cap+1):
        for t in range(min(v,weight)+1):
            for s in range(1,sites+1):
                row=by[s]
                for (d,w),h in by[s-1].items():
                    if d+v<=total and w+t<=weight:
                        k=d+v,w+t
                        row[k]=row.get(k,0)+h
    return by


def pleth(rows,j,c,d,a):
    # Alternate in all three coordinates, padding by the zero atom.
    lam=(j*c-d,d-a,a)
    assert lam[0]>=lam[1]>=lam[2]
    value=0
    for p in permutations(range(3)):
        r,s,t=(x+y-i for i,(x,y) in enumerate(zip(lam,p)))
        if min(r,s,t)<0:
            continue
        sign=(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        value+=sign*sum(row.get((s+t,t),0) for row in rows[:j+1])
    assert value>=0
    return value


def check(a,c,n,L):
    i=a+1
    Q=[q for q in range(2,a+1,2) if 2*q>=a and 4*q<=3*a]
    dmax=i+max(Q)+n*a
    assert 2*dmax-a<=a*c and a-1-n>=max(Q) and c>=2
    high=multisets(a,c+1,n+L,(n+L)*a,a)
    low=multisets(a,1,i,dmax,a)
    enlarged=multisets(i,1,a,dmax,a)
    x=Counter()
    y=Counter()
    degrees=set()
    for q in Q:
        for (degree,t),num in high[n].items():
            d=degree+i+q
            degrees.add(d)
            if a-q<=t<=a:
                x[d]+=num
    for l,table in enumerate(high):
        for (degree,t),num in table.items():
            y[degree+i-l]+=num*((t==a)-(t==a-(i-l)-1))
    assert sum(x.values())==sum(sum(h for (d,t),h in high[n].items() if a-q<=t<=a) for q in Q)
    assert sum(y[d] for d in degrees)<=sum(sum(h for (d,t),h in row.items() if t==a) for row in high)
    nonempty=0
    for d in degrees:
        diagonal=pleth(low,a,a,d,a)
        cap=pleth(enlarged,a,i,d,a)-diagonal
        sites=pleth(low,i,a,d,a)-diagonal
        assert 0<=x[d]<=cap and 0<=y[d]<=sites
        nonempty+=int(x[d]>0 and y[d]>0)
    print("a c n L",a,c,n,L,"degrees",len(degrees),"both positive",nonempty,
          "total X",sum(x.values()),"total Y on D",sum(y[d] for d in degrees))


def aggregate(a,c,end):
    # Forget total degree. Count colors with the same second weight together.
    from math import comb
    g=[[0]*(a+1) for _ in range(end+1)]
    g[0][0]=1
    for t in range(a+1):
        colors=a-max(t-1,c)
        factor=[comb(colors+r-1,r) for r in range(end+1)]
        for j in range(end,0,-1):
            for r in range(1,j+1):
                for w in range(r*t,a+1):
                    g[j][w]+=factor[r]*g[j-r][w-r*t]
    return g


def moments(a,c,end):
    g=aggregate(a,c,end)
    checks=margins=0
    for s in range(1,end+1):
        for w,f in enumerate(g[s]):
            count=moment=0
            for r in range(1,s+1):
                for t in range(w//r+1):
                    num=(a-max(t-1,c))*g[s-r][w-r*t]
                    count+=num
                    moment+=t*num
            assert count==s*f and moment==w*f
            checks+=1
        if (s-1)*(c+1)>=2*a and s<end and 4*end<=a and 2*end<=a-c:
            assert all(x<=y for x,y in zip(g[s-1],g[s-1][1:]))
            assert s*sum(g[s])<=16*(a+s)*g[s][a]
            assert s*s*g[s+1][a]<=40*a*a*g[s][a]
            margins+=1
    print("binary moments",a,c,end,checks,"growth tests",margins)
    if a<=10:
        atoms=[(v,t) for v in range(c+1,a+1) for t in range(v+1)]
        for s,row in enumerate(g):
            brute=Counter(sum(t for _,t in z) for z in combinations_with_replacement(atoms,s))
            assert row==[brute[w] for w in range(a+1)]
        print("direct enumeration through",end,"sites matched")


if __name__=="__main__":
    for params in ((12,5,1,2),(16,7,2,3),(20,7,2,2),(24,9,3,3)):
        check(*params)
    for params in ((8,3,4),(10,5,4),(60,20,15),(100,27,24),(144,52,36)):
        moments(*params)
