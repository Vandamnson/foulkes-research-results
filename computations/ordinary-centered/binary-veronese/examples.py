"""Compare the actual plethysms by transposed extraction and by binary layers."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-diagonal"))
from functools import cache
from layers import binary
from diagonal import G, add, mul, hw, wedge, clean, divisor
from endpoints import ordinary, repunit
from itertools import product, permutations
from math import factorial
assert __debug__


def deficit_three(n,c,nu):
    # Width three, with three transposed deficit letters. On a cycle
    # the empty group is exterior. Each chosen letter flips the parity.
    # Adapted from binary-diagonal/endpoints.py. Here the binary
    # coefficient at B is read at B-3 and has no negative powers.
    q,p = 3,sum(nu)
    tau = tuple(n-2-sum(t>=i for t in nu) for i in range(3,0,-1))
    # At x=1 the unsigned site counts are at most the number of ordered
    # strings in an alphabet of size 2^q*(c+1). Allow both reciprocal
    # factors per letter, denominator signs, and the 1-x difference.
    bound = ((2**q*(c+1))**n*(sum(tau)+q+2)**(2*q)*factorial(q)*2)
    bits = bound.bit_length()+3
    base = 1<<bits

    @cache
    def site(r,w):
        if r==0:
            return int(not any(w))
        v = 0
        for j in range(1,r+1):
            for letters in product(*(range(1+int(z>=j)) for z in w)):
                m = sum(letters)
                child = site(r-j,tuple(z-j*l for z,l in zip(w,letters)))
                term = repunit(child,bits*j,c-2+m)
                v += (-1)**((j-1)*(1+m))*term
        y,rem = divmod(v,r)
        assert not rem and y>=0
        return y

    @cache
    def remove(i,w):
        if i==0:
            return site(n,w)
        j = i-1
        return sum((-1)**l*repunit(remove(i-1,w[:j]+(w[j]-l,)+w[j+1:]),bits,l+1)
                   for l in range(w[j]+1))

    ans = 0
    for perm in permutations(range(q)):
        sign = (-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        target = tuple(h+v-i for i,(h,v) in enumerate(zip(tau,perm)))
        if min(target)>=0:
            ans += sign*remove(q,target)
    ans *= 1-base
    size = n*c-p-6
    out = [0]*(size+1)
    for i in range(size//2+1):
        # Round before centering so a negative earlier digit cannot borrow.
        higher = ans if i==0 else ((ans>>(bits*i-1))+1)//2
        val = (higher+base//2)%base-base//2
        assert 0<=val<=bound
        for h in range(i,size-i+1):
            out[h] += val
    remove.cache_clear()
    site.cache_clear()
    return clean(tuple(out))


def range_data(a,g,h,r,t):
    assert 0<=t<=r<=a-h-2
    L,b = a-h,a+g
    nu = (3,)*t+(2,)*(r-t)+(1,)*(L-2-r)
    q,z = nu[0],nu.count(nu[0])
    assert len(nu)==L-2 and z>0
    hi = L*(L-2*q)//2
    thin = sum(nu)+q-1-z<2*(L-1)+nu.count(1)
    if t>=2:
        assert not thin
        hi = min(hi,z*(z+1)//2)
    else:
        assert thin
    assert hi>=q and a*b-2*hi-sum(nu)>=0
    return nu,q,hi


def previous(a,b,nu,B):
    L,q,z = len(nu)+2,nu[0],nu.count(nu[0])
    m = b-L
    return (2*(B+sum(nu))+(q+m)**2<=(L-3)**2 and (z>=m or B>q+a*m))


# Adapted from binary-diagonal/layers.py with the full index truncation.
def verify(args):
    a,g,h,r,t = args
    b,L = a+g,a-h
    nu,lo,hi = range_data(*args)
    p = sum(nu)
    @cache
    def K(n,c):
        if t>=2:
            return deficit_three(n,c,nu)
        return binary(n,c,L,r,t)
    @cache
    def Q(s,c):
        v = ()
        for j in range(s-L+1):
            v = add(v,mul(wedge(c,j),K(s-j,c)),(-1)**j)
        return clean(v)

    weights = [a*b-p-2*B for B in range(lo,hi+1)]
    checked = negative = layers = 0
    source = target = ()
    for s in range(L,b+1):
        u,k = a-s,b-s
        last = clean(mul(Q(s,a),G(a,k)))
        target = add(target,last)
        if u<0:
            test = hw(last)
            assert all(test.get(v,0)>=0 for v in weights)
            continue
        first = clean(mul(Q(s,b),G(b,u)))
        source = add(source,first)
        check_s = check_t = ()
        for i in range(min(k,s)+1):
            Z = ()
            for l in range(i+1):
                Z = add(Z,mul(Q(s,a+k-l),divisor(s,i,u,k,l)),(-1)**(i-l))
            Z = clean(Z)
            x = clean(mul(Z,G(k+i,u-i))) if i<=u else ()
            y = clean(mul(Z,G(u+i,k-i)))
            check_s = add(check_s,x)
            check_t = add(check_t,y)
            if not i:
                assert x==y
                continue
            layers += 1
            radius = (u+i)*(k-i)
            for v,c in hw(Z).items():
                negative += int(c<0)
                if min(abs(v-w) for w in weights)<=radius:
                    assert c>=0
                    checked += 1
            diff = hw(add(y,x,-1))
            assert all(diff.get(w,0)>=0 for w in weights)
        assert first==clean(check_s) and last==clean(check_t)
    assert clean(source)==K(a,b)
    assert clean(target)==K(b,a)
    S,T = hw(source),hw(target)
    result = [(S.get(v,0),T.get(v,0)) for v in weights]
    assert all(0<=x<=y for x,y in result)
    return layers,checked,negative,result


def main():
    # Retain the mixed extraction of layers.py
    # and change its inputs to the new criterion. Allow k>s in the identity.
    count = positive = outside = 0
    print("a b L q z B_max S(max) T(max) layers tested_weights negative_elsewhere positive_outside")
    for a,b,L,r,t in [(a,b,L,r,0) for a,b,L,r in [(7,8,5,2),(8,12,5,3),(9,14,6,4),(10,13,7,5),
                    (12,13,8,5),(12,14,8,6),(13,15,7,5),(12,17,8,6),
                    (14,18,9,7),(15,16,10,7),(16,17,10,8),(16,18,11,7)]]+[
        (9,11,8,4,1),(10,14,8,5,1),(11,12,9,5,1),(12,14,10,5,1),
        (13,14,9,6,1),(14,15,10,7,1),(15,16,11,7,1),
        (11,13,9,7,4),(12,13,9,7,4),(12,14,9,7,5),
        (12,13,10,8,5),(13,14,10,8,6)]:
        args = (a,b-a,a-L,r,t)
        nu,lo,hi = range_data(*args)
        S,T = ordinary(a,b,nu),ordinary(b,a,nu)
        n,w,neg,pairs = verify(args)
        assert pairs==[(S[B],T[B]) for B in range(lo,hi+1)]
        pos = [B for B in range(lo,hi+1) if S[B]>0]
        extra = sum(not previous(a,b,nu,B) for B in pos)
        count += len(pairs)
        positive += len(pos)
        outside += extra
        print(a,b,L,nu[0],nu.count(nu[0]),hi,*pairs[-1],n,w,neg,extra,flush=True)
    print("comparisons",count,"positive sources",positive,"positive outside Diagonal Theorem 1",outside)


if __name__=="__main__":
    main()
