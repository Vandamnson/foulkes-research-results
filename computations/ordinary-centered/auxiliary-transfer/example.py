"""Exact ordinary multiplicities for (14) from the mixed character identity.

Specialize X=(1,q) and use either one or two deficit variables. Evaluate
positive coefficient polynomials at q=2**bits, chosen above a bound on
all counts. Weyl differences and the contraction factor are applied only
to the unpacked counts.
"""
from collections import Counter
from functools import cache
from math import comb

def calculate(n,f,c,B,s):
    # n sites of degree f, two rows above c, s rows reduced from c to zero.
    assert c%2==0 and n>=s+2 and c<=f and s in (1,2)
    d=f-c
    m=c+(s==2)
    colors=[(i,j) for i in range(c+1) for j in range(m+1 if s==2 else 1)]
    count=sum(d+i+j+1 for i,j in colors)
    # Uniform over all intermediate multisets, including smaller sizes.
    limit_sites=c+(m if s==2 else 0)
    bits=comb(limit_sites+count,limit_sites).bit_length()
    mask=(1<<bits)-1

    @cache
    def weight(t,r):
        # q-binomial [t+r choose r] using the last possible exponent.
        if not t or not r:
            return 1
        return weight(t-1,r)+(weight(t,r-1)<<(bits*t))

    data={(0,0,0):1}
    for i,j in colors[1:]:
        new=data.copy()
        for (sites,x,y),value in data.items():
            limit=min(n-sites,(c-x)//i if i else n,(m-y)//j if j else n)
            for r in range(1,limit+1):
                key=sites+r,x+r*i,y+r*j
                new[key]=new.get(key,0)+weight(d+i+j,r)*value
        data=new

    # Multiply (1-q) for X and optionally (1-y0/y1), reversing the equal deficit parts for Y.
    shifts=Counter({(0,0,0):1})
    def factor(dx,du,dv):
        for (h,x,y),v in list(shifts.items()):
            shifts[h+dx,x+du,y+dv]-=v
    factor(1,0,0)
    if s==2:
        factor(0,1,-1)
    for h in (0,1):
        factor(h,1,0)
        if s==2:
            factor(h,0,1)
    required=Counter((c-x,(c if s==2 else 0)-y) for h,x,y in shifts)
    # Empty deficit cells have far higher occupancy. Use the ordinary
    # Gaussian binomial recurrence (1-q**(d+r))/(1-q**r) for them.
    row=[1]+[0]*B
    result=0
    for r in range(n+1):
        if r:
            for h in range(B,d+r-1,-1):
                row[h]-=row[h-d-r]
            for h in range(r,B+1):
                row[h]+=row[h-r]
        if n-r>limit_sites:
            continue
        for x,y in required:
            packed=data.get((n-r,x,y),0)
            if not packed:
                continue
            use=[(B-h,v) for (h,u,w),v in shifts.items()
                 if v and (c-u,(c if s==2 else 0)-w)==(x,y)]
            while packed and use:
                coeff=packed&mask
                result+=coeff*sum(v*row[h] for h,v in use if h>=0)
                packed>>=bits
                use=[(h-1,v) for h,v in use if h>0]
    assert result>=0
    weight.cache_clear()
    return result

def small():
    # Independent multiset enumeration at small ranks and c=2.
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"marked-interpolation"))
    from multiplicities import original
    total=0
    for a in (4,5,6):
        c=2
        for B in range(0,7):
            tail=(c+B,)+(c,)*(a-3)
            if a*(a+1)-sum(tail)<c+B:
                continue
            for s,n,f in [(1,a,a+1),(2,a+1,a)]:
                want=original(n,f,tail)
                result=calculate(n,f,c,B,s)
                assert result==want,(a,B,s,want,result)
                total+=1
    print(total,"independent multiplicity checks",flush=True)

def family(r):
    a=8*r*r
    c=6
    q=a-4*r-c
    B=a*q//2+4*r
    d=a-c-3
    k=d-1
    assert (B+1<k*d-k*(k-1)//2 and 1<d-k+1 and a-1>3 and
            k*d-k*(k-1)//2-B-1==(4*r-11)*a//2-4*r+34)
    assert q%2==0 and 4*B>a*a and q+c+4*r<=a+1
    assert len({s*(a-s) for s in range(1,r+2)})==r+1
    assert a*(a+1)-6*(a-2)-B>6+B
    return a,c,B

def main():
    small()
    for r in range(3,1001):
        family(r)
    print("998 family parameter checks")
    for r in (3,4):
        a,c,B=family(r)
        print("a b lambda1 lambda2 c repeats",a,a+1,a*(a+1)-c*(a-2)-B,c+B,c,a-3,flush=True)
        S=calculate(a,a+1,c,B,1)
        T=calculate(a+1,a,c,B,2)
        assert r+1<=S<T
        print(f"S {S}\nT {T}\nT-S {T-S}",flush=True)
    print("All checks passed.")

if __name__=="__main__":
    main()
