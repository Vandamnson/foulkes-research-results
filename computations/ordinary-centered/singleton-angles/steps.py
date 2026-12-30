"""Integer checks of the staircase and transfer bounds in Proof.md."""
from collections import Counter
from random import Random

assert __debug__
rng=Random(20261230)
steps=Counter()


def extremes(lo,hi):
    assert lo<=hi
    return sorted({lo,hi,rng.randint(lo,hi)})


def criterion(i,H,r,m,x):
    assert r>=2 and H<r and r<=x<=i
    R=H+r
    # Multiply (7) through by r-1.
    assert (2*R-r-1)*(R+m-2)+2*(R-1)*(x-1)<(i+H)*(r-1)


def step(a,h,Hstar,G,v):
    L=a//32
    c=L//4
    P=L//12
    assert 3<=h<=L//4 and Hstar+G-1<=h-2
    i=a+G-v
    n=a+v
    N=n+1
    H=a+1+Hstar-i
    delta=i-N
    assert H<=h-2-abs(delta) and 8*abs(delta)<L
    assert 2*(P+1)*(c+1)<=(L-P-h-2)*c
    assert (c-P)*(3*L-16-8*P)>16*P*c
    for j in extremes(h,4*L-1):
        for ell in extremes(h-1,min(L-1,j)):
            k=j-ell
            x=j+delta
            assert x>=3 and n+1-j==i-x
            if x<=c:
                assert j+2<=L and i-x>=2
            criterion(i,H,ell+delta,ell,x)
            steps["small"]+=1
    data=[]
    for ell in extremes(L,n):
        for j in extremes(ell,n):
            data.append(("A",ell,j))
    for ell in extremes(h-1,L-1):
        for j in extremes(4*L,n):
            data.append(("B",ell,j))
        for j in extremes(max(h,ell),4*L-1):
            data.append(("C",ell,j))
    for case,ell,j in data:
        p={'A':0,'B':L,'C':8*L}[case]
        k=j-ell
        is_c=int(case=='C')
        ep=ell+p+1-is_c
        assert L+1<=ep<=N
        t=N-ep
        r=i-t
        R=j+delta+1-p+is_c*(i-1)
        if case=='C':
            assert i-2*p>=16*L
            assert i-8*L<R<i-3*L
            choices=extremes(5*L,6*L)
        else:
            if case=='B':
                assert k-2*p>L>=ell
            assert 8*R>7*L and R<=i
            choices=extremes(c+1,5*L//8) if R<=2*L else extremes(5*L//8+1,L)
        for y in choices:
            x=R-y
            assert min(x,y)>c and max(x+P,y)<=i-c
            if case=='C':
                r0=2*i-2*p-t-x
                assert r0==y-k and L<=r0<=6*L<=r<=2*p
                assert i-r0+i-2*p==t+x
            else:
                r0=max(c+1,r-x)
                assert r0<=min(y,r,i-x)
                assert t+x-i+r0>=0
                assert k-2*p==t+x+y-i
            assert i-r0>=max(t,x)
            criterion(i,H,r0,P,y)
            steps[case]+=1
    steps["total"]+=1
    steps["past midpoint"]+=int(n>=i)


for _ in range(4096):
    L=rng.choice((128,129,143,1536,rng.randint(128,10**7)))
    a=32*L+rng.randrange(32)
    h=rng.choice((3,4,L//4,rng.randint(3,L//4)))
    hs=rng.choice((0,h-2,h//2-1,rng.randint(0,h-2)))
    G=min(h-1-hs,hs+1)
    for v in extremes(0,G-1):
        step(a,h,hs,G,v)

for key,value in sorted(steps.items()):
    print(key,value)
