"""Measure the gain from high profiles modulo the entire polarization ideal on binary sites."""
from steps import cache,zprod
from matching import separation
from two_donors import profiles,P,Eliminate
from random import Random
from math import prod

@cache
def high_profiles(n,d,j,lo=(1,0)):
    if n==0:return ((),) if not d and not j else ()
    if not 0<=j<=d or n*lo[0]>d:return ()
    return tuple(((m,t),)+rest for m in range(lo[0],d//n+1)
                 for t in range(min(m,j)+1) if (m,t)>=lo
                 for rest in high_profiles(n-1,d-m,j-t,(m,t)))

def row(rng,n,old,new):
    z=[(rng.randrange(P),rng.randrange(P)) for _ in range(n-1)]
    z.append(tuple(-sum(row)%P for row in zip(*z)))
    e=[1]+[0]*n
    for i,(x,y) in enumerate(z):
        for j in range(i+1,0,-1):e[j]=(x*e[j]+y*e[j-1])%P
        e[0]=x*e[0]%P
    @cache
    def atom(i,m,t):
        x,y=z[i]
        return pow(x,m-t,P)*pow(y,t,P)%P
    @cache
    def power(m,t):
        return sum(atom(i,m,t) for i in range(n))%P
    @cache
    def orbit(sequence):
        if not sequence:return 1
        i=len(sequence)-1
        return sum(atom(i,*v)*orbit(sequence[:r]+sequence[r+1:])
                   for r,v in enumerate(sequence) if r==0 or sequence[r-1]!=v)%P
    return ([e[i]*prod(power(*v) for v in alpha)%P for i,alpha in old],
            [orbit(alpha) for alpha in new])

def check(p,N,E,y):
    assert separation(p,N,E)
    n=p+1
    L=p+N+E
    d=L-n
    old=[(i,u) for i in range(min(n,y)+1) for u in profiles(d,y-i)]
    new=[u for u in high_profiles(n,L,y) if u[-1][0]>=N]
    expect=sum(zprod(q,p,(L-i,i) if i else (L,)) for q in range(N,L-p+1)
               for i in range(y+1))
    rng=Random(17*n+23*N+41*E+997*y)
    A=Eliminate()
    B=Eliminate()
    for _ in range(len(old)+expect+6):
        a,b=row(rng,n,old,new)
        A.add(dict(enumerate(a)))
        B.add(dict(enumerate(b+a)))
    gain=len(B.rows)-len(A.rows)
    print(p,N,E,y,len(old),len(new),len(A.rows),len(B.rows),expect,gain,flush=True)
    assert expect==gain>0

if __name__=='__main__':
    print('p N E y donor-cols high-cols rank-donor rank-both prediction gain')
    for p,N,E,top in [(7,6,3,4),(8,6,3,4),(9,7,3,3),(10,8,4,2),
                      (7,9,3,4),(8,7,4,4),(9,8,5,3),(8,10,4,3)]:
        for y in range(2,top+1):check(p,N,E,y)
