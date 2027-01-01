"""Check numerical bounds and separation of all feasible parameter assignments.

The proof works at arbitrary size. This finite sweep uses worst-case total
transverse degree and all linear counts allowed by the two elementary bounds.
"""
from collections import Counter,defaultdict
assert __debug__

def check(s,q,l,stats):
    a=s+q-3
    b=a+1
    x=s-q
    B=2*s-2
    p=q*l
    e=p-q
    N=b-1
    assert q-1<=l<=x and 2*l<=s+q and q>=5 and x>=5
    assert B-b==x and B+2*q==2*a+4
    assert 2*B+p<=(b-1)*a+1
    for i in range(a+2,B+1):
        assert B-i+q<=a-1 and B-i+2*q<=i
    n=s-1
    Y=x+n
    D=Y+p
    assert 2*Y+p<=(n-1)*s+1 and D<(q+1)*n
    for r in range(2,n+1):
        rho=(Y+q if r==2 else q if r-1<=l else 0)
        assert D+rho<=n*s-r*(s-q)+r-1
    M=q-1
    assert N>=l+M
    stats['parameter triples']+=1
    slots=defaultdict(set)
    for d in range(l,s-1):
        if 2*d>=N+3:
            t=s+1-d
            R=2*d-s+1
            assert t>=3 and R>q and 2*(t-1)+R==s+1
            assert d+1<=s and s+1+q-4==N
            stats['high d']+=1
            continue
        if 2*d==N:
            assert d>=3 and 2*d>=q
            stats['balanced d']+=1
            continue
        special=2*d>N
        for m in range(int(special),min(q,d-l+2)+1):
            r=max(int(special),m-q+2)
            t=N-d-r
            j=2*d-q+4-3*r
            C=j-1
            beta=2*t+5*r
            assert 0<=r<=m and r<=2 and m-r<=q-2
            assert t>=3 and 2*t>=q
            assert beta==B+q-j and q<=beta<=B
            assert C>=l+2 and q<=j<=s
            assert 2*B+p<=b*C+1 and B+p+q<=(b-1)*C+2
            if not r or (special and r==1):
                assert C>=q+4*r
                stats['direct cap']+=1
            else:
                assert m-r==q-2 and C>=max(4,q)
                assert 2*beta+e-M<=(N-M)*C+1
                assert beta+e+3-2*l<=(N-l-M+1)*C
                # Every possible stage of the recursive Koszul bound.
                for i in range(M,l+M):
                    u=i-M+1
                    size=beta+e-max(M,i-1)
                    assert size+(beta if u==1 else q)<=(N-i)*C+u
                stats['lifted cap']+=1
            assert (r,m-r) not in slots[j]
            slots[j].add((r,m-r))
            stats[f'U5 power {r}']+=1
            stats['exceptional']+=int(special)
    for j,v in slots.items():
        h={r for r,m in v}
        if len(h)>1:
            assert h=={0,2}
            stats['shared marker degrees']+=1

def run():
    stats=Counter()
    for q in range(5,21):
        for x in range(max(5,q-1),66):
            for l in range(q-1,min(x,(x+2*q)//2)+1):
                check(x+q,q,l,stats)
    print(dict(stats))

if __name__=='__main__':run()
