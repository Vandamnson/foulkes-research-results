"""Direct binary matrices. A nonzero minor modulo a prime certifies rational rank."""
from collections import Counter
from math import factorial, comb
from four import pair

P=1000000007


def derivative(a,d):
    return 0 if d>a else factorial(d)*comb(a,d)


def column(n,m,k,j,form):
    # Differentiate X^(m-j)Y^j and X^(n-s)Y^s directly in the contraction.
    v=Counter()
    for s,h in form.items():
        for i in range(k+1):
            a=derivative(m-j,k-i)*derivative(j,i)
            b=derivative(n-s,i)*derivative(s,k-i)
            if a*b:
                row=j+s-k
                assert 0<=row<=m+n-2*k
                v[row]+=(-1)**i*comb(k,i)*h*a*b
    return {r:t%P for r,t in v.items() if t%P}


def full(n,m,k,form):
    pivots={}
    for j in range(m+1):
        v=column(n,m,k,j,form)
        while v:
            r=min(v)
            if r not in pivots:
                z=pow(v[r],-1,P)
                pivots[r]={u:(w*z)%P for u,w in v.items()}
                break
            z=v[r]
            for u,w in pivots[r].items():
                t=(v.get(u,0)-z*w)%P
                if t:
                    v[u]=t
                else:
                    v.pop(u,None)
        if not v:
            return False
    return True


def test(n,m,k):
    s=4 if (n,m,k) in ((11,13,4),(11,14,4)) else n//2
    if m<n and k>=6:
        forms=[{i:pow(i+7,17+h,P) for i in range(n+1)} for h in range(4)]
    else:
        forms=[{0:1,n:1,s:z} for z in (3,7,11,19)]
    assert any(full(n,m,k,F) for F in forms),(n,m,k)


if __name__=='__main__':
    total=Counter()
    for k in [2,4]:
        for n in range(2*k+1,25):
            for m in range(k,4*n+2*k):
                test(n,m,k)
                total[k]+=1
    for k in [6,8,10,12]:
        for n in (40*k,40*k+1):
            for m in [k,2*k-2,2*k-1,n,n+k-1,n+k,n+2*k-2,2*n+k]:
                test(n,m,k)
                total[k]+=1
    print('direct full column ranks by order',dict(total))
    for d in [2,3]:
        indices=[r for r in range(4) if d-r in range(4)]
        middle=[pair(4,11,5,1,r,d-r) for r in indices]
        alternate=[pair(4,11,4,1,r,d-r) for r in indices]
        print('n = 11, m =',11+d,'middle',*[str(a) for a in middle])
        print('n = 11, m =',11+d,'alternate',*[str(a) for a in alternate])
        assert 0 in middle and 0 not in alternate
