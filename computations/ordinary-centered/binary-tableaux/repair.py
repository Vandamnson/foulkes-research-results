"""Subtract the Koszul correction, check the remaining terms, and restore by tableaux."""
import sys
from pathlib import Path
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-veronese"))
from examples import G, hw, binary, deficit_three, ordinary, add, mul, clean, divisor, wedge
from corners import alternating, hook
assert __debug__


def correction(m,P,s,c,v):
    j = s-m
    if j<v+1 or j>c:
        return ()
    assert m*c-P-j>=0
    prod = mul(wedge(c-1,j),G(1,m*c-P-j))
    return tuple((-1)**(j-v-1)*x for x in prod)


def by_tableaux(a,b,m,v,d,B):
    if m>b:
        return 0
    x = B-d
    start = max(0,a-m)
    stop = min(b-m,a)
    value = sum(hook(H,a+b-m-H+1,v+1).get(x,0) for H in range(start+1,stop+1))
    assert value==alternating(b-m,a,v+1).get(x,0)-alternating(a-m,b,v+1).get(x,0)
    return value


def inspect(a,b,L,z):
    nu = (3,)*z+(2,)*(L-2-z)
    d,p = 2-z,sum(nu)
    assert z<L-2 and p+2*d==2*L-z
    m,P = L,p+2*d
    Bs = list(range(3,L*(L-6)//2+1))
    weights = [a*b-p-2*B for B in Bs]
    @cache
    def K(n,c):
        if z==1:
            return binary(n,c,L,L-2,z)
        return deficit_three(n,c,nu)

    @cache
    def Q(s,c):
        ans = ()
        for j in range(s-L+1):
            ans = add(ans,mul(wedge(c,j),K(s-j,c)),(-1)**j)
        return clean(ans)

    @cache
    def corrected(s,c):
        return clean(add(Q(s,c),correction(m,P,s,c,z),-1))

    def at(V):
        data = hw(V)
        return [data.get(w,0) for w in weights]

    def incidence(fun,s,u,k,i):
        ans = ()
        for l in range(i+1):
            ans = add(ans,mul(fun(s,a+k-l),divisor(s,i,u,k,l)),(-1)**(i-l))
        return clean(ans)

    def negative(V,radius):
        return sum(c<0 and min(abs(v-w) for w in weights)<=radius for v,c in hw(V).items())

    oldbad = 0
    full = regular = error = ()
    for s in range(L,b+1):
        u,k = a-s,b-s
        def piece(fun):
            t = mul(fun(s,a),G(a,k))
            if u<0:
                return clean(t)
            return clean(add(t,mul(fun(s,b),G(b,u)),-1))

        before = piece(Q)
        after = piece(corrected)
        corr = piece(lambda n,c:correction(m,P,n,c,z))
        assert before==clean(add(after,corr))
        full = add(full,before)
        error = add(error,corr)
        regular = add(regular,after)
        if (a,b,L,z)==(8,11,8,1):
            print("  B=7, s",s,"ordinary regular correction",at(before)[4],at(after)[4],at(corr)[4])
        assert min(at(after))>=0
        if s>a:
            oldbad += negative(before,0)
            continue
        restored = ()
        for i in range(1,min(k,s)+1):
            radius = (u+i)*(k-i)
            oldbad += negative(incidence(Q,s,u,k,i),radius)
            Z = incidence(corrected,s,u,k,i)
            assert negative(Z,radius)==0,(a,b,L,z,s,i)
            D = G(u+i,k-i)
            if i<=u:
                D = add(D,G(k+i,u-i),-1)
            delta = mul(Z,D)
            assert min(at(delta))>=0
            restored = add(restored,delta)
        assert clean(restored)==after

    S,T = ordinary(a,b,nu),ordinary(b,a,nu)
    low = [by_tableaux(a,b,L,z,d,B) for B in Bs]
    assert at(error)==low
    assert at(full)==[T[B]-S[B] for B in Bs]
    assert at(full)==[x+y for x,y in zip(at(regular),low)]
    assert all(0<=x<=y for x,y in zip(low,at(full)))
    return len(Bs),oldbad,sum(x>0 for x in low),Bs[-1],S[Bs[-1]],T[Bs[-1]],low[-1]


if __name__=="__main__":
    cases = [(8,11,8,1),(9,12,9,1),(10,13,9,1),(11,13,9,1),(12,13,9,1),
             (12,14,9,1),(13,14,9,1),(14,15,10,1),(16,17,11,1),
             (10,13,9,2),(11,13,9,2),(12,13,9,2),(11,14,10,3),(12,14,10,3)]
    totals = [0,0,0]
    print("a b L z inputs negative_before positive_bounds B_max S_max T_max bound")
    for args in cases:
        data = inspect(*args)
        print(*args,*data,flush=True)
        totals = [x+y for x,y in zip(totals,data)]
    print("inputs, negative coefficients before correction, positive lower bounds",*totals)
