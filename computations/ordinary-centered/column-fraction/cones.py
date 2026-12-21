"""Newton coefficients on the unbounded strips for Y=1, L=0."""
from collections import Counter
from functools import cache
from math import comb, lcm
from rows import coefficients
assert __debug__


def differences(values):
    out=[]
    while values:
        out.append(values[0])
        values=[y-x for x,y in zip(values,values[1:])]
    return out


def grid(p,d,K):
    for j in range(K):
        yield [j]
    for j in range(K,K+p):
        yield [j+i*p for i in range(d+1)]


def test(tau,K=64):
    e=sum(tau)
    D=2*e+1
    mu=e*e+2*e+2*sum(comb(t,2) for t in tau)
    period=lcm(*range(1,e+2))
    assert e in (2,3) and K>=64 and mu<=21
    @cache
    def row(a):
        h=a-2
        start=1+comb(a-e,2)+sum(comb(t,2) for t in tau)
        top=D*a-mu
        assert a*(a+1)-h-e-2*start==top
        s,t=(coefficients(n,f,h,tau) for n,f in ((a,a+1),(a+1,a)))
        assert len(s)==len(t)==start+top//2+1
        return start,[v-u for u,v in zip(s,t)]

    finite=bad=0
    for a in range(2+len(tau),3*K+mu+1):
        start,vals=row(a)
        for m in range(1+tau[0],len(vals)):
            finite+=1
            assert vals[m]>=0
            if a>=6:
                assert (vals[m]>0)==(m>start),(a,m,vals[m],start)
            if (vals[m]>0)!=(m>start):
                bad+=1
    def gap(i,u,v):
        a=u+v if i<e else 2*u+v+mu
        J=i*a+u
        start,values=row(a)
        m=start+J
        assert a>=K and tau[0]<m<len(values)
        ans=values[m]
        assert (ans>0)==(J>0) and ans>=0
        return ans

    signs=Counter()
    tiles=0
    for i in range(e+1):
        for us in grid(period,D,K):
            for vs in grid(period,D,K):
                if len(us)==len(vs)==1:
                    continue
                tiles+=1
                # Sample one extra point in each free direction as a control.
                values=[differences([gap(i,u,v) for v in vs]) for u in us]
                for j,col in enumerate(zip(*values)):
                    for r,x in enumerate(differences(list(col))):
                        assert x>=0,(tau,i,us,vs,r,j,x)
                        if r+j>D-2:
                            assert x==0
                        if r<D and j<D:
                            signs[x>0]+=1
    print("tau",tau,"period",period,"finite",finite,
          "strictness exceptions below six",bad,"tiles",tiles,
          "positive",signs[True],"zero",signs[False],flush=True)
    row.cache_clear()
    return finite,tiles,signs[True],signs[False]


if __name__=="__main__":
    print("Totals",tuple(map(sum,zip(*(test(t) for t in
        [(2,),(1,1),(3,),(2,1),(1,1,1)])))))
