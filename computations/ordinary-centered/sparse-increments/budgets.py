"""Probes of numerical inequalities and an independent two-strip check."""
from random import Random
from math import comb,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'separated-coordinate'))
from strips import capacity,add_strip

def budgets(B,k,s):
    p=lambda t:B**(20*s*t)
    a=p(100)
    u=a//B**110
    H=a//B**3
    q=p(24)
    H0=p(82)
    A=H0//(4*B**90)
    v=4*a//B**7
    assert k<=B and a>=B**2000 and B>=4096
    assert 2*a*B+2*a**2//B**110<a*a
    assert u+64*(80*isqrt(a*B)*p(10)+81*p(10))+1<a//2
    R=a//B**6
    assert (a*B+a-2)//(a-1)<=2*B
    N=a+1-2*B*R-R-1
    assert N>=a//2 and 8*R<=N and 16*H<=N and N>=H+R
    assert H<=a//100 and a//B>4*H+4 and H<=a+1-H
    assert 2*(H-k+1-q-a//(2*B**6))>H//2
    assert H-u>H//2>A
    inc=2*p(88)+2*a//B**7+3*k*a//B**108
    assert inc+2*k*u<=3*a//B**7
    assert 6*(inc+2*k*u)<=H
    assert 3*a//B**7<min(a//(2*B**6),v)
    assert a-3*a//B**7>v+q
    assert H>=3*k*k*(2*v+q)
    assert k*q>210 and 6*k*q>=100
    # Check the sparse record count without logarithms.
    assert 12*(3*a)**8<=a**20

def check_strip(k,rng):
    q=k**3+5
    v=rng.randint(1,4*q)
    g=2*v+q
    i=rng.randrange(k-1)
    gaps=[rng.randint(q,3*g) if rng.randrange(3)==0 else rng.randint(q,g-1)
          for _ in range(k-1)]
    x=[rng.randrange(g)]
    for r in gaps:x.insert(0,x[0]+r)
    b=[max(w+q,x[i]+k*g if l<=i+1 else 0) for l,w in enumerate(x)]
    C=capacity(x,b)
    e=C-q+rng.randint(1,v)
    assert C<e+q<=C+v and e>v
    # Pick any eligible gap, including choices that must move left.
    j=i
    while j and x[j-1]-x[j]<g:j-=1
    assert b[j+1]-x[j]>=g
    y=x.copy()
    y[j]+=2*v
    assert all(t>=w>=u for t,w,u in zip(y,x,y[1:]+[0]))
    assert sum(y)-sum(x)==2*v and capacity(y,b)==C
    z=add_strip(y,b,e-v,q)
    assert sum(z)-sum(x)==e+v
    assert min(z[0],b[1])-z[1]>=q
    return (j!=i,j==0,i-j)

def hilbert(N,R,j):
    assert N>=R+j and 8*R<=N and 16*j<=N
    assert comb(N,j)<=R*comb(N,j-1)
    assert 3**N>2**R*sum(comb(N,i)*2**(N-i) for i in range(j))
    # Compare the bases in the uniform proof, clearing powers of 16.
    assert 3**16*16**16>8*17**16*2**18

if __name__=='__main__':
    print('N R j Hilbert-test-only')
    for data in [(256,32,16),(1000,100,45),(3072,384,192),(8192,1024,512)]:
        hilbert(*data)
        print(*data,True)
    print('B exponent min-k max-k checks')
    for B in (4096,4097,8192,10007,32768):
        for s in (1,2):
            ks=sorted({1,2,3,4,11,51,isqrt(B),B//8,B//3,B//2,B-1,B})
            for k in ks:budgets(B,k,s)
            print(B,2000*s,ks[0],ks[-1],len(ks),flush=True)
    print('k strips walked-left ended-first longest-walk')
    rng=Random(189)
    for k in (2,3,4,6,11,24,52):
        out=list(zip(*(check_strip(k,rng) for _ in range(1500))))
        print(k,len(out[0]),sum(out[0]),sum(out[1]),max(out[2]))
