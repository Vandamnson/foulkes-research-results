"""Full donor and high profiles in the binary positive orbit quotient."""
from collections import Counter
from itertools import combinations
from math import comb
from detect import independent,high_profiles,Eliminate,P
from steps import delta,zprod

def check(p,y):
    n=p+1
    L=3*p-1
    N=p+2
    r=p-2
    assert y in (r,r+1)
    basis=sorted(high_profiles(n,L,y),key=lambda a:a[::-1])
    index={a:i for i,a in enumerate(basis)}
    A=Eliminate()
    for b in (0,1):
        for mon in high_profiles(n,L-1,y-b):
            row=Counter()
            for i,(d,k) in enumerate(mon):
                v=tuple(sorted(mon[:i]+mon[i+1:]+((d+1,k+b),)))
                row[index[v]]+=1
            A.add(row)
    mus=[(L,)]+[(L-i,i) for i in range(1,y+1)]
    quotient=len(basis)-len(A.rows)
    assert quotient==sum(delta(n,mu) for mu in mus)
    # Coefficients with a singleton reduce by the zero coordinate
    # sums to coefficients supported at fewer sites.
    for s in range(min(y,n)+1):
        for coeff in independent(n,L-n,y-s):
            if any(d==1 for d,b in coeff):continue
            row=Counter()
            for subset in combinations(range(n),s):
                a=tuple(sorted((u+1,v+int(i in subset))
                               for i,(u,v) in enumerate(coeff)))
                row[index[a]]+=1
            A.add(row)
    D=len(A.rows)
    for i,alpha in enumerate(basis):
        if alpha[-1][0]>N:A.add({i:1})
    upper=len(A.rows)-D
    assert upper==sum(zprod(q,p,mu) for mu in mus for q in range(N+1,L-p+1))
    # x^N times the obstruction, or x^(N-1)y times it.
    row=Counter()
    for h in range(r+1):
        mon=((1,0),)*(h+1)+((1,1),)*(r-h)+((r,h),(N,y-r))
        row[index[mon]]+=(-1)**(r-h)*comb(r,h)
    witness=int(A.add(row))
    for i,alpha in enumerate(basis):
        if alpha[-1][0]==N:A.add({i:1})
    gain=len(A.rows)-D-upper
    target=sum(zprod(N,p,mu) for mu in mus)
    assert witness==1 and gain==target
    print(p,y,len(basis),quotient,D+quotient-len(basis),upper,target,gain,witness,flush=True)

if __name__=='__main__':
    print('prime',P)
    print('p y ambient centered ideal higher expected-at-N gain-at-N witness')
    for p in (6,7):
        for y in (p-2,p-1):check(p,y)
